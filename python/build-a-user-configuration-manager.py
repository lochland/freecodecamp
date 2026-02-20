def add_setting(settings, given_setting):
    key = given_setting[0].lower()
    value = given_setting[1].lower()
    if key in settings.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings.update({key: value})
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings, given_setting):
    key = given_setting[0].lower()
    value = given_setting[1].lower()
    if key in settings.keys():
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, given_setting):
    key = given_setting.lower()
    if key in settings.keys():
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"

def view_settings(settings):
    message = "Current User Settings:\n"
    if settings == {}:
        return "No settings available."
    else:
        for key, value in settings.items():
            key = key.title()
            message += f"{key}: {value}\n"
        return message

test_settings = {
    "theme": "dark",
    "notifications": "enabled",
    "volume": "high"
}