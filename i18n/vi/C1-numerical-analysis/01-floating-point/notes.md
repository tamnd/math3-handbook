---
title: "Ghi chú"
source: content/C1-numerical-analysis/01-floating-point/notes.md
source_hash: "9da54316"
translator: agent
reviewed_by: ""
---

## Lịch sử

Máy tính rơle Z3 của K. Zuse năm 1941 đã dùng số dấu phẩy động nhị phân. Trong những năm 1960 và 1970, mỗi hãng sản xuất máy tính có định dạng và quy tắc làm tròn riêng. W. Kahan dẫn dắt công việc dẫn tới chuẩn IEEE 754 năm 1985, được sửa đổi năm 2008 và 2019 [@ieee2019], và nhận Giải Turing năm 1989 cho công việc này. Ghi chú của ông về phép cộng có bù [@kahan1965] có từ trước đó.

J. Wilkinson xây dựng phép phân tích sai số làm tròn trong những năm 1950 tại Phòng thí nghiệm Vật lý Quốc gia ở Anh. Bài báo của ông [@wilkinson1959] mô tả đa thức ở @sec:flp-conditioning, mà ông tình cờ gặp, và cuốn sách của ông [@wilkinson1963] biến phân tích sai số ngược thành phương pháp chuẩn. P. Sterbenz chứng minh bổ đề của mình năm 1974, và bài tổng quan của D. Goldberg [@goldberg1991] đưa các kết quả này đến với người lập trình. W. Horner công bố phương pháp của mình năm 1819, nhưng các nhà toán học Trung Quốc thế kỷ mười ba và I. Newton đã biết nó sớm hơn.

## Đi tiếp từ đây

Mô hình chuẩn mở đầu mọi phép phân tích sai số trong tập này. Chương 2 dùng cận chạy cùng phép tính của lược đồ Horner để dừng phương pháp Newton. Chương 7 chứng minh tính ổn định ngược của phép khử Gauss từ @eq:flp-model, và Chương 11 biến hệ thức truy hồi không ổn định của @sec:flp-stability thành một lý thuyết về tính ổn định cho các phương pháp nhiều bước. C3 tiếp tục phép phân tích cho đại số tuyến tính số.

Các phép biến đổi không sai số, như trong @lem:flp-two-sum, cho các lược đồ Horner có bù và các tích vô hướng chính xác như khi dùng độ chính xác gấp đôi [@muller2018]. Độ chính xác hỗn hợp dùng các định dạng 16 bit, như bfloat16 với $u = 2^{-8}$, cho phần lớn công việc, và dùng độ chính xác kép ở những chỗ mà phép phân tích nói là cần.

## Sách khác

N. Higham [@higham2002], Chương 1 đến 5, là tài liệu tham khảo cho chương này, với chứng minh đầy đủ và lịch sử. M. Overton [@overton2001] là một nhập môn ngắn về IEEE 754. J.-M. Muller và các đồng tác giả [@muller2018] viết cuốn sổ tay về số học dấu phẩy động. L. Trefethen và D. Bau [@trefethenbau1997, Lectures 13 to 15] trình bày số dấu phẩy động và tính ổn định bằng ngôn ngữ của đại số tuyến tính.
