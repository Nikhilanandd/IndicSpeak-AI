# AI-Powered Assistive Learning System for Indian Regional Languages

An interactive, multilingual learning platform that helps users improve **pronunciation** and **grammar** in Indian regional languages such as **Telugu, Hindi, and Tamil**.

The system combines **Automatic Speech Recognition (ASR)** and **Natural Language Processing (NLP)** to analyze spoken input, detect errors, and provide **real-time corrective feedback**.

---

## Project Overview and Goals

This project is designed as an AI tutor for language learners. It listens to user speech, transcribes it, evaluates pronunciation quality, checks grammar, and suggests corrections in a learner-friendly format.

### Goals
- Improve spoken fluency in regional Indian languages
- Detect and explain pronunciation mistakes at word/phoneme level
- Identify grammar errors and suggest corrected sentence forms
- Provide instant and actionable feedback
- Build a scalable and extensible multilingual educational tool

---

## Key Features

- **Multilingual support**: Telugu, Hindi, Tamil (extensible to more languages)
- **Speech-to-text pipeline** using transformer-based ASR
- **Pronunciation error detection** with confidence/alignment signals
- **Grammar correction and explanation** using NLP models
- **Real-time feedback loop** (score + correction + suggestion)
- **User progress tracking** (optional module for future versions)

---

## ASR + Pronunciation + Grammar Pipeline Details

### 1. Audio Input and Preprocessing
- Capture user speech from microphone or uploaded audio.
- Normalize audio and remove noise where possible.
- Segment speech into processable chunks for low-latency inference.

### 2. ASR Module (Speech to Text)
- Use transformer-based ASR models to transcribe spoken language.
- Generate transcript with token/word confidence scores.
- Support Telugu, Hindi, and Tamil through multilingual or language-specific checkpoints.

### 3. Pronunciation Assessment Module
- Compare spoken output against expected text or reference pronunciation.
- Detect pronunciation issues such as substitution, omission, and stress errors.
- Use alignment and confidence signals to localize problematic words/phonemes.

### 4. Grammar Analysis Module
- Process ASR transcript through grammar-checking NLP models.
- Identify grammatical issues such as tense mismatch, agreement errors, and word-order mistakes.
- Produce corrected sentence candidates with error labels.

### 5. Feedback Generation Module
- Combine pronunciation and grammar results into a unified response.
- Provide clear corrective feedback with examples and improvement tips.
- Return a learner-friendly score and priority areas for practice.

### 6. Real-Time Interaction Layer
- Display transcript, highlights, and corrections in near real time.
- Allow users to retry the same phrase and track improvement across attempts.
