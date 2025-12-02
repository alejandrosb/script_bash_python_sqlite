#!/bin/bash

PYTHON_SCRIPT="cargardatos.py"

echo "Iniciando el proceso de carga de SQLite a Pandas."
echo -e "\\n"

if [ ! -f "$PYTHON_SCRIPT" ]; then
    echo "Error: El archivo $PYTHON_SCRIPT no se encontró."
    exit 1
fi

python3 "$PYTHON_SCRIPT"

if [ $? -eq 0 ]; then
    echo "Proceso de carga completado."
else
    echo "El script de Python falló."
fi