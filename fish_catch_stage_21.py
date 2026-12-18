# === Stage 21: Месячный отчёт ===
# Project: FishCatch
from datetime import date, timedelta


class MonthlyReport:
    def __init__(self, year, month):
        self.year = year
        self.month = month
        self.catches = []

    def add_catch(self, catch):
        if self._is_in_month(catch.date):
            self.catches.append(catch)

    def _is_in_month(self, target_date):
        return target_date.year == self.year and target_date.month == self.month

    @property
    def days_in_month(self):
        return self._days_in_month(self.year, self.month)

    @staticmethod
    def _days_in_month(year, month):
        last_day = date(year, month, 1) + timedelta(days=MonthlyReport._days_in_month(year, month) - 1)
        while last_day.month != month:
            last_day -= timedelta(days=1)
        return last_day.day

    @property
    def total_catches(self):
        return len(self.catches)

    @property
    def total_weight(self):
        return sum(catch.weight for catch in self.catches)

    @property
    def average_weight(self):
        if not self.catches:
            return 0.0
        return self.total_weight / self.total_catches

    @property
    def largest_catch(self):
        if not self.catches:
            return None
        return max(self.catches, key=lambda c: c.weight)

    def previous_month_report(self):
        prev_year = self.year
        prev_month = self.month - 1
        if prev_month < 1:
            prev_month = 12
            prev_year -= 1
        return MonthlyReport(prev_year, prev_month)

    def comparison(self, previous_report):
        return {
            'previous_total': previous_report.total_catches,
            'previous_weight': previous_report.total_weight,
            'previous_average': previous_report.average_weight,
            'previous_days': previous_report.days_in_month,
            'current_total': self.total_catches,
            'current_weight': self.total_weight,
            'current_average': self.average_weight,
            'current_days': self.days_in_month,
            'catches_delta': self.total_catches - previous_report.total_catches,
            'weight_delta': self.total_weight - previous_report.total_weight,
            'average_delta': self.average_weight - previous_report.average_weight,
            'catches_growth': self._growth(self.total_catches, previous_report.total_catches),
            'weight_growth': self._growth(self.total_weight, previous_report.total_weight),
            'average_growth': self._growth(self.average_weight, previous_report.average_weight),
        }

    @staticmethod
    def _growth(current, previous):
        if previous == 0:
            return None if current == 0 else float('inf')
        return (current - previous) / previous * 100
