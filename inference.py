def estimate_age_and_gender(domain: str):
    # قواعد بسيطة – قابلة للتطوير
    age = {
        "18-24": 35,
        "25-34": 40,
        "35-44": 15,
        "45+": 10
    }

    gender = {
        "Male": 60,
        "Female": 40
    }

    return age, gender
