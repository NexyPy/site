from nexy.core.models import NexyConfigModel


class NexyConfig(NexyConfigModel):
    useTitle = "Nexy"
    useAliases = {"@": "src"}
    useVite = True
    useDevTools = False
