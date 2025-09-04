from core.info_extractor import SmartInfoExtractor
from core.decision_engine import MultiDimensionalDecisionEngine
from core.dispatcher import DynamicResourceDispatcher


class SmartFireAlarmSystem:
    def __init__(self):
        self.extractor = SmartInfoExtractor()
        self.decider = MultiDimensionalDecisionEngine()
        self.dispatcher = DynamicResourceDispatcher()

    def process_alert(self, alert_text: str) -> dict:
        """处理报警信息"""
        extracted_info = self.extractor.extract(alert_text)

        # 如果是RAG返回，则直接返回
        if 'dispatch_plan' in extracted_info:
            return {
                'extracted_info': extracted_info,
                'dispatch_plan': extracted_info['dispatch_plan'],
                'source': 'RAG'
            }

        # 否则走常规流程
        decision = self.decider.make_decision(extracted_info)
        dispatch_plan = self.dispatcher.generate_dispatch(decision)

        return {
            'extracted_info': extracted_info,
            'dispatch_plan': dispatch_plan,
            'source': '智能决策'
        }
