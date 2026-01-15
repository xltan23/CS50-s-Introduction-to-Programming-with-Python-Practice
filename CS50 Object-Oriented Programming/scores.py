class Scores():
    def __init__(self, accuracy, presentation):
        self.accuracy = accuracy
        self.presentation = presentation

    def __str__(self):
        return f"Accuracy: {self.accuracy}, Presentation: {self.presentation}"
    
    # Overloads the + operator
    def __add__(self, other):
        total_accuracy = self.accuracy + other.accuracy
        total_presentation = self.presentation + other.presentation
        return Scores(total_accuracy/2, total_presentation/2)
    
koryo = Scores(2.2, 3.9)
taebaek = Scores(2.5, 4.2)

print(taebaek+koryo)