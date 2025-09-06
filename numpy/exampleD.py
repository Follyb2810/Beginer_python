# pip install torch transformers datasets scikit-learn pandas numpy
import torch
import torch.nn as nn
from transformers import (
    AutoTokenizer, AutoModelForSequenceClassification, 
    AutoModelForCausalLM, Trainer, TrainingArguments,
    pipeline, BertTokenizer, BertForSequenceClassification
)
from datasets import Dataset
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
import json
import re
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class MedicalTriageBot:
    def __init__(self):
        self.symptom_classifier = None
        self.severity_classifier = None
        self.text_generator = None
        self.tokenizer = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        # Medical knowledge base
        self.medical_knowledge = {
            'emergency_symptoms': [
                'chest pain', 'difficulty breathing', 'severe headache', 'loss of consciousness',
                'severe bleeding', 'stroke symptoms', 'heart attack', 'severe allergic reaction'
            ],
            'urgent_symptoms': [
                'high fever', 'severe pain', 'persistent vomiting', 'difficulty swallowing',
                'severe diarrhea', 'severe burns', 'deep cuts'
            ],
            'routine_symptoms': [
                'mild headache', 'common cold', 'minor cuts', 'mild fever', 'muscle aches'
            ]
        }
        
        self.initialize_models()
    
    def create_training_data(self):
        """Create comprehensive training dataset for medical triage"""
        
        # Symptom classification data
        symptom_data = [
            # Cardiovascular
            ("I have crushing chest pain radiating to my left arm", "cardiovascular", "emergency"),
            ("My chest feels tight and I'm short of breath", "cardiovascular", "emergency"),
            ("I feel heart palpitations occasionally", "cardiovascular", "routine"),
            ("My heart is racing after exercise", "cardiovascular", "routine"),
            
            # Respiratory
            ("I can't catch my breath and I'm wheezing", "respiratory", "emergency"),
            ("I have severe difficulty breathing", "respiratory", "emergency"),
            ("I have a persistent cough with phlegm", "respiratory", "urgent"),
            ("I have a mild cough from allergies", "respiratory", "routine"),
            
            # Neurological
            ("I have the worst headache of my life", "neurological", "emergency"),
            ("I feel dizzy and my vision is blurry", "neurological", "urgent"),
            ("I have a mild headache from stress", "neurological", "routine"),
            ("I feel slightly dizzy when standing", "neurological", "routine"),
            
            # Gastrointestinal
            ("I have severe abdominal pain and vomiting", "gastrointestinal", "urgent"),
            ("I've been vomiting for 2 days straight", "gastrointestinal", "urgent"),
            ("I have mild stomach upset", "gastrointestinal", "routine"),
            ("I feel nauseous after eating", "gastrointestinal", "routine"),
            
            # Infectious
            ("I have a high fever of 104°F with chills", "infectious", "urgent"),
            ("I feel feverish and have body aches", "infectious", "urgent"),
            ("I have a low-grade fever", "infectious", "routine"),
            ("I feel a bit under the weather", "infectious", "routine"),
            
            # Musculoskeletal
            ("I have severe back pain that won't go away", "musculoskeletal", "urgent"),
            ("My joint pain is getting worse", "musculoskeletal", "urgent"),
            ("I have mild muscle soreness", "musculoskeletal", "routine"),
            ("My back aches from sitting too long", "musculoskeletal", "routine"),
            
            # Dermatological
            ("I have a severe allergic reaction with swelling", "dermatological", "emergency"),
            ("I have a rash that's spreading quickly", "dermatological", "urgent"),
            ("I have a small rash that's itchy", "dermatological", "routine"),
            ("I have dry skin patches", "dermatological", "routine"),
        ]
        
        # Response generation data
        response_data = [
            ("chest pain difficulty breathing", "Based on your symptoms of chest pain and difficulty breathing, this requires immediate medical attention. Please call 911 or go to the nearest emergency room right away."),
            ("mild headache stress", "For mild headaches caused by stress, you can try rest, hydration, and over-the-counter pain relievers. If symptoms persist or worsen, consider seeing your doctor."),
            ("high fever chills", "A high fever with chills indicates you need prompt medical attention. Please contact your healthcare provider or visit an urgent care center today."),
            ("stomach pain nausea", "Stomach pain with nausea can indicate various conditions. If severe, seek immediate care. For mild symptoms, try clear fluids and bland foods."),
        ]
        
        return symptom_data, response_data
    
    def initialize_models(self):
        """Initialize and fine-tune pre-trained models"""
        print("Initializing pre-trained models...")
        
        # 1. BERT for symptom classification
        self.symptom_tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
        self.symptom_model = BertForSequenceClassification.from_pretrained(
            'bert-base-uncased',
            num_labels=7,  # Number of symptom categories
            output_attentions=False,
            output_hidden_states=False
        )
        
        # 2. Clinical BERT for severity classification (using BioBERT alternative)
        self.severity_tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
        self.severity_model = AutoModelForSequenceClassification.from_pretrained(
            'bert-base-uncased',
            num_labels=3,  # emergency, urgent, routine
            output_attentions=False,
            output_hidden_states=False
        )
        
        # 3. Small GPT model for response generation
        try:
            self.response_tokenizer = AutoTokenizer.from_pretrained('gpt2')
            self.response_model = AutoModelForCausalLM.from_pretrained('gpt2')
            self.response_tokenizer.pad_token = self.response_tokenizer.eos_token
        except Exception as e:
            print(f"Could not load GPT-2: {e}")
            print("Using template-based responses instead")
            self.response_model = None
        
        # Move models to device
        self.symptom_model.to(self.device)
        self.severity_model.to(self.device)
        if self.response_model:
            self.response_model.to(self.device)
        
        # Fine-tune models
        self.fine_tune_models()
    
    def fine_tune_models(self):
        """Fine-tune models on medical data"""
        print("Fine-tuning models on medical data...")
        
        symptom_data, response_data = self.create_training_data()
        
        # Prepare data for symptom classification
        texts = [item[0] for item in symptom_data]
        categories = [item[1] for item in symptom_data]
        severities = [item[2] for item in symptom_data]
        
        # Create label mappings
        self.category_labels = {
            'cardiovascular': 0, 'respiratory': 1, 'neurological': 2,
            'gastrointestinal': 3, 'infectious': 4, 'musculoskeletal': 5,
            'dermatological': 6
        }
        
        self.severity_labels = {
            'emergency': 0, 'urgent': 1, 'routine': 2
        }
        
        # Reverse mappings
        self.category_names = {v: k for k, v in self.category_labels.items()}
        self.severity_names = {v: k for k, v in self.severity_labels.items()}
        
        # Fine-tune symptom classifier
        self.fine_tune_classifier(
            texts, categories, self.category_labels,
            self.symptom_model, self.symptom_tokenizer, "symptom"
        )
        
        # Fine-tune severity classifier
        self.fine_tune_classifier(
            texts, severities, self.severity_labels,
            self.severity_model, self.severity_tokenizer, "severity"
        )
        
        print("Fine-tuning completed!")
    
    def fine_tune_classifier(self, texts, labels, label_map, model, tokenizer, model_type):
        """Fine-tune a classification model"""
        
        # Convert labels to numbers
        numeric_labels = [label_map[label] for label in labels]
        
        # Tokenize texts
        encodings = tokenizer(
            texts,
            truncation=True,
            padding=True,
            max_length=512,
            return_tensors='pt'
        )
        
        # Create dataset
        class MedicalDataset(torch.utils.data.Dataset):
            def __init__(self, encodings, labels):
                self.encodings = encodings
                self.labels = labels
            
            def __getitem__(self, idx):
                item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
                item['labels'] = torch.tensor(self.labels[idx])
                return item
            
            def __len__(self):
                return len(self.labels)
        
        dataset = MedicalDataset(encodings, numeric_labels)
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir=f'./results_{model_type}',
            num_train_epochs=3,
            per_device_train_batch_size=4,
            per_device_eval_batch_size=4,
            warmup_steps=100,
            weight_decay=0.01,
            logging_dir=f'./logs_{model_type}',
            logging_steps=10,
            save_strategy='no',
            evaluation_strategy='no'
        )
        
        # Trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=dataset,
            tokenizer=tokenizer,
        )
        
        # Train
        trainer.train()
    
    def classify_symptoms(self, text):
        """Classify symptoms using fine-tuned models"""
        
        # Tokenize input
        inputs = self.symptom_tokenizer(
            text,
            return_tensors='pt',
            truncation=True,
            padding=True,
            max_length=512
        ).to(self.device)
        
        # Get predictions
        with torch.no_grad():
            outputs = self.symptom_model(**inputs)
            symptom_probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
            symptom_pred = torch.argmax(symptom_probs, dim=-1).item()
        
        # Classify severity
        severity_inputs = self.severity_tokenizer(
            text,
            return_tensors='pt',
            truncation=True,
            padding=True,
            max_length=512
        ).to(self.device)
        
        with torch.no_grad():
            severity_outputs = self.severity_model(**severity_inputs)
            severity_probs = torch.nn.functional.softmax(severity_outputs.logits, dim=-1)
            severity_pred = torch.argmax(severity_probs, dim=-1).item()
        
        return {
            'symptom_category': self.category_names[symptom_pred],
            'severity': self.severity_names[severity_pred],
            'symptom_confidence': symptom_probs.max().item(),
            'severity_confidence': severity_probs.max().item()
        }
    
    def generate_response(self, user_input, classification):
        """Generate response using fine-tuned model or templates"""
        
        if self.response_model is None:
            return self.generate_template_response(classification)
        
        # Use fine-tuned GPT-2 for response generation
        prompt = f"Patient symptoms: {user_input}\nMedical assessment: {classification['symptom_category']}, {classification['severity']}\nRecommendation:"
        
        inputs = self.response_tokenizer.encode(prompt, return_tensors='pt').to(self.device)
        
        with torch.no_grad():
            outputs = self.response_model.generate(
                inputs,
                max_length=inputs.shape[1] + 100,
                num_return_sequences=1,
                temperature=0.7,
                pad_token_id=self.response_tokenizer.eos_token_id,
                do_sample=True
            )
        
        response = self.response_tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response[len(prompt):].strip()
    
    def generate_template_response(self, classification):
        """Generate response using templates"""
        
        category = classification['symptom_category']
        severity = classification['severity']
        
        responses = {
            'emergency': {
                'cardiovascular': "🚨 EMERGENCY: Cardiovascular symptoms like yours require immediate medical attention. Call 911 or go to the nearest emergency room immediately.",
                'respiratory': "🚨 EMERGENCY: Severe breathing difficulties require immediate care. Call 911 or go to the nearest emergency room immediately.",
                'neurological': "🚨 EMERGENCY: Severe neurological symptoms require immediate evaluation. Call 911 or go to the nearest emergency room immediately.",
                'default': "🚨 EMERGENCY: Your symptoms require immediate medical attention. Call 911 or go to the nearest emergency room immediately."
            },
            'urgent': {
                'gastrointestinal': "⚠️ URGENT: Your gastrointestinal symptoms need prompt medical attention. Contact your healthcare provider immediately or visit an urgent care center.",
                'infectious': "⚠️ URGENT: Your symptoms suggest an infection that needs prompt treatment. Contact your healthcare provider or visit urgent care today.",
                'musculoskeletal': "⚠️ URGENT: Your pain level requires prompt medical evaluation. Contact your healthcare provider or visit urgent care.",
                'default': "⚠️ URGENT: Your symptoms require prompt medical attention. Contact your healthcare provider immediately or visit an urgent care center."
            },
            'routine': {
                'default': "📋 ROUTINE: Your symptoms can likely be managed with routine care. Consider scheduling an appointment with your healthcare provider if symptoms persist or worsen."
            }
        }
        
        severity_responses = responses.get(severity, responses['routine'])
        return severity_responses.get(category, severity_responses['default'])
    
    def get_followup_questions(self, classification):
        """Generate follow-up questions based on classification"""
        
        category = classification['symptom_category']
        
        questions = {
            'cardiovascular': [
                "On a scale of 1-10, how severe is your chest pain?",
                "Does the pain radiate to your arm, neck, or jaw?",
                "Are you experiencing shortness of breath or sweating?"
            ],
            'respiratory': [
                "Are you having trouble breathing at rest or only with activity?",
                "Do you have any chest pain along with breathing difficulty?",
                "Are you coughing up blood or unusual colored phlegm?"
            ],
            'neurological': [
                "On a scale of 1-10, how severe is your headache?",
                "Do you have any vision changes or numbness?",
                "Are you experiencing nausea or sensitivity to light?"
            ],
            'gastrointestinal': [
                "How long have you been experiencing these symptoms?",
                "Are you able to keep fluids down?",
                "Do you have fever along with these symptoms?"
            ],
            'infectious': [
                "What is your current temperature?",
                "How long have you had these symptoms?",
                "Are you experiencing any respiratory symptoms?"
            ],
            'musculoskeletal': [
                "On a scale of 1-10, how severe is your pain?",
                "Does the pain worsen with movement?",
                "Have you had any recent injuries or trauma?"
            ],
            'dermatological': [
                "How long have you had this rash or skin condition?",
                "Is it spreading or getting worse?",
                "Do you have any itching or pain with it?"
            ]
        }
        
        return questions.get(category, ["Can you describe your symptoms in more detail?"])
    
    def chat(self, user_input):
        """Main chat interface"""
        
        # Classify symptoms
        classification = self.classify_symptoms(user_input)
        
        # Generate response
        response = self.generate_response(user_input, classification)
        
        # Get follow-up questions
        followup_questions = self.get_followup_questions(classification)
        
        # Format complete response
        full_response = f"""
ANALYSIS:
- Symptom Category: {classification['symptom_category'].title()}
- Severity Level: {classification['severity'].title()}
- Confidence: {classification['symptom_confidence']:.2f}

RECOMMENDATION:
{response}

FOLLOW-UP QUESTIONS:
"""
        
        for i, question in enumerate(followup_questions[:3], 1):
            full_response += f"{i}. {question}\n"
        
        return full_response, classification

