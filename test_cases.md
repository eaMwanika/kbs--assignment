# Test Cases for Medical Diagnosis Assistant

## Test Case 1
**ID:** TC01  
**Input Symptoms:** fever, cough, headache, fatigue  
**Expected Rule Triggered:** Flu rule  
**Expected Conclusion:** Patient may have Flu  
**Explanation:** All required symptoms matched (fever, cough, headache, fatigue). No missing symptoms.

---

## Test Case 2
**ID:** TC02  
**Input Symptoms:** fever, chills, headache  
**Expected Rule Triggered:** Malaria rule  
**Expected Conclusion:** Not enough evidence for Malaria  
**Explanation:** Matched symptoms: fever, chills, headache. Missing symptom: fatigue. System should explain why conclusion was not reached.

---

## Test Case 3
**ID:** TC03  
**Input Symptoms:** nausea, vomiting, diarrhea  
**Expected Rule Triggered:** Food Poisoning rule  
**Expected Conclusion:** Patient may have Food Poisoning  
**Explanation:** All required symptoms matched. Recommendation: Seek hydration and medical consultation.

---

## Test Case 4
**ID:** TC04  
**Input Symptoms:** cough, sore throat, headache  
**Expected Rule Triggered:** Common Cold rule  
**Expected Conclusion:** Patient may have Common Cold  
**Explanation:** All required symptoms matched. Recommendation: Home care advice (rest, fluids).
