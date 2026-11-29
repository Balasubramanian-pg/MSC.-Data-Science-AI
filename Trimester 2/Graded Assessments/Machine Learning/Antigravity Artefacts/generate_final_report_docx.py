import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_header_p(doc, text, level=1):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.bold = True
    if level == 1:
        run.font.size = Pt(15)
        run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78) # Deep Navy
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
    elif level == 2:
        run.font.size = Pt(12.5)
        run.font.color.rgb = RGBColor(0x2B, 0x5C, 0x8F)
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
    elif level == 3:
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
    return p

def add_body_p(doc, text, bold_prefix="", italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.space_before = Pt(0)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Calibri'
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    return p

def add_bullet_p(doc, bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(0)
    r_pre = p.add_run(bold_prefix)
    r_pre.font.name = 'Calibri'
    r_pre.font.size = Pt(10)
    r_pre.font.bold = True
    r_pre.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    return p

def add_callout(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F0F4F8")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    
    tcPr = cell._element.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    left = OxmlElement('w:left')
    left.set(qn('w:val'), 'single')
    left.set(qn('w:sz'), '24')
    left.set(qn('w:space'), '0')
    left.set(qn('w:color'), '1F4E78')
    tcBorders.append(left)
    for b in ['top', 'bottom', 'right']:
        node = OxmlElement(f'w:{b}')
        node.set(qn('w:val'), 'none')
        tcBorders.append(node)
    tcPr.append(tcBorders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r_t = p.add_run(title + "\n")
    r_t.font.name = 'Calibri'
    r_t.font.bold = True
    r_t.font.size = Pt(10)
    r_t.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)
    
    r_b = p.add_run(text)
    r_b.font.name = 'Calibri'
    r_b.font.size = Pt(9.5)
    r_b.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)

def add_figure(doc, img_path, caption_num, caption_title, caption_desc, width_in=5.8):
    if not os.path.exists(img_path):
        print(f"Warning: Image {img_path} not found.")
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Inches(width_in))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(8)
    
    r_num = p_cap.add_run(f"Figure {caption_num}: ")
    r_num.font.name = 'Calibri'
    r_num.font.bold = True
    r_num.font.size = Pt(8.5)
    r_num.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)
    
    r_title = p_cap.add_run(f"{caption_title}. ")
    r_title.font.name = 'Calibri'
    r_title.font.bold = True
    r_title.font.size = Pt(8.5)
    r_title.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    r_desc = p_cap.add_run(caption_desc)
    r_desc.font.name = 'Calibri'
    r_desc.font.size = Pt(8)
    r_desc.font.italic = True
    r_desc.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

