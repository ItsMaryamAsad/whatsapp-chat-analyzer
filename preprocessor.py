import re
import pandas as pd
from textblob import TextBlob

def preprocessor(data):
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s[AP]M\s-\s'

    messages = re.split(pattern, data)[1:]

    dates = re.findall(pattern, data)

    df = pd.DataFrame({'user_messages': messages, 'message_date': dates})

    # Remove the trailing ' -' first
    df['message_date_clean'] = df['message_date'].str.replace(r'\s-\s$', '', regex=True)

    # Convert to datetime
    df['message_dates'] = pd.to_datetime(df['message_date_clean'], format='%m/%d/%y, %I:%M %p')

    df = df[['user_messages', 'message_dates']]

    # separate users and messages
    users = []
    messages = []
    for message in df['user_messages']:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]:  # user name
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append('group_notification')
            messages.append(entry[0])

    df['user'] = users
    df['message'] = messages
    df.drop(columns=['user_messages'], inplace=True)

    df['year'] = df['message_dates'].dt.year
    df['month'] = df['message_dates'].dt.month_name()
    df['only_date'] = df['message_dates'].dt.date
    df['month_num'] = df['message_dates'].dt.month
    df['day'] = df['message_dates'].dt.day
    df['day_name'] = df['message_dates'].dt.day_name()
    df['hour'] = df['message_dates'].dt.hour
    df['minute'] = df['message_dates'].dt.minute

    # Create 'period' column like "0-1", "1-2", ..., "23-0"
    df['period'] = df['hour'].apply(lambda h: f"{h}-{(h + 1) % 24}")

    return df

def preprocess_message(msg):
    # Remove URLs and special characters
    msg = re.sub(r"http\S+", "", msg)
    msg = re.sub(r"[^A-Za-z0-9\s]", "", msg)
    msg = msg.lower().strip()
    return msg

def get_sentiment(message):
    blob = TextBlob(message)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def preprocess_df(df):
    """Preprocess the entire DataFrame"""
    df['cleaned_message'] = df['message'].apply(preprocess_message)
    df['Sentiment'] = df['cleaned_message'].apply(get_sentiment)
    return df