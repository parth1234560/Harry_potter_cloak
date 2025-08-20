import cv2
import numpy as np
cap=cv2.VideoCapture(0)
background=cv2.imread(r"C:\Users\PARTH\OneDrive\Desktop\python\opencv_linkedin\invisibility Cloak\image.jpg")
if background is None:
    print("❌Error: Background image nt found. Check path!")
    exit()
while(cap.isOpened()):
    ret,current_frame=cap.read()
    if ret:
        #convert from rgb to hsv color space
        hsv_frame=cv2.cvtColor(current_frame,cv2.COLOR_BGR2HSV)
        #range for lower red
        lower_red_1 = np.array([0, 120, 70])
        upper_red_1 = np.array([10, 255, 255])



        mask1=cv2.inRange(hsv_frame,lower_red_1,upper_red_1)
        #range for upper red
        lower_red_2 = np.array([170, 120, 70])
        upper_red_2 = np.array([180, 255, 255])

        mask2=cv2.inRange(hsv_frame,lower_red_2,upper_red_2)
        #generating the final yellow mask
        yellow_mask=mask1+mask2
        yellow_mask=cv2.morphologyEx(yellow_mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8),iterations=10)
        yellow_mask=cv2.morphologyEx(yellow_mask,cv2.MORPH_DILATE,np.ones((3,3),np.uint8),iterations=1)
        #substituting the red portion with background image
        part1=cv2.bitwise_and(background,background ,mask=yellow_mask)
        #detecting the things that are not read
        red_free=cv2.bitwise_not(yellow_mask)
        #if cloak is not present show the current image
        part2=cv2.bitwise_and(current_frame,current_frame,mask=red_free)
        
        #final output
        cv2.imshow("cloak",part1+part2)
        if cv2.waitKey(5)==ord('q'):
            break
cap.release()
cv2.destroyAllWindows()
        