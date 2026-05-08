import streamlit as st
import orq
from orq import Orq

# --- 1. THIẾT LẬP KẾT NỐI ORQ.AI ---
# Dán mã API Key từ hình image_540b78.png của bạn vào đây
ORQ_API_KEY = "sk-orq-eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJvcnEuYWkiLCJ3b3Jrc3BhY2VfaWQiOiI0YzhiYjljNy02ODFmLTQ5OWEtOTdhZC03NjczY2Y3MWMxMzMiLCJrZXlfaWQiOiIwMUtSMzhCUFZUVk5TV1Y4MVdaVlhEUEhYWCIsImlhdCI6MTc3ODIyNTg5Nn0.c7JsuAiq2HPuVbMURqTFxm_NV5rTXs4FJnqn-RWgPzQ" 

# Tên Deployment bạn đã tạo thành công trong hình image_541319.png
DEPLOYMENT_ID = "gia_su" 

# Khởi tạo Client kết nối
client = Orq(api_key=ORQ_API_KEY)

# --- 2. CẤU HÌNH GIAO DIỆN STREAMLIT ---
st.set_page_config(page_title="Gia sư AI Chuyên Toán & Lý", page_icon="🎓")

st.title("🎓 Gia sư AI Chuyên Toán & Lý")
st.markdown("---")

# Khởi tạo bộ nhớ cuộc trò chuyện
if "messages" not in st.session_state:
    st.session_state.messages = []

# Hiển thị các tin nhắn cũ
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- 3. XỬ LÝ NHẬP LIỆU VÀ TRẢ LỜI ---
if prompt := st.chat_input("Nhập đề bài hoặc câu hỏi của bạn..."):
    # Hiển thị tin nhắn của người dùng
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Gọi AI xử lý qua ORQ.ai
    with st.chat_message("assistant"):
        with st.spinner("Đang suy luận..."):
            try:
                # Gọi đúng Deployment ID 'gia_su' bạn đã tạo
                response = client.deployments.invoke(
                    key=DEPLOYMENT_ID,
                    inputs={"user_query": prompt}
                )
                
                # Lấy nội dung trả về
                answer = response.choices[0].message.content
                st.markdown(answer)
                
                # Lưu vào lịch sử
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
            except Exception as e:
                st.error(f"Lỗi kết nối hệ thống: {str(e)}")
                st.info("Kiểm tra lại API Key và trạng thái Deployment trên Orq.ai")
