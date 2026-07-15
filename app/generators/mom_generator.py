from pathlib import Path


class MOMGenerator:
    """
    Generates a professional Minutes of Meeting (MOM)
    from the structured MeetingWorkflowResult.
    """

    def __init__(self):

        template_path = (
            Path(__file__).resolve().parents[1]
            / "templates"
            / "mom_template.md"
        )

        self.template = template_path.read_text(
            encoding="utf-8"
        )

    def generate(self, analysis):

        report = self.template

        report = report.replace(
            "{meeting_type}",
            analysis.meeting_type.meeting_type
        )

        report = report.replace(
            "{meeting_objective}",
            analysis.summary.meeting_objective
        )

        report = report.replace(
            "{executive_summary}",
            analysis.summary.executive_summary
        )

        report = report.replace(
            "{technical_summary}",
            analysis.summary.technical_summary
        )

        report = report.replace(
            "{business_summary}",
            analysis.summary.business_summary
        )

        report = report.replace(
            "{decisions}",
            self._format_decisions(analysis.decisions)
        )

        report = report.replace(
            "{action_items}",
            self._format_action_items(analysis.action_items)
        )

        report = report.replace(
            "{risks}",
            self._format_risks(analysis.risks) if analysis.risks else "No risks."
        )

        report = report.replace(
            "{people}",
            ", ".join(analysis.entities.people) if analysis.entities else ""
        )

        report = report.replace(
            "{applications}",
            ", ".join(analysis.entities.applications) if analysis.entities else ""
        )

        report = report.replace(
            "{topics}",
            ", ".join(analysis.entities.topics) if analysis.entities else ""
        )

        report = report.replace(
            "{calendar_events}",
            self._format_calendar_events(analysis.calendar_events) if analysis.calendar_events else "No calendar events."
        )

        return report

    def _format_decisions(self, decisions):

        if not decisions.decisions:
            return "No decisions."

        lines = []

        for item in decisions.decisions:

            lines.append(
                f"• {item.decision}"
            )

        return "\n".join(lines)

    def _format_action_items(self, action_items):

        if not action_items.action_items:
            return "No action items."

        lines = []

        for item in action_items.action_items:

            lines.append(
                f"• {item.owner} -> {item.task} (Due: {item.deadline})"
            )

        return "\n".join(lines)

    def _format_risks(self, risks):

        if not risks or not risks.risks:
            return "No risks."

        lines = []

        for item in risks.risks:

            lines.append(
                f"• {item.risk} [{item.severity}]"
            )

        return "\n".join(lines)

    def _format_calendar_events(self, events):

        if not events.events:
            return "No calendar events."

        lines = []

        for item in events.events:

            lines.append(
                f"• {item.title} ({item.date})"
            )

        return "\n".join(lines)
