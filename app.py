import streamlit as st
from plotly.express import timeline
import preprocessor,helper
import matplotlib.pyplot as plt
import emoji
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
import seaborn as sns
import calendar

from helper import most_common_words, daily_timeline

st.sidebar.title('Whatsapp Chat Analyzer')

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode('utf-8')
    df = preprocessor.preprocessor(data)

    st.dataframe(df)

    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0, 'Overall')

    selected_user = st.sidebar.selectbox('show analysis wrt', user_list)

    if st.sidebar.button('Show analysis'):
        # st.header('Top Statistics')
        st.title("Top Statistics")

        # Unpack stats
        (num_messages, words, num_media_messages, links,
         avg_msgs_active_days, num_emojis,
         start_date, end_date, total_days,
         avg_per_day_total, avg_per_week, avg_per_month,
         active_days) = helper.fetch_stats(selected_user, df)

        # ---------------- Basic Counts ----------------
        with st.expander("📝 Basic Counts", expanded=True):
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Messages", num_messages)
            with col2:
                st.metric("Total Words", words)
            with col3:
                st.metric("Active Days", active_days)
            with col4:
                st.metric("Total Days", total_days)  # new metric

        # ---------------- Links & Emojis ----------------
        with st.expander("🔗 Links & Emojis", expanded=True):
            col5, col6, col7 = st.columns(3)
            with col5:
                st.metric("Links Shared", links)
            with col6:
                st.metric("Total Emojis", num_emojis)
            with col7:
                st.metric("Media Shared", num_media_messages)

        # ---------------- Message Frequency ----------------
        with st.expander("📊 Message Frequency", expanded=True):
            col8, col9, col10, col11 = st.columns(4)
            with col8:
                st.metric("Avg/Active Day", avg_msgs_active_days)
            with col9:
                st.metric("Avg/Day (Duration)", avg_per_day_total)
            with col10:
                st.metric("Avg/Week", avg_per_week)
            with col11:
                st.metric("Avg/Month", avg_per_month)

        # ---------------- Date Range ----------------
        with st.expander("📅 Date Range", expanded=True):
            col12, col13 = st.columns(2)
            with col12:
                st.metric("Start Date", start_date.strftime('%d %b %Y'))
            with col13:
                st.metric("End Date", end_date.strftime('%d %b %Y'))


        # st.title("📊 WhatsApp Chat Statistics")
        #
        # # Unpack stats
        # (num_messages, words, num_media_messages, links,
        #  avg_msgs_active_days, num_emojis,
        #  start_date, end_date, total_days,
        #  avg_per_day_total, avg_per_week, avg_per_month,
        #  active_days) = helper.fetch_stats(selected_user, df)
        #
        # # ---------------- Basic Counts ----------------
        # st.subheader("📝 Basic Counts")
        # col1, col2, col3, col4 = st.columns(4)
        # with col1:
        #     st.metric("Total Messages", num_messages)
        # with col2:
        #     st.metric("Total Words", words)
        # with col3:
        #     st.metric("Media Shared", num_media_messages)
        # with col4:
        #     st.metric("Active Days", active_days)
        #
        # # ---------------- Links & Emojis ----------------
        # st.subheader("🔗 Links & Emojis")
        # col5, col6 = st.columns(2)
        # with col5:
        #     st.metric("Links Shared", links)
        # with col6:
        #     st.metric("Total Emojis", num_emojis)
        #
        # # ---------------- Message Frequency ----------------
        # st.subheader("📊 Message Frequency")
        # col7, col8, col9, col10 = st.columns(4)
        # with col7:
        #     st.metric("Avg/Active Day", avg_msgs_active_days)
        # with col8:
        #     st.metric("Avg/Day (Duration)", avg_per_day_total)
        # with col9:
        #     st.metric("Avg/Week", avg_per_week)
        # with col10:
        #     st.metric("Avg/Month", avg_per_month)
        #
        # # ---------------- Date Range ----------------
        # st.subheader("📅 Date Range")
        # col11, col12 = st.columns(2)
        # with col11:
        #     st.metric("Start Date", start_date.strftime('%d %b %Y'))
        # with col12:
        #     st.metric("End Date", end_date.strftime('%d %b %Y'))

        #Monthly Timeline
        st.title('Timelines')
        timeline = helper.monthly_timeline(selected_user,df)
        # st.dataframe(timeline)
        # fig, ax = plt.subplots()
        # ax.plot(timeline['time'], timeline['messages'], marker='o')
        # plt.xticks(rotation='vertical')
        # plt.xlabel('Month-Year')
        # plt.ylabel('Number of Messages')
        # plt.title('Monthly Timeline')
        # st.pyplot(fig)

        fig = px.line(
            timeline,
            x='time',  # Month-Year labels
            y='messages',  # Number of messages
            markers=True,  # Show points
            title='Monthly Timeline',
            labels={'time': 'Month-Year', 'messages': 'Number of Messages'}
        )

        # Optional: rotate x-axis labels for better readability
        fig.update_layout(
            xaxis_tickangle=-45,
            height=500,
            margin=dict(l=40, r=40, t=40, b=150)
        )

        # Display in Streamlit
        st.plotly_chart(fig, use_container_width=True)

        #Daily Timeline
        # st.title('Daily Timeline')
        daily_timeline_df = helper.daily_timeline(selected_user, df)

        # Create a line chart using Plotly
        fig = px.line(
            daily_timeline_df,
            x='only_date',
            y='messages',
            title='Daily Timeline',
            labels={'only_date': 'Date', 'messages': 'Number of Messages'},
            markers=True
        )

        # Optional: customize layout
        fig.update_layout(
            xaxis_tickangle=-45,
            height=500,
            margin=dict(l=40, r=40, t=50, b=100)
        )

        # Show in Streamlit
        st.plotly_chart(fig, use_container_width=True)

        #Weekly Timeline
        # st.title("Weekly Timeline")
        weekly = helper.weekly_timeline(selected_user, df)

        weekly['week_start'] = pd.to_datetime(weekly['week_start'])

        # Plot using Plotly
        fig = px.line(
            weekly,
            x='week_start',
            y='messages',
            title='Weekly Timeline',
            markers=True,
            labels={'week_start': 'Week Start', 'messages': 'Number of Messages'}
        )

        fig.update_layout(
            xaxis_tickangle=-45,
            height=400,
            margin=dict(l=20, r=20, t=50, b=100)
        )

        st.plotly_chart(fig, use_container_width=True)


        # fig, ax = plt.subplots()
        # ax.plot(weekly['week_start'], weekly['messages'], marker='o')
        # plt.xticks(rotation=45)
        # st.pyplot(fig)

        #Week Activity Map
        st.title("Activity Maps")
        col1, col2 = st.columns(2)

        with col1:
            st.subheader('Most Busy Day')
            busy_day = helper.week_activity_map(selected_user, df)
            fig_day = px.bar(
                x=busy_day.index,
                y=busy_day.values,
                labels={'x': 'Day', 'y': 'Messages'},
                color=busy_day.values,
                color_continuous_scale='Purples',
                text=busy_day.values,
            )
            fig_day.update_traces(hovertemplate='Day=%{x} <br> Messages=%{y} <extra></extra>', textposition='outside')
            fig_day.update_layout(
                xaxis_title='Day',
                yaxis_title='Messages',
                coloraxis_colorbar=dict(title='Messages')  # show color bar
            )
            st.plotly_chart(fig_day, use_container_width=True)

        with col2:
            st.subheader('Most Busy Month')
            busy_month = helper.month_activity_map(selected_user, df)
            fig_month = px.bar(
                x=busy_month.index,
                y=busy_month.values,
                labels={'x': 'Month', 'y': 'Messages'},
                color=busy_month.values,
                color_continuous_scale='Greens',
                text=busy_month.values
            )
            fig_month.update_traces(hovertemplate='Month=%{x} <br> Messages=%{y} <extra></extra>', textposition='outside')
            fig_month.update_layout(
                xaxis_title='Month',
                yaxis_title='Messages',
                # coloraxis_showscale=False
                coloraxis_colorbar=dict(title='Messages')
            )
            st.plotly_chart(fig_month, use_container_width=True)

        #Activity Heatmap
        # st.title('Weekly Activity Map')
        st.subheader('Percentage of Messages')
        user_heatmap = helper.activity_heatmap(selected_user, df)

        # Convert raw counts to percentages
        user_heatmap_percentage = user_heatmap / user_heatmap.values.sum() * 100

        fig, ax = plt.subplots(figsize=(15, 6))
        ax = sns.heatmap(
            user_heatmap_percentage,
            cmap='Blues',
            linewidths=0.5,
            linecolor='gray',
            annot=True,  # show values in cells
            fmt=".1f",  # one decimal place
            cbar_kws={'label': 'Percentage of Messages'}
        )

        ax.set_xlabel('Hour Period', fontsize=12)
        ax.set_ylabel('Day of Week', fontsize=12)
        plt.xticks(rotation=90, ha='right', fontsize=10)
        plt.yticks(rotation=0, fontsize=10)
        plt.title(f'Weekly Activity Map for {selected_user} (Percentage)', fontsize=16)
        st.pyplot(fig)

        st.subheader('Number of Messages')

        # Get numeric heatmap data
        user_heatmap = helper.activity_heatmap(selected_user, df)

        # Increase figure size to enlarge boxes
        fig, ax = plt.subplots(figsize=(15, 6))

        # Draw heatmap
        sns.heatmap(
            user_heatmap,
            cmap='Reds',
            linewidths=0.5,  # thicker lines between boxes
            linecolor='gray',
            annot=True,  # show counts in boxes
            # annot_kws={'size': 18},
            fmt='g',  # integer format
            cbar_kws={'label': 'Number of Messages'}  # colorbar label
        )

        # Label axes and title
        ax.set_xlabel('Hour Period', fontsize=12)
        ax.set_ylabel('Day of Week', fontsize=12)
        plt.xticks(rotation=90, ha='right', fontsize=10)
        plt.yticks(rotation=0, fontsize=10)
        plt.title(f'Weekly Activity Map for {selected_user}(Messages)', fontsize=16)

        # Show plot in Streamlit
        st.pyplot(fig)

        #finding the most busy users in the group(Group Level)
        if selected_user == 'Overall':
            st.title('Most busy users')
            x, new_df = helper.most_busy_users(df)
            fig, ax = plt.subplots()

            col1, col2 = st.columns(2)

            # with col1:
            #     ax.bar(x.index, x.values, color='red')
            #     plt.xticks(rotation='vertical')
            #     plt.title('Most busy users')
            #     st.pyplot(fig)
            with col1:
                total_messages = x.sum()
                percent_contribution = (x / total_messages * 100).round(2)
                fig_users = px.bar(
                    x=x.index,
                    y=x.values,
                    labels={'x': 'User', 'y': 'Messages'},
                    color=x.values,
                    color_continuous_scale='Reds',
                    text=x.values
                )
                fig_users.update_traces(
                    textposition='outside',
                    customdata=percent_contribution,
                    hovertemplate='User: %{x}<br>Messages: %{y}<br>Contribution: %{customdata}%<extra></extra>'
                )
                fig_users.update_layout(
                    xaxis_title='User',
                    yaxis_title='Messages',
                    coloraxis_colorbar=dict(title='Messages'),
                    bargap=0.2  # wider bars
                )
                st.plotly_chart(fig_users, use_container_width=True)

            with col2:
                st.dataframe(new_df)

        #WordCloud
        st.title('Word Cloud')
        df_wc = helper.create_wordcloud(selected_user,df)
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #Most common words
        st.title('Most Common Words')
        most_common_df = helper.most_common_words(selected_user,df)
        fig, ax = plt.subplots()
        ax.barh(most_common_df['word'], most_common_df['count'], color='purple')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        # st.dataframe(most_common_df)

        #Emoji analysis
        emojis_df = helper.emoji_helper(selected_user,df)
        st.title('Most Common Emojis')

        col1, col2 = st.columns(2)
        with col1:
            st.dataframe(emojis_df)

        with col2:
            plt.rcParams["font.family"] = "Segoe UI Emoji"  # for Windows
            # or "Apple Color Emoji" on macOS

            st.subheader("Emoji Distribution")
            fig, ax = plt.subplots()
            top_emojis = emojis_df.head(5)
            ax.pie(
                top_emojis['count'],
                labels=top_emojis['emoji'],
                autopct='%0.1f%%',
                startangle=90
            )
            ax.axis("equal")
            st.pyplot(fig)

        # ADD DESCRIPTIONS
        emojis_df["description"] = emojis_df["emoji"].apply(
            lambda e: emoji.demojize(e).replace(":", "").replace("_", " "))

        # FULL-WIDTH BAR CHART with Hover
        st.subheader("Emoji Frequency (Top 20)")
        fig_bar = px.bar(
            emojis_df.head(20),
            x="emoji",
            y="count",
            hover_data=["description"],  # 👈 tooltip with description
            text="count",
            color="count",
            color_continuous_scale="sunset"
        )
        fig_bar.update_traces(textposition="outside")
        st.plotly_chart(fig_bar, use_container_width=True)

        st.title("Sentiment Analysis")

        # Example: df is your WhatsApp chat DataFrame
        # Preprocess the entire dataframe
        df = preprocessor.preprocess_df(df)

        # Count sentiment
        sentiment_count = df['Sentiment'].value_counts()

        # Plot pie chart
        fig = px.pie(
            names=sentiment_count.index,
            values=sentiment_count.values,
            color=sentiment_count.index,
            color_discrete_map={'Positive': 'green', 'Negative': 'red', 'Neutral': 'gray'},
            title="Sentiment Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)