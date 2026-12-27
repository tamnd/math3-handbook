---
title: "Nhanh hơn dung lượng"
source: content/P5-information-theory/08-fano-converse/01-cnvs-opening.md
source_hash: "c5cf2618"
translator: agent
reviewed_by: ""
---

Một công ty bán một mã cho một đường truyền vô tuyến. Đường truyền là một kênh nhị phân đối xứng: mỗi bit đến nơi bị sai với xác suất 0.1, độc lập với các bit khác. Mã đóng gói 600 bit của thông điệp vào 1000 bit được gửi, nên tốc độ của mã là 0.6. Tờ quảng cáo hứa “gần như không có sai số”. Điều đó có thể đúng không?

Dung lượng của đường truyền là $1 - h(0.1) = 0.531$ bit trên mỗi lần dùng kênh (@prop:cpty-examples). Vậy 1000 lần dùng mang không quá 531 bit về thông điệp (@thm:cpty-n-letters). Thông điệp có 600 bit cân đối. Sau khi từ đã đến nơi, còn lại ít nhất 69 bit bất định.

Phải chăng 69 bit còn thiếu có nghĩa là có nhiều sai số? Chưa hẳn. Độ bất định là một trung bình, và trung bình này có thể được phân bố theo nhiều cách khác nhau:

- Bộ giải mã có thể biết chắc chắn thông điệp trong 88.5 phần trăm số khối, và không biết gì trong 11.5 phần trăm còn lại. Trung bình cũng là $0.115 \cdot 600 = 69$ bit.
- Mỗi khối có thể có một vài bit sai.
- Mọi khối có thể bị mất hoàn toàn.

Ba định lý của chương này trả lời tờ quảng cáo.

1. *Khối.* Ít nhất 11 phần trăm số khối của mã này là sai (@thm:cnvs-weak-converse). Các khối dài hơn không giúp gì. Với tốc độ 0.6, cận tăng theo độ dài và tiến tới 11.5 phần trăm.
2. *Bit.* Tính trung bình, ít nhất 1.5 phần trăm số bit của thông điệp là sai, với mỗi độ dài khối (@prop:cnvs-bit-error).
3. *Khối dài.* Trường hợp thứ nhất trong danh sách trên không thể xảy ra với các khối dài. Với độ dài khối 1000, không quá 24.3 phần trăm số khối là đúng, với độ dài 10000 không quá 2 phần trăm, và với độ dài 100000 không quá 0.2 phần trăm (@thm:cnvs-strong-converse).

Người mua có thể hy vọng vào một ý tưởng mới mà chưa ai thử. Các định lý này loại trừ khả năng đó, vì chúng đúng với mỗi bộ mã hóa và mỗi bộ giải mã. Các định lý này đếm thông tin hoặc đếm các tập gồm các từ đầu ra, và không bao giờ nhìn vào bên trong mã.

Còn phản hồi thì sao? Giả sử bên nhận có một máy phát mạnh và có thể gửi trả lại mỗi bit nhận được mà không có sai số. Khi đó, tại mỗi thời điểm, bên gửi biết điều gì đã bị sai. Ngay cả vậy cũng không cứu được tờ quảng cáo, và cận 11 phần trăm vẫn giữ nguyên (@thm:cnvs-feedback).

Với tốc độ nhỏ hơn 0.531, các định lý không nói gì, và điều đó là hợp lý. Chương 9 chứng minh rằng có các mã với sai số nhỏ cho mỗi tốc độ nhỏ hơn dung lượng. Vậy số 0.531 là ranh giới chính xác.

::: check chk:cnvs-opening
1. Đường truyền được thay bằng một kênh xóa nhị phân làm mất mỗi bit với xác suất 0.4. Một mã gửi 700 bit cân đối trong 1000 lần dùng kênh. Còn lại ít nhất bao nhiêu bit bất định?
2. Người bán hàng gửi thông điệp $00 \ldots 0$ một triệu lần và cho thấy rằng lần nào bộ giải mã cũng đúng. Vì sao việc này không chứng minh được gì?
3. Cũng công ty đó chào bán một mã có tốc độ 0.5. Ba định lý nói gì về mã này?
:::
