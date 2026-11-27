# ================================
# SCHOOL CLUB MEMBER BADGE
# ================================

# 
member_name = input("Enter member name: ")

club_name = input("Enter club name :")

value1 = member_name
value2 = 45
value3 = 3.20



badge_code = member_name[:3] + club_name[:3] + str(value2) + str(value3)
final_badge = "Badge: " + badge_code
print(final_badge)