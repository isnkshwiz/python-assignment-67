from analytics import (
    FileManager,
    DataLoader,
    ResultSaver,
    Report
)

from analytics.analyser import (
    TopStudentsAnalyser,
    DataAnalyser
)


def main():

    filepath = "global_university_students_performance_habits_10000 (1).csv"

    # File management
    fm = FileManager(filepath)

    try:
        fm.check_file()
        fm.create_output_folder()

    except Exception as e:
        print(e)
        return

    # Load data
    dl = DataLoader(filepath)
    dl.load()
    dl.preview()

    # Main analyser
    top_analyser = TopStudentsAnalyser(dl.students)

    # Polymorphism example
    analysers = [
        top_analyser,
        DataAnalyser(dl.students[:10])
    ]

    print("-" * 40)
    print("Running all analysers:")
    print("-" * 40)

    for analyser in analysers:
        print(analyser)
        analyser.analyse()
        analyser.print_results()

    # Report generation
    saver = ResultSaver({}, "output/result.json")

    report = Report(top_analyser, saver)
    report.generate()


if __name__ == "__main__":
    main()