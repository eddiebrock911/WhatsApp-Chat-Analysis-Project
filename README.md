# 💬 WhatsApp Chat Analysis

<p align="center">
  <strong>Data Analysis • NLP • Data Visualization • Streamlit</strong>
</p>

<p align="center">
  Turn your exported WhatsApp chat into meaningful statistics, visualizations, activity patterns, word insights, and conversation analytics.
</p>

<p align="center">
  <a href="https://whatkit.onrender.com">🚀 Live Demo</a> •
  <a href="https://github.com/eddiebrock911/WhatsApp-Chat-Analysis-Project">💻 Source Code</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge">
  <img src="https://img.shields.io/badge/Seaborn-Visualization-4C72B0?style=for-the-badge">
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/NLP-Text%20Analysis-6A5ACD?style=for-the-badge">
  <img src="https://img.shields.io/badge/Render-Deployed-46E3B7?style=for-the-badge&logo=render&logoColor=black">
</p>

---

## 📌 Overview

**WhatsApp Chat Analysis** is a Python-based Data Analysis and NLP project that transforms exported WhatsApp chat data into useful insights and visualizations.

The project is designed to analyze both **personal conversations and group chats**, helping users understand messaging patterns, activity trends, frequently used words, emojis, and other chat statistics.

The application combines:

* 🐍 Python
* 📊 Pandas
* 📈 Data Visualization
* 🧠 Natural Language Processing
* ☁️ Streamlit
* 🌐 Web Deployment

The project includes both a Jupyter Notebook for analysis and a Streamlit application for interactive exploration.

---

## 🚀 Live Demo

### 🌐 Try the Web Application

**Live Demo:**
https://whatkit.onrender.com

The repository currently lists the deployed application in its GitHub About section.

---

## ✨ Features

### 📊 Chat Statistics

Analyze important conversation metrics such as:

* Total messages
* Total words
* Media shared
* Message frequency
* User activity

### 👥 User Analysis

For group conversations, analyze individual participants and identify:

* Most active members
* Message contribution
* Individual activity
* User-specific statistics

### 📅 Timeline Analysis

Understand how conversation activity changes over time.

Possible insights include:

* Daily messaging activity
* Monthly message trends
* High-activity periods
* Conversation growth patterns

### ☁️ Word Analysis

Discover frequently used words and visualize text patterns through:

* Word frequency
* Most common words
* Word clouds
* Stop-word filtering

### 😀 Emoji Analysis

Explore emoji usage within conversations and identify commonly used emojis.

### 🕐 Activity Analysis

Understand when conversations are most active:

```text
Hour of Day
      ↓
Day of Week
      ↓
Activity Pattern
      ↓
Visualization
```

### 🧹 Text Preprocessing

The project includes a dedicated preprocessing module for converting raw WhatsApp exports into structured data.

---

## 🧠 Project Architecture

```text
                  WhatsApp Chat Export
                          │
                          ▼
                ┌───────────────────┐
                │  Text Preprocessor│
                │  preprocessor.py  │
                └─────────┬─────────┘
                          │
                          ▼
                 Structured Dataset
                          │
                          ▼
                ┌───────────────────┐
                │ Analysis Functions│
                │    helper.py      │
                └─────────┬─────────┘
                          │
              ┌───────────┼───────────┐
              ▼           ▼           ▼
          Statistics   NLP/Text   Time Analysis
              │           │           │
              └───────────┼───────────┘
                          ▼
                ┌───────────────────┐
                │ Streamlit Dashboard│
                │      app.py       │
                └─────────┬─────────┘
                          │
                          ▼
                    📊 Insights
```

---

## 🔄 Data Processing Pipeline

```text
Raw WhatsApp Export
        ↓
Message Parsing
        ↓
Date & Time Extraction
        ↓
User Identification
        ↓
Message Cleaning
        ↓
Text Processing
        ↓
Stopword Removal
        ↓
Statistical Analysis
        ↓
Visualization
        ↓
Interactive Dashboard
```

---

## 📥 How to Export WhatsApp Chat

To analyze a conversation, first export the chat from WhatsApp as a text file.

The typical workflow is:

```text
WhatsApp
   ↓
Open Chat
   ↓
Chat Options
   ↓
Export Chat
   ↓
Without Media
   ↓
.txt File
   ↓
Upload / Process
```

