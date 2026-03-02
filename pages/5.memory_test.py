import streamlit as st
import pygame
st.write("After you have listened to the audio write the words you remember one by one in the space given with spaces in between(please write in lowercase and don't use any special characters like comma)")
if(st.button("play audio")):
   pygame.mixer.init() 
   sound_file ="memory_test.mp3" 
   sound = pygame.mixer.Sound(sound_file)  
   sound.play()  
   pygame.time.wait(int(sound.get_length() * 1000)) 
   
str=[]
item=st.text_input("Enter your response:")
p=item.split()
st.write(p)
if item!="":
    if p==["book","apple","ball","pen","pencil"]:
        st.write("100% accuracy. No short-term memory loss")
        correct = "no"
        st.session_state.mem = correct
    else:
        st.write("have short-term memory loss")
        incorrect = "yes"
        st.session_state.mem = incorrect