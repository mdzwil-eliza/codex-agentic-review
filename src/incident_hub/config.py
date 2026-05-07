from dataclasses import dataclass
from os import getenv


@dataclass(frozen=True)
class Settings:
    database_url: str = "sqlite:///./incident_hub.db"
    seed_demo_data: bool = True

    @classmethod
    def from_env(cls) -> "Settings":
        seed_value = getenv("INCIDENT_HUB_SEED_DEMO_DATA", "true").lower()
        return cls(
            database_url=getenv("INCIDENT_HUB_DATABASE_URL", cls.database_url),
            seed_demo_data=seed_value not in {"0", "false", "no"},
        )
