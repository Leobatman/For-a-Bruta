"""
VULCAN Core Configuration
"""

from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class VulcanConfig:
    version: str = "4.0"
    author: str = "Leonardo Pereira"
    callsign: str = "VULCAN Enterprise"
    
    # Adicionar configurações de banco de dados, API, etc. depois
    db_url: str = "sqlite:///vulcan.db"
    log_level: str = "INFO"

config = VulcanConfig()
