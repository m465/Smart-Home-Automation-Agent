from typing import Optional
from langchain_core.tools import tool
from pydantic import BaseModel, Field, model_validator
from SmartHome import SmartHome
import json

home = SmartHome()

class UpdateDeviceInput(BaseModel):
    device_id: str = Field(
        ...,
        description="The exact Id of the device to control (e.g. 'living_room_light','heater')."
    )
    status: Optional[str] = Field(
        None,
        description="Device status: 'on' or 'off'"
    )
    brightness: Optional[int] = Field(
        None,
        description="Brightness level (0-100)"
    )
    target_temp: Optional[int] = Field(
        None,
        description="Temperature setting in Celsius"
    )
    color: Optional[str] = Field(
        None,
        description="Lights color (e.g. red, yellow, green)"
    )
    mode: Optional[str] = Field(
        None,
        description="Device mode (e.g., 'heat', 'cool', 'auto')"
    )
    
    @model_validator(mode='after')
    def check_at_least_one_update(self):
        if not any([self.status, self.brightness, self.target_temp, self.color]):
            raise ValueError("At least one setting must be provided")
        return self
    
        
class AddRuleInput(BaseModel):
    trigger: str = Field(
        ...,
        description="The condition that triggers the rule (e.g. 'temperature > 35')."
    )
    action :str = Field(
        ...,
        description="The action to take when triggered (e.g.' turn-on the AC)."
    )
    
    
@tool(args_schema=UpdateDeviceInput)
def  update_device_tool(device_id: str, status: Optional[str] = None, brightness: Optional[int] = None, color: Optional[str] = None, target_temp: Optional[int] = None, mode: Optional[str]=None) -> str:
    """update the setting of smart home devices.
    You MUST PROVIDE THE 'updates' DICTIONARY with the new values. 
    """  
    return home.update_device(device_id=device_id,
        status=status,
        brightness=brightness,
        color=color,
        target_temp=target_temp,
        mode=mode)   

@tool(args_schema=AddRuleInput)
def add_rule_tool(trigger: str, action: str) ->str:
    """ 
    Add a new automation rule to the system.
    use it when user say 'if X happens do Y'
    """
    return home.add_rule(trigger,action)

@tool
def get_status_tool() ->str:
    """
    returns the current status of the devices and sensors.
    always call this first to understand the current-state/context.
    """
    return json.dumps(home.get_all_status())

smart_home_tools = [get_status_tool, update_device_tool, add_rule_tool]