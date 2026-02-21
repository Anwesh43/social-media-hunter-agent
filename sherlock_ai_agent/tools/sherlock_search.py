from services.command_executor_service import CommandExecutorService

commandExecutorService = CommandExecutorService(["poetry", "run", "sherlock"])

def searchUserNameFromSocialMedia(username : str):
    print("calling searchUserNameFromSocialMedia tool")
    out, err = commandExecutorService.execute(username)
    #print(out)
    #print(err)
    return out 

