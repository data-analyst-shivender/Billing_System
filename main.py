from tkinter import Tk,Label,Button,Entry,Frame,messagebox
from tkinter.ttk import Combobox
from PIL import Image,ImageTk
import time
import sqlite3
import mail
import item_list
item_list.create_schema()
    
def dt_tm():
    datetime=time.strftime('%d %m %Y %r')
    dt_lbl.config(text=datetime)
    dt_lbl.after(1000,dt_tm)
    
root_win=Tk()
root_win.state('zoomed')
root_win.configure(bg='limegreen')

main_lbl=Label(root_win,text='Billing system',bg='limegreen',fg='blueviolet',
          font=('arial',50,'bold'))
main_lbl.pack()

datetime=time.strftime('%d %m %Y %r')
dt_lbl=Label(root_win,text=datetime,bg='limegreen',font=('ariel',15,'bold'),fg='blue')
dt_lbl.pack()
dt_tm()

img=Image.open('logo1.png').resize((450,125))  
tkimg=ImageTk.PhotoImage(img,master=root_win)     
logo_lbl=Label(root_win,image=tkimg)
logo_lbl.place(relx=.011,rely=0)

img2=Image.open('logo2.png').resize((450,129))
tkimg2=ImageTk.PhotoImage(img2,master=root_win)
logo2_lbl=Label(root_win,image=tkimg2)
logo2_lbl.place(relx=.694,rely=0)

# *----------------------Login_SCRN--------------------*

