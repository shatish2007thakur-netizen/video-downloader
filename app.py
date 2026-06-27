import streamlit as st
import yt_dlp
import os

# वेबसाइट का लेआउट और नाम सेट करना
st.set_page_config(page_title="Universal Video Downloader", page_icon="🎬", layout="centered")

st.title("🎬 Universal Video Downloader")
st.write("अपने किसी भी पसंदीदा वीडियो का लिंक नीचे पेस्ट करें और सीधे डाउनलोड करें।")

# यूज़र से लिंक इनपुट लेना
url = st.text_input("वीडियो लिंक पेस्ट करें (YouTube, TikTok, Instagram आदि):", placeholder="https://...")

if url:
    if st.button("वीडियो तैयार करें", type="primary"):
        with st.spinner("वीडियो को डाउनलोड के लिए तैयार किया जा रहा है... कृपया रुकें।"):
            
            # क्लाउड सर्वर पर एक टेम्परेरी फाइल नाम
            temp_filename = "online_video.mp4"
            
            ydl_opts = {
                'format': 'best',
                'outtmpl': temp_filename,
                'quiet': True,
                'no_warnings': True,
            }
            
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    video_title = info.get('title', 'Downloaded_Video')
                
                # फाइल को बाइट्स में रीड करना ताकि यूज़र ब्राउज़र से डाउनलोड कर सके
                with open(temp_filename, "rb") as file:
                    video_bytes = file.read()
                
                # सर्वर से फाइल डिलीट करना (ताकि स्पेस न भरे)
                os.remove(temp_filename)
                
                # यूज़र को असली डाउनलोड बटन दिखाना
                st.success(f"सफलतापूर्वक तैयार: {video_title[:50]}...")
                st.download_button(
                    label="💾 वीडियो डाउनलोड करने के लिए यहाँ क्लिक करें",
                    data=video_bytes,
                    file_name=f"{video_title}.mp4",
                    mime="video/mp4"
                )
                
            except Exception as e:
                st.error(f"एरर: वीडियो प्रोसेस नहीं हो पाया। कृपया लिंक चेक करें।")
