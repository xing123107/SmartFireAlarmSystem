# models/rag_service.py
class RAGService:
    def get_predefined_plan(self, location: str) -> list:
        """根据地点查询预设应急预案"""
        # 示例：从数据库或向量库中检索
        predefined_plans = {
            "XX化工厂": ["特种消防车×3", "泡沫车×3", "防化车", "指挥车"],
            "XX商场": ["大型水罐车×2", "登高车", "救援车×2"]
        }
        return predefined_plans.get(location, [])
