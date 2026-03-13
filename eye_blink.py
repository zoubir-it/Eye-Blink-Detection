import cv2

#import cv2



# Load the Haar Cascade model
alg = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
haar_cascade = cv2.CascadeClassifier(alg)

eye_file = cv2.data.haarcascades + "haarcascade_eye.xml"
eye_cascade = cv2.CascadeClassifier(eye_file)

# Initialize the webcam
cam = cv2.VideoCapture(0)


blink_count = 0
eye_open = True

while True:
    _, img = cam.read()  # Read frame from camera
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # Convert to grayscale

    # Detect faces
    faces = haar_cascade.detectMultiScale(gray_img, 1.3, 4)

    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

        center_x = x + w // 2
        center_y = y + h // 2
        center = (center_x, center_y)

        #cv2.circle(img, center, 5, (0, 0, 255), -1)
    
        face_region = gray_img[y: y+h, x: x+w]
        eyes = eye_cascade.detectMultiScale(face_region)  
        
        #print(f"eyes detected: {len(eyes)}")
        for (ex, ey, ew, eh) in eyes:
            #cv2.rectangle(face_region, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)
            cv2.rectangle(img, (x + ex, y + ey), (x + ex + ew, y + ey + eh), (255, 0, 0), 2)
        
            
            
        if len(eyes) >= 2:
            if eye_open == False:
                blink_count += 1
                eye_open = True
            

        else:
            
            eye_open = False

    cv2.putText(img, f"Blinks: {blink_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, 2)
            


    


    # Display the result
    cv2.imshow("My Camera", img)

    # Exit on pressing 'Esc' key
    key = cv2.waitKey(10)
    if key == 27:
        break


#print(f"eyes blink count: {blink_count}")
# Release resources
cam.release()
cv2.destroyAllWindows()  

#print(f"eyes blink count: {blink_count}")

