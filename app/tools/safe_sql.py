ALLOWED_VIEWS = {"analytics.customer_complaint_summary", "analytics.monthly_sales"}

def validate_read_only_query(sql: str) -> str:
    """Minimal guardrail demonstration, NOT a complete SQL security boundary."""
    normalized = " ".join(sql.strip().lower().split())
    if not normalized.startswith("select "):
        raise ValueError("Only SELECT queries are allowed.")
    blocked = [" insert ", " update ", " delete ", " drop ", " alter ", " truncate ", ";"]
    padded = f" {normalized} "
    if any(token in padded for token in blocked):
        raise ValueError("Query contains a blocked operation or statement separator.")
    if not any(view in normalized for view in ALLOWED_VIEWS):
        raise ValueError("Query must use an approved analytics view.")
    return sql
