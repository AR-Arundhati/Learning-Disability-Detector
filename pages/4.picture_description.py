import streamlit as st
from PIL import Image
st.write("Describe the below picture in a few sentences using the elements you see in the picture")
img = Image.open("picture_description.png")
st.image(img, width=500)
s=st.text_input("Enter your response:")
sr=s.split()
lst=[]
O=["children","playing","park","playground","slide","see-saw","bycicle","swing","mud","trampoline","skating","jumping"]
for i in sr:
    for n in O:
        if i==n:
            lst.append(i)
if s!="":
    if len(lst)<3:
        st.write("similarity percentage",len(lst)*10,"%. Have difficulty describing a picture")
        picincorrect = "yes"
        st.session_state.pic = picincorrect
    else:
        st.write("similarity percentage",len(lst)*10,"%. Have no difficulty describing a picture")
        piccorrect = "no"
        st.session_state.pic = piccorrect

