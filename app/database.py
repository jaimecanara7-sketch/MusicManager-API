"""Configuración centralizada del cliente Supabase."""
import os

from dotenv import load_dotenv
from supabase import Client, create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
# Admite ambos nombres para no romper la configuración local ya existente.
SUPABASE_KEY = os.getenv("SUPABASE_SECRET_KEY") or os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "Faltan SUPABASE_URL y/o SUPABASE_SECRET_KEY (también se admite SUPABASE_KEY) en el entorno."
    )

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
