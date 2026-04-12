import time
import smtplib
from email.message import EmailMessage
from datetime import datetime

def email_me():
  EMAIL_ADDRESS = "jadhavkusum2806@gmail.com"
  EMAIL_PASSWORD = "csoaxnejudbbvklg"
  TO_EMAIL = "jadhavkusum2806@gmail.com"


  messages = [
      "Keep going, you're doing better than you think.",
      "Small progress is still progress.",
      "Stay consistent, results will come.",
      "You're capable of more than you realize.",
      "Focus beats motivation every time.",
      "Discipline will take you further than talent.",
      "Don't quit now, you're closer than you think.",
      "Every effort compounds over time.",
      "You control your direction.",
      "Make today count."
  ]

  def send_email(message):
      msg = EmailMessage()
      msg['Subject'] = 'Your Reminder'
      msg['From'] = EMAIL_ADDRESS
      msg['To'] = TO_EMAIL
      msg.set_content(message)

      try:
          with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
              smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
              smtp.send_message(msg)
          print("Sent:", message)

      except Exception as e:
          print("Error:", e)


  while True:
      current_minute = datetime.now().minute
      
      index = current_minute % 10   # choose message based on unit no. of current time 
      selected_message = messages[index]

      send_email(selected_message)

      print(f"Minute: {current_minute}, Message index: {index}")
      print("Waiting 5 minutes...\n")

      time.sleep(300)# 300/60=5min
def main():
    email_me()

if __name__ == "__main__":
    main()