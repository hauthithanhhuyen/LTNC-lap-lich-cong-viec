class Job:
    def __init__(self, name, start_str, end_str):
        self.name = name
        self.start_str = start_str
        self.end_str = end_str
        self.start_minutes = self._parse_time(start_str)
        self.end_minutes = self._parse_time(end_str)

    def _parse_time(self, time_str):
        h, m = map(int, time_str.split(':'))
        return h * 60 + m

    @staticmethod
    def format_time(minutes):
        h = minutes // 60
        m = minutes % 60
        return f"{h:02d}:{m:02d}"