from rest_framework.pagination import LimitOffsetPagination

class MoviePagination(LimitOffsetPagination):
    default_limit = 5   # default items per request
    max_limit = 50      # maximum allowed
