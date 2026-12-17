"""Print a grandma's funniest text message."""


def grandma_text():
    greeting = "HI SWEETIE IT'S GRANDMA."
    message = "I MADE SOUP. THE PHONE SAYS YOU READ THIS, SO I KNOW YOU'RE ALIVE. COME EAT."
    signoff = "LOVE, GRANDMA"
    return f"{greeting} {message} {signoff}"


def main():
    line = grandma_text()
    print(line)


if __name__ == "__main__":
    main()
