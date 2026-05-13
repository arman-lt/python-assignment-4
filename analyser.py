class Report:
    """
    Task 4 — Association (USES-A).
    Report USES-A DataAnalyser and USES-A ResultSaver.
    It does NOT inherit from either class.
    """

    def __init__(self, analyser, saver):
        self.analyser = analyser   # USES-A DataAnalyser (or child)
        self.saver = saver         # USES-A ResultSaver

    def generate(self):
        """Run the full pipeline: analyse → print → save."""
        print("Generating report...")
        self.analyser.analyse()
        self.analyser.print_results()
        self.saver.save_json()
        print("Report complete.")

    def __str__(self):
        return f"Report: using {self.analyser.__class__.__name__}"
