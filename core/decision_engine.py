import json
from typing import Dict, List

class MultiDimensionalDecisionEngine:
    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> Dict:
        """加载规则"""
        with open('config/rules.json', 'r', encoding='utf-8') as f:
            return json.load(f)

    def make_decision(self, info: Dict) -> Dict:
        """生成决策结果"""
        base_vehicles = self._get_base_vehicles(info)
        additional_vehicles = self._get_additional_vehicles(info)
        priority = self._calculate_priority(info)

        return {
            'base_vehicles': base_vehicles,
            'additional_vehicles': additional_vehicles,
            'priority': priority
        }

    def _get_base_vehicles(self, info: Dict) -> List[str]:
        """获取基础车辆"""
        place_code = info.get('place_code')
        severity_code = info.get('severity_code')

        if not place_code or not severity_code:
            return []

        key = f"({place_code}, {severity_code})"
        return self.rules['vehicle_dispatch_rules'].get(key, [])

    def _get_additional_vehicles(self, info: Dict) -> List[str]:
        """增派特殊车辆"""
        vehicles = []
        special_risks = info.get('special_risks', [])
        trapped_people = info.get('trapped_people', '')

        # 根据特殊风险增派
        for risk in special_risks:
            addons = self.rules.get('special_risks_addons', {}).get(risk, [])
            vehicles.extend(addons)

        # 根据被困人数增派
        if '人被困' in trapped_people:
            if '救援车' not in vehicles:
                vehicles.append('救援车')
            if int(trapped_people.split('人')[0]) > 3 and '救护车' not in vehicles:
                vehicles.append('救护车')

        return list(set(vehicles))  # 去重

    def _calculate_priority(self, info: Dict) -> int:
        """计算优先级"""
        place_code = info.get('place_code', 1)
        severity_code = info.get('severity_code', 1)
        return place_code * 10 + severity_code
