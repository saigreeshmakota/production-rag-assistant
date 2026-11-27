from slowapi import Limiter
from slowapi.util import get_remote_address

# In-memory limits protect a single API process. Use a shared Redis backend
# before running multiple workers or replicas.
limiter = Limiter(key_func=get_remote_address, default_limits=["120/minute"])
