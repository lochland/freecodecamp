full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):

    if not isinstance(name, str):
        return "The character name should be a string"
    elif name == "":
        return "The character should have a name"
    elif len(name) > 10:
        return "The character name is too long"
    elif name.count(" ") > 0:
        return "The character name should not contain spaces"
    elif not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers"
    elif strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    elif strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"
    elif not (strength + intelligence + charisma) == 7:
        return "The character should start with 7 points"
    else:
        final_text = name + "\nSTR " + full_dot * strength + empty_dot * (10-strength) + "\nINT " + full_dot * intelligence + empty_dot * (10-intelligence) + "\nCHA " + full_dot * charisma + empty_dot * (10-charisma)
        return final_text

print(create_character(input("Input name: "), int(input("Input strength: ")), int(input("Input intelligence: ")), int(input("Input charisma: "))))