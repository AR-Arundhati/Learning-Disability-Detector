import streamlit as st

import streamlit as st
st.write("Listen to the sudio carefully and spell each words one by one with spaces between each words till you run into a word which you dont know how to spell. Please play the audio again or pause when necessary if needed(please don't use any special characters like comma).")
st.audio("spelling_test.mp3", format="audio/mpeg", loop=False)
r = st.text_input("Enter your response:")
sr = r.split()
lst_c = []
lst_t = []
lst_ic = []
O = ["see","cut","mat", "in", "ran", "bag", "ten",
      "hat", "dad", "bed", "leg", "dot", "pen", "yet",
      "hay", "good", "till", "be","with","with", "from",
      "time", "call", "help", "week","pie", "boat", 
      "mind", "sooner", "year", "dream","sight",
      "mouth", "large", "might", "brought","mistake",
      "pair","while","skate","stayed","yoke",
      "island","nerve","join","fare","iron","health",
      "direct","calm","headache","final","circus",
      "increase","slippery","lodge","style","bargain",
      "copies","guest","policy","view","library",
      "cushion","safety","patient","account","earliest",
      "institution","similar","generous","orchestra",
      "equally","individual","merely","enthusiastic",
      "appreciate","familiar","source","immediate",
      "breathe","permanent","sufficient","broach",
      "customary","especially","materially","cemetry",
      "leisure","accredited","fraternally","subterranean",
      "apparatus","portmanteau", "politician","miscellaneous",
      "mortgage","equipped","exaggerate","amateur","committee"]
for i in sr:
    for n in O:
        if i==n:
            lst_c.append(i)
    lst_t.append(i)
lst_ic=[p for p in lst_t]
for a in lst_t:
    if a in lst_c:
        lst_ic.remove(a)
if r!="":
    st.write("your response:",lst_t)
    st.write("correctly spelt words:",lst_c)
    st.write("incorrectly spelt words:",lst_ic)
    st.write("number of correctly spelt words:",len(lst_c))
    s=(len(lst_c)/10)+5
    st.write("Your spelling age:",s)
spelling= st.text_input("does your spelling age allign with your current age? (type yes or no)")
if(st.button("submit")):
    st.session_state.spell = spelling
