
browser_stack = []

browser_stack.append("https://www.google.com")
browser_stack.append("https://www.youtube.com")
browser_stack.append("https://www.reddit.com")
browser_stack.append("https://www.github.com")

print("Current browser history stack:")
print(browser_stack)

removed_site1 = browser_stack.pop()
print("\nUser clicked Back.")
print("Removed:", removed_site1)
print("Stack after first pop:")
print(browser_stack)

removed_site2 = browser_stack.pop()
print("\nUser clicked Back again.")
print("Removed:", removed_site2)
print("Stack after second pop:")
print(browser_stack)

current_site = browser_stack[-1]
print("\nCurrent website (top of stack):")
print(current_site)
