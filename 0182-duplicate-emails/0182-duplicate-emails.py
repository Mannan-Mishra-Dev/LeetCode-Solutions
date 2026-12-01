import pandas as pd

def duplicate_emails(person: pd.DataFrame) -> pd.DataFrame:
    email_counts = person['email'].value_counts()
    duplicates = email_counts[email_counts > 1].index
    return pd.DataFrame({'Email': duplicates})