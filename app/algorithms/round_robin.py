# Round Robin Algorithm
# Distributes requests sequentially across all online servers.

class RoundRobin:
    def __init__(self):
        self.current_index = 0

    def _is_online(self, server):
        if isinstance(server, dict):
            return server.get("status") == "online"
        return getattr(server, "status", None) == "online"

    def get_next_server(self, servers):
        online_servers = [s for s in servers if self._is_online(s)]
        if not online_servers:
            return None

        server = online_servers[self.current_index % len(online_servers)]
        self.current_index += 1
        return server

round_robin_balancer = RoundRobin()