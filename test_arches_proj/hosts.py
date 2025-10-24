import re
from django_hosts import patterns, host

host_patterns = patterns(
    "",
    host(re.sub(r"_", r"-", r"test_arches_proj"), "test_arches_proj.urls", name="test_arches_proj"),
)
