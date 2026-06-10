# Test Cases for Medical Diagnosis Assistant (KBS)

This document validates the reasoning and recommendations of the system.  
Each test case includes: ID, Input Symptoms, Expected Rule Triggered, Expected Conclusion, and Explanation.


## Test Case 1
ID: TC01  
Input Symptoms: fever, cough, headache, fatigue  
Expected Rule Triggered: Flu rule  
Expected Conclusion: Patient may have Flu  
Explanation: All required symptoms matched. No missing symptoms.


## Test Case 2
ID: TC02  
Input Symptoms: fever, chills, headache  
Expected Rule Triggered: Malaria rule  
Expected Conclusion: Not enough evidence for Malaria  
Explanation: Missing symptom: fatigue. System should explain why conclusion was not reached.


## Test Case 3
ID: TC03  
Input Symptoms: nausea, vomiting, diarrhea  
Expected Rule Triggered: Food Poisoning rule  
Expected Conclusion: Patient may have Food Poisoning  
Explanation: All required symptoms matched. Recommendation: Hydration + medical consultation.


## Test Case 4
ID: TC04  
Input Symptoms: cough, sore throat, headache  
Expected Rule Triggered: Common Cold rule  
Expected Conclusion: Patient may have Common Cold  
Explanation: All required symptoms matched. Recommendation: Home care advice (rest, fluids).


## Test Case 5
ID: TC05  
Input Symptoms: fever, cough, chest pain, shortness of breath  
Expected Rule Triggered: Pneumonia rule  
Expected Conclusion: Patient may have Pneumonia  
Explanation: All required symptoms matched. Recommendation: Seek medical consultation immediately.


## Test Case 6
ID: TC06  
Input Symptoms: fever, cough, fatigue, loss of appetite  
Expected Rule Triggered: COVID-19 rule  
Expected Conclusion: Patient may have COVID-19  
Explanation: All required symptoms matched. Recommendation: Diagnostic test (PCR/antigen).


## Test Case 7
ID: TC07  
Input Symptoms: headache, nausea, dizziness  
Expected Rule Triggered: Migraine rule  
Expected Conclusion: Patient may have Migraine  
Explanation: All required symptoms matched. Recommendation: Rest + medication.


## Test Case 8
ID: TC08  
Input Symptoms: rash, cough  
Expected Rule Triggered: Allergy rule  
Expected Conclusion: Patient may have Allergy  
Explanation: All required symptoms matched. Recommendation: Avoid allergens, consult doctor if severe.


## Test Case 9
ID: TC09  
Input Symptoms: fever, rash, joint pain  
Expected Rule Triggered: Dengue rule  
Expected Conclusion: Patient may have Dengue  
Explanation: All required symptoms matched. Recommendation: Seek medical consultation immediately.


## Test Case 10
ID: TC10  
Input Symptoms: cough, shortness of breath, chest pain  
Expected Rule Triggered: Asthma rule  
Expected Conclusion: Patient may have Asthma  
Explanation: All required symptoms matched. Recommendation: Use inhaler, consult physician.


## Test Case 11
ID: TC11  
Input Symptoms: fever, abdominal pain, diarrhea, loss of appetite  
Expected Rule Triggered: Typhoid rule  
Expected Conclusion: Patient may have Typhoid  
Explanation: All required symptoms matched. Recommendation: Diagnostic test (blood culture).


## Test Case 12
ID: TC12  
Input Symptoms: nausea, vomiting, abdominal pain  
Expected Rule Triggered: Gastritis rule  
Expected Conclusion: Patient may have Gastritis  
Explanation: All required symptoms matched. Recommendation: Dietary adjustment, consult doctor.


## Test Case 13
ID: TC13  
Input Symptoms: headache, dizziness, fatigue  
Expected Rule Triggered: Hypertension rule  
Expected Conclusion: Patient may have Hypertension  
Explanation: All required symptoms matched. Recommendation: Blood pressure test.


## Test Case 14
ID:** TC14  
Input Symptoms: persistent cough, fever, fatigue, coughing up blood  
Expected Rule Triggered: Tuberculosis rule  
Expected Conclusion: Patient may have Tuberculosis  
Explanation: All required symptoms matched. Recommendation: Diagnostic test (chest X-ray, sputum test).


## Test Case 15
ID: TC15  
Input Symptoms: joint pain, fatigue  
Expected Rule Triggered: Arthritis rule  
Expected Conclusion: Patient may have Arthritis  
Explanation: All required symptoms matched. Recommendation: Medical consultation for long-term management.
