# ================= FINAL FIXED VERSION =================
# FULL ENTIRE MODIFIED APP.PY

import mysql.connector
from flask import Flask, render_template, request, jsonify, send_file
import webbrowser

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors

app = Flask(__name__)

# ================= DATABASE =================

def get_db_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Suryasql@426",
        database="aqua_average_calculator"
    )

# ================= HOME =================

@app.route('/')
def index():

    return render_template('index.html')

# ================= CALCULATE =================

@app.route('/calculate', methods=['POST'])
def calculate():

    try:

        data = request.json

        raw_weight = data.get(
            'strub_weight',
            35
        )

        if raw_weight == "" or raw_weight is None:

            raw_weight = 35

        tub_weight = float(raw_weight)

        tubs = data.get(
            'strubs',
            []
        )

        fish_summary = {

            "Rohu": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            },

            "Katla": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            },

            "Grass": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            },

            "RB": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            },

            "KB": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            },

            "MIX": {
                "strubs": 0,
                "pieces": 0,
                "weight": 0,
                "average": 0
            }

        }

        total_tubs = 0
        total_pieces = 0
        total_weight = 0

        for item in tubs:

            raw_pieces = item.get(
                'pieces',
                0
            )

            if raw_pieces == "" or raw_pieces is None:

                raw_pieces = 0

            pieces = int(raw_pieces)

            fish_type = item.get(
                'fish_type',
                'Rohu'
            )

            if fish_type not in fish_summary:

                continue

            fish_summary[fish_type]["strubs"] += 1
            fish_summary[fish_type]["pieces"] += pieces
            fish_summary[fish_type]["weight"] += tub_weight

            total_tubs += 1
            total_pieces += pieces
            total_weight += tub_weight

        for fish in fish_summary:

            fish_pieces = fish_summary[fish]["pieces"]

            fish_weight = fish_summary[fish]["weight"]

            if fish_pieces == 0:

                avg = 0

            else:

                avg = round(
                    fish_weight / fish_pieces,
                    4
                )

            fish_summary[fish]["average"] = avg

        return jsonify({

            "success": True,
            "fish_summary": fish_summary,
            "total_strubs": total_tubs,
            "total_weight": round(total_weight, 2),
            "total_pieces": total_pieces

        })

    except Exception as e:

        print("CALCULATE ERROR:", e)

        return jsonify({

            "success": False,
            "error": str(e)

        })

# ================= SAVE RECORD =================

@app.route('/save-record', methods=['POST'])
def save_record():

    try:

        return jsonify({
            "success": True
        })

    except Exception as e:

        print("SAVE ERROR:", e)

        return jsonify({
            "success": False,
            "error": str(e)
        })

# ================= DOWNLOAD REPORT =================

