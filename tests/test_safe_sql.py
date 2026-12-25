import pytest
from app.tools.safe_sql import validate_read_only_query

def test_allows_approved_read_query():
    query = "SELECT month, count(*) FROM analytics.customer_complaint_summary"
    assert validate_read_only_query(query) == query

@pytest.mark.parametrize("query", [
    "DELETE FROM analytics.customer_complaint_summary",
    "SELECT * FROM analytics.customer_complaint_summary; DROP TABLE users",
    "SELECT * FROM private.users"
])
def test_blocks_unsafe_or_unapproved_query(query):
    with pytest.raises(ValueError):
        validate_read_only_query(query)
