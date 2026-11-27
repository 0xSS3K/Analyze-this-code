# Modulo de proveedor - revision de integracion Hotel Hazbyte.

def register_provider(name: str, endpoint: str) -> dict:
    return {"name": name, "endpoint": endpoint, "status": "pending-review"}


def health_check(endpoint: str) -> bool:
    return endpoint.startswith("https://")
