from model.brace_checker_model import BraceCheckerModel

class CheckerController:
    def __init__(self, view):
        self.view = view
        self.model = BraceCheckerModel()

    def check_text(self):
        text = self.view.get_input_text()
        result = self.model.is_balanced(text)
        if result:
            self.view.display_result("La expresión está balanceada ✅")
        else:
            self.view.display_result("La expresión NO está balanceada ❌")