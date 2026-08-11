# from fontTools.misc.cython import returns
from urlextract import URLExtract
from wordcloud import WordCloud
from collections import Counter
from wordcloud import STOPWORDS
import pandas as pd
from nltk.corpus import stopwords
import emoji
import nltk
import re
# nltk.download('stopwords')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
extract = URLExtract()

def fetch_stats(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    #fetch number of messages
    num_messages = df.shape[0]

    # fetch number of words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # fetch number of media messages
    num_media_messages = df[df['message'] == '<Media omitted>\n'].shape[0]

    # fetch number of link shared
    links = []
    for message in df['message']:
        links.extend(extract.find_urls(message))

    # # extra stats → use only_date
    # active_days = df['only_date'].nunique()
    # avg_msgs_active_days = round(num_messages / active_days, 2) if active_days > 0 else 0

    # emoji count
    emojis = df['message'].apply(lambda x: [c for c in x if c in emoji.EMOJI_DATA]).sum()
    num_emojis = len(emojis)

    # extra stats → use only_date
    active_days = df['only_date'].nunique()
    avg_msgs_active_days = round(num_messages / active_days, 2) if active_days > 0 else 0

    start_date = df['only_date'].min()
    end_date = df['only_date'].max()
    total_days = (end_date - start_date).days + 1

    # Average calculations
    total_msgs = df.shape[0]
    avg_per_day_total = round(total_msgs / total_days, 2) if total_days > 0 else 0
    avg_per_week = round(total_msgs / (total_days / 7), 2) if total_days > 0 else 0
    avg_per_month = round(total_msgs / (total_days / 30), 2) if total_days > 0 else 0

    return num_messages, len(words), num_media_messages, len(links), avg_msgs_active_days, num_emojis, start_date, end_date, total_days, avg_per_day_total, avg_per_week, avg_per_month, active_days

# def chat_duration(df):
#     start_date = df['only_date'].min()
#     end_date = df['only_date'].max()
#     total_days = (end_date - start_date).days + 1
#
#     # Average calculations
#     total_msgs = df.shape[0]
#     avg_per_day = round(total_msgs / total_days, 2) if total_days > 0 else 0
#     avg_per_week = round(total_msgs / (total_days / 7), 2) if total_days > 0 else 0
#     avg_per_month = round(total_msgs / (total_days / 30), 2) if total_days > 0 else 0
#
#     return start_date, end_date, total_days, avg_per_day, avg_per_week, avg_per_month

def most_busy_users(df):
    # Count messages per user
    x = df['user'].value_counts().head()
    df = round((df['user'].value_counts()/ df.shape[0])*100 , 2).reset_index().rename(columns={'user':'name','count':'percentage'})
    return x, df

# Common stopwords (English + custom)
eng_stopwords = set(stopwords.words('english'))

custom_stopwords = set([
    "nhi", "acha", "han", "haan", "hmm", "ok", "the", "to", "is", "are",
    "mein", "mujhe", "kar", "kya", "hai", "haanji", "g", "ji", "thik", "ke", "hain"
])

all_stopwords = eng_stopwords.union(custom_stopwords)

def create_wordcloud(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']
    temp = df[df['message'] != '<Media omitted>\n']  # remove media
    temp = temp[~temp['message'].str.contains('joined using this', na=False)]
    temp = temp[~temp['message'].str.contains('changed the subject', na=False)]

    # Remove stopwords
    clean_messages = []
    for message in temp['message']:
        words = [word.lower() for word in message.split() if word.lower() not in all_stopwords]
        clean_messages.append(" ".join(words))

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    df_wc = wc.generate(" ".join(clean_messages))

    return df_wc

def most_common_words(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']
    temp = temp[df['message'] != '<Media omitted>\n']

    words = []
    for message in temp['message']:
        # words.extend(message.split()
        for word in message.lower().split():
            if word not in all_stopwords:
                words.append(word)

    most_common = Counter(words).most_common(20)

    common_df = pd.DataFrame(most_common, columns=['word', 'count'])
    return common_df

def emoji_helper(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis_list = []

    for message in df['message']:
        for c in message:
            if emoji.is_emoji(c):   #modern way to detect emojis
                emojis_list.append(c)

    emoji_counts = Counter(emojis_list).most_common(len(Counter(emojis_list)))

    emoji_df = pd.DataFrame(emoji_counts, columns=['emoji', 'count'])
    return emoji_df

def monthly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # Group by year, month, and month number
    timeline = df.groupby(['year', 'month', 'month_num']).count()['message'].reset_index()
    timeline.rename(columns={'message': 'messages'}, inplace=True)

    # Sort by year and month number to get chronological order
    timeline = timeline.sort_values(by=['year', 'month_num'])

    # Create a time label for plotting
    timeline['time'] = timeline['month'] + "-" + timeline['year'].astype(str)

    return timeline

def daily_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby(['only_date']).count()['message'].reset_index()

    daily_timeline.rename(columns={'message': 'messages'}, inplace=True)

    return daily_timeline

def weekly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    df['week_start'] = df['message_dates'].dt.to_period('W').apply(lambda r: r.start_time)
    weekly_timeline = df.groupby('week_start').count()['message'].reset_index()
    weekly_timeline.rename(columns={'message': 'messages'}, inplace=True)
    return weekly_timeline

def week_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()

def month_activity_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()

def activity_heatmap(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    days_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    user_heatmap = user_heatmap.reindex(days_order)

    # Ensure correct period order 0-1, 1-2, ..., 23-0
    period_order = [f"{h}-{(h+1)%24}" for h in range(24)]
    user_heatmap = user_heatmap.reindex(columns=period_order, fill_value=0)

    return user_heatmap


