
'''
The following exercises are a bit more complex than those in Chapter 2, but 
they give you an opportunity to use lists in all of the ways described.

3-4. Guest List: If you could invite anyone, living or deceased, to dinner, who 
would you invite? Make a list that includes at least three people you’d like to 
invite to dinner. Then use your list to print a message to each person, inviting 
them to dinner.
(continued)


3-5. Changing Guest List: You just heard that one of your guests can’t make the 
dinner, so you need to send out a new set of invitations. You’ll have to think of 
someone else to invite.
• Start with your program from Exercise 3-4. Add a print() call at the end of 
your program, stating the name of the guest who can’t make it.
• Modify your list, replacing the name of the guest who can’t make it with the 
name of the new person you are inviting.
• Print a second set of invitation messages, one for each person who is still in 
your list.

3-6. More Guests: You just found a bigger dinner table, so now more space is 
available. Think of three more guests to invite to dinner.
• Start with your program from Exercise 3-4 or 3-5. Add a print() call to the 
end of your program, informing people that you found a bigger table.
• Use insert() to add one new guest to the beginning of your list.
• Use insert() to add one new guest to the middle of your list.
• Use append() to add one new guest to the end of your list.
• Print a new set of invitation messages, one for each person in your list.

3-7. Shrinking Guest List: You just found out that your new dinner table won’t 
arrive in time for the dinner, and now you have space for only two guests.
• Start with your program from Exercise 3-6. Add a new line that prints a 
message saying that you can invite only two people for dinner.
• Use pop() to remove guests from your list one at a time until only two 
names remain in your list. Each time you pop a name from your list, print a 
message to that person letting them know you’re sorry you can’t invite them 
to dinner.
• Print a message to each of the two people still on your list, letting them 
know they’re still invited.
• Use del to remove the last two names from your list, so you have an empty 
list. Print your list to make sure you actually have an empty list at the end of 
your program

'''
#This are solutions to assignment 3 
#3.4 Guest list
guest_list=['faith kimani','tallia saida','Gideon warui','oscar munji']
for guest in guest_list:
    print(f'Charles invites you {guest.title()} to his dinner')
#guest who will not make it

#3.5 Changing Guest list
print(f'\n Oscar Munji will not be able to make it \n')
#solution 1
'''
guest_list.remove('oscar munji')
guest_list.append('Joseph Ouma')
'''
#solution 2
guest_list[3]='Joseph Ouma'
for guest in guest_list:
    print(f'Charles cordially invites you {guest.title()} to his dinner')

#3.6 More Guests
print('\n I have found a bigger table\n ')
guest_list.insert(0,'James Kimani')
guest_list.insert(1,'Glen Kyeni')
guest_list.append('John Willis')

for guest in guest_list:
    print(f'Charles cordially invites {guest.title()} to hist dinner')

#3.7 shrink guest list 
print('\n Dear guests,I will only be able to invite two guests \n')

first_guest=guest_list.pop()
second_guest=guest_list.pop()
third_guest=guest_list.pop()
fourth_guest=guest_list.pop()
fifth_guest=guest_list.pop()

uninvited_guests=[first_guest,second_guest,third_guest,fourth_guest,fifth_guest]
print(uninvited_guests)
for guests in uninvited_guests:
    print(f'I am sorry {guests.title()},I could not invite you to the dinner')

print(guest_list)
#delete the remaining  2 guests

del guest_list[0]
del guest_list[0]

print(guest_list)



