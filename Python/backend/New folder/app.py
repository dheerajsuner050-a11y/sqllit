import io
from flask import Flask, render_template, request, send_file
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

app = Flask(__name__)

BASE_GUESTS = 1000

# Base ingredients dictionary (Quantities stored in grams / ml)
INGREDIENTS_REGISTRY = {
    # ------------------ Original Sabji & Vegetables ------------------
    "onion": {"hi": "प्याज", "base_qty": 7000, "unit_type": "weight"},
    "garlic": {"hi": "लहसुन", "base_qty": 2000, "unit_type": "weight"},
    "ginger": {"hi": "अदरक", "base_qty": 1000, "unit_type": "weight"},
    "green_chili": {"hi": "हरी मिर्च", "base_qty": 1500, "unit_type": "weight"},
    "capsicum": {"hi": "शिमला मिर्च", "base_qty": 3000, "unit_type": "weight"},
    "coriander_leaves": {"hi": "हरा धनिया", "base_qty": 2000, "unit_type": "weight"},
    "green_peas": {"hi": "हरा मटर (छीलवा कर देना)", "base_qty": 10000, "unit_type": "weight"},
    "potato": {"hi": "बड़े आलू", "base_qty": 40000, "unit_type": "weight"},
    "tomato": {"hi": "टमाटर देशी", "base_qty": 8000, "unit_type": "weight"},

    # ------------------ Spices, Oils & Cooking Liquids ------------------
    "garam_masala": {"hi": "गरम मसाला", "base_qty": 250, "unit_type": "weight"},
    "chaat_masala": {"hi": "चाट मसाला", "base_qty": 200, "unit_type": "weight"},
    "chana_masala": {"hi": "चना मसाला", "base_qty": 200, "unit_type": "weight"},
    "kitchen_king": {"hi": "किचन किंग मसाला", "base_qty": 200, "unit_type": "weight"},
    "cumin": {"hi": "जीरा", "base_qty": 250, "unit_type": "weight"},
    "red_chili_powder": {"hi": "लाल मिर्च", "base_qty": 2000, "unit_type": "weight"},
    "turmeric": {"hi": "हल्दी", "base_qty": 250, "unit_type": "weight"},
    "coriander_powder": {"hi": "धनिया पिसा", "base_qty": 500, "unit_type": "weight"},
    "whole_red_chili": {"hi": "खड़ी लाल मिर्च", "base_qty": 100, "unit_type": "weight"},
    "whole_coriander": {"hi": "खड़ा धनिया", "base_qty": 500, "unit_type": "weight"},
    "bay_leaf": {"hi": "तेज पान", "base_qty": 100, "unit_type": "weight"},
    "peanuts": {"hi": "मूंगफली दाना", "base_qty": 3000, "unit_type": "weight"},
    "sesame_seeds": {"hi": "तिल सफेद", "base_qty": 2000, "unit_type": "weight"},
    "refined_oil": {"hi": "रिफाइंड तेल", "base_qty": 7000, "unit_type": "volume"},
    "kasuri_methi": {"hi": "कस्तूरी मेथी", "base_qty": 100, "unit_type": "weight"},
    "kashmiri_chili": {"hi": "कश्मीरी मिर्च", "base_qty": 200, "unit_type": "weight"},
    "dry_coconut_powder": {"hi": "खोपरा बूरा", "base_qty": 1000, "unit_type": "weight"},
    "poppy_seeds": {"hi": "खसखस", "base_qty": 200, "unit_type": "weight"},
    "cooking_oil": {"hi": "कुकिंग ऑयल", "base_qty": 7000, "unit_type": "volume"},
    "water": {"hi": "पानी", "base_qty": 180000, "unit_type": "volume"},
    "curd": {"hi": "दही", "base_qty": 8000, "unit_type": "weight"},
    "tomato_ketchup": {"hi": "टोमैटो केचप", "base_qty": 500, "unit_type": "weight"},
    "chili_sauce": {"hi": "चिली सॉस", "base_qty": 500, "unit_type": "weight"},
    "asafoetida": {"hi": "हींग", "base_qty": 25, "unit_type": "weight"},

    # ------------------ NEW FOOD THALI & SWEET ITEMS ------------------
    "mawa_gulab_jamun": {"hi": "मावा (गुलाब जामुन)", "base_qty": 40000, "unit_type": "weight"},
    "mawa_barfi": {"hi": "बर्फी का मावा", "base_qty": 40000, "unit_type": "weight"},
    "wheat_flour": {"hi": "आटा (गेहूं का)", "base_qty": 70000, "unit_type": "weight"},
    "sugar": {"hi": "शक्कर", "base_qty": 80000, "unit_type": "weight"},
    "oil_for_puri": {"hi": "तेल (पूरी तलने के लिए)", "base_qty": 20000, "unit_type": "volume"},
    "saffron": {"hi": "केसर", "base_qty": 10, "unit_type": "weight"},
    "green_cardamom": {"hi": "हरी इलायची", "base_qty": 100, "unit_type": "weight"},
    "almond_flakes": {"hi": "बादाम कतरन", "base_qty": 250, "unit_type": "weight"},
    "pistachio_flakes": {"hi": "पिस्ता कतरन", "base_qty": 250, "unit_type": "weight"}
}


