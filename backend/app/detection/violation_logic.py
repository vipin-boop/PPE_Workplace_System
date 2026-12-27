import time

last_violation = {}

def allow_violation(person_id, vtype, cooldown):
    key = f"{person_id}_{vtype}"
    now = time.time()

    if key not in last_violation or now - last_violation[key] > cooldown:
        last_violation[key] = now
        return True

    return False
