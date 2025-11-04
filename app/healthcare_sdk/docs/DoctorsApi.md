# openapi_client.DoctorsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_doctor_doctors_post**](DoctorsApi.md#add_doctor_doctors_post) | **POST** /doctors/ | Add Doctor
[**book_appointment_doctors_doctor_id_appointments_post**](DoctorsApi.md#book_appointment_doctors_doctor_id_appointments_post) | **POST** /doctors/{doctor_id}/appointments/ | Book Appointment
[**cancel_appointment_doctors_appointments_appointment_id_delete**](DoctorsApi.md#cancel_appointment_doctors_appointments_appointment_id_delete) | **DELETE** /doctors/appointments/{appointment_id} | Cancel Appointment
[**get_available_doctors_doctors_available_get**](DoctorsApi.md#get_available_doctors_doctors_available_get) | **GET** /doctors/available | Get Available Doctors
[**get_booked_slots_doctors_doctor_id_booked_slots_get**](DoctorsApi.md#get_booked_slots_doctors_doctor_id_booked_slots_get) | **GET** /doctors/{doctor_id}/booked_slots | Get Booked Slots
[**get_doctor_details_doctors_doctor_id_get**](DoctorsApi.md#get_doctor_details_doctors_doctor_id_get) | **GET** /doctors/{doctor_id} | Get Doctor Details
[**get_my_appointments_doctors_appointments_my_get**](DoctorsApi.md#get_my_appointments_doctors_appointments_my_get) | **GET** /doctors/appointments/my | Get My Appointments
[**list_doctors_doctors_get**](DoctorsApi.md#list_doctors_doctors_get) | **GET** /doctors/ | List Doctors


# **add_doctor_doctors_post**
> DoctorResponse add_doctor_doctors_post(doctor_create, authorization=authorization)

Add Doctor

### Example


```python
import openapi_client
from openapi_client.models.doctor_create import DoctorCreate
from openapi_client.models.doctor_response import DoctorResponse
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    doctor_create = openapi_client.DoctorCreate() # DoctorCreate | 
    authorization = 'authorization_example' # str |  (optional)

    try:
        # Add Doctor
        api_response = api_instance.add_doctor_doctors_post(doctor_create, authorization=authorization)
        print("The response of DoctorsApi->add_doctor_doctors_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->add_doctor_doctors_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **doctor_create** | [**DoctorCreate**](DoctorCreate.md)|  | 
 **authorization** | **str**|  | [optional] 

### Return type

[**DoctorResponse**](DoctorResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **book_appointment_doctors_doctor_id_appointments_post**
> object book_appointment_doctors_doctor_id_appointments_post(doctor_id, appointment_in, authorization=authorization)

Book Appointment

### Example


```python
import openapi_client
from openapi_client.models.appointment_in import AppointmentIn
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    doctor_id = 'doctor_id_example' # str | 
    appointment_in = openapi_client.AppointmentIn() # AppointmentIn | 
    authorization = 'authorization_example' # str |  (optional)

    try:
        # Book Appointment
        api_response = api_instance.book_appointment_doctors_doctor_id_appointments_post(doctor_id, appointment_in, authorization=authorization)
        print("The response of DoctorsApi->book_appointment_doctors_doctor_id_appointments_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->book_appointment_doctors_doctor_id_appointments_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **doctor_id** | **str**|  | 
 **appointment_in** | [**AppointmentIn**](AppointmentIn.md)|  | 
 **authorization** | **str**|  | [optional] 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **cancel_appointment_doctors_appointments_appointment_id_delete**
> Dict[str, object] cancel_appointment_doctors_appointments_appointment_id_delete(appointment_id, authorization=authorization)

Cancel Appointment

### Example


```python
import openapi_client
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    appointment_id = 'appointment_id_example' # str | 
    authorization = 'authorization_example' # str |  (optional)

    try:
        # Cancel Appointment
        api_response = api_instance.cancel_appointment_doctors_appointments_appointment_id_delete(appointment_id, authorization=authorization)
        print("The response of DoctorsApi->cancel_appointment_doctors_appointments_appointment_id_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->cancel_appointment_doctors_appointments_appointment_id_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **appointment_id** | **str**|  | 
 **authorization** | **str**|  | [optional] 

### Return type

**Dict[str, object]**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_available_doctors_doctors_available_get**
> List[DoctorResponse] get_available_doctors_doctors_available_get(day=day)

Get Available Doctors

### Example


```python
import openapi_client
from openapi_client.models.doctor_response import DoctorResponse
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    day = 'day_example' # str | Day name or 'Today'/'Tomorrow' (optional)

    try:
        # Get Available Doctors
        api_response = api_instance.get_available_doctors_doctors_available_get(day=day)
        print("The response of DoctorsApi->get_available_doctors_doctors_available_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->get_available_doctors_doctors_available_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **day** | **str**| Day name or &#39;Today&#39;/&#39;Tomorrow&#39; | [optional] 

### Return type

[**List[DoctorResponse]**](DoctorResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_booked_slots_doctors_doctor_id_booked_slots_get**
> object get_booked_slots_doctors_doctor_id_booked_slots_get(doctor_id, var_date)

Get Booked Slots

Returns a list of booked (non-canceled) time slots for a given doctor and date.

### Example


```python
import openapi_client
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    doctor_id = 'doctor_id_example' # str | 
    var_date = 'var_date_example' # str | 

    try:
        # Get Booked Slots
        api_response = api_instance.get_booked_slots_doctors_doctor_id_booked_slots_get(doctor_id, var_date)
        print("The response of DoctorsApi->get_booked_slots_doctors_doctor_id_booked_slots_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->get_booked_slots_doctors_doctor_id_booked_slots_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **doctor_id** | **str**|  | 
 **var_date** | **str**|  | 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_doctor_details_doctors_doctor_id_get**
> DoctorResponse get_doctor_details_doctors_doctor_id_get(doctor_id)

Get Doctor Details

### Example


```python
import openapi_client
from openapi_client.models.doctor_response import DoctorResponse
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    doctor_id = 'doctor_id_example' # str | 

    try:
        # Get Doctor Details
        api_response = api_instance.get_doctor_details_doctors_doctor_id_get(doctor_id)
        print("The response of DoctorsApi->get_doctor_details_doctors_doctor_id_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->get_doctor_details_doctors_doctor_id_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **doctor_id** | **str**|  | 

### Return type

[**DoctorResponse**](DoctorResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_my_appointments_doctors_appointments_my_get**
> object get_my_appointments_doctors_appointments_my_get(authorization=authorization)

Get My Appointments

### Example


```python
import openapi_client
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)
    authorization = 'authorization_example' # str |  (optional)

    try:
        # Get My Appointments
        api_response = api_instance.get_my_appointments_doctors_appointments_my_get(authorization=authorization)
        print("The response of DoctorsApi->get_my_appointments_doctors_appointments_my_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->get_my_appointments_doctors_appointments_my_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authorization** | **str**|  | [optional] 

### Return type

**object**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_doctors_doctors_get**
> List[DoctorResponse] list_doctors_doctors_get()

List Doctors

### Example


```python
import openapi_client
from openapi_client.models.doctor_response import DoctorResponse
from openapi_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost
# See configuration.py for a list of all supported configuration parameters.
configuration = openapi_client.Configuration(
    host = "http://localhost"
)


# Enter a context with an instance of the API client
with openapi_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openapi_client.DoctorsApi(api_client)

    try:
        # List Doctors
        api_response = api_instance.list_doctors_doctors_get()
        print("The response of DoctorsApi->list_doctors_doctors_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DoctorsApi->list_doctors_doctors_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[DoctorResponse]**](DoctorResponse.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

