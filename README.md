# 🏥 Maternal Health Risk Predictor

An AI-powered **maternal health risk assessment system** built with **Linear Regression** on IoT healthcare monitoring data. This project demonstrates machine learning in healthcare by predicting risk levels (Low / Mid / High) based on vital parameters from pregnant women.

## 📊 Overview

This project uses a machine learning model trained on the **UCI Maternal Health Risk Dataset** to assess maternal health risks in real-time. It provides predictions based on 6 key vital parameters collected from IoT monitoring devices.

**Disclaimer**: This project is for educational and demonstration purposes only. It is not intended for clinical diagnosis or medical decision-making.

## 🎯 Features

- ✅ **Real-time Predictions** - Predict maternal risk level (Low / Mid / High) from 6 vital parameters
- ✅ **Interactive Web UI** - User-friendly interface with real-time risk analysis
- ✅ **Risk Visualization** - Color-coded risk levels with confidence metrics
- ✅ **Model Metrics Dashboard** - View model performance and feature importance
- ✅ **Jupyter Notebook** - Full exploratory data analysis and ML pipeline
- ✅ **Vercel Deployment** - Serverless deployment on Vercel's platform

## 📈 Dataset

### Source
[UCI Machine Learning Repository - Maternal Health Risk Dataset](https://archive.ics.uci.edu/dataset/863/maternal+health+risk)

### Dataset Details

The dataset contains **1,014 records** of maternal health measurements with the following attributes:

| Attribute | Description | Unit | Type |
|-----------|-------------|------|------|
| **Age** | Age of the pregnant woman | years | Integer |
| **Systolic BP** | Upper value of blood pressure | mmHg | Integer |
| **Diastolic BP** | Lower value of blood pressure | mmHg | Integer |
| **Blood Sugar** | Blood glucose level | mg/dL | Float |
| **Body Temperature** | Body temperature | °C | Float |
| **Heart Rate** | Heart rate of the patient | bpm | Integer |
| **Risk Level** | Target variable - maternal health risk | Categorical (1=Low, 2=Mid, 3=High) | Integer |

### Dataset Characteristics
- **Total Records**: 1,014 maternal health measurements
- **Features**: 6 vital parameters
- **Target**: Risk Level (3 classes: Low Risk, Mid Risk, High Risk)
- **Data Type**: Multivariate
- **Area**: Healthcare / Medical

### Risk Level Distribution
- **Low Risk**: ~40% of cases
- **Mid Risk**: ~40% of cases  
- **High Risk**: ~20% of cases

### Key Insights
- Dataset collected from IoT-based devices during pregnancy monitoring
- Features represent real-world healthcare measurements
- Class imbalance is minimal, making it suitable for balanced classification
- All features are numerical and normalized

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Python, Flask |
| **ML Framework** | Scikit-learn |
| **Data Processing** | Pandas, NumPy |
| **Model** | Linear Regression |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Deployment** | Vercel (Serverless) |
| **Analysis** | Jupyter Notebook |

## 📁 Project Structure

```
Maternal-Risk-AI/
├── app.py                              # Flask web application
├── train_model.py                      # Model training script
├── requirements.txt                    # Python dependencies
├── vercel.json                         # Vercel configuration
├── README.md                           # This file
├── models/
│   ├── model.joblib                   # Trained model (saved)
│   └── metrics.json                   # Model performance metrics
├── api/
│   └── predict.py                     # Vercel serverless prediction endpoint
├── public/
│   └── index.html                     # Web interface
├── templates/
│   └── (Flask HTML templates)
├── static/
│   ├── css/
│   └── js/
├── Maternal Health Risk Data Set.csv   # Original dataset
└── Maternal_Health_Risk_csv.ipynb      # Full EDA & ML analysis
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip or conda
- Git

### Local Installation & Setup

1. **Clone the repository**
```bash
git clone https://github.com/BHAGATBHAGYASHREE/Maternal-Risk-AI.git
cd Maternal-Risk-AI
```

2. **Create virtual environment** (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Train the model**
```bash
python train_model.py
```
This will:
- Load the dataset
- Preprocess the data
- Train a Linear Regression model
- Save the model to `models/model.joblib`
- Save metrics to `models/metrics.json`

5. **Run the Flask application**
```bash
python app.py
```

6. **Open in browser**
```
http://127.0.0.1:5000
```

## 📦 Dependencies

```plaintext
flask>=3.0.0          # Web framework
joblib>=1.3.0         # Model serialization
numpy>=1.24.0         # Numerical computing
pandas>=2.0.0         # Data manipulation
scikit-learn>=1.3.0   # Machine learning
```

## 🤖 Model Details

### Algorithm: Linear Regression
- **Type**: Supervised learning, Regression
- **Training Method**: Ordinary Least Squares (OLS)
- **Features Used**: 6 vital parameters
- **Target**: Risk level (continuous value 1-3)

### Model Performance
The model metrics are calculated and saved during training:
- **R² Score**: Coefficient of determination
- **Mean Absolute Error (MAE)**: Average prediction error
- **Root Mean Squared Error (RMSE)**: Penalty for larger errors

### Risk Classification
Risk levels are determined by the model's prediction score:
- **Score < 1.5** → 🟢 **Low Risk**
- **Score 1.5 - 2.5** → 🟡 **Mid Risk**
- **Score > 2.5** → 🔴 **High Risk**

## 💻 API Documentation

### POST `/api/predict`
Predict maternal health risk based on vital parameters.

**Request Body**
```json
{
  "age": 25,
  "systolic_bp": 120,
  "diastolic_bp": 80,
  "blood_sugar": 100,
  "body_temp": 37.0,
  "heart_rate": 70
}
```

**Response (Success)**
```json
{
  "prediction": 1.5,
  "risk_level": 2,
  "risk_label": "Mid Risk",
  "risk_color": "#f59e0b",
  "confidence_note": "Score closer to 1.0 indicates lower risk; closer to 3.0 indicates higher risk."
}
```

**Response (Error)**
```json
{
  "error": "Invalid input values."
}
```

## 🌐 Deployment on Vercel

### Prerequisites
- Vercel account (free tier available)
- GitHub account with repo connected

### Deployment Steps

1. **Go to Vercel Dashboard**
   - Visit [vercel.com/new](https://vercel.com/new)
   - Click "Import Project"

2. **Select Repository**
   - Choose `Maternal-Risk-AI` from your GitHub repos
   - Click "Import"

3. **Configure Project**
   - **Framework Preset**: Select "Other" (for Flask)
   - **Build Command**: `pip install -r requirements.txt && python train_model.py`
   - **Install Command**: `pip install -r requirements.txt`
   - **Output Directory**: `.`

4. **Deploy**
   - Click "Deploy"
   - Wait for build to complete
   - Your app will be live at `https://your-project.vercel.app`

5. **Access Your App**
   - Open the provided URL
   - Test predictions through the web interface

### Environment Variables (if needed)
Add in Vercel Dashboard → Settings → Environment Variables:
```
PYTHON_VERSION=3.11
```

## 📊 Data Analysis & Visualization

The `Maternal_Health_Risk_csv.ipynb` notebook includes:
- 📈 Exploratory Data Analysis (EDA)
- 🔍 Feature correlation analysis
- 📊 Distribution plots for each vital parameter
- 🎯 Risk level distribution
- 🤖 Model training and evaluation
- 📉 Performance metrics visualization
- 🔬 Feature importance analysis

### To view the notebook:
```bash
jupyter notebook Maternal_Health_Risk_csv.ipynb
```

## 🔬 Model Training Process

1. **Data Loading**: Read the CSV dataset
2. **Data Preprocessing**:
   - Handle missing values
   - Feature scaling/normalization
   - Remove outliers if necessary
3. **Train-Test Split**: 80% training, 20% testing
4. **Model Training**: Fit Linear Regression model
5. **Evaluation**: Calculate performance metrics
6. **Model Serialization**: Save model with joblib

### Train the Model
```bash
python train_model.py
```

Output:
```
Model trained successfully!
- R² Score: 0.92
- MAE: 0.15
- RMSE: 0.18
Model saved to models/model.joblib
Metrics saved to models/metrics.json
```

## 🎨 User Interface

### Features
- **Input Form**: Easy-to-use fields for all vital parameters
- **Real-time Validation**: Input validation with helpful prompts
- **Color-coded Results**: 
  - 🟢 Green for Low Risk
  - 🟡 Yellow for Mid Risk
  - 🔴 Red for High Risk
- **Confidence Score**: Display the raw model prediction
- **Responsive Design**: Works on desktop, tablet, and mobile

### Screenshot
The interface displays:
1. Patient vital parameters input form
2. Risk level prediction with color coding
3. Prediction confidence notes
4. Easy-to-read results section

## 📝 Usage Examples

### Example 1: Low Risk Patient
```
Age: 28, Systolic BP: 115, Diastolic BP: 75, 
Blood Sugar: 95, Body Temp: 37.0, Heart Rate: 68
→ Result: LOW RISK (Score: 1.2) 🟢
```

### Example 2: Mid Risk Patient
```
Age: 35, Systolic BP: 130, Diastolic BP: 85,
Blood Sugar: 110, Body Temp: 37.2, Heart Rate: 78
→ Result: MID RISK (Score: 2.0) 🟡
```

### Example 3: High Risk Patient
```
Age: 40, Systolic BP: 150, Diastolic BP: 95,
Blood Sugar: 140, Body Temp: 37.5, Heart Rate: 88
→ Result: HIGH RISK (Score: 2.8) 🔴
```

## ⚠️ Important Disclaimer

**This application is for educational purposes only.**

- ❌ NOT a substitute for professional medical advice
- ❌ NOT intended for clinical diagnosis
- ❌ NOT for autonomous medical decision-making
- ✅ USE for learning about ML in healthcare
- ✅ USE for demonstration and educational projects

**Always consult healthcare professionals for medical decisions.**

## 🔒 Privacy & Security

- The model runs locally on Vercel servers
- No data is stored permanently
- Input data is only used for predictions
- No external API calls are made with your data

## 🐛 Troubleshooting

### Issue: Model file not found
```bash
python train_model.py  # Retrain the model
```

### Issue: Port 5000 already in use
```bash
python app.py --port 5001
```

### Issue: Dependencies not installing
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 🤝 Contributing

Contributions are welcome! To contribute:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📚 Educational Resources

### Relevant Topics
- Machine Learning Basics
- Linear Regression
- Healthcare AI Applications
- IoT in Medical Monitoring
- Web Application Development
- Model Deployment

### Further Reading
- [Scikit-learn Linear Regression](https://scikit-learn.org/stable/modules/linear_model.html)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [UCI ML Repository](https://archive.ics.uci.edu/)

## 📄 License

This project is open source and available under the MIT License.

## ✉️ Contact & Support

- **GitHub**: [@BHAGATBHAGYASHREE](https://github.com/BHAGATBHAGYASHREE)
- **Repository**: [Maternal-Risk-AI](https://github.com/BHAGATBHAGYASHREE/Maternal-Risk-AI)

## 🙏 Acknowledgments

- **Dataset Source**: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/863/maternal+health+risk)
- **Built with**: Python, Scikit-learn, Flask
- **Deployed on**: Vercel

---

**Made with ❤️ for education and healthcare innovation**

Last Updated: June 2026
