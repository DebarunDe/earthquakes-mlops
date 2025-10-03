from geopy.geocoders import Nominatim


def get_coordinates(locationName: str) -> tuple:
    geolocator = Nominatim(user_agent="earthquakes_mlops_app")
    location = geolocator.geocode(locationName)
    if location:
        return (location.latitude, location.longitude)
    else:
        raise ValueError("Location not found")
