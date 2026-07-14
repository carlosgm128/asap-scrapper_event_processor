from playwright.async_api import async_playwright
from playwright.sync_api import sync_playwright, Playwright

from model.EventExecutorABC import EventExecutorABC
from model.Event import Event
from utils.logger import logger

class AshbyDashboardScrapper(EventExecutorABC):

    _processor_name = "scrap_ashly_board"

    @logger
    def process_event(self, event: Event):
        extract_website_data = self._extract_event_data(event)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(extract_website_data.get("dashboard_url", None))

    def who_am_i(self):
        return self._processor_name


    @logger
    def _extract_event_data(self, payload: Event) -> dict:
        return {
            "dashboard_url": "https://www.ashlyboard.com/dashboard",
        }


if __name__ == "__main__":
    processor = AshbyDashboardScrapper()
    processor.process_event(Event(event_type='scrap_ashly_board'))