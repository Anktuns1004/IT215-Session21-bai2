# 1. Ba phần của JWT là gì?
# =>Header, Payload,Signature
#2. Payload của JWT có được mã hóa để che giấu dữ liệu hay không?
#=>KHÔNG,Payload (và cả Header) chỉ được chuyển đổi định dạng (encode) sang chuẩn Base64URL để có thể dễ dàng truyền đi qua môi trường Internet mà không bị lỗi font chữ.
#3. Signature (Chữ ký) có vai trò gì?
#=>Signature có vai trò như một con dấu niêm phong để đảm bảo tính toàn vẹn của dữ liệu.
#4. Điều gì xảy ra nếu người dùng tự sửa trường role trong Payload?
#=>Ngay khi Payload bị thay đổi, cấu trúc của tấm thẻ đã khác ban đầu.
#=>Khi Server nhận được vé, nó sẽ lấy Header và Payload (đã bị sửa) cộng với SECRET_KEY đang giấu kín để tính toán ra một Chữ ký mới.
import jwt 
from datetime import datetime, timedelta, timezone

SECRET_KEY = "khoa-bi-mat"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int) -> str:
    """Tạo Access Token với thời gian sống được chỉ định"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_access_token(token: str) -> dict:
    """Giải mã Token, tự động kiểm tra chữ ký và hạn sử dụng."""
    try:
        decoded_payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded_payload
        
    except Exception as e:
        return {"error": "Token không hợp lệ hoặc đã hết hạn!"}


if __name__ == "__main__":
    token = create_access_token(
        data={
            "sub": "student01@gmail.com",
            "user_id": 1,
            "role": "student"
        },
        expires_minutes=30
    )


    print("Chuỗi TOKEN được cấp")
    print(token)
    print("Kết quả mã hợp lệ")
    print(decode_access_token)