> The exact WhatsApp menu labels can vary between Android, iOS, and app versions.

---

## 🧹 Text Preprocessing

WhatsApp exports are not immediately suitable for data analysis because the raw text contains:

* Dates
* Times
* User names
* System messages
* Message content
* Media placeholders

The preprocessing stage converts the raw export into structured information.

Conceptually:

```text
Raw Message
     ↓
Date Extraction
     ↓
Time Extraction
     ↓
User Extraction
     ↓
Message Extraction
     ↓
Structured DataFrame
```

A simplified structure can look like:

| Date | Time | User   | Message      |
| ---- | ---- | ------ | ------------ |
| Date | Time | User A | Message text |
| Date | Time | User B | Message text |
| Date | Time | User A | Message text |

---

## 📊 Data Analysis

Once the chat is converted into a structured DataFrame, different statistics can be calculated.

### Overall Statistics

```text
Total Messages
Total Words
Total Media
Active Users
```

### User-Level Statistics

```text
Messages per User
Words per User
Media per User
Activity Percentage
```

### Time-Based Statistics

```text
Messages by Date
Messages by Month
Messages by Day
Messages by Hour
```

---

## 📈 Visualization

The project uses data visualization to make chat patterns easier to understand.

Possible visualizations include:

### Monthly Timeline

```text
Messages
   │
   │       ╭──╮
   │   ╭───╯  ╰──╮
   │───╯         ╰────
   └────────────────────
          Time
```

### Activity Analysis

```text
          Activity
             │
    ┌────────┼────────┐
    │        │        │
  Morning  Afternoon  Night
```

### Word Cloud

Frequently used words can be represented visually, with more frequently occurring words receiving greater prominence.

---

## 🧠 NLP Components

Natural Language Processing is used to extract useful information from chat messages.

The project includes a Hinglish stopword resource:

```text
stop_hinglish.txt
```

This helps reduce common words that may not provide much analytical value when generating word-based insights.

The NLP workflow is approximately:

```text
Chat Messages
      ↓
Text Cleaning
      ↓
Tokenization
      ↓
Stopword Filtering
      ↓
Word Frequency
      ↓
Visualization
```

---

## 📂 Project Structure

The current repository contains the following main files:

```text
WhatsApp-Chat-Analysis-Project/
│
├── __pycache__/
│
├── venv/
│
├── WhatsApp_Chat_Analysis.ipynb
│
├── app.py
│
├── helper.py
│
├── preprocessor.py
│
├── render.yaml
│
├── requirements.txt
│
├── stop_hinglish.txt
│
└── README.md
```

### 📄 File Description

| File                           | Purpose                                       |
| ------------------------------ | --------------------------------------------- |
| `app.py`                       | Main Streamlit application                    |
| `helper.py`                    | Analysis and visualization helper functions   |
| `preprocessor.py`              | WhatsApp chat parsing and preprocessing       |
| `WhatsApp_Chat_Analysis.ipynb` | Exploratory analysis and development notebook |
| `stop_hinglish.txt`            | Hinglish stopword list                        |
| `requirements.txt`             | Python dependencies                           |
| `render.yaml`                  | Render deployment configuration               |
| `README.md`                    | Project documentation                         |

> `venv/` and `__pycache__/` are local development artifacts and generally should not be committed to a production repository.

---

## 🛠️ Tech Stack

### Programming

* Python

### Data Analysis

* Pandas
* NumPy

### Visualization

* Matplotlib
* Seaborn

### Natural Language Processing

* Text preprocessing
* Stopword filtering
* Word frequency analysis
* Word cloud generation

### Web Application

* Streamlit

### Development

* Jupyter Notebook
* Git
* GitHub

### Deployment

* Render

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/eddiebrock911/WhatsApp-Chat-Analysis-Project.git
```

### 2. Navigate to the Project

```bash
cd WhatsApp-Chat-Analysis-Project
```

### 3. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
```

Activate:

```bash
source venv/bin/activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will normally be available at:

```text
http://localhost:8501
```

---

## 📓 Jupyter Notebook

The project also contains:

```text
WhatsApp_Chat_Analysis.ipynb
```

The notebook can be used to understand the underlying data-analysis workflow before using the Streamlit interface.

Typical workflow:

```text
Load Data
   ↓