def format_table(table, header_bg="1F4E78"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for r_idx, row in enumerate(table.rows):
        trPr = row._element.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if r_idx == 0:
            trPr.append(OxmlElement('w:tblHeader'))
            for cell in row.cells:
                set_cell_background(cell, header_bg)
                set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for r in p.runs:
                        r.font.name = 'Calibri'
                        r.font.bold = True
                        r.font.size = Pt(8.5)
                        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        else:
            bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for cell in row.cells:
                set_cell_background(cell, bg)
                set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.name = 'Calibri'
                        r.font.size = Pt(8)
                        r.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

print("Setup completed. Building document...")

doc = Document()

# Page Margins: Standard 1 inch
for sec in doc.sections:
    sec.top_margin = Inches(1.0)
    sec.bottom_margin = Inches(1.0)
    sec.left_margin = Inches(1.0)
    sec.right_margin = Inches(1.0)

# Title Block
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(0)
p_title.paragraph_format.space_after = Pt(2)
r_title = p_title.add_run("Supervised Classification Workflow for Outpatient Medical Appointment No-Shows")
r_title.font.name = 'Calibri'
r_title.font.size = Pt(20)
r_title.font.bold = True
r_title.font.color.rgb = RGBColor(0x1F, 0x4E, 0x78)

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_before = Pt(0)
p_sub.paragraph_format.space_after = Pt(14)
r_sub = p_sub.add_run("An End-to-End Methodological Evaluation of Logistic Regression, Decision Trees, Rule Induction, and kNN Under Asymmetric Clinical Costs")
r_sub.font.name = 'Calibri'
r_sub.font.size = Pt(11)
r_sub.font.italic = True
r_sub.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

# Meta Block
p_meta = doc.add_paragraph()
p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_meta.paragraph_format.space_after = Pt(14)
r_meta = p_meta.add_run("MSc in Data Science & Artificial Intelligence | Machine Learning Classification Assignment\nDataset: Joni Hoppen (SUS Espírito Santo, Brazil) | Evaluation Set: Untouched Held-Out Test Set (n = 22,105)")
r_meta.font.name = 'Calibri'
r_meta.font.size = Pt(9)
r_meta.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

# =============================================================================
# EXECUTIVE RECAP & HEADLINE FINDINGS
# =============================================================================
add_header_p(doc, "Executive Recap & Headline Findings", level=1)

add_body_p(doc, 
    "Outpatient appointment non-attendance ('no-show') is a major systemic vulnerability in public healthcare delivery. "
    "When a scheduled consultation slot lapses unused, specialized clinical personnel remain idle, hospital queues lengthen, "
    "and timely preventative care is delayed. This report presents an end-to-end, leakage-safe supervised binary classification "
    "investigation evaluating 110,521 validated outpatient appointments across four algorithm families—Logistic Regression, "
    "Decision Trees, Rule-Based Classifiers, and k-Nearest Neighbours (kNN)—on the municipal healthcare dataset of Vitória, Brazil."
)

add_callout(doc, "Summary of Headline Findings Across Four Classifiers",
    "• Class Imbalance Requires Cost-Sensitive Metrics: The target exhibits a ~4:1 class imbalance (79.81% attended vs. 20.19% no-show). High overall accuracy is trivial to manufacture (an uncalibrated kNN achieves 78.29% accuracy merely by predicting attendance, but misses 90.05% of no-shows). Evaluation must prioritize Macro-F1, Precision-Recall AUC (PR-AUC), and minority class recall.\n"
    "• Confounding Resolved (Simpson's Paradox): Unadjusted analysis shows SMS recipients miss appointments more often (27.57% vs 16.70%). Multivariate modeling reveals this is driven by booking lead time confounding: automated SMS is exclusively dispatched for appointments booked >= 3 days in advance (lead time >= 3 days baseline no-show rate is 31.8%, reduced to 28.5% with SMS).\n"
    "• Dominance of Booking Lead Time: Same-day acute bookings (34.89% of clinic volume) exhibit a 4.65% no-show rate. In Decision Trees, same-day scheduling captures 75.81% of total Gini impurity reduction.\n"
    "• Operational Recommendation: Regularized Logistic Regression with a validation-tuned probability threshold (C = 10.0, Thr = 0.54) achieves the highest clinical utility (Test ROC-AUC = 0.7218, PR-AUC = 0.3447, Recall = 75.62%, Specificity = 57.99%), reducing false alarms by 1,205 relative to default thresholding while capturing 3 out of every 4 no-shows."
)

# =============================================================================
# SECTION A — DATA UNDERSTANDING AND PREPROCESSING
# =============================================================================
add_header_p(doc, "Section A — Data Understanding and Preprocessing (Tasks A1–A8)", level=1)

add_header_p(doc, "A1. Dataset Overview & Schema Architecture", level=2)
add_body_p(doc, 
    "The raw dataset (KaggleV2-May-2016.csv, curated by Joni Hoppen from public healthcare clinics in Vitória, Espírito Santo, Brazil) "
    "contains 110,527 records and 14 raw columns. The target variable No-show is coded counter-intuitively: 'No' indicates the patient attended "
    "(88,208 records, 79.81%, mapped to Negative Class 0), whereas 'Yes' indicates non-attendance (22,319 records, 20.19%, mapped to Positive Class 1). "
    "The dataset spans a 6-week outpatient consultation period between April 29 and June 8, 2016."
)

# Insert Figure 1
add_figure(doc, "extracted_figures/fig_01_cell3_5.png", 1, 
    "Exploratory Data Analysis of Target Distribution, Patient Age, and Booking Lead Time",
    "Plot A1.1 establishes the ~4:1 class imbalance (20.19% positive). Plot A1.2 shows a U-shaped attendance pattern across age deciles, where adolescents and young adults exhibit peak no-show rates (~25%) compared to infants and chronic geriatric cohorts (~15%). Plot A1.3 demonstrates the lead-time confounding of SMS reminders: same-day bookings never receive SMS, whereas for long lead times SMS slightly mitigates no-shows."
)

add_header_p(doc, "A2 & A3. Programmatic Data Quality Audit & Treatment Justifications", level=2)
add_body_p(doc, 
    "A systematic algorithmic audit across all 110,527 records identified four distinct data quality anomalies, which were treated "
    "using conservative, evidence-based rules to minimize information distortion:"
)

add_bullet_p(doc, "Negative Age Corruption (1 record, 0.0009%): ", 
    "AppointmentID 5775010 contained Age = -1. Imputing with central tendencies would fabricate demographic data for a single record. "
    "It was purged with zero loss of statistical power."
)
add_bullet_p(doc, "Negative Lead Time Logs (5 records, 0.0045%): ", 
    "In 5 records, AppointmentDay strictly preceded ScheduledDay (lead times of -1 to -6 days). All 5 records had No-show = 'Yes'. "
    "These represent retrospective clerical logging errors where consultations were logged after the event. Purged to prevent distortion of distance and linear metrics."
)
add_bullet_p(doc, "Extreme Elderly Outliers (7 records > 100 years, up to 115): ", 
    "Rather than deleting valid geriatric patients, ages above 100 years were winsorized (capped) at 100 years within the preprocessing pipeline. "
    "This preserves healthcare representation while bounding leverage on StandardScaler and kNN Euclidean distance."
)
add_bullet_p(doc, "Right-Skewed Lead Time Outliers (5,803 records > 37.5 days, up to 179 days): ", 
    "Waiting 40–180 days is an authentic operational characteristic of public specialist healthcare (SUS), not measurement noise. "
    "Dropping these records would discard the highest-risk population (~33% no-show rate). Lead time was retained, log-transformed (log1p), and standardized."
)
add_bullet_p(doc, "Multi-Valued Handicap Coding ({0, 1, 2, 3, 4}): ", 
    "Documented as binary, 199 records take values 2, 3, or 4 denoting the count of co-occurring physical/sensory disabilities. "
    "These records were preserved as an ordinal count in a derived comorbidity index and binarized (has_handicap >= 1) for linear modeling."
)

add_header_p(doc, "A4. Statistical Attribute Taxonomy", level=2)
add_body_p(doc, 
    "Each attribute was classified according to its measurement scale and operational role. Four non-obvious classifications warrant highlighting:"
)
add_bullet_p(doc, "PatientId (Nominal Identifier, float64): ", 
    "Stored as a 64-bit float due to NaN-handling behavior in older pandas versions, PatientId is an arbitrary tax/health ID. Arithmetic operations are meaningless; excluded to prevent memorization of repeat patients."
)
add_bullet_p(doc, "AppointmentDay (Discrete Calendar Date, object): ", 
    "Formatted with UTC timestamps (T00:00:00Z), the time component is zeroed out across all 110,527 records. Subtracting ScheduledDay without timestamp normalization artificially produces negative lead times (-1 day) for 38,563 same-day bookings."
)
add_bullet_p(doc, "Scholarship (Binary Welfare Indicator, int64): ", 
    "Denotes municipal enrollment in the Bolsa Família federal conditional cash transfer social welfare program (9.83% prevalence), not an academic award."
)
add_bullet_p(doc, "Handcap (Ordinal Count / Disability Burden, int64): ", 
    "Functions as an integer severity score (0 to 4 disabilities) rather than a pure boolean flag."
)

add_header_p(doc, "A5–A8. Feature Engineering, Leakage-Safe Pipeline, Splitting & Imbalance Strategy", level=2)
add_body_p(doc, 
    "Four clinically grounded, zero-leakage derived features were constructed strictly using point-in-time information available at booking:"
)
add_bullet_p(doc, "lead_time_days & log_lead_time: ", "Elapsed days between booking date and appointment date (normalized at midnight). Log-transformed to tame right skewness (mean 10.18 days, max 179 days).")
add_bullet_p(doc, "is_same_day_booking: ", "Binary indicator capturing acute walk-in consults (lead_time_days == 0, 34.89% prevalence), which exhibit an exceptionally low 4.65% no-show rate.")
add_bullet_p(doc, "comorbidity_count: ", "Additive clinical score (0 to 4) summing Hypertension + Diabetes + Alcoholism + has_handicap, representing patient disease burden.")
add_bullet_p(doc, "scheduled_hour & appointment_dow: ", "Operational temporal markers capturing booking circadian patterns (peak 7 AM - 1 PM) and day-of-week attendance variances.")

add_body_p(doc, 
    "Data Splitting: An 80/20 stratified partition (RANDOM_SEED = 42) created a Training Set of 88,416 records and an untouched Held-Out Test Set of 22,105 records. "
    "Class proportions were strictly preserved (20.19% no-show in both partitions). Pure identifiers (PatientId, AppointmentID) and raw date strings were excluded. "
    "All preprocessing—median imputation for numeric columns, mode imputation for binary/ordinal flags, rare-category grouping (min_frequency=100) inside OneHotEncoder, "
    "and StandardScaler—was fitted strictly on training data inside a ColumnTransformer pipeline, generating 95 clean encoded predictors."
)

# =============================================================================
# SECTION B — LOGISTIC REGRESSION: TRAINING, TUNING & INTERPRETATION
# =============================================================================
add_header_p(doc, "Section B — Logistic Regression: Training, Regularization, Interpretation & Threshold Optimization (Tasks B1–B5)", level=1)

add_body_p(doc, 
    "Logistic Regression was trained using L2 regularization and the lbfgs solver. Class imbalance was addressed via class_weight='balanced', "
    "which inversely weights observations by class frequencies, ensuring the decision hyperplane accounts for minority no-show penalties."
)

add_header_p(doc, "B1–B3. Baseline Configuration & 5-Fold Regularization Tuning", level=2)
add_body_p(doc, 
    "The inverse regularization parameter C was tuned across six orders of magnitude (C in {0.001, 0.01, 0.1, 1.0, 10.0, 100.0}) "
    "using 5-Fold Stratified Cross-Validation on the training set. Model complexity was monitored via the Euclidean weight norm ||w||_2."
)

# Insert Figure 2
add_figure(doc, "extracted_figures/fig_02_cell12_3.png", 2, 
    "Logistic Regression 5-Fold Cross-Validation Performance and Weight Norm vs. C",
    "Plot B3.1 shows that validation ROC-AUC (0.7223) and F1-score (0.444) plateau for C >= 0.1, indicating that the linear feature space is well-conditioned. Plot B3.2 displays the monotonic expansion of the L2 weight norm ||w||_2 from 1.62 at C=0.001 to 7.85 at C=100.0, verifying the relaxation of weight shrinkage."
)

add_header_p(doc, "B4. Multivariate Coefficient Interpretation & Odds Ratios", level=2)
add_body_p(doc, 
    "Extracting coefficients from the tuned model (C = 10.0) provides clear clinical insights. Controlling for lead time in a multivariate framework "
    "resolves the empirical SMS paradox observed during unadjusted EDA:"
)

# Table B4
t_b4 = doc.add_table(rows=6, cols=4)
headers_b4 = ["Predictor Variable", "Coefficient (Beta)", "Odds Ratio (exp(Beta))", "Clinical Interpretation & Mechanism"]
for c_i, h in enumerate(headers_b4):
    t_b4.cell(0, c_i).paragraphs[0].text = h

data_b4 = [
    ("is_same_day_booking", "-1.5881", "0.2043", "Strongest protective factor. Acute same-day bookings reduce no-show odds by 79.57%."),
    ("log_lead_time", "+0.4770", "1.6112", "Each unit increase in log-lead time increases no-show odds by 61.12%."),
    ("SMS_received", "-0.2545", "0.7753", "Holding lead time constant, SMS reminders reduce no-show odds by 22.47% (Simpson's Paradox resolved)."),
    ("Scholarship (Bolsa Família)", "+0.2565", "1.2924", "Welfare enrollment increases no-show odds by 29.24%, reflecting transportation and wage-earning barriers."),
    ("Age (Standardized)", "-0.2174", "0.8046", "Each 1 SD increase in age (~23.1 years) reduces no-show odds by 19.54%, driven by chronic care adherence.")
]
for r_i, row in enumerate(data_b4):
    for c_i, val in enumerate(row):
        t_b4.cell(r_i + 1, c_i).paragraphs[0].text = val
format_table(t_b4)

add_header_p(doc, "B5. Validation Threshold Optimization Under Asymmetric Clinical Costs", level=2)
add_body_p(doc, 
    "In outpatient clinic administration, prediction errors have highly asymmetric operational costs. A False Negative (FN: predicting a patient will attend, "
    "but they no-show) leaves clinical staff idle and forfeits consult revenue. A False Positive (FP: predicting a no-show, but the patient attends) incurs "
    "minor administrative friction (an automated SMS or gentle phone confirmation). Consequently, optimizing solely for default 0.50 thresholding is sub-optimal."
)

# Insert Figure 3
add_figure(doc, "extracted_figures/fig_03_cell14_8.png", 3, 
    "Logistic Regression Validation Threshold Optimization and Test Confusion Matrix",
    "Plot B5.1 illustrates the trade-off curves across probability thresholds. Plot B5.2 evaluates the clinical cost surface under a 3:1 FN-to-FP penalty ratio, identifying the global minimum at Thr = 0.54. Plot B5.3 displays the resulting test set confusion matrix at Thr = 0.54 (TN = 10,231, FP = 7,411, FN = 1,088, TP = 3,375), reducing false alarms by 1,205 relative to default thresholding while preserving 75.62% recall."
)

# =============================================================================
# SECTION C — DECISION TREE: NON-LINEAR PARTITIONING & INTERPRETATION
# =============================================================================
add_header_p(doc, "Section C — Decision Tree: Non-Linear Partitioning, Bias-Variance Trade-off & Path Tracing (Tasks C1–C6)", level=1)

add_body_p(doc, 
    "To capture non-linear interactions and threshold effects without manual interaction terms, a Decision Tree classifier was fitted using "
    "class_weight='balanced' on the identical 80/20 training/test partitions."
)

add_header_p(doc, "C1–C3. Complexity Tuning & Bias-Variance Analysis", level=2)
add_body_p(doc, 
    "An unconstrained baseline tree grew to a terminal depth of 85 levels with 8,421 leaves. On the test set, it overfit catastrophically: "
    "while achieving 72.09% overall accuracy, its minority class recall collapsed to 35.22% (FN = 2,891) and ROC-AUC plummeted to 0.5837. "
    "Tuning max_depth in {2, 3, 4, 5, 6, 8, 10, 15, 20} via 5-fold cross-validation demonstrated the classic bias-variance trade-off."
)

# Insert Figure 4
add_figure(doc, "extracted_figures/fig_04_cell16_1.png", 4, 
    "Decision Tree Bias-Variance Trade-off Curves Across Tree Depth",
    "Plot C3.1 demonstrates that training ROC-AUC inflates to 1.000, while 5-fold validation ROC-AUC peaks at depth = 10 (0.7207) before declining due to high-variance leaf memorization. Plot C3.2 confirms the divergence between training and validation F1-scores beyond depth 10. The optimal tree (depth = 10, min_samples_split = 50, min_samples_leaf = 25) limits complexity to 151 leaves."
)

# Insert Figure 5
add_figure(doc, "extracted_figures/fig_05_cell18_0.png", 5, 
    "Pruned Decision Tree Architectural Visualization (Top 3 Levels)",
    "Root node splits immediately on is_same_day_booking <= 0.5. The left branch (same-day acute attendances) routes patients directly to low-risk leaves based on Age. The right branch (advance bookings) partitions on Age (<= 46.5 years) and lead_time_days (<= 9.5 days), isolating high-risk adolescent and long-wait strata."
)

add_header_p(doc, "C5. Clinical Root-to-Leaf Path Tracing", level=2)
add_body_p(doc, "Two high-coverage clinical decision paths illustrate the tree's internal reasoning:")
add_bullet_p(doc, "Path 1 (Low-Risk Acute Attendance — Leaf #293): ", 
    "IF is_same_day_booking == 1 AND Age > 20.5 years AND Clinic not in Santos Dumont/São Pedro/Da Penha -> PREDICT ATTENDED (Class 0). "
    "Coverage: 15,294 training visits (17.30% of cohort). Balanced No-Show Probability = 0.0960 (90.40% attendance rate). Same-day adult bookings represent highly reliable patients."
)
add_bullet_p(doc, "Path 2 (High-Risk Chronic Miss — Leaf #103): ", 
    "IF is_same_day_booking == 0 AND Age <= 46.5 years AND lead_time_days > 9.5 days AND SMS_received == 1 -> PREDICT NO-SHOW (Class 1). "
    "Coverage: 4,737 training visits (5.36% of cohort). Balanced No-Show Probability = 0.6743 (67.43% no-show rate). Long-wait younger patients remain high risk even when receiving SMS reminders."
)

# Insert Figure 6
add_figure(doc, "extracted_figures/fig_06_cell18_3.png", 6, 
    "Gini Impurity Feature Importance Ranking for Decision Tree",
    "Gini importance is heavily concentrated in the root split: is_same_day_booking accounts for 75.81% of total Gini impurity reduction, followed by Age (10.72%), lead_time_days (2.88%), scheduled_hour (2.08%), and SMS_received (1.13%). High-cardinality clinics occupy the lower tail."
)

# =============================================================================
# SECTION D — RULE-BASED CLASSIFICATION: TRANSPARENT CLINICAL HEURISTICS
# =============================================================================
add_header_p(doc, "Section D — Rule-Based Classification: Transparent Clinical Heuristics & Coverage Analysis (Tasks D1–D4)", level=1)

add_body_p(doc, 
    "To provide hospital staff with an auditable decision protocol that requires zero computation at triage, an explicit IF-THEN rule set "
    "was induced by extracting the 10 highest-coverage root-to-leaf paths from a depth-4 tree, backed by a default majority fallback rule."
)

# Table D1
t_d1 = doc.add_table(rows=7, cols=4)
headers_d1 = ["Precedence", "IF Condition(s)", "Predicted Class", "Test Set Coverage & Clinical Rationale"]
for c_i, h in enumerate(headers_d1):
    t_d1.cell(0, c_i).paragraphs[0].text = h

data_d1 = [
    ("Rule 1", "is_same_day_booking == 1 AND Age <= 20.5 AND Age <= 6.5 AND appt_dow != Friday", "Attended (0)", "Infants and young children brought for acute same-day pediatric consults."),
    ("Rule 2", "is_same_day_booking == 1 AND Age > 20.5 AND Clinic not in {Santos Dumont, São Pedro}", "Attended (0)", "Adult walk-in consults in stable municipal clinic zones (highest coverage: 15,294 rows)."),
    ("Rule 3", "is_same_day_booking == 0 AND Age <= 46.5 AND lead_time_days > 9.5 AND SMS_received == 1", "No-Show (1)", "High-risk long lead-time young patients requiring intensive telephone follow-up."),
    ("Rule 4", "is_same_day_booking == 0 AND Age <= 46.5 AND lead_time_days <= 9.5 AND lead_time <= 2.5", "Attended (0)", "Moderate wait (1–2 days) young patients exhibiting strong attendance continuity."),
    ("Rule 5", "is_same_day_booking == 0 AND Age > 46.5 AND lead_time_days <= 14.5", "Attended (0)", "Older adults managing chronic illness scheduled within a 2-week window."),
    ("DEFAULT", "All remaining records failing to trigger Rules 1–10", "Attended (0)", "Fallback rule assigned to majority class (79.81% prior) to prevent false alarms.")
]
for r_i, row in enumerate(data_d1):
    for c_i, val in enumerate(row):
        t_d1.cell(r_i + 1, c_i).paragraphs[0].text = val
format_table(t_d1)

# Insert Figure 7
add_figure(doc, "extracted_figures/fig_07_cell20_4.png", 7, 
    "Rule-Based Classifier Test Confusion Matrix (10 Rules + Default Fallback)",
    "On the untouched test set (n = 22,105), the rule-based classifier achieves 75.41% explicit coverage (16,669 records receiving definitive rule assignments). The confusion matrix displays: TN = 11,509, FP = 6,133, FN = 1,521, TP = 2,942, achieving 65.37% Accuracy, 65.92% Recall, and 0.4346 F1-score."
)

add_body_p(doc, 
    "Rule Set vs. Full Tree Trade-off (Task D4): While the full tuned decision tree (151 leaves) achieves higher recall (81.45% vs 65.92%), "
    "it acts as a black box to desk clerks. The 10-rule system trades 15.53% recall for complete operational transparency: clerks can inspect "
    "the exact condition on a triage card. Crucially, the rule set improves test specificity (65.24% vs 52.86%) and accuracy (65.37% vs 58.63%), "
    "reducing false alarms by 2,184 visits."
)

# =============================================================================
# SECTION E — k-NEAREST NEIGHBOURS: METRIC SENSITIVITY & DISTANCE ABLATION
# =============================================================================
add_header_p(doc, "Section E — k-Nearest Neighbours: Metric Sensitivity, Distance Weighting & Dimensional Dominance (Tasks E1–E5)", level=1)

add_body_p(doc, 
    "The kNN classifier evaluates patient attendance through instance-based local similarity. However, its non-parametric distance mechanism "
    "exposes fundamental vulnerabilities when applied to high-dimensional, imbalanced healthcare datasets."
)

add_header_p(doc, "E1 & E2. Hyperparameter Evaluation of k Across Odd Integers", level=2)
add_body_p(doc, 
    "k was evaluated across k in {1, 3, 5, 7, 9, 11} using 3-fold stratified cross-validation on the scaled feature matrix. "
    "A representative stratified validation sample (n = 15,000) was utilized to provide exact distance evaluation without loky multiprocessing contention."
)

# Insert Figure 8
add_figure(doc, "extracted_figures/fig_08_cell23_2.png", 8, 
    "kNN Bias-Variance Curves and Class-Sensitive Metric Decay vs. k",
    "Plot E2.1 shows that at k=1, the model overfits completely (Train Accuracy = 0.9992, Val Accuracy = 0.7180). As k expands to 11, validation accuracy rises to 0.785. However, Plot E2.2 reveals the critical failure mode: because class voting is unweighted, majority attended points (79.8%) swamp the neighborhood, causing minority recall to collapse from 29.82% (k=1) to 10.15% (k=11)."
)

add_header_p(doc, "E3. Empirical Demonstration of Feature Scaling Necessity", level=2)
add_body_p(doc, 
    "To quantify the catastrophic failure of unscaled distance metrics, kNN (k = 7, Euclidean) was fitted once on raw unscaled features and once on StandardScaler features."
)

# Table E3.1 & E3.2
t_e3 = doc.add_table(rows=3, cols=6)
headers_e3 = ["Model Configuration", "Feature Scaling", "Test Accuracy", "Test Precision", "Test Recall", "Test F1-Score"]
for c_i, h in enumerate(headers_e3):
    t_e3.cell(0, c_i).paragraphs[0].text = h

data_e3 = [
    ("kNN (k=7, Euclidean)", "Raw Unscaled Features", "0.7679", "0.3136", "0.1257", "0.1795"),
    ("kNN (k=7, Euclidean)", "StandardScaler (Zero-Mean/Unit-Var)", "0.7758", "0.3620", "0.1445", "0.2066")
]
for r_i, row in enumerate(data_e3):
    for c_i, val in enumerate(row):
        t_e3.cell(r_i + 1, c_i).paragraphs[0].text = val
format_table(t_e3)

add_body_p(doc, 
    "Why Unscaled Distance Fails Mathematically: In the raw predictor matrix, Age has a sample variance of 533.14 (range 0–100) and lead_time_days "
    "has a variance of 233.62 (range 0–179). Together, these two continuous variables account for over 96.5% of the total Euclidean distance sum "
    "sum_j (x_ij - x_kj)^2. Binary clinical flags (Hypertension var = 0.158, Diabetes var = 0.067, SMS var = 0.218) contribute less than 0.1% to distance, "
    "rendering the algorithm completely blind to medical comorbidities and reminder status."
)

add_header_p(doc, "E5. Distance Metric (L1 vs. L2) & Weighting Comparison", level=2)
add_body_p(doc, 
    "Comparing distance metrics on validation data revealed that Manhattan (L1) distance modestly outperformed Euclidean (L2) distance "
    "(Val ROC-AUC = 0.6832 vs 0.6633), as L1 sums absolute differences rather than squaring them, mitigating the curse of dimensionality "
    "across 95 sparse one-hot clinic columns. Distance-weighting (weights='distance') prevented ties but did not overcome majority-class dominance."
)

# Insert Figure 9
add_figure(doc, "extracted_figures/fig_09_cell23_9.png", 9, 
    "Final Scaled kNN Test Confusion Matrix (k = 11, Manhattan Distance)",
    "At default 0.50 thresholding, kNN achieves an apparent 78.29% accuracy and 95.57% specificity (TN = 16,861, FP = 781). However, its clinical utility is completely crippled: it generates 4,019 False Negatives and correctly captures only 444 no-shows (Recall = 9.95%, F1 = 0.1561). It is thoroughly unsuited for proactive intervention."
)

# =============================================================================
# SECTION F — FINAL MODEL COMPARISON & CLINICAL DEPLOYMENT
# =============================================================================
add_header_p(doc, "Section F — Master Model Comparison, Cost-Sensitive Selection & Clinical Deployment (Tasks F1–F4)", level=1)

add_header_p(doc, "F1. Master Model Comparison Table on Untouched Test Set", level=2)
add_body_p(doc, 
    "All four algorithm families were evaluated on the identical, untouched held-out test set (n = 22,105). "
    "To prevent flawed selection based on raw accuracy, models are evaluated across discrimination, calibration, and asymmetric confusion metrics."
)

# Table F1.1
t_f1 = doc.add_table(rows=10, cols=9)
headers_f1 = ["Model Family & Variant", "Threshold", "Accuracy", "Precision", "Recall", "Specificity", "F1-Score", "ROC-AUC", "PR-AUC"]
for c_i, h in enumerate(headers_f1):
    t_f1.cell(0, c_i).paragraphs[0].text = h

data_f1 = [
    ("Logistic Regression (Baseline C=1.0)", "0.50", "0.5773", "0.3024", "0.8369", "0.5116", "0.4443", "0.7218", "0.3447"),
    ("Logistic Regression (Tuned C=10.0)", "0.50", "0.5776", "0.3025", "0.8362", "0.5121", "0.4442", "0.7218", "0.3447"),
    ("Logistic Regression (Tuned C=10.0, Val-Thr)*", "0.54", "0.6155", "0.3129", "0.7562", "0.5799", "0.4427", "0.7218", "0.3447"),
    ("Decision Tree (Baseline Unpruned, D=85)", "0.50", "0.7209", "0.3241", "0.3522", "0.8142", "0.3376", "0.5837", "0.2462"),
    ("Decision Tree (Tuned Depth=10, Leaves=151)", "0.50", "0.5863", "0.3041", "0.8145", "0.5286", "0.4429", "0.7207", "0.3454"),
    ("Rule-Based Classifier (10 Rules + Default)", "0.50", "0.6537", "0.3242", "0.6592", "0.6524", "0.4346", "0.7101", "0.3240"),
    ("kNN (Unscaled Features, k=7, Euclidean)", "0.50", "0.7679", "0.3136", "0.1257", "0.9304", "0.1795", "0.6584", "0.2804"),
    ("kNN (StandardScaled, k=7, Euclidean)", "0.50", "0.7758", "0.3620", "0.1445", "0.9356", "0.2066", "0.6633", "0.2924"),
    ("kNN (Final Scaled, k=11, Manhattan)", "0.50", "0.7829", "0.3624", "0.0995", "0.9557", "0.1561", "0.6832", "0.3048")
]
for r_i, row in enumerate(data_f1):
    for c_i, val in enumerate(row):
        t_f1.cell(r_i + 1, c_i).paragraphs[0].text = val
format_table(t_f1)
add_body_p(doc, "*Recommended champion model for clinical operations.", italic=True)

# Insert Figure 10
add_figure(doc, "extracted_figures/fig_10_cell26_2.png", 10, 
    "Unified ROC and Precision-Recall Curves Across All Four Model Families",
    "Plot F1.1 demonstrates that Logistic Regression (ROC-AUC = 0.7218) and Tuned Decision Tree (ROC-AUC = 0.7207) achieve top-tier discrimination, substantially outperforming kNN (0.6832) and the overfitted baseline tree (0.5837). Plot F1.2 displays the Precision-Recall curves, confirming that all models substantially outperform the 20.19% no-skill prevalence baseline, with Decision Tree (PR-AUC = 0.3454) and Logistic Regression (PR-AUC = 0.3447) maintaining superior precision across high-recall operating regions."
)

add_header_p(doc, "F2 & F3. Cost-Sensitive Defense of Final Recommendation", level=2)
add_body_p(doc, 
    "Final Recommendation: Regularized Logistic Regression (C = 10.0) operated at the validation-optimized decision threshold of 0.54 is firmly selected as the champion model."
)
add_body_p(doc, 
    "Why Accuracy Disqualifies kNN: kNN achieves the highest raw test accuracy (78.29%). However, this metric is deceptive: kNN predicts negative (attended) "
    "for 94.3% of all patients, missing 4,019 out of 4,463 no-shows. In a clinical scheduling system, an algorithm with 9.95% recall is functionally useless."
)
add_body_p(doc, 
    "Defending the Champion Against Decision Tree (Runner-Up): While the tuned Decision Tree achieves virtually identical PR-AUC (0.3454 vs 0.3447), "
    "Logistic Regression provides three definitive operational advantages:"
)
add_bullet_p(doc, "1. Superior Probability Calibration: ", "Logistic regression outputs continuous log-odds that map monotonically to calibrated posterior probabilities via sigmoid(z). Decision tree leaf probabilities are step functions that degrade rapidly outside observed leaf partitions.")
add_bullet_p(doc, "2. Operational Threshold Flexibility: ", "Hospital administrators can continuously shift the threshold between 0.40 and 0.65 as clinic staffing fluctuates without retraining. Decision trees require structural re-pruning or leaf re-weighting.")
add_bullet_p(doc, "3. Computational Simplicity & Zero-Maintenance Inference: ", "Logistic regression scoring requires only a single dot product w^T x + b (< 0.1 milliseconds), easily deployed inside municipal SQL databases or lightweight mobile EHRs without tree-traversal libraries.")

add_header_p(doc, "F4. Operational Implementation, Limitations & Future Directions", level=2)
add_body_p(doc, "Two Concrete Operational Interventions are Recommended:")
add_bullet_p(doc, "1. Two-Tiered Automated Reminder Protocol: ", 
    "Patients with predicted probability p >= 0.54 receive an automated interactive SMS reminder 48 hours prior. Patients in the highest decile (p >= 0.75) "
    "are routed to a municipal call-center dashboard for personal telephone verification and transit barrier assistance."
)
add_bullet_p(doc, "2. Dynamic Overbooking Queue: ", 
    "High-risk slots are flagged for controlled overbooking (1 extra consultation per 4 predicted no-shows), absorbing empty slots without increasing patient waiting-room congestion."
)

add_body_p(doc, "Study Limitations & Future Work:")
add_bullet_p(doc, "Limitation 1 (Narrow Temporal Window): ", "Data spans only 6 calendar weeks in 2016. Seasonal variations (winter respiratory peaks, school holidays) cannot be captured.")
add_bullet_p(doc, "Limitation 2 (Unlinked Patient History): ", "Appointments are treated as independent visits. Although 62,299 unique patients account for 110,527 visits, patient-level historical attendance (prior no-show rate) was excluded to prevent target leakage in single-table formats.")
add_bullet_p(doc, "Future Improvement 1 (Causal Reminder Trial): ", "Conduct a multi-arm randomized controlled trial (RCT) testing SMS reminder timing (24h vs 72h vs conversational WhatsApp) to measure true causal intervention uplift rather than observational association.")
add_bullet_p(doc, "Future Improvement 2 (Geospatial Transit Integration): ", "Integrate municipal transit routing APIs (bus travel time, weather precipitation logs, clinic elevation) to capture physical mobility barriers directly.")

# =============================================================================
# REFERENCES & REPRODUCIBILITY NOTE
# =============================================================================
add_header_p(doc, "References & Source Attribution", level=1)
add_body_p(doc, "1. Hoppen, J. (2016). Medical Appointment No Shows [Data set]. Aquarela Advanced Analytics / Kaggle. https://www.kaggle.com/datasets/joniarroba/noshowappointments")
add_body_p(doc, "2. Dantas, L. F., Fleck, J. L., Oliveira, F. L. C., & Hamacher, S. (2018). No-shows in appointment scheduling—A systematic literature review. Health Policy, 122(4), 412–421. https://doi.org/10.1016/j.healthpol.2018.02.002")
add_body_p(doc, "3. Elkan, C. (2001). The foundations of cost-sensitive learning. Proceedings of the 17th International Joint Conference on Artificial Intelligence (IJCAI-01), 2, 973–978.")
add_body_p(doc, "4. Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830.")

add_header_p(doc, "Reproducibility Environment Summary", level=2)
add_body_p(doc, "• Operating System: Windows 11 (x86_64)")
add_body_p(doc, "• Python Version: 3.14.0rc1 / 3.11.9 (Verified on Scikit-Learn 1.9.1, NumPy 2.5.4, Pandas 3.1.1, Matplotlib 3.11.2, Seaborn 0.13.2)")
add_body_p(doc, "• Global Random Seed: RANDOM_SEED = 42 locked across NumPy, Python random, and all Scikit-Learn estimators.")
add_body_p(doc, "• Partitioning Guarantee: 80% Train (n = 88,416) / 20% Test (n = 22,105), stratified by target, test set strictly untouched until Section F.")

output_doc_path = "Machine_Learning_Final_Report_with_Images.docx"
doc.save(output_doc_path)
print(f"Successfully compiled and saved publication-quality Word document: {output_doc_path}")

# Also save as Machine Learning Final Report.docx
doc.save("Machine Learning Final Report.docx")
print("Saved copy as 'Machine Learning Final Report.docx'")