def format_quantity(grams_or_ml, unit_type="weight"):
    """Format base quantities (g/ml) into kg/Liter or g/ml."""
    if grams_or_ml >= 1000:
        val = grams_or_ml / 1000
        formatted_val = f"{int(val)}" if val.is_integer() else f"{val:.2f}"
        return f"{formatted_val} Liter" if unit_type == "volume" else f"{formatted_val} kg"
    else:
        formatted_val = f"{int(grams_or_ml)}" if grams_or_ml.is_integer() else f"{grams_or_ml:.1f}"
        return f"{formatted_val} ml" if unit_type == "volume" else f"{formatted_val} gram"


def get_scaled_ingredients(guest_count):
    """Calculates scaled ingredient requirements for a given guest count."""
    multiplier = guest_count / BASE_GUESTS
    scaled_list = []
    total_grams = 0.0

    for idx, (key, item_info) in enumerate(INGREDIENTS_REGISTRY.items(), start=1):
        raw_qty = item_info["base_qty"] * multiplier
        total_grams += raw_qty
        scaled_list.append({
            "index": idx,
            "item": item_info["hi"],
            "quantity": format_quantity(raw_qty, item_info["unit_type"])
        })

    total_kg = total_grams / 1000
    return scaled_list, total_kg


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        people = float(request.form.get('people', 1000))
        if people <= 0:
            people = 1000
    except ValueError:
        people = 1000

    scaled_data, total_kg = get_scaled_ingredients(people)

    return {
        "people": int(people),
        "total_kg": f"{total_kg:.2f} kg",
        "data": scaled_data
    }


@app.route('/download-pdf', methods=['POST'])
def download_pdf():
    try:
        people = int(request.form.get('people', 1000))
    except ValueError:
        people = 1000

    scaled_data, total_kg = get_scaled_ingredients(people)

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    elements = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=18, alignment=1)
    sub_style = ParagraphStyle('SubStyle', parent=styles['Normal'], fontSize=11, alignment=1, textColor=colors.HexColor("#555555"))

    elements.append(Paragraph("<b>Catering Management Calculator</b>", title_style))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph(f"Full Menu & Thali | Base Standard: {BASE_GUESTS} Guests | Total Guests: <b>{people}</b>", sub_style))
    elements.append(Spacer(1, 15))

    table_data = [["S.No.", "Item Name (सामान)", "Quantity (मात्रा)"]]
    for row in scaled_data:
        table_data.append([str(row["index"]), row["item"], row["quantity"]])

    table_data.append(["-", "कुल वजन (Total Weight)", f"{total_kg:.2f} kg"])

    t = Table(table_data, colWidths=[50, 300, 150])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#ff6b35")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#dddddd")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor("#f8f9fa")]),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#2b2d42")),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.white),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))

    elements.append(t)
    doc.build(elements)
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"Catering_Thali_List_{people}_People.pdf",
        mimetype='application/pdf'
    )


if __name__ == '__main__':
    app.run(debug=True)