from typing import Optional
class SmartHome:
    def __init__(self):
        # storage for automation
        self.automations = {}
        # mock hardware state
        self.devices={
            "living_room_light": {"status":"off","brightness":0, "color":"white"},
            "kitchen_light": {"status":"off", "brightness":0},
            "thermostat":{"mode":"cool","target_temp":19},
            "heater":{"status":"off"}
        }
        # mock sensor state
        self.sensors={
            "indoor_temp":23,
            "outdoor_temp":11,
            "motion_detection":False
        }
        
    def get_all_status(self):
        full_state = {
            "device_status": self.devices,
            "sensor_readings": self.sensors,
            "active_rules": self.automations
        }
    
        return full_state
        
    def update_device(self, device_id: str, status: Optional[str] = None, brightness: Optional[int] = None, color: Optional[str] = None, target_temp: Optional[int] = None, mode: Optional[str]=None):
        if device_id not in self.devices:
            return f"Error: Device '{device_id}' not found. Available devices: '{list(self.devices.keys())}'"
        
        current_state = self.devices[device_id]
        
        updates = {}
        if status is not None: updates['status'] = status
        if brightness is not None: updates['brightness'] = brightness
        if color is not None: updates['color'] = color
        if target_temp is not None: updates['target_temp'] = target_temp
        if mode is not None: updates['mode'] = mode
        
        if device_id=="heater" and  updates.get("status")=="on":
            if self.sensors["outdoor_temp"] >=35:
                return (f"Error: safety conflict. Cannot turn on the heater because"
                        f"outdoor temperature is {self.sensors['outdoor_temp']}°C")
                
        if device_id == "thermostat" and "target_temp" in updates:
            try:
                temp_val = int(updates['target_temp'])
                if temp_val < 15 and temp_val >45:
                    return f"safety conflict: target temperature must be between 15 and 45"
            
            except ValueError:
                return "Error: temperature must be in number"
            
                
        for key in updates.keys():
            if key not in current_state:
                return f"Error: device '{device_id}' does not have a '{key}' setting"
        
        applied_changes = []
        
        for key, value in updates.items():
            self.devices[device_id][key] = value
            applied_changes.append(f"{key} set to {value}")
            
        return f"Success: {device_id} updated -> {','.join(applied_changes)}"    
            
            
    def add_rule(self, trigger: str, action: str):
        rule_id = len(self.automations) + 1
        
        new_rule = {
            "id" : rule_id,
            "trigger" : trigger,
            "action" : action
        }
        
        self.automations.append(new_rule)
        
        return (f"Success: Automation created (Id: '{rule_id}')"
                f"When '{trigger}',system will '{action}'.")

     
        