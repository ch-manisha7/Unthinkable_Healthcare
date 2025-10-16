# 🏥 AI Healthcare Symptom Checker

An AI-powered symptom analysis tool that provides educational health information using Google's Gemini API. This application helps users understand potential conditions based on their symptoms with an intuitive interface and risk assessment.

## ✨ Features

- **AI-Powered Analysis**: Uses Google Gemini 2.0 Flash for intelligent symptom analysis
- **Risk Level Assessment**: Automatically categorizes symptoms into Low, Medium, or High risk
- **Beautiful UI/UX**: Modern design with soft pastel colors and smooth animations
- **Real-time Feedback**: Character counter and input validation
- **Query History**: Tracks last 100 symptom queries
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Medical Disclaimers**: Clear safety warnings and educational notices
- **Print Functionality**: Export analysis results

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Google Gemini API key

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd healthcare-symptom-checker
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure API Key**
Open `app.py` and replace the API key:
```python
GEMINI_API_KEY = "your-api-key-here"
```

4. **Run the application**
```bash
python app.py
```

5. **Access the application**
Open your browser and navigate to:
```
http://localhost:5000
```

## 📁 Project Structure

```
healthcare-symptom-checker/
├── app.py                 # Flask backend application
├── templates/
│   └── index.html        # Frontend HTML interface
├── static/               # Static files (if any)
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
└── .gitignore           # Git ignore rules
```

## 🔧 Configuration

### API Endpoints

- `GET /` - Main application interface
- `POST /api/analyze` - Analyze symptoms
- `GET /api/history` - Get query history
- `GET /api/health` - Health check endpoint

### Environment Variables (Optional)

For production deployment, use environment variables:

```bash
export GEMINI_API_KEY="your-api-key"
export FLASK_ENV="production"
```

## 💡 Usage

1. **Enter Symptoms**: Type or use quick-add tags to describe symptoms
2. **Analyze**: Click "Analyze Symptoms" button
3. **View Results**: See AI analysis with risk level assessment
4. **Take Action**: Follow recommended next steps

### Example Symptoms

- "mild headache and tired" → Low Risk
- "persistent cough for 2 weeks, fever" → Medium Risk
- "severe chest pain, difficulty breathing" → High Risk

## 🎨 Key Features Explained

### Risk Level Detection

The system intelligently categorizes symptoms:

- **🟢 Low Risk**: Mild symptoms, common conditions
- **🟡 Medium Risk**: Persistent symptoms requiring attention
- **🔴 High Risk**: Severe symptoms needing urgent care

### Smart Keyword Analysis

Uses multiple keyword categories to assess severity:
- Critical: emergency, immediately, life-threatening
- High: severe, acute, difficulty breathing
- Medium: persistent, concerning, should see doctor
- Low: mild, common, rest, over-the-counter

## ⚠️ Important Disclaimers

**This tool is for EDUCATIONAL PURPOSES ONLY**

- NOT a substitute for professional medical advice
- NOT for diagnosing medical conditions
- NOT for medical emergencies
- Always consult qualified healthcare professionals
- Call emergency services for urgent situations

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **AI Model**: Google Gemini 2.0 Flash
- **Styling**: Custom CSS with animations
- **Fonts**: Inter, Georgia (Google Fonts)

## 📊 API Response Format

```json
{
  "symptoms": "user input symptoms",
  "analysis": "AI generated analysis",
  "disclaimer": "educational disclaimer",
  "timestamp": "2025-10-16T12:00:00"
}
```

## 🔒 Security Notes

- **API Key**: Never commit API keys to version control
- **Input Validation**: All user inputs are validated
- **Rate Limiting**: Consider implementing for production
- **HTTPS**: Use HTTPS in production environments

## 🚢 Deployment

### Local Development
```bash
python app.py
```

### Production (using Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 🐛 Troubleshooting

**Issue**: API Key Error
- **Solution**: Verify your Gemini API key is valid and properly configured

**Issue**: Port already in use
- **Solution**: Change port in `app.py` or kill the process using port 5000

**Issue**: Module not found
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

## 📝 Future Enhancements

- [ ] User authentication and personalized history
- [ ] Multi-language support
- [ ] Voice input for symptoms
- [ ] Integration with health databases
- [ ] PDF export of analysis reports
- [ ] Symptom tracking over time

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is for educational purposes. Please ensure compliance with healthcare regulations in your region.

## 👥 Authors

Your Name - Initial work

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- Flask framework for backend
- Medical disclaimer templates from healthcare organizations

---

**⚠️ Remember**: This is an educational tool. Always consult healthcare professionals for medical advice.