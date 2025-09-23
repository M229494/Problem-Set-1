def convert(time):
   time = time.lower().strip()

   if "am" in time:
       x = time.replace("am", "").strip()
       y = False

   elif "pm" in time:
       x = time.replace("pm", "").strip()
       y = True

   else:
       x = time
       y = None

   hours, minutes = x.split(":")
   hours = int(hours)
   minutes = int(minutes)

   if y is True and hours != 12:
     hours += 12

   elif y is False and hours == 12:
     hours = 0

   return hours + minutes / 60

def main():
    time = input("what is the time? ").strip()
    time_float = convert(time)

    if 7 <= time_float <= 8:
     print("breakfast time")

    elif 12 <= time_float <= 13:
     print("lunch time")

    elif 18 <= time_float <=19:
     print("dinner time")

if __name__ == "__main__":
 main()
