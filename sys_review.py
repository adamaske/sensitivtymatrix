"""
Systematic Literature Review Protocol
=====================================

Title: Statistical Power and Sample Size Practices in Functional Near-Infrared 
       Spectroscopy (fNIRS) Auditory Research: A Systematic Review and Meta-Analysis

This document provides a complete protocol for conducting a rigorous systematic
review following PRISMA 2020 guidelines.

Protocol Registration: Should be registered on PROSPERO before beginning
                       (https://www.crd.york.ac.uk/prospero/)

Author: [Your Name]
Date: [Date]
Version: 1.0
"""

# =============================================================================
# SECTION 1: RESEARCH QUESTIONS AND OBJECTIVES
# =============================================================================

RESEARCH_QUESTIONS = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                         PRIMARY RESEARCH QUESTIONS                            ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  RQ1: What sample sizes are typically used in fNIRS auditory research,        ║
║       and how do they vary by study design (within-subject vs between-group)? ║
║                                                                               ║
║  RQ2: What effect sizes are reported in fNIRS auditory studies, and how       ║
║       do they vary by stimulus type, population, and brain region?            ║
║                                                                               ║
║  RQ3: What proportion of fNIRS auditory studies report a priori power         ║
║       analyses, and what parameters do they use?                              ║
║                                                                               ║
║  RQ4: What is the estimated statistical power of published fNIRS auditory     ║
║       studies based on reported sample sizes and effect sizes?                ║
║                                                                               ║
║  RQ5: How do methodological factors (e.g., number of channels, correction     ║
║       methods, analysis approach) influence required sample sizes?            ║
║                                                                               ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                        SECONDARY RESEARCH QUESTIONS                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  RQ6: Are there differences in effect sizes between clinical (CI, hearing     ║
║       impaired) and healthy populations?                                      ║
║                                                                               ║
║  RQ7: Has statistical practice in fNIRS auditory research improved over       ║
║       time (temporal trends)?                                                 ║
║                                                                               ║
║  RQ8: What is the replication rate of key findings across studies?            ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# =============================================================================
# SECTION 2: ELIGIBILITY CRITERIA (PICOS FRAMEWORK)
# =============================================================================

