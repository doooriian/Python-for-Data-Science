import time

timestamp = time.time()
formatted_date = time.strftime("%b %d %Y", time.localtime(timestamp))

print(f"Seconds since January 1, 1970: {timestamp:,.4f} "
      f"or {timestamp:.2e} in scientific notation")
print(formatted_date)
