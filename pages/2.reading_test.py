import streamlit as st

import speech_recognition as sr
import streamlit as st
from PIL import Image
img = Image.open("reading_test.png")
st.image(img, width=500)

st.write("Once you click the start recording button, Read out the words one by one clearly till you run into a word that you don't know")
if(st.button("start recording")):

    init_rec = sr.Recognizer()
    
    st.write("This might take some time. Please be patient")
    with sr.Microphone() as source:
        audio_data = init_rec.record(source, duration=20)
        st.write("Recognizing your speech.............")
        text = init_rec.recognize_google(audio_data)
        st.write(text)
    sr=text.split()
    lst_c=[]
    lst_t=[]
    lst_ic=[]
    O=["tree","little","milk","egg","book",
    "school","sit","frog","playing","bun",
    "flower","road","clock","train","picture",
    "think","summer","people","something","dream",
    "downstairs","biscuit","shepherd","thirsty",
    "crowd","sandwich","beginning","postage",
    "island","saucer","angel","ceiling","appeared",
    "gnome","canary","attractive","imagine","nephew",
    "gradually","smolder","applaud","disposal",
    "nourished","diseased","university","orchestra",
    "knowledge","audience","situated","physics",
    "campaign","choir","intercede","fascinate",
    "forfeit","siege","recent","plausible","prophecy",
    "colonel","soloist","systematic","slovenly",
    "classification","genuine","institution","pivot",
    "conscience","heroic","pneumonia","preliminary",
    "antique","susceptible","enigma","oblivion",
    "scintillate","satirical","sabre","beguile"]
    for i in sr:
        for n in O:
            if i==n:
                lst_c.append(i)
        lst_t.append(i)
    lst_ic=[p for p in lst_t]
    for a in lst_t:
        if a in lst_c:
            lst_ic.remove(a)
    st.write("your response",lst_t)
    st.write("correct words",lst_c)
    st.write("incorrect words",lst_ic)
    st.write("number of correct words:",len(lst_c))
    s=(len(lst_c)+5)/10
    st.write("your grade level:",s)
reading= st.text_input("does you grade level with your current grade? (type yes or no)")
if(st.button("submit")):
    st.session_state.read = reading
# r= sr.Recognizer()
# st.write("Running")

# p = pyaudio.PyAudio()
# for i in range(p.get_device_count()):
#     print(p.get_device_info_by_index(i))

# with sr.Microphone(1) as source:
#     r.adjust_for_ambient_noise(source, 1)  # Adjust for ambient
#     st.write("Say something!")
#     audio=r.listen(source)
# st.write("Runnnnnn")
# try:
#     st.write("Analyzing voice data  "+r.recognize_google(audio, language='en-IN'))
# except Exception:
#     st.write("Something went wrong")
# import speech_recognition as sr
# import pyttsx3 

# u_i = []
# r = sr.Recognizer() 


# # def SpeakText(command):
    
# #     # Initialize the engine
# #     engine = pyttsx3.init()
# #     engine.say(command) 
# #     engine.runAndWait()
    
# while(1):    
#     try:
        
#         # use the microphone as source for input.
#         with sr.Microphone() as source2:
            
#             # wait for a second to let the recognizer
#             # adjust the energy threshold based on
#             # the surrounding noise level 
#             r.adjust_for_ambient_noise(source2, duration=0.2)
            
#             #listens for the user's input 
#             audio2 = r.listen(source2)
            
#             # Using google to recognize audio
#             MyText = r.recognize_google(audio2)
#             MyText = MyText.lower()

#             st.write("Did you say ",MyText)
#             # for i in MyText:
#             #     u_i.append(i)
#             # SpeakText(MyText)
            
#     except sr.RequestError as e:
#         print("Could not request results".format(e))
        
#     except sr.UnknownValueError:
#         print("unknown error occurred")


