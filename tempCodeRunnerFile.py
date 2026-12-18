import qrcode 
upi_id=input("enter your upi id=")

phone_url=f"upi://pay?pa={upi_id}&pn=Recipient%2OName&mc=1234"
paytm_url=f"upi://pay?pa={upi_id}&pn=Recipient%2OName&mc=1234"
google_url=f"upi://pay?pa={upi_id}&pn=Recipient%2OName&mc=1234"
#creat eQR codes for each payment app
phone_qr=qrcode.make(phone_url)
paytm_qr=qrcode.make(paytm_url)
google_qr=qrcode.make(google_url)
#save the qr code into a image file
phone_qr.save('phonepe_qr.png')
paytm_qr.save('phonepe_qr.png')
google_qr.save('phonepe_qr.png')
#disply the qr codes 
phone_qr.show()
paytm_qr.show()
google_qr.show()