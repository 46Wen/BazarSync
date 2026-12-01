<p align="center">
  <img src="assets/logo.png" alt="BazarSync" width="160">
</p>

<h1 align="center">BazarSync</h1>

<p align="center">
  Aplicación de escritorio para la <b>gestión de inventario de bazares</b>, con control de acceso por roles,
  historial automático de precios y estadísticas básicas.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyQt6-GUI-41CD52?logo=qt&logoColor=white" alt="PyQt6">
  <img src="https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/bcrypt-hash%20de%20contrase%C3%B1as-555" alt="bcrypt">
</p>

---

## Descripción

BazarSync nace de un problema real de los pequeños bazares: el control del stock y de los precios suele llevarse a mano o en hojas de cálculo sueltas.
La aplicación centraliza el catálogo en una base de datos MySQL y ofrece una interfaz gráfica sencilla adaptada a cada tipo de usuario.

Proyecto desarrollado en equipo para la asignatura **Proyecto de Sistemas de la Información** del grado en
**Ingeniería Matemática aplicada al Análisis de Datos** (Universidad Europea, 2024).

## Funcionalidades

| Rol | Qué puede hacer |
|---|---|
| **Cliente** | Consultar el catálogo, buscar artículos por nombre (sin ver precios de compra). |
| **Empleado** | Todo lo anterior + añadir artículos, actualizar nombre y stock, cambiar precio de compra/venta y aplicar descuentos. |
| **Propietario** | Todo lo anterior + gestionar permisos de usuarios y acceder al menú de estadísticas (artículo más caro/barato, historial de precios). |

Además:

- **Autenticación segura**: las contraseñas se almacenan con hash **bcrypt**; los usuarios nuevos se registran como clientes.
- **Historial de precios automático**: dos *triggers* de MySQL registran cada cambio de precio de compra o de venta en la tabla `historial_precios`.
- **Catálogo de ejemplo** con más de 3.400 artículos para probar búsquedas y estadísticas.
- **Consultas parametrizadas** en todas las operaciones, lo que evita la inyección SQL.

## Arquitectura

```
BazarSync/
├── src/                     # Código de la aplicación (PyQt6)
│   ├── main.py              # Punto de entrada
│   ├── config.py            # Conexión a BD vía variables de entorno + rutas de recursos
│   ├── usuario.py           # Modelo de dominio: Usuario → Cliente / Empleado / Propietario
│   ├── articulo.py          # Modelo de dominio: Artículo
│   ├── PestañaInicial.py    # Pantalla de bienvenida (login / registro)
│   ├── IniciarSesion.py, CrearCuenta.py
│   ├── VistaCliente.py, VistaEmpleado.py, MenuPropietario.py
│   ├── MenuEstadisticas.py, HistorialDePrecios.py
│   └── …                    # Una ventana por operación (añadir, stock, precios, descuentos, permisos)
├── database/
│   ├── BazarSync.sql        # Esquema, triggers y datos de ejemplo
│   └── usuarios_demo.sql    # Un usuario de prueba por rol
├── docs/diagramas/          # Diagrama de clases y entidad-relación (PNG + draw.io)
└── assets/                  # Logotipos
```

### Modelo de datos

<p align="center">
  <img src="docs/diagramas/entidad_relacion.png" alt="Diagrama entidad-relación" width="600">
</p>

### Diagrama de clases

<p align="center">
  <img src="docs/diagramas/diagrama_clases.png" alt="Diagrama de clases" width="600">
</p>

La jerarquía `Usuario → Cliente → Empleado → Propietario` aplica herencia para que cada rol amplíe los permisos del anterior.

## Puesta en marcha

**Requisitos:** Python 3.10 o superior y un servidor MySQL 8 en local.

```bash
# 1. Clonar el repositorio
git clone https://github.com/46Wen/BazarSync.git
cd BazarSync

# 2. Crear el entorno e instalar las dependencias
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# 3. Crear la base de datos y cargar los usuarios de prueba
mysql -u root -p < database/BazarSync.sql
mysql -u root -p < database/usuarios_demo.sql

# 4. Configurar la conexión
cp .env.example .env        # y escribe tu contraseña de MySQL en .env

# 5. Lanzar la aplicación
python src/main.py
```

### Usuarios de prueba

| Usuario | Contraseña | Rol |
|---|---|---|
| `propietario_demo` | `Propietario123` | Propietario |
| `empleado_demo` | `Empleado123` | Empleado |
| `cliente_demo` | `Cliente123` | Cliente |

## Tecnologías

- **Python 3.12** y **PyQt6** para la interfaz gráfica.
- **MySQL** para la persistencia, con *triggers* para la auditoría de precios.
- **mysql-connector-python** como driver.
- **bcrypt** para el hash de contraseñas.
- **draw.io** para el modelado UML y E-R.

## Equipo

Proyecto universitario realizado en grupo de cuatro personas. Esta versión del repositorio la publica y mantiene
**Wenjie Jiang** ([@46Wen](https://github.com/46Wen)).

**Mi aportación:** diseño del modelo de datos (diagrama de clases y diagrama entidad-relación) y de las
clases de dominio (`articulo.py`, `usuario.py`). Más tarde preparé esta versión para el portafolio: centralicé la configuración de la
base de datos, eliminé las credenciales del código, añadí los usuarios de demostración y escribí la documentación.
