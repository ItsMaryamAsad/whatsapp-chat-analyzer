# 💬 WhatsApp Chat Analyzer

An interactive **WhatsApp Chat Analyzer** built with **Python and Streamlit** that transforms exported WhatsApp conversations into meaningful statistics, visualizations, word analysis, emoji insights, activity patterns, and sentiment analysis.

## 🚀 Live Demo

👉 **[Try the WhatsApp Chat Analyzer](https://whatsapp-chat-analyzer-50.streamlit.app/)**

Upload your exported WhatsApp `.txt` chat file and explore your conversation through interactive analytics.

## ✨ Features

### 📊 Top Statistics

* Total messages
* Total words
* Media messages
* Links shared
* Active days
* Average messages per day
* Average messages per week
* Average messages per month
* Most used emojis
* Chat duration

### 👥 User Analysis

* Analyze the entire conversation
* Analyze individual participants
* Identify the most active users
* View each user's contribution percentage

### 📈 Activity Analysis

* Monthly message timeline
* Daily message timeline
* Weekly activity
* Monthly activity
* Day-wise activity
* Hourly activity heatmap

### ☁️ Word Analysis

* Most commonly used words
* Word cloud visualization
* Custom English and Roman Urdu stopwords
* Filtering of media and system messages

### 😊 Emoji Analysis

* Most frequently used emojis
* Emoji frequency analysis

### 🔗 Link Analysis

* Counts links shared within the conversation

### ❤️ Sentiment Analysis

Messages are classified as:

* 🟢 Positive
* 🔴 Negative
* ⚪ Neutral

Sentiment analysis is performed using **TextBlob**.

## 🛠️ Technologies Used

* **Python**
* **Streamlit** — Interactive web application
* **Pandas** — Data processing and analysis
* **Plotly** — Interactive visualizations
* **Matplotlib** — Data visualization
* **Seaborn** — Statistical visualization
* **NLTK** — Stopword processing
* **TextBlob** — Sentiment analysis
* **WordCloud** — Word cloud generation
* **Emoji** — Emoji detection and analysis
* **URLExtract** — Link extraction

## 🧠 How It Works

The application follows a simple data-processing pipeline:

```text
WhatsApp Export (.txt)
        ↓
    File Upload
        ↓
   Text Parsing
        ↓
 Data Preprocessing
        ↓
 ┌───────────────┐
 │   Analytics   │
 ├───────────────┤
 │ Statistics    │
 │ User Analysis │
 │ Word Analysis │
 │ Emoji Analysis│
 │ Activity      │
 │ Sentiment     │
 └───────────────┘
        ↓
Interactive Visualizations
```

### 1. Upload Chat

Export a WhatsApp conversation as a `.txt` file and upload it through the Streamlit interface.

### 2. Preprocess the Data

The application extracts:

* Date and time
* User
* Message
* Year
* Month
* Day
* Hour
* Day of week
* Activity period

### 3. Analyze the Conversation

The processed data is used to calculate statistics and generate visualizations.

### 4. Sentiment Analysis

Messages are cleaned and analyzed using TextBlob to determine their general sentiment.

## 📂 Project Structure

```text
whatsapp-chat-analyzer/
│
├── app.py                  # Main Streamlit application
├── helper.py               # Analysis and visualization functions
├── preprocessor.py         # WhatsApp chat preprocessing
├── requirements.txt        # Project dependencies
├── .gitignore              # Ignored files
└── README.md               # Project documentation
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ItsMaryamAsad/whatsapp-chat-analyzer.git
cd whatsapp-chat-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📱 How to Export a WhatsApp Chat

1. Open the WhatsApp conversation.
2. Open the chat options.
3. Select **Export Chat**.
4. Choose **Without Media**.
5. Save the exported `.txt` file.
6. Upload the file to the application.

## 🔐 Privacy

**Your chat data is not included in this GitHub repository.**

Users upload their own `.txt` file through the application for analysis.

For privacy, avoid uploading or committing personal WhatsApp conversations to GitHub.

## ⚠️ Limitations

* The current parser is designed for a specific WhatsApp export date/time format.
* Sentiment analysis using TextBlob works best with English text and may be less accurate for Roman Urdu or mixed-language conversations.
* Very large chat exports may require additional processing time.
* Media files are not analyzed; only the exported text information is processed.

## 🚀 Future Improvements

* 🌐 Support multiple WhatsApp export formats
* 🌍 Improve multilingual and Roman Urdu sentiment analysis
* 📊 Add more advanced statistics
* 😊 Improve emoji visualization
* 🔥 Add conversation trends and insights
* 📥 Add downloadable analysis reports
* 🎨 Improve UI and customization
* 🤖 Integrate a more advanced NLP sentiment model
* 📱 Improve mobile responsiveness

## 👩‍💻 Author

**Maryam Asad**

Software Engineering Student | Machine Learning & AI Enthusiast

---

⭐ If you found this project interesting, consider giving the repository a star!
