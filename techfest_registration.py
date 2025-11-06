#MIDTERM EXAM
#Welcome Message

print("Welcome to SMIT TechFest!")
print("Event organized by Vincent Angelus Dantes of APPDAET BTCS1")

#Task 1: Registration Setup

participant_count = int(input("\nHow many participants will register? "))

if participant_count <= 0:
    print("Invalid number of participants.")
    exit()
else:

#Task 2: Collect Participant Information

    participants = []

    for i in range(participant_count):
        name = input("Enter participant name: ")
        track = input("Enter chosen track: ")
        participants.append({"name": name, "track": track})

    print("\nRegistered participants:")
    for i, participant in enumerate(participants, start=1):
        print(f"{i}. {participant['name']} - {participant['track']}")

#Task 3: Track Diversity Report

    unique_tracks = set()

    for participant in participants:
        unique_tracks.add(participant['track'])

    print("\nTracks offered in this event:")

    if len(unique_tracks) < 2:
        print("Not enough variety in tracks.")
    else:
        print(", ".join(unique_tracks))

#Task 4: Duplicate Name Detection

    registered_participants = set()
    duplicates = False

    for participant in participants:
        name = participant['name']
        if name in registered_participants:
            print(f"\nDuplicate name found: {name}")
            duplicates = True
            break
        else:
            registered_participants.add(name)
    if not duplicates:
        print("\nNo duplicate names.")

#Task 5: Track Summary Report

    print("\nParticipants per track: ")

    track_summary = {}
    for participant in participants:
        track = participant["track"]
        if track in track_summary:
            track_summary[track] += 1
        else:
            track_summary[track] = 1

    for track, count in track_summary.items():
        print(f"{track}: {count}")