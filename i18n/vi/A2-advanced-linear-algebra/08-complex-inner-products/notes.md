---
title: Ghi chú
source: content/A2-advanced-linear-algebra/08-complex-inner-products/notes.md
source_hash: "a48a5d1a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Charles Hermite gặp các ma trận đối xứng liên hợp năm 1855, trong một ghi chú ngắn về một định lý của Cauchy về ma trận đối xứng [@hermite1855]. Ông chứng minh rằng các trị riêng của chúng là số thực, và tên ông gắn liền với chúng từ đó. Năm 1907 Frigyes Riesz [@riesz1907] và Maurice Fréchet [@frechet1907] in hai ghi chú trong cùng một số của Comptes rendus. Họ chứng minh @thm:cip-riesz cho không gian các hàm có bình phương với tích phân hữu hạn.

Otto Toeplitz [@toeplitz1918] định nghĩa miền giá trị số năm 1918 và chứng minh rằng biên của nó lồi, và Felix Hausdorff [@hausdorff1919] hoàn tất chứng minh tính lồi một năm sau đó. John von Neumann đưa ra các tiên đề của không gian tích trong phức trong cuốn sách năm 1932 của ông về cơ học lượng tử [@vonneumann1932], với vị trí tuyến tính đứng trước. Paul Dirac viết tích trong dưới dạng một cặp ngoặc $\langle u | v \rangle$ gồm một "bra" và một "ket" [@dirac1939], với liên hợp ở bên trái, và vật lý giữ thứ tự này. Mathlib theo vật lý.

Joseph Fourier khai triển nhiệt trong một thanh thành chuỗi các hàm sin và cosin năm 1822 [@fourier1822]. Carl Friedrich Gauss tìm ra phương pháp nhanh cho biến đổi rời rạc khoảng năm 1805, để khớp quỹ đạo các tiểu hành tinh, nhưng ông không công bố. James Cooley và John Tukey tìm lại nó năm 1965 [@cooley1965], và Heideman, Johnson và Burrus lần theo lịch sử về tới Gauss [@heideman1984].

## Đi tiếp từ đây

Chương 9 chứng minh định lý phổ: một toán tử có một cơ sở trực chuẩn gồm các vectơ riêng khi và chỉ khi nó chuẩn tắc, $T^*T = TT^*$. Sau đó chương này dựng phân tích cực và phân tích giá trị kỳ dị. Chương 10 bỏ tính dương của quy tắc 3 và nghiên cứu các dạng song tuyến tính và dạng toàn phương còn lại.

Trong N2 gradient của một hàm là vectơ Riesz của đạo hàm của nó, như @sec:cip-riesz đã nói. Trong P3 hàm đặc trưng của một phân phối là một biến đổi Fourier. Trong C1 biến đổi Fourier nhanh của @exr:cip-fft trở thành một công cụ để nhân đa thức và nhân các số nguyên lớn.

## Sách khác

Axler [@axler2024] đi theo cùng thứ tự các chủ đề, với vị trí tuyến tính đứng trước (xem @pit:cip-order). Halmos [@halmos1958] cho cách nhìn không dùng tọa độ về toán tử liên hợp và không gian đối ngẫu. Roman [@roman2008] trình bày biểu diễn Riesz và đặt trường hợp thực và phức cạnh nhau, còn Horn và Johnson [@hornjohnson2013] là tài liệu tham khảo cho các sự kiện về ma trận.
