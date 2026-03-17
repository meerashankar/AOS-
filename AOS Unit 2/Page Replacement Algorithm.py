pages = list(map(int, input("Enter page reference string: ").split()))
frames_count = int(input("Enter number of frames: "))
frames = []
index = 0
faults = 0
for page in pages:
 if page not in frames:
  if len(frames) < frames_count:
    frames.append(page)
  else:
    frames[index] = page
    index = (index + 1) % frames_count
  faults += 1
  print("Frames:", frames)
print("Total Page Faults =", faults)
