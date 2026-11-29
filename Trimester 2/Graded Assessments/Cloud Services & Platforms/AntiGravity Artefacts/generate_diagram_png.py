import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(12, 6.8), dpi=300)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 680)
ax.axis('off')

# Background
fig.patch.set_facecolor('#FFFFFF')

# Outer Boundary
region_box = patches.FancyBboxPatch((40, 30), 1120, 560, boxstyle='round,pad=10,rounding_size=15',
                                   facecolor='#F8FAFC', edgecolor='#CBD5E1', linewidth=1.5, linestyle='--')
ax.add_patch(region_box)

# Region Header
ax.text(60, 560, 'AWS REGION (e.g., us-east-1)  |  MANAGED BY LEAST-PRIVILEGE IAM USER: "Assignment"', 
        fontsize=10, fontweight='bold', color='#475569', family='sans-serif')

def draw_card(x, y, w, h, title, subtitle, details, badge_txt, border_col, header_col):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle='round,pad=5,rounding_size=10',
                                facecolor='#FFFFFF', edgecolor=border_col, linewidth=2)
    ax.add_patch(box)
    badge = patches.FancyBboxPatch((x+15, y+h-38), 45, 26, boxstyle='round,pad=3,rounding_size=5',
                                  facecolor=header_col, edgecolor='none')
    ax.add_patch(badge)
    ax.text(x+37.5, y+h-25, badge_txt, fontsize=9, fontweight='bold', color='#FFFFFF', 
            ha='center', va='center', family='sans-serif')
    ax.text(x+70, y+h-20, title, fontsize=12, fontweight='bold', color='#0F172A', family='sans-serif')
    ax.text(x+70, y+h-34, subtitle, fontsize=9, color='#64748B', family='sans-serif')
    
    line = patches.Rectangle((x+15, y+h-48), w-30, 1, facecolor='#E2E8F0', edgecolor='none')
    ax.add_patch(line)
    
    curr_y = y+h-65
    for line_text, col in details:
        ax.text(x+20, curr_y, line_text, fontsize=8.5, color=col, family='sans-serif')
        curr_y -= 16

# 1. User
draw_card(70, 260, 180, 140, 'User / Producer', 'Data Ingestion', [
    ('Uploads raw CSV files', '#334155'),
    ('sales_data.csv (10 rows)', '#64748B'),
    ('customers.csv (5 rows)', '#64748B'),
    ('Direct AWS S3 API/Console', '#2563EB')
], 'USER', '#2563EB', '#2563EB')

# 2. S3 Bucket
draw_card(320, 250, 210, 160, 'Amazon S3', 'Object Storage', [
    ('Bucket: msc-dsai-serverless', '#334155'),
    ('Public Access: Blocked (Secure)', '#059669'),
    ('Event Notification configured', '#334155'),
    ('Trigger event: ObjectCreated:*', '#D97706'),
    ('Filter suffix: .csv (optional)', '#64748B')
], 'S3', '#DB2777', '#DB2777')

# 3. AWS Lambda
draw_card(600, 240, 220, 180, 'AWS Lambda', 'Serverless Compute', [
    ('ProcessCSVMetadata', '#0F172A'),
    ('Runtime: Python 3.12 / 3.11', '#64748B'),
    ('Downloads object via get_object', '#334155'),
    ('Parses CSV in-memory (csv.reader)', '#334155'),
    ('Extracts rows, cols, size, timestamp', '#059669'),
    ('Executes under assumed IAM Role', '#475569')
], 'FN', '#F59E0B', '#D97706')

# 4. CloudWatch Logs
draw_card(890, 360, 230, 140, 'Amazon CloudWatch', 'Logs & Observability', [
    ('Log Group: /aws/lambda/...', '#334155'),
    ('Structured stdout JSON metrics', '#059669'),
    ('Latency, memory, duration metrics', '#64748B'),
    ('Retains audit & debug trail', '#334155')
], 'LOG', '#DC2626', '#DC2626')

