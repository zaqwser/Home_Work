from behave import given, when, then

@given("I am logged in")
def step_impl(context):
    context.dashboard.login()

@when("I open the Reports page")
def step_impl(context):
    context.dashboard.go_to_reports()

@then("I should see the Reports section")
def step_impl(context):
    context.dashboard.verify_reports()

@when("I open the Invoices page")
def step_impl(context):
    context.dashboard.go_to_invoices()

@then("I should see the Invoices section")
def step_impl(context):
    context.dashboard.verify_invoices()

@when("I open the Home page")
def step_impl(context):
    context.dashboard.go_to_home()

@then("I should see the Home dashboard")
def step_impl(context):
    context.dashboard.verify_home()
