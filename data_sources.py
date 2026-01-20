def get_basic_traffic(domain: str):
    # بيانات تقديرية – لا تتبع حقيقي
    return {
        "country": {
            "Egypt": 45,
            "Saudi Arabia": 20,
            "UAE": 15,
            "Other": 20
        },
        "device": {
            "Mobile": 70,
            "Desktop": 28,
            "Tablet": 2
        },
        "time": {
            "Peak": "8 PM – 12 AM",
            "Average Session": "2m 40s"
        }
    }
