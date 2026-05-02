from pathlib import Path  # for object-oriented file handling
import shutil  # used to access files and edit them

# taking file location
f = "C:/Users/Charan Kuppili/Uni/Programming/Python/Project/Python-Case-Study/FileSorter"

# making path object
folder = Path(f"{f}")

print("""
1: Sort
2: Rename
3: Remove files
4: Zipping folders
""")

func = int(input("Enter the task: "))

# File sorting
if func == 1:

    # noting the final locations
    pdf = Path(f"{f}/PDF")
    txt = Path(f"{f}/TXT")
    docx = Path(f"{f}/DOCX")
    py = Path(f"{f}/PY")

    print()

    for item in folder.iterdir():  # .iterdir gives an iterable of files in the given path
        if item.is_file():
            if item.suffix == ".pdf":
                print(f"{item.stem} is PDF")
                init = folder.joinpath(item.name)
                shutil.move(init, pdf)

            elif item.suffix == ".docx":
                print(f"{item.stem} is DOCX")
                init = folder.joinpath(item.name)
                shutil.move(init, docx)

            elif item.suffix == ".txt":
                print(f"{item.stem} is TXT")
                init = folder.joinpath(item.name)
                shutil.move(init, txt)

            elif item.suffix == ".py":
                print(f"{item.stem} is Python")
                init = folder.joinpath(item.name)
                shutil.move(init, py)

            else:
                print("None")

    print("\nFiles sorted")

# File renaming
elif func == 2:
    org = input("Enter file to be renamed: ")
    new = input("Enter the new file name: ")

    opath = Path(f"{f}/{org}")
    npath = opath.with_name(f"{new}")

    shutil.move(opath, npath)
    print(f"Renamed {org} to {new}")

# File removal
elif func == 3:
    org = input("Enter the file/folder: ")
    path = folder.joinpath(org)

    if path.exists() and path.is_file():
        path.unlink()
        print("File removed")

    elif path.exists() and path.is_dir():
        shutil.rmtree(path)
        print("Folder removed")

    else:
        print("No file found")

# File zipping
elif func == 4:
    name = input("Enter the folder to be zipped: ")
    path = folder.joinpath(name)

    shutil.make_archive(path, "zip", name)
    print("Folder Zipped")