import json

class ResultSaver:
    def __init__(self, result_data, filepath="output/result.json"):
        self.result_data = result_data
        self.filepath = filepath

    def save_json(self):
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump(self.result_data, f, indent=4)
            print(f"Result saved to {self.filepath}")
        except Exception as e:
            print(f"Error saving file: {e}")
