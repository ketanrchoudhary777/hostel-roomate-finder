"""Bennett Hostel Roommate Finder — educational local prototype.
Run: python roommate_finder.py
Uses only the Python standard library. Profiles live in roommate_data.json.
Room placement is a DEMO SUGGESTION, not an official hostel allocation.
"""
from dataclasses import dataclass, asdict
from pathlib import Path
import json, re

DATA_FILE = Path(__file__).with_name('roommate_data.json')
BLOCKS = [f'C{i}' for i in range(1, 13)]  # boys' hostel blocks only
COURSES = ['Computer Science Engineering (CSE)', 'CSE - Artificial Intelligence', 'CSE - AI and Machine Learning', 'CSE - Data Science', 'CSE - Cyber Security', 'Electronics and Communication Engineering (ECE)', 'Mechanical Engineering', 'Biotechnology', 'Civil Engineering', 'BBA', 'B.Com', 'BA', 'BA LLB', 'BBA LLB', 'Other']
ROOM_CAPACITY = 3

@dataclass
class Student:
    name: str
    mobile: str
    course: str
    batch: int                  # numeric cohort/batch, 1–60 (not admission year)
    hobbies: str
    food: str                  # veg / non-veg
    block: str                 # C1 through C12
    floor: int
    room: int                  # floor-coded room: floor * 100 + room index, e.g. 302

def load_students():
    if DATA_FILE.exists():
        try: return [Student(**x) for x in json.loads(DATA_FILE.read_text(encoding='utf-8'))]
        except (ValueError, TypeError): print('Saved data could not be read; starting with an empty list.')
    return []

def save_students(students):
    DATA_FILE.write_text(json.dumps([asdict(s) for s in students], indent=2), encoding='utf-8')

def ask_int(prompt, low, high):
    while True:
        try:
            n=int(input(prompt))
            if low <= n <= high: return n
        except ValueError: pass
        print(f'Enter a whole number from {low} to {high}.')

def ask_choice(prompt, choices):
    while True:
        v=input(prompt).strip().casefold()
        for choice in choices:
            if v == choice.casefold(): return choice
        print('Choose one of: ' + ', '.join(choices))

def compatible(a,b):
    """Hard rules: boys' blocks only; same block, floor, course, batch no., and food."""
    return (a.block==b.block and a.floor==b.floor and
            a.course.casefold()==b.course.casefold() and
            a.batch==b.batch and a.food==b.food)

def hobby_score(a,b):
    x={h.strip().casefold() for h in a.hobbies.split(',') if h.strip()}
    y={h.strip().casefold() for h in b.hobbies.split(',') if h.strip()}
    return len(x & y)/max(1,len(x | y))

