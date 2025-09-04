from typing import List

class DynamicResourceDispatcher:
    def generate_dispatch(self, decision: dict) -> List[str]:
        """合并并去重车辆列表"""
        base = decision.get('base_vehicles', [])
        add = decision.get('additional_vehicles', [])
        all_vehicles = base + add
        return list(dict.fromkeys(all_vehicles))
