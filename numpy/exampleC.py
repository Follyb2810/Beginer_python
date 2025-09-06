import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import re
import json
from datetime import datetime

class TriageChatbot:
    def __init__(self):
        self.symptom_classifier = None
        self.severity_classifier = None
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.conversation_history = []
        self.current_symptoms = []
        self.patient_info = {}
        
        # Initialize with sample training data
        self.initialize_models()
    
    def initialize_models(self):
        """Initialize ML models with sample medical data"""
        
        # Sample training data for symptom classification
        symptom_data = [
            # Chest pain symptoms
            ("chest pain sharp stabbing", "chest_pain", "high"),
            ("chest hurts when breathing", "chest_pain", "high"),
            ("chest pressure heavy feeling", "chest_pain", "high"),
            ("chest discomfort mild", "chest_pain", "medium"),
            
            # Breathing issues
            ("shortness of breath cant breathe", "breathing", "high"),
            ("difficulty breathing wheezing", "breathing", "high"),
            ("breathing problems asthma", "breathing", "medium"),
            ("slightly winded tired", "breathing", "low"),
            
            # Headache symptoms
            ("severe headache migraine", "headache", "medium"),
            ("head hurts pounding", "headache", "medium"),
            ("mild headache stress", "headache", "low"),
            ("headache with fever", "headache", "high"),
            
            # Fever symptoms
            ("high fever chills", "fever", "high"),
            ("fever body aches", "fever", "medium"),
            ("low grade fever", "fever", "low"),
            ("feeling feverish", "fever", "low"),
            
            # Abdominal pain
            ("severe stomach pain", "abdominal", "high"),
            ("stomach hurts nausea", "abdominal", "medium"),
            ("mild stomach ache", "abdominal", "low"),
            ("abdominal cramps", "abdominal", "medium"),
            
            # General symptoms
            ("feeling dizzy lightheaded", "neurological", "medium"),
            ("nausea vomiting", "gastrointestinal", "medium"),
            ("rash itchy skin", "dermatological", "low"),
            ("back pain muscle", "musculoskeletal", "low"),
        ]
        
        # Prepare training data
        texts = [item[0] for item in symptom_data]
        categories = [item[1] for item in symptom_data]
        severities = [item[2] for item in symptom_data]
        
        # Train symptom classifier
        self.symptom_classifier = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, stop_words='english')),
            ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
        ])
        
        self.symptom_classifier.fit(texts, categories)
        
        # Train severity classifier
        self.severity_classifier = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, stop_words='english')),
            ('classifier', MultinomialNB())
        ])
        
        self.severity_classifier.fit(texts, severities)
    
    def preprocess_text(self, text):
        """Clean and preprocess user input"""
        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        return text.strip()
    
    def extract_severity_indicators(self, text):
        """Extract severity indicators from text"""
        high_severity_words = ['severe', 'intense', 'unbearable', 'worst', 'emergency', 'cant', 'unable']
        medium_severity_words = ['moderate', 'uncomfortable', 'bothering', 'concerning']
        low_severity_words = ['mild', 'slight', 'little', 'minor']
        
        text_lower = text.lower()
        
        high_count = sum(1 for word in high_severity_words if word in text_lower)
        medium_count = sum(1 for word in medium_severity_words if word in text_lower)
        low_count = sum(1 for word in low_severity_words if word in text_lower)
        
        return {'high': high_count, 'medium': medium_count, 'low': low_count}
    
    def classify_symptoms(self, user_input):
        """Classify symptoms and determine severity"""
        processed_input = self.preprocess_text(user_input)
        
        # Predict symptom category
        symptom_category = self.symptom_classifier.predict([processed_input])[0]
        symptom_confidence = max(self.symptom_classifier.predict_proba([processed_input])[0])
        
        # Predict severity
        severity = self.severity_classifier.predict([processed_input])[0]
        severity_confidence = max(self.severity_classifier.predict_proba([processed_input])[0])
        
        # Adjust severity based on keyword analysis
        severity_indicators = self.extract_severity_indicators(user_input)
        if severity_indicators['high'] > 0:
            severity = 'high'
        elif severity_indicators['low'] > 0 and severity_indicators['high'] == 0:
            severity = 'low'
        
        return {
            'category': symptom_category,
            'severity': severity,
            'confidence': {
                'symptom': symptom_confidence,
                'severity': severity_confidence
            }
        }
    
    def determine_triage_level(self, symptoms):
        """Determine overall triage level based on symptoms"""
        high_priority_symptoms = ['chest_pain', 'breathing', 'neurological']
        
        max_severity = 'low'
        has_high_priority = False
        
        for symptom in symptoms:
            if symptom['severity'] == 'high':
                max_severity = 'high'
            elif symptom['severity'] == 'medium' and max_severity != 'high':
                max_severity = 'medium'
            
            if symptom['category'] in high_priority_symptoms:
                has_high_priority = True
        
        # Determine triage level
        if max_severity == 'high' or has_high_priority:
            return 'emergency'
        elif max_severity == 'medium':
            return 'urgent'
        else:
            return 'routine'
    
    def generate_response(self, triage_level, symptoms):
        """Generate appropriate response based on triage level"""
        responses = {
            'emergency': {
                'message': "⚠️ EMERGENCY: Based on your symptoms, you need immediate medical attention. Please call 911 or go to the nearest emergency room immediately.",
                'actions': [
                    "Call emergency services (911)",
                    "Go to nearest emergency room",
                    "Do not drive yourself - call ambulance"
                ]
            },
            'urgent': {
                'message': "🚨 URGENT: Your symptoms require prompt medical attention. Please contact your healthcare provider immediately or visit an urgent care center.",
                'actions': [
                    "Contact your primary care doctor",
                    "Visit urgent care center",
                    "Monitor symptoms closely"
                ]
            },
            'routine': {
                'message': "📋 ROUTINE: Your symptoms can likely be managed with routine care. Consider scheduling an appointment with your healthcare provider.",
                'actions': [
                    "Schedule appointment with your doctor",
                    "Monitor symptoms",
                    "Follow up if symptoms worsen"
                ]
            }
        }
        
        return responses[triage_level]
    
    def ask_followup_questions(self, symptom_category):
        """Generate follow-up questions based on symptom category"""
        questions = {
            'chest_pain': [
                "On a scale of 1-10, how would you rate your chest pain?",
                "Does the pain radiate to your arm, neck, or jaw?",
                "Are you experiencing shortness of breath?"
            ],
            'breathing': [
                "Are you having trouble breathing at rest or only with activity?",
                "Do you have any chest pain along with breathing difficulty?",
                "Are you coughing up blood or phlegm?"
            ],
            'headache': [
                "On a scale of 1-10, how severe is your headache?",
                "Do you have fever, stiff neck, or vision changes?",
                "Is this different from your usual headaches?"
            ],
            'fever': [
                "What is your temperature if you've measured it?",
                "Are you experiencing chills or body aches?",
                "Do you have any other symptoms like cough or sore throat?"
            ],
            'abdominal': [
                "Where exactly is the pain located in your abdomen?",
                "Are you experiencing nausea or vomiting?",
                "On a scale of 1-10, how severe is the pain?"
            ]
        }
        
        return questions.get(symptom_category, ["Can you describe your symptoms in more detail?"])
    
    def chat(self, user_input):
        """Main chat interface"""
        self.conversation_history.append(f"User: {user_input}")
        
        # Classify the input
        analysis = self.classify_symptoms(user_input)
        self.current_symptoms.append(analysis)
        
        # Determine triage level
        triage_level = self.determine_triage_level(self.current_symptoms)
        
        # Generate response
        response_data = self.generate_response(triage_level, self.current_symptoms)
        
        # Create comprehensive response
        response = f"""
SYMPTOM ANALYSIS:
- Category: {analysis['category'].replace('_', ' ').title()}
- Severity: {analysis['severity'].upper()}
- Confidence: {analysis['confidence']['symptom']:.2f}

TRIAGE ASSESSMENT: {triage_level.upper()}

{response_data['message']}

RECOMMENDED ACTIONS:
"""
        for action in response_data['actions']:
            response += f"• {action}\n"
        
        # Add follow-up questions for non-emergency cases
        if triage_level != 'emergency':
            questions = self.ask_followup_questions(analysis['category'])
            response += f"\nFOLLOW-UP QUESTIONS:\n"
            for question in questions[:2]:  # Limit to 2 questions
                response += f"• {question}\n"
        
        self.conversation_history.append(f"Bot: {response}")
        return response
    
    def reset_conversation(self):
        """Reset conversation state"""
        self.conversation_history = []
        self.current_symptoms = []
        self.patient_info = {}

