from typing import ClassVar

from nexy.core.models import NexyConfigModel


class NexyConfig(NexyConfigModel):
    useTitle = "Nexy"
    useAliases: ClassVar[dict[str, str]] = {"@": "src"}
    useVite = True
    useDevTools = False
