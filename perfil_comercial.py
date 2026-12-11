from pyspark.sql import SparkSession, functions as F
from sedona.spark import SedonaContext
from pyproj import Transformer

GIROS = {
    "461110": "Abarrotes",
    "465311": "Papelerias",
    "722515": "Cafeterias",
    "464111": "Farmacias"
}

spark = (
    SparkSession.builder
    .appName("PerfilComercialCDMX")
    .master("local[*]")
    .config("spark.driver.memory", "2g")
    .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer")
    .config(
        "spark.kryo.registrator",
        "org.apache.sedona.core.serde.SedonaKryoRegistrator"
    )
    .config("spark.sql.extensions", "org.apache.sedona.sql.SedonaSqlExtensions")
    .config("spark.sql.autoBroadcastJoinThreshold", "-1")
    .getOrCreate()
)

sedona = SedonaContext.create(spark)
spark.sparkContext.setLogLevel("ERROR")

HDFS = "hdfs://localhost:9000"

denue = spark.read.format("geoparquet").load(
    f"{HDFS}/data/raw/geodatos_mexico/denue_nacional.parquet"
)

censo = spark.read.format("geoparquet").load(
    f"{HDFS}/data/raw/geodatos_mexico/censo_2020_nacional.parquet"
)

transformador = Transformer.from_crs(
    "EPSG:4326", "EPSG:6372", always_xy=True
)

def perfil_comercial(lat, lon, radio=500):
    x, y = transformador.transform(lon, lat)

    # Filtrado espacial de establecimientos
    negocios_cercanos = (
        denue
        .filter(
            (F.expr("ST_X(geometry)") >= x - radio) &
            (F.expr("ST_X(geometry)") <= x + radio) &
            (F.expr("ST_Y(geometry)") >= y - radio) &
            (F.expr("ST_Y(geometry)") <= y + radio)
        )
        .filter(
            F.expr(
                f"ST_Distance(geometry, ST_Point({x}, {y})) <= {radio}"
            )
        )
    )

    resumen_negocios = negocios_cercanos.agg(
        F.count("*").alias("total_establecimientos"),
        *[
            F.sum(
                F.when(F.col("codigo_act") == codigo, 1).otherwise(0)
            ).alias(nombre)
            for codigo, nombre in GIROS.items()
        ]
    ).first().asDict()

    # Censo: manzanas que intersectan el círculo
    manzanas_cercanas = censo.filter(
        F.expr(
            f"ST_Intersects(geometry, "
            f"ST_Buffer(ST_Point({x}, {y}), {radio}))"
        )
    )

    resumen_censo = manzanas_cercanas.agg(
        F.count("*").alias("manzanas"),
        F.sum(F.greatest(F.col("POBTOT"), F.lit(0))).alias("poblacion"),
        F.sum(F.greatest(F.col("VIVTOT"), F.lit(0))).alias("viviendas")
    ).first().asDict()

    return {
        "latitud": lat,
        "longitud": lon,
        "radio_metros": radio,
        **resumen_censo,
        **resumen_negocios
    }

if __name__ == "__main__":
    import json

    try:
        resultado = perfil_comercial(19.4326, -99.1332)
        print("\n=== PERFIL COMERCIAL 500 M ===")
        print(json.dumps(resultado, indent=2, ensure_ascii=False))
    finally:
        spark.stop()
