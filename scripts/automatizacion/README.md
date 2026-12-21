# Automatización de reportes (capítulo 16)

Este script lee los archivos Excel de `datos/ventas_semanales/`, los limpia, calcula los indicadores principales y genera un reporte en la carpeta `reportes/`.

## Uso

Desde la raíz del proyecto:

```bash
python scripts/automatizacion/pipeline_reporte.py
```

Salidas que crea en `reportes/`:

- `ventas_consolidadas.csv`: todos los archivos combinados y limpios.
- `ventas_por_producto.png`: gráfico de ventas por producto.
- `reporte_semanal.html`: reporte para abrir en el navegador o imprimir a PDF.
- `pipeline.log`: registro de cada ejecución y de los errores.

## Programarlo cada semana

**Linux / macOS (cron).** Abre `crontab -e` y agrega esta línea para ejecutarlo todos los lunes a las 9:00:

```cron
0 9 * * 1 cd /ruta/al/proyecto && python scripts/automatizacion/pipeline_reporte.py
```

**Windows (Programador de tareas).**

1. Abre el Programador de tareas y crea una tarea básica.
2. Repetición: semanal, lunes, 9:00.
3. Acción: "Iniciar un programa".
   - Programa: ruta a `python.exe` (por ejemplo, el de tu entorno virtual `.venv\Scripts\python.exe`).
   - Argumentos: `scripts\automatizacion\pipeline_reporte.py`.
   - "Iniciar en": la carpeta raíz del proyecto.

## Enviar el reporte por correo

El envío por correo se muestra en el capítulo 16 con `smtplib`. Nunca guardes la contraseña en el código: usa una contraseña de aplicación y guárdala en una variable de entorno (`CORREO_REMITENTE`, `CORREO_CLAVE_APP`).

## Antes de automatizar

- Ejecuta el script a mano al menos una vez y revisa las salidas.
- Prueba con un archivo faltante o corrupto para ver cómo responde.
- Revisa `reportes/pipeline.log` después de cada ejecución.
