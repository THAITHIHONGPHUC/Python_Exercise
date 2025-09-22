s = "minhnhutvh@gmai.com•Sat•Jan•5•09:14:16"

start_position = s.find("@")
end_position = s.find("•", start_position)

print(s[start_position +1 : end_position])