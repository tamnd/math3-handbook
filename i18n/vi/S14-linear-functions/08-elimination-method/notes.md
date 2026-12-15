---
title: Ghi chú
source: content/S14-linear-functions/08-elimination-method/notes.md
source_hash: "837c9631"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp cộng đại số là phương pháp tổng quát lâu đời nhất để giải hệ phương trình bậc nhất. Cuốn sách Trung Quốc *Cửu chương toán thuật* (Chín chương về nghệ thuật tính toán) đưa ra ví dụ đầu tiên được biết đến về những phương pháp ma trận như vậy [@oconnor1996]. Một bài toán trong sách nói về ba loại lúa: ba bó loại thứ nhất, hai bó loại thứ hai và một bó loại thứ ba được 39 đấu, và tiếp theo là hai dữ kiện nữa [@oconnor1996]. Sách viết các số thành một bảng trên bàn tính. Sau đó sách nhân một cột với 3 rồi trừ một cột khác khỏi nó nhiều lần nhất có thể [@oconnor1996]. Đây chính là phương pháp cộng đại số, làm trên các cột số thay vì trên các phương trình viết ra.

Ở châu Âu, phương pháp này chỉ trở nên phổ biến vào đầu thế kỷ mười chín [@oconnor1996]. Carl Friedrich Gauss nghiên cứu quỹ đạo của tiểu hành tinh Pallas bằng các quan sát được thực hiện từ năm 1803 đến năm 1809. Từ đó ông nhận được một hệ sáu phương trình bậc nhất với sáu ẩn [@oconnor1996]. Ông giải hệ này bằng một cách khử có hệ thống, ngày nay gọi là phép khử Gauss [@oconnor1996].

::: note {for=history}
Bạn có biết? Phương pháp của *Cửu chương toán thuật* trừ các bội của một cột khỏi một cột khác, như trong @thm:elm-add, sớm hơn Gauss hơn một nghìn năm [@oconnor1996]. Cái tên “phép khử Gauss” vinh danh một người dùng về sau, không phải người đầu tiên.
:::

## Kiến thức này dẫn tới đâu

Chương 9 khớp các đường thẳng với dữ liệu, và Chương 10 so sánh các phương án bằng điểm mà hai đường thẳng gặp nhau. Chương 11 thay các phương trình bằng các bất phương trình. Trong S15, Chương 12, một đường thẳng cắt một parabol. Trong A1, phương pháp cộng đại số giải các hệ có nhiều phương trình và nhiều ẩn. Số $ae - bd$ của @thm:elm-formula trở thành định thức của một ma trận, và công thức trở thành quy tắc Cramer.

## Sách tham khảo

Rusczyk [@rusczyk2007] giải nhiều hệ bằng phương pháp cộng đại số, với các câu chuyện về vận tốc, hỗn hợp và chữ số. Gelfand, Glagoleva và Kirillov [@gelfand1990] giải thích các trường hợp đặc biệt bằng các đường thẳng trong mặt phẳng. Wu [@wu2020] chứng minh rằng cộng một bội của một phương trình vào phương trình kia giữ nguyên các nghiệm, như trong @thm:elm-add. Sách lớp 8 của Nhật Bản [@kodaira1992c] dạy phương pháp cộng đại số bằng phép cộng và phép trừ, và so sánh nó với phương pháp thế.