@app.route('/download-report', methods=['POST'])
def download_report():

    try:

        data = request.json

        buyer_name = data.get(
            'buyer_name',
            ''
        )

        place_name = data.get(
            'place_name',
            ''
        )

        sale_date = data.get(
            'sale_date',
            ''
        )

        tub_weight = float(
            data.get(
                'strub_weight',
                35
            )
        )

        tubs = data.get(
            'strubs',
            []
        )

        fish_summary = data.get(
            'fish_summary',
            {}
        )

        pdf_path = "fish_report.pdf"

        c = canvas.Canvas(
            pdf_path,
            pagesize=landscape(A4)
        )

        width, height = landscape(A4)

        # ================= HEADER =================

        c.setFont(
            "Helvetica-Bold",
            18
        )

        c.setFillColorRGB(0, 0.5, 0)

        c.drawCentredString(
            width / 2,
            height - 20,
            "Fish Average Calculation"
        )

        c.setFillColor(colors.black)

        c.rect(
            15,
            height - 60,
            width - 30,
            28
        )

        c.setFont(
            "Helvetica",
            9
        )

        c.drawString(
            25,
            height - 45,
            f"Seller : {buyer_name}"
        )

        c.drawString(
            210,
            height - 45,
            f"Place : {place_name}"
        )

        c.drawString(
            410,
            height - 45,
            f"Tub Weight : {tub_weight}"
        )

        c.drawString(
            620,
            height - 45,
            f"Date : {sale_date}"
        )

        # ================= SETTINGS =================

        headers = [
            "Tub",
            "R",
            "K",
            "G",
            "RB",
            "KB",
            "M"
        ]

        box_width = 185
        box_height = 395

        row_height = 7.5

        x_positions = [
            18,
            212,
            406,
            600
        ]

        start_y = height - 75

        header_positions = [
            5,
            42,
            65,
            88,
            112,
            140,
            168
        ]

        fish_map = {
            "Rohu": 1,
            "Katla": 2,
            "Grass": 3,
            "RB": 4,
            "KB": 5,
            "MIX": 6
        }

        # ================= DRAW SECTION =================

        def draw_section_box(
            x,
            start_num,
            end_num
        ):

            c.rect(
                x,
                start_y - box_height,
                box_width,
                box_height
            )

            c.line(
                x,
                start_y - 20,
                x + box_width,
                start_y - 20
            )

            verticals = [
                35,
                58,
                81,
                104,
                132,
                160
            ]

            for v in verticals:

                c.line(
                    x + v,
                    start_y,
                    x + v,
                    start_y - box_height
                )

            c.setFont(
                "Helvetica-Bold",
                7
            )

            for h_index, h in enumerate(headers):

                c.drawString(
                    x + header_positions[h_index],
                    start_y - 14,
                    h
                )

            current_y = start_y - 28

            c.setFont(
                "Helvetica",
                7
            )

            for tub_no in range(
                start_num,
                end_num + 1
            ):

                c.drawString(
                    x + 5,
                    current_y,
                    str(tub_no)
                )

                if tub_no <= len(tubs):

                    item = tubs[tub_no - 1]

                    fish_type = item.get(
                        'fish_type',
                        ''
                    )

                    pieces = str(
                        item.get(
                            'pieces',
                            ''
                        )
                    )

                    if fish_type in fish_map:

                        pos = fish_map[fish_type]

                        c.setFillColor(colors.blue)

                        c.drawString(
                            x + header_positions[pos],
                            current_y,
                            pieces
                        )

                        c.setFillColor(colors.black)

                c.line(
                    x,
                    current_y - 1,
                    x + box_width,
                    current_y - 1
                )

                current_y -= row_height

        # ================= PAGE 1 =================

        draw_section_box(x_positions[0], 1, 50)
        draw_section_box(x_positions[1], 51, 100)
        draw_section_box(x_positions[2], 101, 150)
        draw_section_box(x_positions[3], 151, 200)

        # ================= PAGE 2 =================

        c.showPage()

        draw_section_box(x_positions[0], 201, 250)
        draw_section_box(x_positions[1], 251, 300)
        draw_section_box(x_positions[2], 301, 350)
        draw_section_box(x_positions[3], 351, 400)

        # ================= SUMMARY TABLE =================

        summary_y = 105

        c.rect(
            170,
            25,
            430,
            95
        )

        # vertical lines
        c.line(280, 25, 280, 120)
        c.line(390, 25, 390, 120)
        c.line(500, 25, 500, 120)

        c.setFont(
            "Helvetica-Bold",
            10
        )

        headers2 = [
            "Fish",
            "Tubs",
            "Pieces",
            "Avg"
        ]

        positions2 = [
            185,
            300,
            410,
            520
        ]

        for i, h in enumerate(headers2):

            c.drawString(
                positions2[i],
                summary_y,
                h
            )

        c.line(
            170,
            summary_y - 8,
            600,
            summary_y - 8
        )

        fish_order = [
            "Rohu",
            "Katla",
            "Grass",
            "RB",
            "KB",
            "MIX"
        ]

        current_y = summary_y - 18

        total_tubs = 0
        total_kg = 0

        c.setFont(
            "Helvetica",
            9
        )

        for fish in fish_order:

            values = fish_summary.get(
                fish,
                {
                    "strubs": 0,
                    "pieces": 0,
                    "average": 0
                }
            )

            total_tubs += values['strubs']

            total_kg += (
                values['strubs'] * tub_weight
            )

            c.drawString(
                positions2[0],
                current_y,
                fish
            )

            c.drawString(
                positions2[1],
                current_y,
                str(values['strubs'])
            )

            c.drawString(
                positions2[2],
                current_y,
                str(values['pieces'])
            )

            c.drawString(
                positions2[3],
                current_y,
                str(values['average'])
            )

            if fish != "MIX":

                c.line(
                    170,
                    current_y - 4,
                    600,
                    current_y - 4
                )

            current_y -= 12

        # ================= TOTAL BOX =================

        c.rect(
            630,
            25,
            120,
            95
        )

        c.setFont(
            "Helvetica-Bold",
            14
        )

        c.setFillColorRGB(0, 0.5, 0)

        # TOTAL TEXT
        c.drawCentredString(
            690,
            100,
            "TOTAL"
        )

        # TUBS TEXT
        c.drawCentredString(
            690,
            75,
            "TUBS"
        )

        c.setFillColor(colors.black)

        # TOP SEPARATOR LINE
        c.line(
            630,
            60,
            750,
            60
        )

        # TOTAL TUBS NUMBER
        c.setFont(
            "Helvetica-Bold",
            18
        )

        c.drawCentredString(
            690,
            48,
            str(total_tubs)
        )

        # KG SEPARATOR LINE
        c.line(
            630,
            38,
            750,
            38
        )

        # KG TEXT
        c.setFont(
            "Helvetica-Bold",
            10
        )

        c.drawCentredString(
            690,
            28,
            f"{int(total_kg)} KG"
        )

        # BOTTOM BORDER FIX
        c.line(
            630,
            25,
            750,
            25
        )

        # ================= SAVE PDF =================

        c.save()

        return send_file(
            pdf_path,
            as_attachment=True
        )

    except Exception as e:

        print("PDF ERROR:", e)

        return jsonify({
            "success": False,
            "error": str(e)
        })

# ================= RUN =================

if __name__ == '__main__':

    webbrowser.open(
        'http://127.0.0.1:5000'
    )

    app.run(debug=True)