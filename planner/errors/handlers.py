

@app.exception_handler(LoginRequiredError)
def login_required_error_handle(request:Request, ex:LoginRequiredError):
    print("LoginRequiredError exeption_handler")
    return RedirectResponse("/user/login", status_code=status.HTTP_303_SEE_OTHER)

