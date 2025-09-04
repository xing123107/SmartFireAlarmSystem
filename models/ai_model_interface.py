# models/ai_model_interface.py
class AIModelInterface:
    def is_key_fire_unit(self, location: str) -> bool:
        """判断是否为重点防火单位（AI模型输出）"""
        # 待接入真实AI模型
        return False

    def classify_alert(self, text: str) -> dict:
        """对报警信息做语义分析，返回结构化字段"""
        # 示例输出格式
        return {
            'place_type': '高层建筑物火灾',
            'place_code': 2,
            'severity': '三级',
            'severity_code': 3,
            'trapped_people': '2人被困',
            'special_risks': ['危险品']
        }
