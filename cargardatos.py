import sqlite3
import pandas as pd
import sys

NOMBRE_BD = "localbdventas.db" 
CONSULTA_SQL_VENTAS = "SELECT * FROM ventas_mensuales;" 

def cargar_sqlite_a_pandas(db_nombre, sql_query_ventas):
    try:
        conn = sqlite3.connect(db_nombre)
        print(f"Conexión exitosa a la base de datos: {db_nombre}\n")
        df = pd.read_sql_query(sql_query_ventas, conn)
        print(f"Datos cargados en un DataFrame de Pandas con {len(df)} filas.\n")
        print("\n--- Primeras 5 filas del DataFrame ---\n")
        print(df.head())
        print("--------------------------------------\n")
        return df

    except sqlite3.Error as e:
        print(f"Error al conectar o ejecutar la consulta: {e}")
        sys.exit(1)
        
    finally:
        if 'conn' in locals() and conn:
            conn.close()
            print("Cerrando conexión a SQLite.\n")

if __name__ == "__main__":
    dataframe_resultado = cargar_sqlite_a_pandas(NOMBRE_BD, CONSULTA_SQL_VENTAS)
    