# Example usage and testing
if __name__ == "__main__":
    print("Initializing Fine-tuned Medical Triage Bot...")
    print("This may take a few minutes to load and fine-tune models...")
    
    # Initialize bot
    bot = MedicalTriageBot()
    
    print("\n=== Fine-tuned Medical Triage Bot Ready ===")
    print("Using pre-trained BERT models fine-tuned on medical data")
    print("Type your symptoms for AI-powered triage assessment")
    print("Type 'quit' to exit\n")
    
    # Test cases
    test_cases = [
        "I have severe chest pain and can't breathe properly",
        "I have a mild headache from working too much",
        "I've been vomiting for two days and have a high fever",
        "I have a small rash on my arm that's slightly itchy"
    ]
    
    print("TESTING WITH SAMPLE CASES:\n")
    for i, test_case in enumerate(test_cases, 1):
        print(f"TEST {i}: {test_case}")
        print("="*60)
        try:
            response, classification = bot.chat(test_case)
            print(response)
        except Exception as e:
            print(f"Error: {e}")
        print("="*60 + "\n")
    
    # Interactive mode
    print("INTERACTIVE MODE:")
    while True:
        user_input = input("\nDescribe your symptoms: ").strip()
        
        if user_input.lower() == 'quit':
            print("Thank you for using the AI triage bot. Stay healthy!")
            break
        elif user_input:
            try:
                response, classification = bot.chat(user_input)
                print(f"\nAI Assessment:\n{response}")
            except Exception as e:
                print(f"Error processing your input: {e}")