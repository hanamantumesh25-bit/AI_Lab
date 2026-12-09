def vacuum_cleaner():
    # 0 = Clean, 1 = Dirty
    rooms = {'A': 1, 'B': 1}
    location = 'A'
    cost = 0

    print(f"Initial State: {rooms}, Agent at: {location}")

    while 1 in rooms.values():
        if rooms[location] == 1:
            print(f"Room {location} is Dirty -> Sucking dirt.")
            rooms[location] = 0
            cost += 1
        else:
            print(f"Room {location} is already Clean.")

        # Move to the other room if any room is still dirty
        if 1 in rooms.values():
            location = 'B' if location == 'A' else 'A'
            print(f"Moving to Room {location}.")
            cost += 1

    print(f"Final State: {rooms} | Total Cost: {cost}")

if __name__ == "__main__":
    vacuum_cleaner()

