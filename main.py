import json
from smart_fire_alarm_system import SmartFireAlarmSystem


def main():
    system = SmartFireAlarmSystem()

    alert_text = "摩尔着火，火势很大，没有人员被困"

    result = system.process_alert(alert_text)

    print("【提取信息】")
    print(json.dumps(result["extracted_info"], ensure_ascii=False, indent=2))
    print("\n【派遣方案】")
    print("\n".join(result["dispatch_plan"]))

if __name__ == "__main__":
    main()