# Example usage and testing
if __name__ == "__main__":
    # Initialize the chatbot
    chatbot = TriageChatbot()
    
    print("=== ML Triage Chatbot Prototype ===")
    print("Type your symptoms and I'll help assess the urgency.")
    print("Type 'quit' to exit, 'reset' to start over.\n")
    
    # Test cases
    test_cases = [
        "I have severe chest pain that radiates to my left arm",
        "I have a mild headache from stress",
        "I can't breathe properly and feel dizzy",
        "My stomach hurts a little after eating"
    ]
    
    print("TESTING WITH SAMPLE CASES:\n")
    for i, test_case in enumerate(test_cases, 1):
        print(f"TEST {i}: {test_case}")
        print("="*50)
        response = chatbot.chat(test_case)
        print(response)
        print("\n" + "="*50 + "\n")
        chatbot.reset_conversation()
    
    # Interactive mode
    print("INTERACTIVE MODE:")
    print("Enter your symptoms:")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == 'quit':
            print("Thank you for using the triage chatbot. Stay healthy!")
            break
        elif user_input.lower() == 'reset':
            chatbot.reset_conversation()
            print("Conversation reset. Please describe your symptoms.")
            continue
        elif user_input:
            response = chatbot.chat(user_input)
            print(f"\nChatbot: {response}")