---
title: "Ghi chú"
source: content/C9-cryptography/06-discrete-logarithms/notes.md
source_hash: "ae7ee4e3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diffie và Hellman công bố cuộc trao đổi năm 1976, trong bài báo cũng đề xuất khóa công khai [@diffie1976]. ElGamal biến cuộc trao đổi thành mã hóa và chữ ký năm 1985 [@elgamal1985]. Pollard đưa ra phương pháp rho và phương pháp chuột túi để tìm chỉ số năm 1978 [@pollard1978], và Adleman chứng minh một cận thời gian dưới mũ cho phương pháp tính chỉ số năm 1979 [@adleman1979]. Shoup chứng minh cận dưới tổng quát năm 1997 [@shoup1997]. Năm 1998, Cramer và Shoup đưa ra hệ mã hóa thực tế đầu tiên an toàn trước tấn công chọn bản mã mà không cần tiên tri ngẫu nhiên [@cramershoup1998]. Shor tìm ra thuật toán lượng tử năm 1994; bản trên tạp chí ra năm 1997 [@shor1997]. Nghiên cứu Logjam năm 2015 cho thấy một lần tính toán trước cho một số nguyên tố dùng chung có giá trị lớn đến mức nào [@adrian2015].

## Đi tiếp từ đây

Chương 7 đưa các ý tưởng này lên các đường cong eliptic. Với các đường cong trên trường nguyên tố, chưa ai biết một phương pháp tương tự phương pháp tính chỉ số, và các nhóm có thể nhỏ. Chương 8 ký các thông điệp của cuộc trao đổi, và điều này trả lời cho @prop:dlgc-man-in-the-middle; chữ ký Schnorr ở đó dựa trên lôgarit rời rạc. Chương 9 xây dựng các cam kết và các chứng minh tri thức trên lôgarit rời rạc, với giao thức của Schnorr làm mẫu. Chương 11 trình bày các tiêu chuẩn dựa trên các bài toán khác.

## Sách khác

[@katzlindell2020, Chương 9 đến 12] trình bày nội dung này với nhịp chậm hơn. [@bonehshoup2023, Chương 10, 11, 12 và 16] phát biểu các kết quả với các lợi thế chính xác và có nhiều bài tập.
