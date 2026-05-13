from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import SleepAnalyser, GpaAnalyser

def main():
    fm = FileManager('students.csv')
    if not fm.check_file():
        return
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    print("Running all analysers:")
    analysers = [SleepAnalyser(dl.students), GpaAnalyser(dl.students[:10])]
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()
        print()

    saver = ResultSaver({}, 'output/result.json')
    report = Report(analysers[0], saver)
    report.generate()

if __name__ == "__main__":
    main()
