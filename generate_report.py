import csv
import json
from datetime import datetime, timezone
from pathlib import Path


def main():
    # Store generated files in the output folder.
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Sample data for this learning exercise.
    students = [
        {"name": "Ram", "subject": "Computer Science", "score": 85},
        {"name": "Sita", "subject": "Computer Science", "score": 92},
        {"name": "Hari", "subject": "Computer Science", "score": 78},
    ]

    average_score = sum(student["score"] for student in students) / len(students)

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_students": len(students),
        "average_score": round(average_score, 2),
        "students": students,
    }

    # 1. Plain-text report
    txt_path = output_dir / "report.txt"
    with txt_path.open("w", encoding="utf-8") as file:
        file.write("STUDENT SCORE REPORT\n")
        file.write("====================\n")
        file.write(f"Generated (UTC): {report['generated_at_utc']}\n")
        file.write(f"Total students: {report['total_students']}\n")
        file.write(f"Average score: {report['average_score']}\n\n")
        for student in students:
            file.write(
                f"{student['name']}: {student['score']} "
                f"({student['subject']})\n"
            )

    # 2. JSON report
    json_path = output_dir / "report.json"
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)
        file.write("\n")

    # 3. CSV report
    csv_path = output_dir / "report.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "subject", "score"],
        )
        writer.writeheader()
        writer.writerows(students)

    # 4. Execution log, also included in the artifact
    log_path = output_dir / "execution.log"
    with log_path.open("w", encoding="utf-8") as file:
        file.write("Report generation completed successfully.\n")
        file.write(f"Generated {len(students)} student records.\n")
        file.write(f"Average score: {average_score:.2f}\n")

    print("Report generation completed!")
    print(f"Total students: {len(students)}")
    print(f"Average score: {average_score:.2f}")
    print("Generated files:")
    for path in sorted(output_dir.iterdir()):
        print(f"- {path}")


if __name__ == "__main__":
    main()
