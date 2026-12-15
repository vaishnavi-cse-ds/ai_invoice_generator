# 📄 AI Invoice Analyzer

An AI-powered invoice analysis application built using **Python, Streamlit, and Google Gemini 2.5 Flash**. It allows users to upload invoice images and ask questions to extract and understand information from the documents using generative AI.

## ✨ Features

- **Invoice Image Upload:** Upload invoice images in JPG, JPEG, and PNG formats.
- **AI-Powered Analysis:** Uses Google Gemini 2.5 Flash to understand invoice contents.
- **Question Answering:** Ask questions about invoice numbers, dates, seller details, total amounts, and other visible information.
- **Interactive Interface:** Simple and user-friendly interface built with Streamlit.
- **Input Validation:** Handles invalid images, missing questions, and API configuration errors.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- Pillow (PIL)
- Python-dotenv

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vaishnavi-cse-ds/ai_invoice_generator.git
cd ai_invoice_generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

### 5. Run the application

```bash
streamlit run vision.py
```

The application will open in your browser.

## 🔍 How It Works

1. Upload an invoice image.
2. Enter a question related to the invoice.
3. The application sends the image and question to Google Gemini.
4. Gemini analyzes the document and generates a response.
5. View the AI-generated answer in the application.
## 📸 Application Preview

![AI Invoice Analyzer](assets/invoice-analyzer.png)

## 🔐 Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- Avoid uploading confidential invoice documents containing sensitive information.

## 👩‍💻 Author

**Vaishnavi Ravella**

GitHub: [vaishnavi-cse-ds](https://github.com/vaishnavi-cse-ds)