Explore Data
   ↓
Clean Data
   ↓
Preprocess Messages
   ↓
Generate Statistics
   ↓
Create Visualizations
   ↓
Build Dashboard
```

---

## 🎯 Use Cases

This project can be used for:

* 📊 Personal chat analytics
* 👥 Group chat analysis
* 📈 Messaging behavior analysis
* 🧪 NLP experimentation
* 📚 Data Science learning
* 🧠 Text analytics
* 📊 Exploratory Data Analysis
* 🎓 Academic projects
* 💼 Data Science portfolio demonstrations

---

## 🔐 Privacy

WhatsApp conversations can contain highly sensitive personal information.

For privacy:

* Use your own exported chat data.
* Avoid uploading chats containing other people's private information without appropriate permission.
* Do not commit personal chat exports to a public GitHub repository.
* Avoid exposing private messages, phone numbers, names, or other identifying information in screenshots.

A privacy-first workflow is especially important for chat-analysis projects because the input data can contain the complete contents of private conversations.

---

## ⚠️ Limitations

The analysis depends on the quality and format of the exported WhatsApp chat.

Potential limitations include:

* Different WhatsApp export formats
* Date-format differences
* Multilingual messages
* Hinglish text
* Deleted-message placeholders
* Media placeholders
* System messages
* Formatting differences between platforms

Very short conversations may also produce limited statistical insights.

---

## 🔮 Future Improvements

Potential upgrades for this project:

* [ ] Add interactive Plotly charts
* [ ] Add chat sentiment analysis
* [ ] Add positive/negative/neutral sentiment trends
* [ ] Add message response-time analysis
* [ ] Add conversation heatmaps
* [ ] Add advanced emoji analytics
* [ ] Add media statistics
* [ ] Add link analysis
* [ ] Add user comparison dashboard
* [ ] Add monthly/yearly reports
* [ ] Add downloadable PDF reports
* [ ] Add downloadable CSV analytics
* [ ] Add automatic language detection
* [ ] Add multilingual NLP
* [ ] Add AI-powered chat summaries
* [ ] Add conversation topic detection
* [ ] Add privacy-focused local processing
* [ ] Add automated tests
* [ ] Add GitHub Actions CI/CD

---

## 🚀 Advanced Architecture Roadmap

A more advanced version could combine Data Analytics, NLP, and AI:

```text
                 WhatsApp Export
                       │
                       ▼
                Chat Preprocessor
                       │
                       ▼
                 Structured Data
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
      Statistics      NLP       Time Series
          │            │            │
          └────────────┼────────────┘
                       ▼
                Analytics Engine
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
       Charts       Word Cloud    Sentiment
          │            │            │
          └────────────┼────────────┘
                       ▼
                Streamlit Dashboard
                       │
                       ▼
                User Insights
```

---

## 📚 Skills Demonstrated

This project demonstrates practical experience with:

```text
Python
  ↓
Pandas
  ↓
Data Cleaning
  ↓
Exploratory Data Analysis
  ↓
NLP
  ↓
Data Visualization
  ↓
Streamlit
  ↓
Deployment
```

It is a good example of converting a raw dataset into an interactive **Data Science application** rather than keeping the analysis limited to a notebook.

---

## 👨‍💻 Author

### Ankit

**AI / Machine Learning Developer**

**GitHub:**
https://github.com/eddiebrock911

**Repository:**
https://github.com/eddiebrock911/WhatsApp-Chat-Analysis-Project

**Live Demo:**
https://whatkit.onrender.com

---

## ⭐ Support

If you find this project useful:

⭐ Star the repository
🍴 Fork the project
🐛 Report bugs
💡 Suggest improvements

---

## 📜 License

This project is intended for educational and experimental purposes.

If you use external datasets, libraries, fonts, stopword lists, or other third-party resources, verify their respective licenses before redistribution.

---

<p align="center">

<strong>💬 WhatsApp → 📊 Data → 🧠 NLP → 📈 Insights</strong>

<br><br>

Built with <strong>Python • Pandas • NLP • Streamlit</strong>

<br><br>

Made by <strong>Ankit</strong> 🚀

</p>

