import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Theme Colors (Dark Tactical Defense)
    BG_COLOR = RGBColor(15, 23, 42)      # Slate Dark Blue
    CARD_BG = RGBColor(30, 41, 59)       # Lighter Slate
    TEXT_WHITE = RGBColor(248, 250, 252) # White
    ACCENT_CYAN = RGBColor(56, 189, 248) # Cyan Accent
    ACCENT_GOLD = RGBColor(251, 191, 36) # Gold Accent
    MUTED_TEXT = RGBColor(148, 163, 184)# Muted Gray

    def set_dark_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    def add_header(slide, title_text, category_text="SIH 2026 SUBMISSION"):
        # Header text box
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.9))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = ACCENT_CYAN
        
        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE

    blank_layout = prs.slide_layouts[6]

    # ==========================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide1)

    tb = slide1.shapes.add_textbox(Inches(1.0), Inches(1.2), Inches(11.333), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "SMART INDIA HACKATHON 2026"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "IBVAP – Intelligent Border Video Analytics Platform"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(10)

    p = tf.add_paragraph()
    p.text = "An Edge-Native, Zero-Trust AI Video Analytics Platform for Off-Grid Border Outposts"
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_GOLD
    p.space_after = Pt(25)

    p = tf.add_paragraph()
    p.text = "Problem Statement ID: SIH26187 | Theme: Blockchain & Cybersecurity"
    p.font.size = Pt(13)
    p.font.color.rgb = MUTED_TEXT

    p = tf.add_paragraph()
    p.text = "PS Title: AI-Based Video Analytics Platform for Border Surveillance using Existing CCTV"
    p.font.size = Pt(13)
    p.font.color.rgb = MUTED_TEXT
    p.space_after = Pt(25)

    p = tf.add_paragraph()
    p.text = "Team ID: 130312  |  Team Name: VYRON_06  |  Category: Software"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 2: SOLUTION & ARCHITECTURE
    # ==========================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide2)
    add_header(slide2, "Slide 2: Proposed Solution & Core Architecture")

    tb = slide2.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "1. Software-Defined AI Layer (Zero Camera Replacement)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Reuses existing RTSP/ONVIF CCTV cameras; requires only 1 edge AI node (NVIDIA Jetson Orin Nano, ~15W) per BOP.\n• Multi-Task Pipeline: Single-pass inference combining YOLO11, ByteTrack, SCRFD, InsightFace, and custom YOLO11-Plate ANPR."
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "2. Blockchain Evidence-Integrity Pipeline (Hyperledger Fabric)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Auto Clip Trigger ──► Extract Metadata & Compute SHA-256 Hash ──► Commit Hash to Permissioned Ledger Node.\n• Tamper-Proof Audit: Video clips stay off-chain in encrypted storage; immutable on-chain hashes verify legal evidence integrity."
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "3. Core Capabilities"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Human/Vehicle Detection & Tracking  |  Software ANPR & Face Recognition  |  Virtual Fence Intrusion Alerts\n• CLAHE Thermal Night Enhancement  |  Zero-Stream Telemetry (2 KB JSON payloads over LoRaWAN/Cellular)"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 3: TECHNICAL APPROACH & BENCHMARKS
    # ==========================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide3)
    add_header(slide3, "Slide 3: Technical Approach, Performance & Readiness")

    tb = slide3.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Prototype Readiness Breakdown (100% Core Pipeline Functional)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Multi-Stream Ingestion (100%): Asynchronous RTSP decoding & CLAHE preprocessing.\n• AI Inference Core (100%): YOLO11 + ByteTrack tracking & custom YOLO11-Plate OCR engine.\n• GIS Dashboard (100%): React/Tailwind UI featuring multi-camera matrix & real-time telemetry logs.\n• Security Hardening (50%): JWT authentication complete; mTLS & Hyperledger ledger node integration underway."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "AI Performance Benchmarks"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Jetson Orin Nano (8GB Edge Unit): 4x 1080p Streams @ 15 FPS | 32 FPS Throughput | 180 ms Latency\n• RTX 3060 / i7 Laptop: 8x 1080p Streams @ 25 FPS | 68 FPS Throughput | 85 ms Latency\n*Note: Public dashboard 1-minute camera display cap is a cloud hosting guardrail; edge nodes run 24/7 continuously."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "Dataset & Training Profile"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Volume: 12,500 custom images (48,000 labeled bounding boxes) + UFPR-ALPR plate dataset.\n• Conditions: 60% Daylight | 25% Night/IR Thermal | 15% Heavy Fog/Dust  (Split: 70% Train / 20% Val / 10% Test)."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 4: COST MODEL & SECURITY MATRIX
    # ==========================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide4)
    add_header(slide4, "Slide 4: Cost Model, Security Architecture & Comparison")

    tb = slide4.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "1. 5-Year Cost Model per BOP (4-Camera Outpost)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Traditional Hardware Overhaul: 4x Smart Cameras (₹2.4L) + Server (₹1.1L) + Wiring (₹1.0L) + AMC (₹1.5L) = ₹6,00,000\n• IBVAP Add-On Solution: Existing Cameras (₹0) + 1x Jetson Node (₹45k) + Router (₹30k) + License/AMC (₹75k) = ₹1,50,000\n• Quantified Savings: 75% Cost Reduction (Saves ₹4.5 Lakh per BOP by eliminating camera replacements)."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(12)

    p = tf.add_paragraph()
    p.text = "2. Zero-Trust Security & Access Control (RBAC)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Encryption: TLS 1.3 data in transit; AES-256 for local SQLite ring buffer at rest.\n• Role Matrix: Operator (Feeds & Alerts) | Auditor (Audit Logs & Hash Verification) | Admin (Fence Config & Models)."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(12)

    p = tf.add_paragraph()
    p.text = "3. Competitive Advantage Matrix"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Reuses Existing Cameras: IBVAP (Yes) | Staqu JARVIS (Yes) | Vehant OKEAN (Yes) | Legacy CCTV (Yes)\n• Multi-Task Pipeline (ANPR+FRS+Fence): IBVAP (Yes) | Staqu (Modules) | Vehant (Modules) | Legacy CCTV (No)\n• Zero-Stream Telemetry (2KB LoRa): IBVAP (Yes) | Competitors (Not Publicly Disclosed) | Legacy CCTV (No)\n• Blockchain Evidence Hash: IBVAP (Hyperledger Fabric) | Competitors (Standard Logs) | Legacy CCTV (No)"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 5: IMPACT, POLICY & PRIVACY
    # ==========================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide5)
    add_header(slide5, "Slide 5: Impact, Policy Alignment & Privacy Framework")

    tb = slide5.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "1. Operational Impact"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• Response Acceleration: Drops incident alert generation and QRT dispatch latency to under 2 seconds.\n• Off-Grid Resilience: 72-hour local offline storage ring buffer with auto-synchronization upon backhaul reconnect.\n• Operator Efficiency: Converts passive recording into active, automated alert-based intervention."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "2. Data Privacy & Retention Policy"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• 24-Hour Ephemeral Purge: Unflagged biometric face embeddings and plate reads auto-purge within 24 hours.\n• Encrypted Incident Clips: Only verified intrusion video clips are saved in AES-256 encrypted storage.\n• DPDP Act 2023 Compliance: Fully compliant with national data privacy standards under lawful defense exceptions."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(15)

    p = tf.add_paragraph()
    p.text = "3. Government Scheme Alignment"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• MHA CIBMS & BOLD-QIT: Aligns directly with smart border management frameworks.\n• Border Infrastructure & Management (BIM): Integrates with the ₹13,020 Crore scheme for smart surveillance.\n• Atmanirbhar Bharat: 100% indigenous software platform fostering defense technology self-reliance."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 6: REFERENCES & COMPLIANCE
    # ==========================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_dark_background(slide6)
    add_header(slide6, "Slide 6: Research References & Technical Standards")

    tb = slide6.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "Academic & Technical Publications"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "1. Papanashi, S., et al. (2026). A Lightweight, Real-Time Human Detection and Tracking System for Privacy-Preserving Occupancy Monitoring. IEEE Access.\n2. Baobaid, A., & Meribout, M. (2026). Edge-GPU Based Face Tracking for Face Detection and Recognition Acceleration. IEEE Internet of Things Journal.\n3. Zhang, Y., et al. (2022). ByteTrack: Multi-Object Tracking by Associating Every Detection Box. European Conference on Computer Vision (ECCV).\n4. Tang, J., et al. (2022). Automatic Number Plate Recognition (ANPR) in Smart Cities: A Systematic Review. Cities."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(20)

    p = tf.add_paragraph()
    p.text = "Regulatory & Security Standards"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf.add_paragraph()
    p.text = "• NIST SP 800-207: Zero Trust Architecture (ZTA) Principles for Secure Edge Communication.\n• ONVIF Core Specification v21.12: Standardized Video Ingestion Across Multi-Vendor IP Cameras.\n• FIPS 180-4: Secure Hash Standard (SHA-256 HMAC Payload Verification)."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE

    # Save Presentation
    output_filename = "IBVAP_SIH2026_Submission.pptx"
    prs.save(output_filename)
    print(f"Presentation generated successfully: {output_filename}")

if __name__ == "__main__":
    create_deck()