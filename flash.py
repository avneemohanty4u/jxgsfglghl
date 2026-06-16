def shutdown():
    user_input = input("Do you want to shutdown? : ").strip().lower()
    if user_input == "yes":
        print("Shutting down...")
    elif user_input == "no":
        print("Shutdown aborted.")
    else:
        print("You must type 'yes' or 'no'.")
        shutdown()
shutdown()
