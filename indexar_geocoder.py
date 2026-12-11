from pathlib import Path
import json
import pyarrow.parquet as pq
from elasticsearch import Elasticsearch, helpers

RUTA = Path.home() / "geocoder_listo_09"
CHECKPOINT = Path.home() / "geocoder_checkpoint.json"
INDICE = "geocoder_mexico"
BATCH = 1000

es = Elasticsearch(
    "http://localhost:9200",
    request_timeout=120,
    max_retries=3,
    retry_on_timeout=True
)

mapping = {
    "properties": {
        "DIRECCION_COMPLETA": {"type": "text"},
        "CP": {"type": "keyword"},
        "NOM_MUN": {"type": "keyword"},
        "NOM_ENT": {"type": "keyword"},
        "location": {"type": "geo_point"}
    }
}

# Crear el índice solo si todavía no existe
if not es.indices.exists(index=INDICE):
    es.indices.create(
        index=INDICE,
        settings={
            "number_of_shards": 1,
            "number_of_replicas": 0
        },
        mappings=mapping
    )
else:
    es.indices.put_mapping(index=INDICE, properties=mapping["properties"])

archivos = sorted(RUTA.glob("*.parquet"))
assert archivos, "No se encontraron archivos Parquet"

# Recuperar punto de avance anterior
avance = 0
if CHECKPOINT.exists():
    avance = json.loads(CHECKPOINT.read_text())["lotes"]

print(f"Índice: {INDICE}", flush=True)
print(f"Lotes completados previamente: {avance}", flush=True)

lote_global = 0
procesados = 0

for num_archivo, archivo in enumerate(archivos):
    parquet = pq.ParquetFile(archivo)
    fila_inicial = 0

    for batch in parquet.iter_batches(batch_size=BATCH):
        filas = batch.to_pylist()
        cantidad = len(filas)

        if lote_global < avance:
            lote_global += 1
            fila_inicial += cantidad
            continue

        acciones = []

        for i, fila in enumerate(filas):
            lat = fila.get("Latitud")
            lon = fila.get("Longitud")

            if lat is None or lon is None:
                raise ValueError(
                    f"Coordenadas faltantes: archivo {num_archivo}, "
                    f"fila {fila_inicial + i}"
                )

            acciones.append({
                "_index": INDICE,
                "_id": f"{num_archivo}_{fila_inicial + i}",
                "_source": {
                    "DIRECCION_COMPLETA": fila["DIRECCION_COMPLETA"],
                    "CP": fila["CP"],
                    "NOM_MUN": fila["NOM_MUN"],
                    "NOM_ENT": fila["NOM_ENT"],
                    "location": f"{lat},{lon}"
                }
            })

        # Solo guardar avance cuando el lote fue indexado
        ok, _ = helpers.bulk(
            es,
            acciones,
            chunk_size=500,
            max_retries=3,
            raise_on_error=True,
            request_timeout=120
        )

        procesados += ok
        lote_global += 1
        fila_inicial += cantidad

        temporal = CHECKPOINT.with_suffix(".tmp")
        temporal.write_text(json.dumps({"lotes": lote_global}))
        temporal.replace(CHECKPOINT)

        if lote_global % 50 == 0:
            print(
                f"Lotes: {lote_global:,} | "
                f"Documentos enviados en esta ejecución: {procesados:,}",
                flush=True
            )

es.indices.refresh(index=INDICE)

print("\n=== INDEXACIÓN TERMINADA ===")
print("Documentos en Elasticsearch:",
      es.count(index=INDICE)["count"])
