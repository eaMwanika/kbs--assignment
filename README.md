Medical Diagnosis Assistant (Knowledge-Based System)

##  Problem Being Solved
Healthcare professionals and students often need quick reasoning support to connect symptoms with possible medical conditions.  
This project implements a Knowledge-Based System (KBS) that:
- Accepts patient symptoms as input.
- Applies a set of medical rules to those facts.
- Produces possible diagnoses and recommendations.
- Explains its reasoning (matched vs missing symptoms).
- Supports multi-step reasoning when multiple rules overlap.

## Facts 
The knowledge base contains these facts (symptoms):
- fever  
- cough  
- sore throat  
- headache  
- fatigue  
- nausea  
- vomiting  
- rash  
- chest pain  
- shortness of breath  
- diarrhea  
- joint pain  
- chills  
- loss of appetite  
- dizziness  

---

## Rules
The system applies these rules:

- Flu Rule
  IF fever AND cough AND headache AND fatigue → THEN Patient may have Flu  

- Malaria Rule 
  IF fever AND chills AND headache AND fatigue → THEN Patient may have Malaria  

- Food Poisoning Rule  
  IF nausea AND vomiting AND diarrhea → THEN Patient may have Food Poisoning  

- Pneumonia Rule 
  IF fever AND cough AND chest pain AND shortness of breath → THEN Patient may have Pneumonia  

- COVID-19 Rule 
  IF fever AND cough AND fatigue AND loss of appetite → THEN Patient may have COVID-19  

- Typhoid Rule
  IF fever AND abdominal pain AND diarrhoea AND loss of appetite - THEN patient may have Typhoid

- Arthritis Rule
  IF joint pain AND fatigue - THEN patient may have Arthritis

- Asthma Rule
  IF cough AND shortness of breath AND chest pain - THEN patient may have Asthma

- Dengue Rule
  IF fever AND rash AND joint pain - THEN patient may have Dengue

- Common Cold Rule
  IF cough AND sore throat AND headache - THEN patient may have Common Cold

- Gastritis Rule
  IF nausea AND vomitting AND abdominal pain - THEN patient may have Gastritis

- Hypertension Rule
  IF headache AND dizziness AND fatigue - THEN patient may have Hypertension

- Tuberculosis
  IF persistent cough AND fever AND fatigue AND coughing up blood - THEN patient may have Tuberculosis
  

## How Inference Works
1. User Input: Patient enters symptoms (comma-separated
2. Rule Matching: The inference engine checks each rule’s conditions against the input facts.  
3. Multi-Step Reasoning:  
   - If multiple rules match, the system outputs multiple possible diagnoses.  
   - If some symptoms are missing, the system explains why a conclusion was not reached.  
4. Recommendations:  
   - Seek medical consultation for severe conditions.  
   - Suggest diagnostic tests if evidence is incomplete.  
   - Provide home care advice for mild conditions.
