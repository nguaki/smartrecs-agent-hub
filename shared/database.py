import os
from google.cloud import firestore

def get_db():
    # Uses your 'gcloud auth' credentials automatically
    project_id = "recommendation-machine-f393e"
    return firestore.Client(project=project_id)