import streamlit as st
import speech_recognition as sr
from PIL import Image
img = Image.open("pronunciation_test.png")
st.image(img, width=800)
st.write("Once you click the start recording button, Read out the complete passage clearly")
if(st.button("start recording")):

    init_rec = sr.Recognizer()
    
    st.write("This might take some time. Please be patient")
    with sr.Microphone() as source:
        audio_data = init_rec.record(source, duration=30) #65
        st.write("Recognizing your speech.............")
        text = init_rec.recognize_google(audio_data)
        st.write("your response:",text)
        st.write("\n")
        st.write("please click on the submit button")
        st.write("compare your response with the given passage and fill out the following:")
        s=st.number_input("enter the number of words substituted:")
        r=st.number_input("enter the number of words reversed:")
        m=st.number_input("enter the number of words mispronounced:")
        s_f=st.number_input("enter the number of words with prefix or suffix additions:")
        words=77
        st.write("words substitutions:",s)
        st.write("words reversals:",r)
        st.write("words mispronounced:",m)
        st.write("words with prefix or suffix added:",s_f)
        st.write("word count:",words)
        sum= s+r+m+s_f
        p=(sum/words)*100
        st.write("percentage of mistake =",p)
        if p>30:
            st.write("Have miscue problems")
            procorrect = "yes"
            st.session_state.pro = procorrect
        else:
            st.write("does not have miscue problem")
            proincorrect = "No"
            st.session_state.pro = proincorrect
        
