from django.db import models

"""
This file contains custom queries to prevent duplicate queries, keep the code clean and etc.
"""


class News(models.QuerySet):
    def latest_article(self):
        return self.order_by('created_at')[:8]

    def interesting(self, limit=5):
        return self.order_by('-is_interesting')

    def visited_week(self):
        return self.order_by('views')

    def suggestion(self):
        return self.filter(is_suggestion=True)
