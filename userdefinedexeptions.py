#Program to print name & salary
class BlankNameException(Exception):
    pass
class InvalidSalaryException(Exception):
    pass
class MailIDExceotion(Exception):
    pass
while True:
    try:

        name=input("Enter Name - ")
        if(len(name)==0):
            raise BlankNameException
        else:
            break
    except IOError:
        print('sorry hardware failure occured...')
        break
    except BlankNameException:
        print('sorry blank entry not allowed...')
        continue
    except Exception as k:
        print('sorry some exception occured...')
        break
    finally:
        print('Thanks')
while True:
    try:
        sal=float(input("Enter Salary - "))
        if(sal <25000):
            raise InvalidSalaryException
            continue
        else:
            break
    except ValueError:
        print('Not a number')
        continue
    except IOError:
        print('sorry hardware failure occured...')
        break
    except InvalidSalaryException:
        print("Invalid Salary...Pleaes Correct Figure...")
    finally:
        print('Thanks')
while True:
    try:
        emailid=input('enter official mail id: ').strip().lower() #all email should end with @ytta.in
        if (emailid.endswith('@ytta.in')):
            break
        else:
            raise MailIDExceotion
            continue

    except IOError:
        print('sorry hardware failure occured...')
        break
    except BlankNameException:
        print('sorry blank entry not allowed...')
        continue
    except Exception as k:
        print('sorry some exception occured...')
        break
    except MailIDExceotion:
        print('sorry, wrong domain for mail id.. ')
        continue
print("NAME\tMonthly Salary\t\tMail ID")
print("*****\t**************")
print("%s\t%0.2f\t\t%s" %(name,sal,emailid))