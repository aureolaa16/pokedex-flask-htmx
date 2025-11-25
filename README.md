# Pokédex Flask + HTMX

Aplicación web de Pokédex que muestra los primeros 151 Pokémon de la primera generación.

## Características

- Lista de 151 Pokémon con imágenes
- Vista detallada con estadísticas, tipos, habilidades
- Navegación entre Pokémon (anterior/siguiente)
- Diseño responsivo con Tailwind CSS
- Carga dinámica con HTMX
- Datos de PokeAPI

## Requisitos

- Python 3.8+
- pip

## Instalación

1. Clonar el repositorio
2. Crear entorno virtual:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Ejecutar el servidor de desarrollo:

```bash
python run.py
```

Visitar: http://127.0.0.1:5000

## Testing

Ejecutar tests:

```bash
pytest
```

Con cobertura:

```bash
pytest --cov=app tests/
```

## Estructura del Proyecto

```
.
├── app/
│   ├── __init__.py           # Factory de Flask
│   ├── routes.py             # Rutas de la aplicación
│   ├── services/
│   │   └── pokeapi.py        # Servicio de PokeAPI
│   ├── templates/            # Templates Jinja2
│   └── static/
│       └── css/styles.css    # Estilos personalizados
├── tests/                    # Tests con pytest
├── run.py                    # Punto de entrada
└── requirements.txt          # Dependencias
```

## Tecnologías

- **Flask 3.0** - Framework web
- **HTMX 1.9** - Interactividad sin JavaScript
- **Tailwind CSS 3.x** - Estilos
- **PokeAPI v2** - Datos de Pokémon
- **pytest** - Testing

## Licencia

MIT