# 5. DynamoDB
draw_card(890, 160, 230, 150, 'Amazon DynamoDB', 'NoSQL Metadata Store', [
    ('Table: FileProcessingMetadata', '#334155'),
    ('Partition Key: file_name (String)', '#4F46E5'),
    ('Attributes: rows, cols, size, etc.', '#334155'),
    ('On-Demand Capacity (Cost-effective)', '#059669'),
    ('Zero-maintenance persistence', '#64748B')
], 'DDB', '#4F46E5', '#4F46E5')

# 6. IAM Execution Role
iam_box = patches.FancyBboxPatch((590, 70), 240, 110, boxstyle='round,pad=5,rounding_size=8',
                                facecolor='#F1F5F9', edgecolor='#64748B', linewidth=1.5, linestyle=':')
ax.add_patch(iam_box)
ax.text(610, 155, 'Lambda Execution Role', fontsize=10, fontweight='bold', color='#1E293B', family='sans-serif')
ax.text(610, 138, 'Service Trust: lambda.amazonaws.com', fontsize=8, color='#64748B', family='sans-serif')
ax.text(610, 120, '• AWSLambdaBasicExecutionRole (Logs)', fontsize=7.5, color='#334155', family='sans-serif')
ax.text(610, 105, '• s3:GetObject (Bucket scoped)', fontsize=7.5, color='#334155', family='sans-serif')
ax.text(610, 90, '• dynamodb:PutItem (Table scoped)', fontsize=7.5, color='#334155', family='sans-serif')

def draw_arrow(start, end, label, label_pos, col='#2563EB', style='->', lw=2):
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle=style, color=col, lw=lw, shrinkA=5, shrinkB=5))
    if label:
        ax.text(label_pos[0], label_pos[1], label, fontsize=8.5, fontweight='bold', color=col,
                ha='center', va='center', bbox=dict(boxstyle='round,pad=0.2', facecolor='#FFFFFF', edgecolor=col, alpha=0.9))

# Arrow 1: User -> S3
draw_arrow((250, 330), (320, 330), '1. PutObject (CSV)', (285, 345), '#2563EB')

# Arrow 2: S3 -> Lambda
draw_arrow((530, 330), (600, 330), '2. ObjectCreated Event', (565, 345), '#D97706')

# Arrow 3: Lambda -> CloudWatch
draw_arrow((820, 350), (890, 430), '3. Log Metrics JSON', (850, 400), '#DC2626')

# Arrow 4: Lambda -> DynamoDB
draw_arrow((820, 300), (890, 235), '4. PutItem (Metadata)', (855, 260), '#4F46E5')

# Role Trust connection
ax.annotate('', xy=(710, 240), xytext=(710, 180),
            arrowprops=dict(arrowstyle='->', color='#64748B', lw=1.5, linestyle=':'))
ax.text(710, 210, 'Assumes Role', fontsize=7.5, color='#475569', ha='center',
        bbox=dict(boxstyle='round,pad=0.2', facecolor='#F1F5F9', edgecolor='#CBD5E1'))

# Header Box
title_box = patches.FancyBboxPatch((40, 605), 1120, 55, boxstyle='round,pad=5,rounding_size=8',
                                  facecolor='#1E293B', edgecolor='none')
ax.add_patch(title_box)
ax.text(600, 638, 'Event-Driven Serverless Data Processing Pipeline Architecture',
        fontsize=14, fontweight='bold', color='#FFFFFF', ha='center', family='sans-serif')
ax.text(600, 618, 'Amazon S3  •  AWS Lambda (Python)  •  Amazon DynamoDB  •  Amazon CloudWatch  •  AWS IAM',
        fontsize=9.5, color='#94A3B8', ha='center', family='sans-serif')

plt.tight_layout()
plt.savefig('architecture_diagram.png', dpi=300, bbox_inches='tight')
print('Architecture diagram image generated successfully: architecture_diagram.png')
