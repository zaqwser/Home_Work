from playwright.sync_api import sync_playwright
from config import BASE_URL, EMAIL, PASSWORD
from pages import DashboardPage

def before_all(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False, slow_mo=300)

def before_scenario(context, scenario):
    context.page = context.browser.new_page()
    context.dashboard = DashboardPage(context.page)

def after_scenario(context, scenario):
    context.page.close()

def after_all(context):
    context.browser.close()
    context.playwright.stop()
