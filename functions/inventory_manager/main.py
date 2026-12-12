from google.cloud import bigquery

def fetch_merchant_inventory(uid: str):
    client = bigquery.Client()
    # James, this is the O(1) Scalability move: Querying the Master Table by UID
    query = """
        SELECT itemID, itemName, brand, description 
        FROM `recommendation-machine-f393e.recommendation_engine.inventory_master`
        WHERE uid = @uid
    """
    job_config = bigquery.QueryJobConfig(
        query_parameters=[bigquery.ScalarQueryParameter("uid", "STRING", uid)]
    )
    
    query_job = client.query(query, job_config=job_config)
    results = query_job.result()
    return [dict(row) for row in results]