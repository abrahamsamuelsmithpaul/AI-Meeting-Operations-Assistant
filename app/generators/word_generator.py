from docx import Document


class WordGenerator:

    def generate(self, analysis, filename):

        doc = Document()

        doc.add_heading("AI Generated Minutes of Meeting", level=1)

        doc.add_heading("Meeting Information", level=2)

        doc.add_paragraph(
            f"Meeting Type: {analysis.meeting_type.meeting_type}"
        )

        doc.add_paragraph(
            f"Meeting Objective: {analysis.summary.meeting_objective}"
        )

        doc.add_heading("Executive Summary", level=2)

        doc.add_paragraph(
            analysis.summary.executive_summary
        )

        doc.add_heading("Technical Summary", level=2)

        doc.add_paragraph(
            analysis.summary.technical_summary
        )

        doc.add_heading("Business Summary", level=2)

        doc.add_paragraph(
            analysis.summary.business_summary
        )

        doc.add_heading("Key Decisions", level=2)

        for decision in analysis.decisions.decisions:
            doc.add_paragraph(
                decision.decision,
                style="List Bullet"
            )

        doc.add_heading("Action Items", level=2)

        table = doc.add_table(rows=1, cols=4)

        table.style = "Table Grid"

        hdr = table.rows[0].cells

        hdr[0].text = "Owner"
        hdr[1].text = "Task"
        hdr[2].text = "Deadline"
        hdr[3].text = "Priority"

        for item in analysis.action_items.action_items:

            row = table.add_row().cells

            row[0].text = item.owner
            row[1].text = item.task
            row[2].text = item.deadline
            row[3].text = item.priority

        doc.add_heading("Risks", level=2)

        for risk in analysis.risks.risks:

            doc.add_paragraph(
                f"{risk.risk} ({risk.severity})",
                style="List Bullet"
            )

        doc.add_heading("Named Entities", level=2)

        doc.add_paragraph(
            "People: " +
            ", ".join(analysis.entities.people)
        )

        doc.add_paragraph(
            "Applications: " +
            ", ".join(analysis.entities.applications)
        )

        doc.add_paragraph(
            "Topics: " +
            ", ".join(analysis.entities.topics)
        )

        doc.add_heading("Calendar Events", level=2)

        for event in analysis.calendar_events.events:

            doc.add_paragraph(
                f"{event.title} ({event.date})",
                style="List Bullet"
            )

        if isinstance(filename, str):
            doc.save(filename)
        else:
            doc.save(filename)
            filename.seek(0)
