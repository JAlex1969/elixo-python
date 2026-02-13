from flask import Blueprint, render_template, session

pages_bp = Blueprint('pages', __name__)

@pages_bp.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@pages_bp.route('/auth')
def auth():
    """Authentication page (login/register)"""
    return render_template('auth.html')

@pages_bp.route('/mapa')
def mapa():
    """Interactive map page"""
    return render_template('mapa.html')

@pages_bp.route('/educacao')
def educacao():
    """Education page"""
    return render_template('educacao.html')

@pages_bp.route('/classificacao')
def classificacao():
    """Classification page"""
    return render_template('classificacao.html')

@pages_bp.route('/contato')
def contato():
    """Contact page"""
    return render_template('contato.html')
