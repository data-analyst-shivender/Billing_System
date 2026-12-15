import gmail

gmail_id='' # write ur email ID
app_pwd=''  # write ur app pwd

def mailing_customer(to,text):
    try:
        conobj=gmail.GMail(gmail_id,app_pwd)
        msg=gmail.Message(to=to,subject='Bill Generated from kbc Restro',text=text)
        conobj.send(msg)
        print('mail send successfully')
        
    except Exception as e:
            print("Error:", e)