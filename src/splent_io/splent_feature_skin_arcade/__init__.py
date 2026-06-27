from splent_framework.blueprints.base_blueprint import create_blueprint

skin_arcade_bp = create_blueprint(__name__)

# Design tokens (the real innosoftdays.com palette/fonts, cleaned up).
ARCADE_TOKENS = {
    "primary": "#1E63BD",
    "primary_contrast": "#FFFFFF",
    "accent": "#EAA903",
    "bg": "#FAFCE6",
    "surface": "#FFFFFF",
    "text": "#1B2430",
    "heading": "#0B1320",
    "muted": "#5B6472",
    "border": "#0B1320",
    "radius": "10px",
    "container": "1160px",
    "font_body": "'Roboto', system-ui, sans-serif",
    "font_heading": "'Pixelify Sans', system-ui, cursive",
    "font_display": "'Pixelify Sans', system-ui, cursive",
    "font_url": "https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;500;600;700&family=Roboto:wght@400;500;700&display=swap",
}


def init_feature(app):
    # A skin sets the theme tokens; skin.css (via the layout.head hook) adds the
    # concrete look on top of the theme's brand-agnostic base stylesheet.
    app.config["THEME_TOKENS"] = ARCADE_TOKENS


def inject_context_vars(app):
    return {}