def login_scrn():
    frm=Frame(root_win)        
    frm.configure(bg='powderblue',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    
    user_lbl=Label(frm,text='Username',font=('arial',20,'bold'),bg='powderblue',fg='red')
    user_lbl.place(relx=.3, rely=.25)

    user_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    user_entry.place(relx=.4, rely=.25)
    user_entry.focus()
    
    pwd_lbl =Label(frm,text='Password',font=('arial',20,'bold'),bg='powderblue',fg='red')
    pwd_lbl.place(relx=.3, rely=.35)
    
    pwd_entry=Entry(frm,font=('arial',20,'bold'),bd=5)
    pwd_entry.place(relx=.4, rely=.35)
    
    user_id='user'
    user_pwd='1234'
    def login():
        by_user=user_entry.get().strip()
        by_pwd=pwd_entry.get().strip()
        # Validation factor
        if len(by_user)==0 and len(by_pwd)==0:
            messagebox.showwarning('Login','Please Enter Username & Password')
            return
        if len(by_user)==0:
            messagebox.showwarning('Login','Please Enter Username')
            return
        if len(by_pwd)==0:
            messagebox.showwarning('Login','Please Enter Password')
            return
        if by_user==user_id and by_pwd==user_pwd:
            frm.destroy() # current frm destroy & called scrn func returned
            admin_scrn()
        else:
            messagebox.showerror('Login','Invalid Credentials, Try Again')
        
    login_btn=Button(frm,text='Login',font=('arial',20,'bold'),bg='powderblue',fg='red',
                     width=8,command=login)#
    login_btn.place(relx=.4, rely=.45)
    
    user_entry.bind('<Return>', lambda event: pwd_entry.focus_set())    # '<Return>' 4 enter event_var 4 login()
    pwd_entry.bind('<Return>', lambda event: login())                   # binded with both entry
    
  # e1.bind('<Down>', lambda event: e2.focus_set())
  # e2.bind('<Up>', lambda event: e1.focus_set())
    def go_down(event):
        pwd_entry.focus_set()
    user_entry.bind('<Down>', go_down)
    
    def go_up(event):                # pwd_entry me down hit hote hi go_up func call ho jayega
        user_entry.focus_set()       # cursor|focus_set user_entry pe ho jayegi
    pwd_entry.bind('<Up>', go_up)

    def reset():
        user_entry.delete(0,'end') 
        pwd_entry.delete(0,'end')         
        user_entry.focus()
    
    reset_btn=Button(frm,text='Reset',font=('arial',20,'bold'),bg='powderblue',fg='red',
                     width=8,command=reset)#
    reset_btn.place(relx=.51, rely=.45)
    
    user_entry.bind('<F5>', lambda event: reset())
    pwd_entry.bind('<F5>', lambda event: reset())
    
    
login_scrn()

#  *----------------------Admin_SCRN--------------------

def admin_scrn():
    frm=Frame(root_win)        
    frm.configure(bg='lime',highlightbackground='black',highlightthickness=1)
    frm.place(relx=.01,rely=.16,relwidth=.98,relheight=.74,)
    
# ----------------------BILL_SCRN--------------------

    def billing_scrn():
        bfrm=Frame(frm)        
        bfrm.configure(bg='orange',highlightbackground='black',highlightthickness=1)
        bfrm.place(relx=.16,rely=.025,relwidth=.83,relheight=.95)
        
        wlc_lbl=Label(bfrm,text=f'Wlc Admin',font=('ariel',16,'bold'),
                bg='powderblue',fg='orange')
        wlc_lbl.place(relx=.009,rely=.02)
        
        def fetch_items():
            conobj = sqlite3.connect('Item_list.sqlite')
            curobj = conobj.cursor()
            curobj.execute('select Items from Restro')
            tup = curobj.fetchall()
            conobj.close()
            # list comprehension 
            items_names = [i[0] for i in tup]       # items_names = []
            return items_names                      # for i in tup:
                                                        # items_names.append(i[0])  |i[0]=first value
        
        # Combobox
        food_type=Combobox(bfrm,values=['<--Select-->']+fetch_items(),font=('ariel',15))
        food_type.place(relx=.03, rely=.1)
        food_type.current(0) 

        nums=list((range(1,10)))
        
        # Combobox
        nums_food=Combobox(bfrm,values=['<--Select-->']+nums,font=('ariel',15))
        nums_food.place(relx=.03, rely=.2)
        nums_food.set('<--Select-->')
        
        # 👉 click pe kuch remove nahi, sirf cursor start me
        def on_focus(event):
            nums_food.icursor(0)

        # 👉 typing start → placeholder hata
        def on_keypress(event):
            if nums_food.get() == 'enter exp/no.':
                nums_food.set('')

        # 👉 agar user sab delete kare → placeholder wapas
        def on_keyrelease(event):
            if nums_food.get().strip() == '':
                nums_food.set('enter exp/no.')
                nums_food.icursor(0)

        nums_food.bind('<FocusIn>', on_focus)
        nums_food.bind('<KeyPress>', on_keypress)
        nums_food.bind('<KeyRelease>', on_keyrelease)
    
        def calculate(event=None):
            try:
                expr = nums_food.get()   # take input 
                result = eval(expr)
                
                values = list(nums_food['values'])
                values.append(result)   # dropdown me add
                nums_food['values'] = values

                nums_food.set(result)   # result show
            except:
                pass  # invalid ignore
        
        # Enter dabate hi calculate
        nums_food.bind("<Return>",calculate)
        
        bill_items = []
        rows = []
        rely_val=.07
        add=0               # billing_scrn var
        def ADD_ITEM():
            nonlocal add,rely_val        # outer func ka var change karna ho → nonlocal
            print('add_btn clicked')
        
            add_itm_name=food_type.get()
            by_admin_qty=nums_food.get()
            
            conobj=sqlite3.connect(database='Item_list.sqlite')  
            curobj=conobj.cursor()                          
            query='select Prices from Restro where Items=?'    
            curobj.execute(query,(add_itm_name,))
            get_price_tup=curobj.fetchone()
            conobj.close()
            if get_price_tup is None:
                messagebox.showwarning('Select','Item not found')
                return
            if add_itm_name == '<--Select-->' or by_admin_qty == '<--Select-->':
                messagebox.showwarning('Select','Please select item & qty')
                return
            try:
                qty = int(by_admin_qty)
            except:
                messagebox.showerror('Quantity','Invalid quantity')
                return
            get_price=get_price_tup[0]
            
            add+=1
            rely_val+=.05
            
            itm_name=Label(b2frm,text=add_itm_name,bg='white',font=('ariel',13),fg='blue')
            itm_name.place(relx=.05,rely=rely_val)
            itm_qty=Label(b2frm,text=qty,bg='white',font=('ariel',13),fg='blue')
            itm_qty.place(relx=.345,rely=rely_val)
            itm_price=Label(b2frm,text=get_price,bg='white',font=('ariel',13),fg='blue')
            itm_price.place(relx=.65,rely=rely_val)
            itm_amt=Label(b2frm,text=qty*get_price,bg='white',font=('ariel',13),fg='blue')
            itm_amt.place(relx=.88,rely=rely_val)

            lbls = [itm_name, itm_qty, itm_price, itm_amt]
            rows.append(lbls)
            bill_items.append(qty * get_price)
            
            print(f'Add Item-{add}')
        addfud_btn=Button(bfrm,text='Add',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=6,height=1,command=ADD_ITEM)#
        addfud_btn.place(relx=.03, rely=.3)
        
        def DEL_ITEM():
            nonlocal rely_val
    
            if not rows:
                messagebox.showinfo('Items', 'No item exists')
                return
            
            last_row = rows.pop()
            for lbl in last_row:
                lbl.destroy()
                
            rely_val -= .05
            
        delfud_btn=Button(bfrm,text='Del',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=6,height=1,command=DEL_ITEM)#
        delfud_btn.place(relx=.13, rely=.3)
        
        mail_lbl=Label(bfrm,text='Gmail ID',font=('arial',20,'bold'))
        mail_lbl.place(relx=.01, rely=.55)
        
        mail_entry=Entry(bfrm,font=('arial',20,'bold'),bd=3,width=19)
        mail_entry.place(relx=.01, rely=.62)
        
        # --bill frm------
        b2frm=Frame(frm)        
        b2frm.configure(bg='white',highlightbackground='black',highlightthickness=1)
        b2frm.place(relx=.37,rely=.05,relwidth=.61,relheight=.9)
        
        itms_lbl=Label(b2frm,text='Items',font=('ariel',18,'bold'),bg='white')
        itms_lbl.place(relx=.05,rely=.05)
                
        qty_lbl=Label(b2frm,text='Qty',font=('ariel',18,'bold'),bg='white')
        qty_lbl.place(relx=.327,rely=.05)
                
        price_lbl=Label(b2frm,text='Price/Unit',font=('ariel',18,'bold'),bg='white')
        price_lbl.place(relx=.604,rely=.05)
                
        amt_lbl=Label(b2frm,text='₹',font=('ariel',18,'bold'),bg='white')
        amt_lbl.place(relx=.88,rely=.05)
        
        
        total_lbl = Label(b2frm, bg='white', font=('arial',15,'bold'))
        total_lbl.place(relx=0.45, rely=.86)
            
        gst_lbl = Label(b2frm, bg='white', font=('arial',15,'bold'))
        gst_lbl.place(relx=0.45, rely=.92)
        
        def total_amt():
            if not bill_items:
                messagebox.showinfo('Bill', 'No items added')
                return

            global total
            total = sum(bill_items)
            total_lbl.config(text=f'Total bill    {total}')
            gst_lbl.config(text=f'with 5% GST   {total+total*.05}')
        
        bill_btn=Button(b2frm,text='Bill',font=('arial',20,'bold'),bg='powderblue',fg='red',
                        height=1,width=5,command=total_amt)#
        bill_btn.place(relx=.87, rely=.86)
        
        def send_mail():
            global total
            try:
                if total=='':
                        messagebox.showwarning("Bill", "Bill Not Generated")
                        return
            except:
                pass
            try:
                to=mail_entry.get()
                if to=='':
                    messagebox.showwarning("Email", "Enter email first")
                    return
                text=f'''Total bill {total}
Total bill with 5% GST {total+total*.05}'''
                mail.mailing_customer(to,text)
            except:
                messagebox.showwarning('connection','please check Internet')
                
        sent_mail_btn=Button(bfrm,text='Send Mail',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=16,command=send_mail)#
        sent_mail_btn.place(relx=.013, rely=.725)
        bfrm.bind('<Return>',lambda e:send_mail())
        
    billing_scrn_btn=Button(frm,text='Billing',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=10,command=billing_scrn)#
    billing_scrn_btn.place(relx=.02, rely=.25)
    root_win.bind('<Control-KeyPress-b>',lambda event: billing_scrn())
    
# ----------------------ADD_Item_SCRN--------------------

    def additm_scrn():
        afrm=Frame(frm)        
        afrm.configure(bg='yellow',highlightbackground='black',highlightthickness=1)
        afrm.place(relx=.16,rely=.025,relwidth=.83,relheight=.95)
        
        wlc_lbl=Label(afrm,text=f'Wlc Admin',font=('ariel',16,'bold'),
                bg='powderblue',fg='orange')
        wlc_lbl.place(relx=.009,rely=.02)
        
        itm_nm_lbl=Label(afrm,text='Item Name',font=('arial',20,'bold'),bg='powderblue',fg='red')
        itm_nm_lbl.place(relx=.2, rely=.25)

        itm_nm_entry=Entry(afrm,font=('arial',20,'bold'),bd=5)
        itm_nm_entry.place(relx=.4, rely=.25)
        itm_nm_entry.focus()
        
        price_lbl =Label(afrm,text='Price/Unit',font=('arial',20,'bold'),bg='powderblue',fg='red')
        price_lbl.place(relx=.2, rely=.4)
        
        price_entry=Entry(afrm,font=('arial',20,'bold'),bd=5)
        price_entry.place(relx=.4, rely=.4)
        
        def ADD_Itm_list():
            print('NEW ITEM ADDED')
            by_itm_nm = itm_nm_entry.get().strip()
            by_price = price_entry.get().strip() 
             
            if len(by_itm_nm)==0 and len(by_itm_nm)==0:
                messagebox.showwarning('Items','please enter Item & price')
                return 
            if len(by_itm_nm)==0:
                messagebox.showwarning('Items','please enter Item')
                return
            if len(by_price)==0:
                messagebox.showwarning('Items','please enter Price')
                return 
            # Item me number allow nahi
            if by_itm_nm.replace(' ','').isdigit():
                messagebox.showwarning('Invalid','Item name cannot be number')
                return
            if float(by_price)==0:
                messagebox.showwarning('Inalid Price','please try different price')
            try:
                by_price = float(by_price) # try by_price float ho warna except
                messagebox.showinfo('Items','Added')
            except:
                messagebox.showwarning('Invalid Price','try price rather than 0')
                return

            if by_itm_nm != '' and by_price != '':
                try:
                    by_price = float(by_price)
                    conobj = sqlite3.connect('Item_list.sqlite')
                    curobj = conobj.cursor()
                    query ='insert into Restro values (?, ?)'
                    curobj.execute(query,(by_itm_nm.capitalize(), by_price))
                    conobj.commit()   
                    conobj.close()
                    messagebox.showinfo('Items','Added')
                    
                except sqlite3.IntegrityError:
                    messagebox.showwarning('Same Item','Item already exists, Please try different Item')
                    
                except Exception as e:          #agr koi exception aaya to e alias me save ho jayega
                    messagebox.showerror('Error', str(e))     # e alias str me covert kr messagebox me ajayega
            else:
                messagebox.showinfo('Items','Empty Field')
        
        add_itm_btn=Button(afrm,text='Add',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=8,height=1,command=ADD_Itm_list)#
        add_itm_btn.place(relx=.4, rely=.55)
        # afrm.bind_all('<Shift-Return>', lambda e: ADD_Itm_list())
        # price_entry.bind('<Shift-Return>', lambda e: ADD_Itm_list())
        # itm_nm_entry.bind('<Shift-Return>', lambda e: ADD_Itm_list())
        
        itm_nm_entry.bind('<Return>', lambda e: price_entry.focus_set())
        price_entry.bind('<Return>', lambda e: ADD_Itm_list())
        
        def go_down(event):
            price_entry.focus_set()
        itm_nm_entry.bind('<Down>', go_down)
            
        def go_up(event):                
            itm_nm_entry.focus_set()       
        price_entry.bind('<Up>', go_up)
    
        
        def reset():
            itm_nm_entry.delete(0,'end') 
            price_entry.delete(0,'end')         
            itm_nm_entry.focus()
        
        reset_btn=Button(afrm,text='Reset',font=('arial',20,'bold'),bg='powderblue',fg='red',
                        width=8,command=reset)#
        reset_btn.place(relx=.53, rely=.55)
        
        itm_nm_entry.bind('<F5>', lambda event: reset())
        price_entry.bind('<F5>', lambda event: reset())
        
    add_itm_btn=Button(frm,text='Add Item',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=10,command=additm_scrn)#
    add_itm_btn.place(relx=.02, rely=.45)
    root_win.bind('<Control-KeyPress-a>',lambda event: additm_scrn())
    
    
# ----------------------EDIT_Item_SCRN--------------------
        
    def editp_scrn():
        efrm=Frame(frm)      
        efrm.configure(bg='gray',highlightbackground='black',highlightthickness=1)
        efrm.place(relx=.16,rely=.025,relwidth=.83,relheight=.95)
        
        wlc_lbl=Label(efrm,text=f'Wlc Admin',font=('ariel',16,'bold'),
                bg='powderblue',fg='orange')
        wlc_lbl.place(relx=.009,rely=.02)
        
        itm_nm_lbl=Label(efrm,text='Item Name',font=('arial',20,'bold'),bg='powderblue',fg='red')
        itm_nm_lbl.place(relx=.2, rely=.25)
        
        def fetch_items():
            conobj = sqlite3.connect('Item_list.sqlite')
            curobj = conobj.cursor()
            curobj.execute('select Items from Restro')
            tup = curobj.fetchall()
            conobj.close()
            # list comprehension 
            items_names = [i[0] for i in tup]       
            return items_names
        
        # Combobox
        itm_nm_type=Combobox(efrm,values=['<--Select-->']+fetch_items(),font=('ariel',19))
        itm_nm_type.place(relx=.4, rely=.25)
        itm_nm_type.current(0)
        
        price_lbl =Label(efrm,text='Set Price',font=('arial',20,'bold'),bg='powderblue',fg='red')
        price_lbl.place(relx=.2, rely=.4)
        
        price_entry=Entry(efrm,font=('arial',20,'bold'),bd=5)
        price_entry.place(relx=.4, rely=.4)
        price_entry.focus()
        
        def set_price():
            selected_itm=itm_nm_type.get()
            by_user_price=price_entry.get()
            
            if  len(selected_itm)==0 and len(by_user_price)==0:
                messagebox.showwarning('Update Price','Please Select Item & enter Price')
                return
            elif selected_itm=='0' and by_user_price=='0':
                messagebox.showwarning('Update Price','Please Select Item & enter Price')
                return
            elif len(selected_itm)==0:
                messagebox.showwarning('Update Price','Please Select Item')
                return
            elif len(by_user_price)==0:
                messagebox.showwarning('Update Price','Please enter Price')
                return
            elif selected_itm.replace(' ','').isdigit():
                messagebox.showwarning('Update Price','Item name cannot be number')
                return
            try:
                by_user_price = float(by_user_price)
                messagebox.showinfo('Update Price','Price successfully Updated')
            except:
                messagebox.showwarning('Update Price','please enter Price in number')
                return
            else:
                messagebox.showwarning('Update Price',f"Item Doesn't Exist")
            
            if selected_itm!='' and by_user_price!='':
                conobj = sqlite3.connect('Item_list.sqlite')
                curobj = conobj.cursor()
                query=('update Restro set Prices=? where Items=?')
                curobj.execute(query,(by_user_price,selected_itm))
                conobj.commit()
                conobj.close()
                messagebox.showinfo('Update Price','Price successfully Updated')
        
        update_itm_btn=Button(efrm,text='Update Item',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=10,height=1,command=set_price)#
        update_itm_btn.place(relx=.4, rely=.55)
        price_entry.bind('<Return>', lambda e: set_price())
        
        def reset():
            itm_nm_type.current(0) 
            price_entry.delete(0,'end')         
            itm_nm_type.focus()
        
        reset_btn=Button(efrm,text='Reset',font=('arial',20,'bold'),bg='powderblue',fg='red',
                        width=6,command=reset)#
        reset_btn.place(relx=.56, rely=.55)
        
        # efrm.bind_all('<F5>', lambda e: reset())
        itm_nm_type.bind('<F5>', lambda event: reset())
        price_entry.bind('<F5>', lambda event: reset())
        
        
    edit_pri_btn=Button(frm,text='Edit Price',font=('arial',20,'bold'),bg='powderblue',fg='red',
                    width=10,command=editp_scrn)
    edit_pri_btn.place(relx=.02, rely=.65)
    root_win.bind('<Control-KeyPress-e>',lambda event: editp_scrn())
    
    def back():
        frm.destroy()
        login_scrn()
        
    back_btn=Button(frm,text='Back',font=('arial',20,'bold'),bg='powderblue',fg='red',
                     width=10,command=back)
    back_btn.place(relx=.0, rely=.0)
    root_win.bind('<Control-Left>', lambda event: back())
    
root_win.mainloop()


