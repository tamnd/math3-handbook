---
title: "Ghi chú"
source: content/D9-boolean-functions/01-fourier-expansion/notes.md
source_hash: "5d65ee06"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. L. Walsh định nghĩa các hàm của ông năm 1923 trên khoảng đơn vị [@walsh1923]. Ông chứng minh rằng chúng tạo thành một hệ trực chuẩn đầy đủ. Phần ghi chú của Chương 1 trong [@odonnell2014] kể phần còn lại của câu chuyện. R. Paley thực hiện nghiên cứu lớn đầu tiên về chuỗi Walsh năm 1932. N. Vilenkin năm 1947 và N. Fine năm 1949 thấy rằng các hàm Walsh là các đặc trưng của một nhóm các từ nhị phân. A. Bonami năm 1968 và K. Kiener năm 1969 có lẽ là những người đầu tiên xếp các đặc trưng $\chi_S$ theo kích thước của $S$, như chương này làm.

Trong nghiên cứu về các mạch chuyển mạch, D. E. Muller dùng các hệ số này năm 1954 để chia các hàm trên 4 bit thành các lớp, và I. Ninomiya năm 1958 cùng S. Golomb năm 1959 đã nghiên cứu chúng. R. Titsworth tính khai triển của $\mathrm{Maj}_n$ năm 1962, bằng các hàm sinh và các tích phân chu tuyến.

O. Rothaus đặt tên và nghiên cứu các hàm bent vào khoảng năm 1966, và ông công bố chúng năm 1976 [@rothaus1976]. Nguyên lý bất định trên hình lập phương Boole có từ T. Matolcsi và J. Szűcs năm 1973 (phần ghi chú của Chương 3 trong [@odonnell2014]). D. Donoho và P. Stark chứng minh các bất đẳng thức cùng loại cho các nhóm khác và dùng chúng để khôi phục các tín hiệu có ít giá trị khác không [@donohostark1989]. Biến đổi nhanh là trường hợp hình lập phương của biến đổi Fourier nhanh của J. Cooley và J. Tukey [@cooley1965].

## Đi tiếp từ đây

Chương 2 đo quyền lực của mỗi bit bằng độ ảnh hưởng và chứng minh bất đẳng thức Poincaré bằng đẳng thức Parseval. Chương 3 nghiên cứu bậc. Chương 4 thêm nhiễu và đọc kết quả từ các trọng lượng $W^k[f]$. Chương 5 dùng tích chập để thử xem một hàm có phải là đặc trưng hay không, và tìm các hệ số lớn từ ít giá trị. Chương 6 chứng minh tính siêu co. Chương 7 dùng nó cho các định lý của Kahn, Kalai và Linial và của Friedgut. Chương 8 thay độ đo đều bằng độ đo lệch của D4 Chương 12. Chương 9 và Chương 10 chuyển từ hình lập phương sang không gian Gauss. Các đặc trưng của những nhóm hữu hạn khác, với các giá trị phức, thuộc về các tập về giải tích Fourier (N8) và về tổ hợp cộng tính (D8). Ở đó, ánh xạ từ $f$ đến các hệ số của nó được gọi là biến đổi Walsh-Hadamard.

## Sách khác

[@odonnell2014, Chapters 1 and 3] bao quát nội dung của chương này, và Mục 5.3 của sách đó tính các hệ số của hàm đa số. [@garbansteif2014, Chapter IV] trình bày cùng khai triển này và hướng tới độ nhạy với nhiễu của mô hình thấm. Cuốn sách thứ nhất và bản ghi bài giảng là nguồn của cuốn thứ hai có miễn phí trên arXiv.

Mathlib xem các đặc trưng của một nhóm cộng hữu hạn là `AddChar`. Nó có trung bình của chúng, `AddChar.expect_eq_ite`, và tính độc lập tuyến tính của chúng, `AddChar.linearIndependent` [@mathlib2026]. Các đặc trưng thực của hình lập phương, các hệ số của hàm đa số và nguyên lý bất định trên hình lập phương Boole không có trong Mathlib.
