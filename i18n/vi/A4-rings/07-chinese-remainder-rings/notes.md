---
title: Ghi chú
source: content/A4-rings/07-chinese-remainder-rings/notes.md
source_hash: "310978ce"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán cổ nhất được biết thuộc loại này nằm trong Tôn Tử toán kinh, sách hướng dẫn toán học của Sunzi. Niên đại của nó không chắc chắn, và các ước tính hiện đại trải từ thế kỷ thứ ba đến thế kỷ thứ năm. Bài toán 26 trong chương thứ ba của sách hỏi một số còn dư $2$ khi đếm theo từng nhóm ba, dư $3$ khi đếm theo nhóm năm và dư $2$ khi đếm theo nhóm bảy. Quy tắc của sách nhân các số dư với $70$, $21$ và $15$ rồi trừ đi các bội của $105$ [@oconnor2003sz]. Đây là các phần tử $e_i$ của @thm:rcrt-crt trong trường hợp này (@exr:rcrt-sunzi).

Qin Jiushao đưa ra một phương pháp tổng quát trong cuốn Số thư cửu chương năm 1247 của ông. Cuốn sách mở đầu bằng bài toán số dư. Qin trước hết thay các môđun không đôi một nguyên tố cùng nhau bằng các môđun đôi một nguyên tố cùng nhau có cùng các nghiệm, như trong @exr:rcrt-qin [@oconnor2003qj; @knuth1997, Section 4.3.2]. Ở châu Âu, Gauss xét các đồng dư bậc nhất và các hệ của chúng trong Phần 2 của *Disquisitiones Arithmeticae* [@gauss1801].

Dạng cho iđêan đến cùng các vành trừu tượng của thế kỷ hai mươi. Năm 1959 Garner đề xuất tính toán với các số dư của các số modulo nhiều môđun, và đưa ra một cách chuyển kết quả trở lại [@garner1959]. Các phương pháp đa môđun ngày nay là tiêu chuẩn trong đại số máy tính, cho tích, định thức và ước chung lớn nhất của các đa thức [@knuth1997, Section 4.3.2].

## Đi tiếp từ đây

Chương 9 dùng định lý cho cấu trúc của các môđun hữu hạn sinh trên một miền iđêan chính. Một môđun cyclic $R/(a)$ với $a = p_1^{k_1} \cdots p_r^{k_r}$ tách thành tích của các môđun $R/(p_i^{k_i})$. Đây là bước đi từ các nhân tử bất biến đến các ước sơ cấp, cho các nhóm abel và cho dạng chính tắc hữu tỉ của một ma trận. A5 dùng định lý để tách $F[x]/(f)$ thành các trường khi $f$ không có nhân tử lặp. Đại số giao hoán dùng các phần tử lũy đẳng để tách một vành thành các mảnh không thể tách thêm.

## Sách khác

[@dummitfoote2004, Section 7.6] chứng minh định lý cho các iđêan nguyên tố cùng nhau của một vành giao hoán theo cùng cách, và áp dụng nó cho $\mathbb{Z}/n$ và cho $F[x]$. [@knuth1997, Section 4.3.2] xem số học modulo như một phương pháp tính toán, cùng với phép chuyển đổi của Garner, lịch sử của nó, và việc chọn các môđun cho một máy tính.
