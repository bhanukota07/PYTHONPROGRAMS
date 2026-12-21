
phishingwords = ["urgent", "verify account", "click here",
               "password", "suspended", "act now",
               "confirm your identity", "winner"]

email = input("enter email text: ")

suspects = [w for w in phishingwords if w in email]

print("Keywords found:", suspects)
print("Count:", len(suspects))

if len(suspects) >= 3:
    print("Risk: HIGH - likely phishing")
elif len(suspects) >= 1:
    print("Risk: MEDIUM - be careful")
else:
    print("Risk: LOW")
