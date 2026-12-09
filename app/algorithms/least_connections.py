# Least Connections Algorithm
# Selects the online server with the fewest active connections.

class LeastConnections:
    def _get_connections(self, server):
        if isinstance(server, dict):
            return server.get("active_connections", 0) or 0
        return getattr(server, "active_connections", 0) or 0

    def _is_online(self, server):
        if isinstance(server, dict):
            return server.get("status") == "online"
        return getattr(server, "status", None) == "online"

    def get_next_server(self, servers):
        online_servers = [s for s in servers if self._is_online(s)]
        if not online_servers:
            return None
        return min(online_servers, key=self._get_connections)

least_connections_balancer = LeastConnections()