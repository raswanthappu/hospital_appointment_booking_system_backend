# AppointmentIn

Input schema for booking a new appointment. This model is used by API routes when a user books an appointment.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**patient_name** | **str** | Full name of the patient. | 
**appointment_date** | **str** | Date in YYYY-MM-DD format (e.g., 2025-12-01) | 
**time_slot** | **str** | Time in HH:MM format (e.g., 09:00) | 

## Example

```python
from openapi_client.models.appointment_in import AppointmentIn

# TODO update the JSON string below
json = "{}"
# create an instance of AppointmentIn from a JSON string
appointment_in_instance = AppointmentIn.from_json(json)
# print the JSON string representation of the object
print(AppointmentIn.to_json())

# convert the object into a dict
appointment_in_dict = appointment_in_instance.to_dict()
# create an instance of AppointmentIn from a dict
appointment_in_from_dict = AppointmentIn.from_dict(appointment_in_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


