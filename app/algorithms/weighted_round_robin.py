# Weighted Round Robin Algorithm
# Distributes requests proportionally based on server weight.
# A server with weight 3 receives 3x more requests than weight 1.

class WeightedRoundRobin:
    def __init__(self):
        self.current_index = 0

    def _is_online(self, server):
        if isinstance(server, dict):
            return server.get("status") == "online"
        return getattr(server, "status", None) == "online"

    def _get_weight(self, server):
        if isinstance(server, dict):
            return server.get("weight", 1) or 1
        return getattr(server, "weight", 1) or 1

    def get_next_server(self, servers):
        online_servers = [s for s in servers if self._is_online(s)]
        if not online_servers:
            return None

        weighted_list = []
        for server in online_servers:
            for _ in range(self._get_weight(server)):
                weighted_list.append(server)

        if not weighted_list:
            return None

        server = weighted_list[self.current_index % len(weighted_list)]
        self.current_index += 1
        return server

weighted_balancer = WeightedRoundRobin()