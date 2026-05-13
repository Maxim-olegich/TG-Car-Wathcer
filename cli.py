import commands

def start_cli():
    while True:
        user_input = input("Input command (help): ")

        match user_input.lower():

            case "start":
                commands.start()

            case "show requests":
                commands.show_requests()
            
            case "add reuest":
                commands.add_reuest()
            
            case "delete reuest":
                commands.delete_request()

            case "help":
                commands.help()
                
            case "exit":
                return
            
            case _:
                print("Unknown command! Type help to show all commands.")