ELIGIBILITY_CRITERIA = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    ELIGIBILITY CRITERIA (PICOS FRAMEWORK)                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  POPULATION                                                                   ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  Include:                                                                     ║
║    • Healthy adults (18+ years)                                               ║
║    • Healthy children and infants                                             ║
║    • Clinical populations with hearing-related conditions:                    ║
║      - Cochlear implant users                                                 ║
║      - Hearing aid users                                                      ║
║      - Hearing impaired individuals                                           ║
║      - Tinnitus patients                                                      ║
║      - Auditory processing disorder                                           ║
║                                                                               ║
║  Exclude:                                                                     ║
║    • Animal studies                                                           ║
║    • Cadaver/phantom studies                                                  ║
║    • Studies with <5 participants                                             ║
║    • Case reports/case series                                                 ║
║                                                                               ║
║  INTERVENTION/EXPOSURE                                                        ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  Include:                                                                     ║
║    • Auditory stimuli (speech, tones, noise, music, environmental sounds)     ║
║    • Audiovisual stimuli with auditory component                              ║
║    • Passive listening paradigms                                              ║
║    • Active listening tasks (detection, discrimination, comprehension)        ║
║                                                                               ║
║  Exclude:                                                                     ║
║    • Purely visual or motor tasks                                             ║
║    • Resting-state only (no auditory stimulation)                             ║
║    • Studies where auditory stimuli are incidental                            ║
║                                                                               ║
║  COMPARISON                                                                   ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  Include:                                                                     ║
║    • Within-subject: Different auditory conditions                            ║
║    • Between-group: Clinical vs control, different populations                ║
║    • Correlational: Brain-behavior relationships                              ║
║                                                                               ║
║  OUTCOMES                                                                     ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  Primary outcomes (must report at least one):                                 ║
║    • Hemodynamic response (HbO, HbR, HbT) to auditory stimuli                 ║
║    • Statistical comparison between conditions/groups                         ║
║                                                                               ║
║  Secondary outcomes (for extraction):                                         ║
║    • Effect sizes (Cohen's d, η², r, β)                                       ║
║    • Sample sizes and power analyses                                          ║
║    • Behavioral correlates                                                    ║
║                                                                               ║
║  STUDY DESIGN                                                                 ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  Include:                                                                     ║
║    • Randomized controlled trials                                             ║
║    • Non-randomized experimental studies                                      ║
║    • Cross-sectional studies                                                  ║
║    • Longitudinal/cohort studies                                              ║
║    • Case-control studies                                                     ║
║                                                                               ║
║  Exclude:                                                                     ║
║    • Reviews, meta-analyses, editorials, commentaries                         ║
║    • Conference abstracts only (no full-text)                                 ║
║    • Technical/methodological papers without human data                       ║
║    • Studies not in English (or specify languages)                            ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# =============================================================================
# SECTION 3: SEARCH STRATEGY
# =============================================================================

SEARCH_STRATEGY = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                            SEARCH STRATEGY                                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  DATABASES TO SEARCH                                                          ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  1. PubMed/MEDLINE                                                            ║
║  2. Web of Science Core Collection                                            ║
║  3. Scopus                                                                    ║
║  4. PsycINFO                                                                  ║
║  5. IEEE Xplore (for technical/engineering aspects)                           ║
║  6. Cochrane Library (for clinical studies)                                   ║
║                                                                               ║
║  SUPPLEMENTARY SEARCHES                                                       ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • Google Scholar (first 200 results)                                         ║
║  • Reference lists of included studies                                        ║
║  • Reference lists of relevant reviews                                        ║
║  • Citation tracking of key papers                                            ║
║  • Contact authors for unpublished data (optional)                            ║
║                                                                               ║
║  GREY LITERATURE                                                              ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • ProQuest Dissertations & Theses                                            ║
║  • OpenGrey                                                                   ║
║  • Conference proceedings (fNIRS Society meetings)                            ║
║  • Preprint servers (bioRxiv, medRxiv, PsyArXiv)                              ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

══════════════════════════════════════════════════════════════════════════════
                         SEARCH TERMS AND BOOLEAN LOGIC
══════════════════════════════════════════════════════════════════════════════

CONCEPT 1: fNIRS Technology
────────────────────────────────────────────────────────────────────────────────
("functional near-infrared spectroscopy" OR "fNIRS" OR "fnirs" OR 
 "near-infrared spectroscopy" OR "NIRS" OR "optical imaging" OR 
 "optical topography" OR "diffuse optical imaging" OR "DOI" OR
 "near infrared" OR "NIR spectroscopy" OR "functional optical imaging")

CONCEPT 2: Auditory Domain
────────────────────────────────────────────────────────────────────────────────
("auditory" OR "hearing" OR "acoustic" OR "speech" OR "language" OR 
 "listening" OR "sound" OR "audio" OR "cochlear" OR "temporal cortex" OR
 "superior temporal" OR "auditory cortex" OR "Heschl" OR "planum temporale" OR
 "voice" OR "music" OR "tone" OR "phonetic" OR "phonological" OR
 "speech perception" OR "speech comprehension" OR "auditory processing")

CONCEPT 3: Brain Activation/Response
────────────────────────────────────────────────────────────────────────────────
("brain" OR "cortex" OR "cortical" OR "neural" OR "cerebral" OR 
 "hemodynamic" OR "activation" OR "response" OR "activity" OR
 "oxygenation" OR "oxyhemoglobin" OR "deoxyhemoglobin" OR "HbO" OR "HbR")

COMBINED SEARCH STRING (PubMed syntax):
────────────────────────────────────────────────────────────────────────────────
((("functional near-infrared spectroscopy"[Title/Abstract] OR 
   "fNIRS"[Title/Abstract] OR "near-infrared spectroscopy"[Title/Abstract] OR
   "NIRS"[Title/Abstract] OR "optical imaging"[Title/Abstract] OR
   "optical topography"[Title/Abstract]))
AND
 (("auditory"[Title/Abstract] OR "hearing"[Title/Abstract] OR 
   "acoustic"[Title/Abstract] OR "speech"[Title/Abstract] OR 
   "listening"[Title/Abstract] OR "sound"[Title/Abstract] OR
   "cochlear"[Title/Abstract] OR "temporal cortex"[Title/Abstract] OR
   "language"[Title/Abstract] OR "voice"[Title/Abstract] OR
   "music"[Title/Abstract] OR "tone"[Title/Abstract]))
AND
 (("brain"[Title/Abstract] OR "cortex"[Title/Abstract] OR 
   "cortical"[Title/Abstract] OR "neural"[Title/Abstract] OR
   "hemodynamic"[Title/Abstract] OR "activation"[Title/Abstract])))

FILTERS:
────────────────────────────────────────────────────────────────────────────────
• Publication date: Database inception to [current date]
• Language: English (or all languages with translation resources)
• Species: Humans
• Article type: Exclude reviews, meta-analyses (search separately for reference)
"""

# =============================================================================
# SECTION 4: STUDY SELECTION PROCESS
# =============================================================================

SELECTION_PROCESS = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                         STUDY SELECTION PROCESS                               ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  STEP 1: DEDUPLICATION                                                        ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • Import all records to reference manager (EndNote, Zotero, or Rayyan)       ║
║  • Remove duplicates automatically                                            ║
║  • Manual check for remaining duplicates                                      ║
║  • Document number removed at each stage                                      ║
║                                                                               ║
║  STEP 2: TITLE/ABSTRACT SCREENING                                             ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • Two independent reviewers screen all titles/abstracts                      ║
║  • Use Rayyan or Covidence for blinded screening                              ║
║  • Apply inclusion/exclusion criteria                                         ║
║  • Record reasons for exclusion                                               ║
║  • Resolve disagreements by discussion or third reviewer                      ║
║  • Calculate inter-rater reliability (Cohen's kappa)                          ║
║    - Target: κ > 0.80 (substantial agreement)                                 ║
║                                                                               ║
║  STEP 3: FULL-TEXT SCREENING                                                  ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • Obtain full texts of potentially eligible studies                          ║
║  • Two independent reviewers assess full texts                                ║
║  • Apply detailed eligibility criteria                                        ║
║  • Document reasons for exclusion (categorized)                               ║
║  • Resolve disagreements by consensus or third reviewer                       ║
║  • Contact authors for missing information if needed                          ║
║                                                                               ║
║  STEP 4: FINAL INCLUSION                                                      ║
║  ──────────────────────────────────────────────────────────────────────────── ║
║  • Final list of included studies                                             ║
║  • Complete PRISMA flow diagram                                               ║
║  • Characteristics table of included studies                                  ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

══════════════════════════════════════════════════════════════════════════════
                              PRISMA FLOW DIAGRAM
══════════════════════════════════════════════════════════════════════════════

                    ┌─────────────────────────────────────┐
                    │   Records identified through        │
                    │   database searching                │
                    │   (n = ___)                         │
                    └─────────────────┬───────────────────┘
                                      │
                    ┌─────────────────┴───────────────────┐
                    │   Additional records from           │
                    │   other sources (n = ___)           │
                    └─────────────────┬───────────────────┘
                                      │
                                      ▼
                    ┌─────────────────────────────────────┐
                    │   Records after duplicates          │
                    │   removed (n = ___)                 │
                    └─────────────────┬───────────────────┘
                                      │
                                      ▼
          ┌─────────────────────────────────────────────────────────┐
          │                                                         │
          ▼                                                         ▼
┌─────────────────────┐                           ┌─────────────────────┐
│  Records screened   │                           │  Records excluded   │
│  (n = ___)          │────────────────────────── │  (n = ___)          │
└─────────┬───────────┘                           └─────────────────────┘
          │
          ▼
┌─────────────────────┐                           ┌─────────────────────┐
│  Full-text articles │                           │  Full-text excluded │
│  assessed (n = ___) │────────────────────────── │  with reasons       │
└─────────┬───────────┘                           │  (n = ___)          │
          │                                       │                     │
          │                                       │  • Not fNIRS: ___   │
          │                                       │  • Not auditory: ___│
          │                                       │  • No human data:___│
          │                                       │  • Review/abstract: │
          │                                       │  • Other: ___       │
          ▼                                       └─────────────────────┘
┌─────────────────────┐
│  Studies included   │
│  in qualitative     │
│  synthesis (n = ___)│
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Studies included   │
│  in quantitative    │
│  synthesis          │
│  (meta-analysis)    │
│  (n = ___)          │
└─────────────────────┘
"""

# =============================================================================
# SECTION 5: DATA EXTRACTION
# =============================================================================

DATA_EXTRACTION_FORM = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                          DATA EXTRACTION FORM                                 ║
╠══════════════════════════════════════════════════════════════════════════════╣

══════════════════════════════════════════════════════════════════════════════
A. STUDY IDENTIFICATION
══════════════════════════════════════════════════════════════════════════════
A1.  Reviewer ID:                    ____________________
A2.  Extraction date:                ____________________
A3.  Study ID:                       ____________________
A4.  First author:                   ____________________
A5.  Publication year:               ____________________
A6.  Journal:                        ____________________
A7.  Country:                        ____________________
A8.  Funding source:                 ____________________
A9.  Conflict of interest declared:  □ Yes  □ No  □ Not stated

══════════════════════════════════════════════════════════════════════════════
B. STUDY DESIGN
══════════════════════════════════════════════════════════════════════════════
B1.  Study design:
     □ Within-subject (repeated measures)
     □ Between-group (independent samples)
     □ Mixed design
     □ Correlational
     □ Longitudinal
     □ Other: ____________________

B2.  Experimental paradigm:
     □ Block design
     □ Event-related design
     □ Mixed design
     □ Resting state + task
     □ Other: ____________________

B3.  Blinding:
     □ Single-blind  □ Double-blind  □ Not blinded  □ Not applicable

══════════════════════════════════════════════════════════════════════════════
C. PARTICIPANTS
══════════════════════════════════════════════════════════════════════════════
C1.  Total sample size (analyzed):   ____________________
C2.  Sample size enrolled:           ____________________
C3.  Dropout/exclusion rate:         ____________________%

C4.  Population type:
     □ Healthy adults
     □ Healthy children
     □ Healthy infants
     □ Cochlear implant users
     □ Hearing aid users
     □ Hearing impaired (no device)
     □ Tinnitus patients
     □ Other clinical: ____________________

C5.  Group sizes (if between-group):
     Group 1: n = ____  Description: ____________________
     Group 2: n = ____  Description: ____________________
     Group 3: n = ____  Description: ____________________

C6.  Age: Mean = ____ SD = ____ Range: ____-____

C7.  Sex distribution: ____% female

C8.  Handedness reported:  □ Yes  □ No
     If yes: ___% right-handed

C9.  Inclusion criteria clearly stated:  □ Yes  □ No
C10. Exclusion criteria clearly stated:  □ Yes  □ No

══════════════════════════════════════════════════════════════════════════════
D. AUDITORY STIMULI
══════════════════════════════════════════════════════════════════════════════
D1.  Stimulus type(s) (check all that apply):
     □ Speech (words)          □ Speech (sentences)
     □ Speech (connected)      □ Vocoded/degraded speech
     □ Pure tones              □ Complex tones
     □ Noise (white/pink)      □ Speech-shaped noise
     □ Music                   □ Environmental sounds
     □ Emotional vocalizations □ Other: ____________________

D2.  Stimulus duration:         ____ seconds
D3.  Inter-stimulus interval:   ____ seconds
D4.  Number of trials per condition: ____
D5.  Total number of conditions: ____

D6.  Stimulus presentation:
     □ Monaural left  □ Monaural right  □ Binaural  □ Free-field

D7.  Stimulus level:            ____ dB (SPL/HL/SL)
D8.  Task demands:
     □ Passive listening
     □ Active detection
     □ Active discrimination
     □ Comprehension/response
     □ Other: ____________________

══════════════════════════════════════════════════════════════════════════════
E. fNIRS METHODOLOGY
══════════════════════════════════════════════════════════════════════════════
E1.  fNIRS device manufacturer:  ____________________
E2.  Device model:               ____________________
E3.  Number of sources:          ____
E4.  Number of detectors:        ____
E5.  Number of channels:         ____
E6.  Source-detector distance:   ____ cm
E7.  Wavelengths:                ____ nm, ____ nm
E8.  Sampling rate:              ____ Hz

E9.  Short-channel separation:   □ Yes  □ No
     If yes, distance:           ____ cm

E10. Brain regions covered (check all):
     □ Superior temporal gyrus (STG)
     □ Middle temporal gyrus (MTG)
     □ Inferior frontal gyrus (IFG)
     □ Prefrontal cortex (PFC)
     □ Occipital cortex
     □ Motor cortex
     □ Other: ____________________

E11. Optode localization method:
     □ 10-20 system
     □ 10-10 system
     □ 3D digitization
     □ MRI coregistration
     □ Photogrammetry
     □ Not specified

══════════════════════════════════════════════════════════════════════════════
F. DATA ANALYSIS
══════════════════════════════════════════════════════════════════════════════
F1.  Preprocessing software:     ____________________
F2.  Analysis software:          ____________________

F3.  Motion artifact correction:
     □ Visual inspection         □ Spline interpolation
     □ Wavelet filtering         □ PCA/ICA
     □ TDDR                      □ Other: ____________________
     □ Not specified

F4.  Systemic artifact correction:
     □ Short-channel regression
     □ PCA of short channels
     □ Global signal regression
     □ Band-pass filtering only
     □ None/not specified

F5.  Chromophore reported:
     □ HbO only  □ HbR only  □ HbO and HbR  □ HbT  □ Other

F6.  Analysis approach:
     □ Block averaging
     □ GLM (General Linear Model)
     □ Both averaging and GLM
     □ Machine learning
     □ Connectivity analysis
     □ Other: ____________________

F7.  Statistical test for main analysis:
     □ Paired t-test
     □ Independent t-test
     □ One-way ANOVA
     □ Repeated measures ANOVA
     □ Mixed ANOVA
     □ Correlation
     □ Regression
     □ Non-parametric test: ____________________
     □ Other: ____________________

F8.  Multiple comparisons correction:
     □ Bonferroni
     □ FDR (Benjamini-Hochberg)
     □ Cluster-based
     □ Permutation testing
     □ None
     □ Not applicable (single ROI)
     □ Other: ____________________

F9.  Region of interest approach:
     □ A priori ROI (hypothesis-driven)
     □ Data-driven (whole-brain)
     □ Both
     □ Single channel

══════════════════════════════════════════════════════════════════════════════
G. STATISTICAL POWER AND SAMPLE SIZE
══════════════════════════════════════════════════════════════════════════════
G1.  A priori power analysis reported:  □ Yes  □ No

     If YES:
     G1a. Target power:          ____%
     G1b. Alpha level:           ____
     G1c. Expected effect size:  ____ (type: □ d  □ η²  □ r  □ other)
     G1d. Effect size source:    □ Pilot data  □ Previous study  □ Convention
     G1e. Calculated n needed:   ____
     G1f. Software used:         ____________________

G2.  Post-hoc power analysis reported:  □ Yes  □ No
     If YES, achieved power:     ____%

G3.  Sample size justification provided:  □ Yes  □ No
     If YES but not power analysis, reason: ____________________

══════════════════════════════════════════════════════════════════════════════
H. RESULTS AND EFFECT SIZES
══════════════════════════════════════════════════════════════════════════════
For EACH main comparison/analysis, extract:

COMPARISON 1: ____________________
H1.  Test statistic:             ____ = ____
H2.  Degrees of freedom:         ____
H3.  P-value:                    ____
H4.  Effect size reported:       □ Yes  □ No
     If YES:
     H4a. Effect size type:      □ Cohen's d  □ η²  □ ηp²  □ r  □ β  □ Other
     H4b. Effect size value:     ____
     H4c. 95% CI:                [____, ____]
H5.  Direction of effect:        ____________________
H6.  Significant at α = 0.05:    □ Yes  □ No

[Repeat for additional comparisons]

══════════════════════════════════════════════════════════════════════════════
I. QUALITY ASSESSMENT NOTES
══════════════════════════════════════════════════════════════════════════════
I1.  Data/code availability:     □ Yes  □ No  □ On request
I2.  Preregistration:            □ Yes  □ No
I3.  Replication attempt:        □ Yes  □ No
I4.  Limitations discussed:      □ Yes  □ No
I5.  Reviewer notes:
     ________________________________________________________________
     ________________________________________________________________

╚══════════════════════════════════════════════════════════════════════════════╝
"""

# =============================================================================
# SECTION 6: QUALITY ASSESSMENT
# =============================================================================

QUALITY_ASSESSMENT = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                         QUALITY ASSESSMENT TOOL                               ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║  Adapted from: Newcastle-Ottawa Scale, Cochrane Risk of Bias, and             ║
║                fNIRS-specific methodological considerations                   ║
║                                                                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

══════════════════════════════════════════════════════════════════════════════
DOMAIN 1: SELECTION AND SAMPLING (Max: 4 stars)
══════════════════════════════════════════════════════════════════════════════
1.1 Sample size justification
    ★ A priori power analysis with clear parameters
    ☆ Post-hoc power analysis or reference to similar studies
    ○ No justification provided

1.2 Participant selection
    ★ Clear inclusion/exclusion criteria, representative sampling
    ☆ Partial criteria reported
    ○ Criteria not reported or convenience sampling only

1.3 Control group (if applicable)
    ★ Matched controls with clear matching criteria
    ☆ Unmatched controls
    ○ No control group when needed

1.4 Dropout and missing data
    ★ <10% dropout, reasons reported, intention-to-treat
    ☆ 10-20% dropout, some information provided
    ○ >20% dropout or not reported

══════════════════════════════════════════════════════════════════════════════
DOMAIN 2: fNIRS METHODOLOGY (Max: 5 stars)
══════════════════════════════════════════════════════════════════════════════
2.1 Device and setup reporting
    ★ Full device specs, wavelengths, sampling rate, S-D distance
    ☆ Partial reporting
    ○ Minimal or no technical details

2.2 Optode placement
    ★ Standardized placement with verification (digitization, photo)
    ☆ Standardized placement, no verification
    ○ Non-standardized or not reported

2.3 Motion artifact handling
    ★ Explicit method reported (e.g., wavelet, spline, TDDR)
    ☆ Visual inspection only
    ○ Not addressed

2.4 Systemic artifact correction
    ★ Short-channel regression or equivalent
    ☆ Band-pass filtering only
    ○ No systemic correction

2.5 Signal quality assessment
    ★ Signal quality metrics reported, channels excluded by criteria
    ☆ Some quality assessment mentioned
    ○ No quality assessment reported

══════════════════════════════════════════════════════════════════════════════
DOMAIN 3: EXPERIMENTAL DESIGN (Max: 4 stars)
══════════════════════════════════════════════════════════════════════════════
3.1 Stimulus presentation
    ★ Appropriate timing (ISI >10s), sufficient trials (>15/condition)
    ☆ Partially appropriate parameters
    ○ Inappropriate or not reported

3.2 Condition counterbalancing
    ★ Randomized/counterbalanced across participants
    ☆ Fixed order with justification
    ○ Fixed order without justification or not reported

3.3 Control conditions
    ★ Appropriate baseline/control conditions included
    ☆ Suboptimal control conditions
    ○ No control conditions

3.4 Blinding (where applicable)
    ★ Appropriate blinding for design
    ☆ Partial blinding
    ○ No blinding when needed

══════════════════════════════════════════════════════════════════════════════
DOMAIN 4: STATISTICAL ANALYSIS (Max: 5 stars)
══════════════════════════════════════════════════════════════════════════════
4.1 Appropriate statistical tests
    ★ Tests match design, assumptions checked/met
    ☆ Appropriate tests, assumptions not verified
    ○ Inappropriate tests

4.2 Multiple comparisons correction
    ★ Appropriate correction applied (FDR, Bonferroni, cluster)
    ☆ Correction mentioned but details unclear
    ○ No correction when needed

4.3 Effect size reporting
    ★ Effect sizes with confidence intervals
    ☆ Effect sizes without CI
    ○ No effect sizes reported

4.4 Both chromophores analyzed
    ★ HbO and HbR reported
    ☆ HbO only with justification
    ○ HbO only without justification

4.5 Reproducibility
    ★ Data/code available, analysis reproducible
    ☆ Detailed methods, no data sharing
    ○ Insufficient detail for replication

══════════════════════════════════════════════════════════════════════════════
OVERALL QUALITY RATING
══════════════════════════════════════════════════════════════════════════════
Total stars: ____ / 18

Rating:
  ★★★★ High quality (15-18 stars)
  ★★★  Good quality (11-14 stars)
  ★★   Fair quality (7-10 stars)
  ★    Low quality (0-6 stars)
"""

# =============================================================================
# SECTION 7: DATA SYNTHESIS AND META-ANALYSIS
# =============================================================================

META_ANALYSIS_PLAN = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    DATA SYNTHESIS AND META-ANALYSIS PLAN                      ║
╠══════════════════════════════════════════════════════════════════════════════╣

══════════════════════════════════════════════════════════════════════════════
A. DESCRIPTIVE SYNTHESIS
══════════════════════════════════════════════════════════════════════════════
1. Narrative summary of study characteristics
2. Summary tables by:
   • Study design (within-subject vs between-group)
   • Population (healthy vs clinical)
   • Stimulus type (speech vs non-speech)
   • Brain region (STG, PFC, etc.)
   
3. Visualization:
   • Forest plots of sample sizes by study type
   • Temporal trends in sample sizes
   • Geographic distribution

══════════════════════════════════════════════════════════════════════════════
B. QUANTITATIVE SYNTHESIS (META-ANALYSIS)
══════════════════════════════════════════════════════════════════════════════

B1. EFFECT SIZE CALCULATION
────────────────────────────────────────────────────────────────────────────────
• Convert all effects to standardized mean difference (Cohen's d)
• For within-subject: d = M_diff / SD_diff
• For between-group: d = (M1 - M2) / SD_pooled
• Calculate from reported statistics (t, F, r) if d not provided
• Use Hedges' g correction for small samples

B2. META-ANALYTIC MODEL
────────────────────────────────────────────────────────────────────────────────
• Random-effects model (anticipated heterogeneity)
• Restricted Maximum Likelihood (REML) estimation
• Software: R (metafor package) or Comprehensive Meta-Analysis

B3. HETEROGENEITY ASSESSMENT
────────────────────────────────────────────────────────────────────────────────
• Q statistic (test for heterogeneity)
• I² statistic (proportion of variance due to heterogeneity)
  - 25%: Low heterogeneity
  - 50%: Moderate heterogeneity  
  - 75%: High heterogeneity
• τ² (between-study variance)
• Prediction intervals

B4. MODERATOR ANALYSES
────────────────────────────────────────────────────────────────────────────────
If sufficient studies (k ≥ 10 per level), examine:

Categorical moderators (subgroup analysis):
  • Study design: within-subject vs between-group
  • Population: healthy vs clinical
  • Age group: adults vs children vs infants
  • Stimulus type: speech vs non-speech
  • Brain region: STG vs PFC vs other
  • Short-channel correction: yes vs no

Continuous moderators (meta-regression):
  • Publication year (temporal trends)
  • Sample size
  • Number of trials
  • Number of channels
  • Quality assessment score

B5. PUBLICATION BIAS ASSESSMENT
────────────────────────────────────────────────────────────────────────────────
• Funnel plot (visual inspection)
• Egger's regression test
• Begg's rank correlation test
• Trim-and-fill method (adjusted estimate)
• P-curve analysis (evidential value)
• Selection models (if warranted)

B6. SENSITIVITY ANALYSES
────────────────────────────────────────────────────────────────────────────────
• Leave-one-out analysis
• Exclude low-quality studies
• Exclude outliers (>3 SD from mean effect)
• Compare fixed vs random effects
• Influence diagnostics (Cook's distance)

══════════════════════════════════════════════════════════════════════════════
C. POWER ANALYSIS OF THE LITERATURE
══════════════════════════════════════════════════════════════════════════════
For each study, calculate post-hoc statistical power based on:
  • Reported sample size
  • Observed or estimated effect size
  • Alpha level used
  • Study design

Then analyze:
  • Distribution of statistical power across studies
  • Median power by study type
  • Proportion of adequately powered studies (>80%)
  • Relationship between power and year of publication

══════════════════════════════════════════════════════════════════════════════
D. SAMPLE SIZE RECOMMENDATIONS
══════════════════════════════════════════════════════════════════════════════
Based on meta-analytic effect sizes, calculate recommended sample sizes for:
  • 80% power
  • 90% power
  • 95% power

For each common study design:
  • Within-subject: speech vs silence
  • Within-subject: speech vs noise
  • Between-group: CI vs NH
  • Correlation: brain-behavior
"""

# =============================================================================
# SECTION 8: REPORTING AND DISSEMINATION
# =============================================================================

REPORTING_PLAN = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                      REPORTING AND DISSEMINATION                              ║
╠══════════════════════════════════════════════════════════════════════════════╣

══════════════════════════════════════════════════════════════════════════════
A. PRISMA 2020 CHECKLIST COMPLIANCE
══════════════════════════════════════════════════════════════════════════════
□ Title: Identify as systematic review/meta-analysis
□ Abstract: Structured summary
□ Introduction: Rationale and objectives
□ Methods: Protocol registration, eligibility, search, selection, 
           data extraction, quality assessment, synthesis
□ Results: Study selection, characteristics, quality, synthesis
□ Discussion: Summary, limitations, conclusions
□ Funding and conflicts of interest

══════════════════════════════════════════════════════════════════════════════
B. REQUIRED SUPPLEMENTARY MATERIALS
══════════════════════════════════════════════════════════════════════════════
1. Complete search strategies for all databases
2. List of excluded studies with reasons
3. Full data extraction table
4. Quality assessment scores for all studies
5. Forest plots for all meta-analyses
6. Funnel plots and bias assessments
7. Sensitivity analysis results
8. PRISMA checklist (completed)

══════════════════════════════════════════════════════════════════════════════
C. DATA AVAILABILITY
══════════════════════════════════════════════════════════════════════════════
• Deposit extracted data in open repository (OSF, Zenodo)
• Share analysis code (R/Python scripts)
• Provide interactive visualizations if possible

══════════════════════════════════════════════════════════════════════════════
D. TARGET JOURNALS
══════════════════════════════════════════════════════════════════════════════
Primary targets:
  1. Neurophotonics (fNIRS-specific)
  2. NeuroImage
  3. Human Brain Mapping
  4. Hearing Research
  5. Ear and Hearing

Secondary targets:
  6. Journal of Neuroscience Methods
  7. Brain Topography
  8. Frontiers in Human Neuroscience

══════════════════════════════════════════════════════════════════════════════
E. DISSEMINATION BEYOND PUBLICATION
══════════════════════════════════════════════════════════════════════════════
• Conference presentation (fNIRS Society, ARO)
• Blog post / accessible summary
• Sample size calculator tool (web-based)
• Guidelines document for researchers
• Social media engagement
"""

# =============================================================================
# SECTION 9: TIMELINE AND RESOURCES
# =============================================================================

TIMELINE = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                         TIMELINE AND RESOURCES                                ║
╠══════════════════════════════════════════════════════════════════════════════╣

══════════════════════════════════════════════════════════════════════════════
ESTIMATED TIMELINE (6-9 months)
══════════════════════════════════════════════════════════════════════════════

Month 1: Preparation
─────────────────────────────────────────────────────────────────────────────
Week 1-2:  • Finalize protocol
           • Register on PROSPERO
           • Set up reference management (Rayyan/Covidence)
           • Train second reviewer
Week 3-4:  • Pilot search strategy
           • Refine search terms
           • Establish inter-rater calibration

Month 2: Search and Screening
─────────────────────────────────────────────────────────────────────────────
Week 1:    • Execute searches in all databases
           • Import and deduplicate records
Week 2-3:  • Title/abstract screening (dual review)
Week 4:    • Resolve conflicts
           • Calculate inter-rater reliability

Month 3: Full-Text Review
─────────────────────────────────────────────────────────────────────────────
Week 1:    • Obtain full texts
Week 2-3:  • Full-text screening (dual review)
Week 4:    • Finalize included studies
           • Contact authors if needed

Month 4-5: Data Extraction
─────────────────────────────────────────────────────────────────────────────
Week 1-4:  • Extract data (dual extraction for 20%)
           • Quality assessment
           • Resolve discrepancies
Week 5-8:  • Calculate effect sizes
           • Prepare data for meta-analysis

Month 6-7: Analysis and Synthesis
─────────────────────────────────────────────────────────────────────────────
Week 1-2:  • Descriptive synthesis
Week 3-4:  • Meta-analyses
Week 5-6:  • Moderator analyses
Week 7-8:  • Publication bias assessment
           • Sensitivity analyses

Month 8-9: Writing and Revision
─────────────────────────────────────────────────────────────────────────────
Week 1-4:  • Draft manuscript
Week 5-6:  • Co-author review
Week 7-8:  • Revisions and submission

══════════════════════════════════════════════════════════════════════════════
REQUIRED RESOURCES
══════════════════════════════════════════════════════════════════════════════

Personnel:
  • Lead reviewer (you)
  • Second independent reviewer
  • Statistician (for meta-analysis consultation)
  • Subject matter expert (fNIRS/auditory)

Software:
  • Reference manager: EndNote, Zotero, or Mendeley
  • Screening: Rayyan (free) or Covidence (paid)
  • Analysis: R (metafor, meta packages) or CMA
  • Visualization: R (ggplot2) or Python (matplotlib)

Access:
  • Database subscriptions (through institution)
  • Interlibrary loan for full texts
  • Author contact information

══════════════════════════════════════════════════════════════════════════════
ESTIMATED COSTS
══════════════════════════════════════════════════════════════════════════════
• Covidence subscription: ~$500/year (optional, Rayyan is free)
• Interlibrary loans: ~$50-100
• Open access publication: $2,000-4,000 (if applicable)
• Conference presentation: $500-1,500

Total (excluding OA fees): $550-1,600
"""

# =============================================================================
# MAIN: PRINT COMPLETE PROTOCOL
# =============================================================================

def print_full_protocol():
    """Print the complete systematic review protocol."""
    
    sections = [
        ("RESEARCH QUESTIONS", RESEARCH_QUESTIONS),
        ("ELIGIBILITY CRITERIA", ELIGIBILITY_CRITERIA),
        ("SEARCH STRATEGY", SEARCH_STRATEGY),
        ("STUDY SELECTION", SELECTION_PROCESS),
        ("DATA EXTRACTION FORM", DATA_EXTRACTION_FORM),
        ("QUALITY ASSESSMENT", QUALITY_ASSESSMENT),
        ("META-ANALYSIS PLAN", META_ANALYSIS_PLAN),
        ("REPORTING PLAN", REPORTING_PLAN),
        ("TIMELINE", TIMELINE),
    ]
    
    print("=" * 80)
    print("   SYSTEMATIC REVIEW PROTOCOL: fNIRS AUDITORY RESEARCH")
    print("   Statistical Power and Sample Size Practices")
    print("=" * 80)
    
    for title, content in sections:
        print(f"\n{'='*80}")
        print(f"  {title}")
        print("=" * 80)
        print(content)
    
    print("\n" + "=" * 80)
    print("                    END OF PROTOCOL")
    print("=" * 80)


if __name__ == "__main__":
    print_full_protocol()