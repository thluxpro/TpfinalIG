import boto3
from pprint import pprint
from decimal import Decimal

# Inicializar conexión a DynamoDB
dynamodb = boto3.resource("dynamodb")

# Acceder a las tablas
data_table = dynamodb.Table("CorporateData")
log_table = dynamodb.Table("CorporateLog")

# Función para mostrar registros de CorporateData
def mostrar_corporate_data(limit=10):
    print(f"\nÚltimos {limit} registros en CorporateData:")
    response = data_table.scan()
    items = response.get("Items", [])
    for item in items[-limit:]:
        pprint(item)

# Función para mostrar registros de CorporateLog
def mostrar_corporate_log(limit=10):
    print(f"\nÚltimos {limit} registros en CorporateLog:")
    response = log_table.scan()
    items = response.get("Items", [])
    # Ordenar por timestamp como string
    items.sort(key=lambda x: str(x.get("timestamp", "")), reverse=True)
    for item in items[:limit]:
        pprint(item)

if __name__ == "__main__":
    #mostrar_corporate_data(limit=5)
    mostrar_corporate_log(limit=50)