from config import BASE_URL, EMAIL, PASSWORD

class DashboardPage:
    def __init__(self, page):
        self.page = page

    def login(self):
        self.page.goto(BASE_URL)
        self.page.fill('input[name="email"]', EMAIL)
        self.page.fill('input[name="password"]', PASSWORD)
        self.page.click("button.submit-btn")
        self.page.wait_for_timeout(5000)

    def go_to_reports(self):
        self.page.goto("https://myezra-staging.ezra.com/reports")

    def verify_reports(self):
        self.page.wait_for_timeout(2000)
        self.page.get_by_text("Each section displays the highest risk score.").wait_for(
            state="visible",
            timeout=5000
        )

    def go_to_invoices(self):
        self.page.goto("https://myezra-staging.ezra.com/invoices")

    def verify_invoices(self):
        self.page.wait_for_timeout(2000)
        self.page.locator("div.invoices").wait_for(
            state="visible",
            timeout=5000,
        )

    def go_to_home(self):
        self.page.goto("https://myezra-staging.ezra.com/home")

    def verify_home(self):
        self.page.wait_for_timeout(2000)
        self.page.locator("div.member-tasks--header.section-header", has_text="My Tasks").wait_for(
            state="visible",
            timeout=5000
        )
