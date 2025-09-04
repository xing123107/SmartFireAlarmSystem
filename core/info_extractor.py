import json
from typing import Dict, List, Optional

class SmartInfoExtractor:
    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> Dict:
        """加载配置文件"""
        with open('config/rules.json', 'r', encoding='utf-8') as f:
            return json.load(f)

    def extract(self, text: str) -> Dict[str, any]:
        """从报警文本中提取关键信息"""
        result = {
            'location': None,
            'place_type': None,
            'place_code': None,
            'severity': None,
            'severity_code': None,
            'trapped_people': None,
            'special_risks': [],
            'additional_info': {}
        }

        # 1. 判断是否为重点防火单位（AI模型接口）
        is_key_unit = self._is_key_fire_unit(text)
        if is_key_unit:
            # 调用RAG获取预案
            pre_plan = self._get_rag_plan(text)
            if pre_plan:
                return {
                    'location': text,
                    'dispatch_plan': pre_plan,
                    'source': 'RAG'
                }

        # 2. 使用规则或AI模型进行语义分析
        ai_output = self._call_ai_model(text)
        if ai_output:
            result.update(ai_output)
        else:
            # 回退到规则匹配
            result['location'] = self._extract_location(text)
            result['place_type'], result['place_code'] = self._classify_place(text)
            result['severity'], result['severity_code'] = self._classify_severity(text)
            result['trapped_people'] = self._extract_trapped_people(text)
            result['special_risks'] = self._extract_special_risks(text)

        return result

    def _is_key_fire_unit(self, text: str) -> bool:
        """判断是否为重点防火单位（AI模型）"""
        # 示例：调用外部AI模型
        # return ai_model.is_key_unit(text)
        return False  # 占位

    def _get_rag_plan(self, text: str) -> Optional[List[str]]:
        """通过RAG获取预设预案"""
        # 示例：查询数据库或向量库
        predefined_plans = {
            "XX化工厂": ["特种消防车×3", "泡沫车×3", "防化车", "指挥车"],
            "XX商场": ["大型水罐车×2", "登高车", "救援车×2"]
        }
        for key in predefined_plans:
            if key in text:
                return predefined_plans[key]
        return None

    def _call_ai_model(self, text: str) -> Dict:
        """调用AI模型进行语义分析"""
        # 示例输出
        return {
            'place_type': '化工单位火灾',
            'place_code': 6,
            'severity': '三级',
            'severity_code': 3,
            'trapped_people': '2人被困',
            'special_risks': ['危险品', '爆炸']
        }

    def _extract_location(self, text: str) -> str:
        """提取位置"""
        import re
        pattern = r'在([^，。,;；\s]+)'
        match = re.search(pattern, text)
        return match.group(1) if match else ""

    def _classify_place(self, text: str) -> tuple:
        """分类场所类型"""
        patterns = self.rules['location_patterns']
        for name, code in patterns.items():
            if name in text:
                return name, code
        return None, None

    def _classify_severity(self, text: str) -> tuple:
        """分类火势程度"""
        severity_map = {
            '轻微': ['小火', '冒烟', '刚开始'],
            '一般': ['中等', '扩散', '蔓延'],
            '严重': ['大火', '大面积', '烧毁'],
            '极其严重': ['特大', '爆炸', '坍塌']
        }
        for level, keywords in severity_map.items():
            for kw in keywords:
                if kw in text:
                    return level, {'轻微': 1, '一般': 2, '严重': 3, '极其严重': 4}[level]
        return None, None

    def _extract_trapped_people(self, text: str) -> str:
        """提取被困人数"""
        import re
        pattern = r'(\d+人被困|有人被困|困住了\d+人)'
        match = re.search(pattern, text)
        return match.group(1) if match else "无"

    def _extract_special_risks(self, text: str) -> List[str]:
        """提取特殊风险"""
        risks = []
        if '危险品' in text or '化学品' in text:
            risks.append('危险品')
        if '爆炸' in text:
            risks.append('爆炸')
        if '高空' in text:
            risks.append('高空')
        return risks
