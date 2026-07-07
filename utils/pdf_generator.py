from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib import colors

from reportlab.lib.units import inch

def generate_pdf(
    patient,
    prediction,
    probability
):
        doc = SimpleDocTemplate(
        "patient_report.pdf"
    )

        styles = getSampleStyleSheet()

        story = []
        story.append(

            Paragraph(

                "<b>Healthcare Disease Prediction Report</b>",

                styles["Title"]

            )

        )

        story.append(Spacer(1,0.3*inch))

        story.append(

            Paragraph(

                "<b>Patient Information</b>",

                styles["Heading2"]

            )

        )
        data = [

            ["Name",patient["name"]],

            ["Age",patient["age"]],

            ["BMI",patient["bmi"]],

            ["Prediction",

            prediction],

            ["Risk",

            f"{probability*100:.2f}%"]

        ]
        table = Table(data)
        table.setStyle(

            TableStyle([

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("BACKGROUND",(0,0),(-1,0),colors.lightblue),

                ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                ("BOTTOMPADDING",(0,0),(-1,0),10),

                ("BACKGROUND",(0,1),(-1,-1),colors.beige)

            ])

        )
        story.append(table)

        story.append(Spacer(1,0.3*inch))
        story.append(

        Paragraph(

        "<b>Recommendations</b>",

        styles["Heading2"]

        )

        )
        recommendations = [

        "Exercise regularly",

        "Eat healthy food",

        "Drink enough water",

        "Avoid sugary beverages",

        "Consult your doctor"

        ]
        for item in recommendations:

            story.append(

                Paragraph(

                    "• "+item,

                    styles["BodyText"]

                )

            )
            story.append(

            Spacer(1,0.4*inch)

            )

            story.append(

            Paragraph(

            "Generated using Healthcare Disease Prediction System",

            styles["Italic"]

            )

            )
            doc.build(story)
            return "patient_report.pdf"