def add_student(students):
    print('\nBENNETT HOSTEL ROOMMATE FINDER — create a profile')
    print('Boys-only classroom prototype for Bennett University C1-C12 hostel blocks. Status is self-declared.')
    if input('Are you a male Bennett student eligible for C1-C12? (yes/no): ').strip().lower()!='yes':
        print('This prototype is for male students eligible for C1-C12.'); return
    name=input('Name / preferred name: ').strip()
    if not name: print('Name cannot be blank.'); return
    mobile=re.sub(r'\D','',input('Indian mobile number (kept private in results): '))
    if mobile.startswith('91') and len(mobile)==12: mobile=mobile[2:]
    if len(mobile)!=10 or mobile[0] not in '6789': print('Enter a valid 10-digit Indian mobile number.'); return
    if any(s.mobile==mobile for s in students): print('That number already has a profile.'); return
    print('Courses:')
    for i, course_name in enumerate(COURSES, 1): print(f'{i}. {course_name}')
    course_choice=ask_int('Choose course number: ',1,len(COURSES))
    course=COURSES[course_choice-1]
    if course=='Other':
        course=input('Enter your course name: ').strip()
        if not course: print('Course is required.'); return
    batch=ask_int('Batch number (1-60; do not enter year): ',1,60)
    hobbies=input('Hobbies, comma-separated: ').strip()
    food=ask_choice('Food preference (veg/nonveg): ',['veg','nonveg'])
    block=ask_choice('Hostel block (C1-C12): ',BLOCKS)
    floor=ask_int('Floor number (1-9): ',1,9)
    room_count=ask_int('Number of rooms on this floor (10-12): ',10,12)
    # Join an existing compatible room with vacancy, preferring shared hobbies.
    occupants={}
    for s in students:
        if s.block==block and s.floor==floor:
            occupants.setdefault(s.room,[]).append(s)
    eligible=[]
    probe=Student(name,mobile,course,batch,hobbies,food,block,floor,1)
    for room, group in occupants.items():
        if len(group)<ROOM_CAPACITY and all(compatible(probe,member) for member in group):
            affinity=sum(hobby_score(probe,member) for member in group)/len(group)
            eligible.append((affinity,room))
    if eligible:
        eligible.sort(key=lambda z:(z[0],-z[1]),reverse=True)
        room=eligible[0][1]
        print(f'Best-fit room suggestion: {block}, floor {floor}, room {room}.')
    else:
        free=[floor*100+r for r in range(1,room_count+1) if floor*100+r not in occupants]
        if not free:
            print('No empty room slot in this floor in the local demo. Choose another floor or contact hostel administration.')
            return
        room=free[0]
        print(f'No compatible room group had space; suggested new group: {block}, floor {floor}, room {room}.')
    print('This is only a demo suggestion; confirm all room changes with hostel administration.')
    students.append(Student(name,mobile,course,batch,hobbies,food,block,floor,room))
    save_students(students)
    print('Profile saved. Mobile number is not shown to other users in match results.')

def find_group(students):
    if not students: print('No student profiles yet.'); return
    for i,s in enumerate(students,1):
        print(f'{i}. {s.name} | {s.course} | batch {s.batch} | {s.block} floor {s.floor} room {s.room}')
    try: me=students[ask_int('Select your profile: ',1,len(students))-1]
    except (ValueError,IndexError): return
    group=[s for s in students if s is not me and s.block==me.block and s.floor==me.floor and s.room==me.room]
    group.sort(key=lambda s:hobby_score(me,s),reverse=True)
    print(f'\nRoom group suggestion for {me.name}: {me.block}, floor {me.floor}, room {me.room} (maximum {ROOM_CAPACITY} students)')
    if not group: print('No roommates in this suggested room yet.')
    for s in group:
        overlap=sorted({h.strip().casefold() for h in me.hobbies.split(',') if h.strip()} & {h.strip().casefold() for h in s.hobbies.split(',') if h.strip()})
        print(f'- {s.name} | {s.course}, batch {s.batch} | {s.food} | shared hobbies: {", ".join(overlap) or "none listed"}')
    print('Mobile numbers are private. Contact details require the student’s explicit consent.')

def delete_profile(students):
    if not students: print('No profiles to delete.'); return
    for i,s in enumerate(students,1): print(f'{i}. {s.name} | {s.course} | {s.block} room {s.room}')
    idx=ask_int('Choose profile to delete: ',1,len(students))-1
    if input(f'Delete {students[idx].name}? (yes/no): ').strip().lower()=='yes':
        students.pop(idx); save_students(students); print('Profile deleted from local data.')

def main():
    students=load_students()
    while True:
        print('\n=== BENNETT HOSTEL ROOMMATE FINDER ===\n1. Add student profile / suggest room group\n2. View roommate group\n3. Delete profile\n4. Exit')
        choice=input('Choose 1-4: ').strip()
        if choice=='1': add_student(students)
        elif choice=='2': find_group(students)
        elif choice=='3': delete_profile(students)
        elif choice=='4': print('Goodbye. Confirm any room change with hostel administration.'); break
        else: print('Choose 1, 2, 3, or 4.')
if __name__=='__main__': main()
