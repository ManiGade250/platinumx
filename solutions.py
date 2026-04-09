# Python Solutions

def convert_minutes(minutes):
    hrs = minutes // 60
    mins = minutes % 60

    if hrs == 0:
        return f"{mins} minutes"
    elif mins == 0:
        return f"{hrs} hr"
    else:
        return f"{hrs} hr {mins} minutes"

def remove_duplicates(s):
    result = ""
    for ch in s:
        if ch not in result:
            result += ch
    return result

# Example usage
print(convert_minutes(130))
print(remove_duplicates("programming"))
