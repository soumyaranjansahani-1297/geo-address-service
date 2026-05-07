from math import radians, sin, cos, sqrt, atan2


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate distance between two coordinates
    using Haversine Formula.
    """

    earth_radius = 6371

    latitude_difference = radians(lat2 - lat1)
    longitude_difference = radians(lon2 - lon1)

    start_latitude = radians(lat1)
    end_latitude = radians(lat2)

    a = (
        sin(latitude_difference / 2) ** 2
        + cos(start_latitude)
        * cos(end_latitude)
        * sin(longitude_difference / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return earth_radius * c