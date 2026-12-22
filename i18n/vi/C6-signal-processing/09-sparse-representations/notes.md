---
title: "Ghi chú"
source: content/C6-signal-processing/09-sparse-representations/notes.md
source_hash: "32af1d72"
translator: agent
reviewed_by: ""
---

## Lịch sử

Welch chứng minh cận của ông năm 1974, cho các tập tín hiệu cần dễ phân biệt với nhau [@welch1974]. Mallat và Zhang đưa ra theo đuổi khớp cho các tín hiệu năm 1993, với một từ điển gồm các cửa sổ được điều biến [@mallatzhang1993]. Cùng năm đó Pati, Rezaiifar và Krishnaprasad thêm phép chiếu lên tất cả các cột đã chọn, và đặt tên cho phương pháp này [@pati1993]. Donoho và Johnstone chứng minh bất đẳng thức với nhà tiên tri cho phép lấy ngưỡng năm 1994 [@donohojohnstone1994]. Natarajan chỉ ra năm 1995 rằng việc tìm nghiệm thưa nhất là NP-khó [@natarajan1995]. Chen, Donoho và Saunders đề xuất theo đuổi cơ sở năm 1998 và giải nó như một quy hoạch tuyến tính [@chendonohosaunders1998]. Lasso của Tibshirani, có liên quan với nó, ra đời năm 1996 [@tibshirani1996].

Năm 2001 Donoho và Huo chứng minh cho các cặp cơ sở rằng chuẩn 1 tìm ra biểu diễn thưa nhất [@donohohuo2001]. Họ bắt đầu từ nguyên lý bất định của Donoho và Stark [@donohostark1989]. Elad và Bruckstein chứng minh cận $p + q \ge \frac2\mu$ cho hai cơ sở [@eladbruckstein2002]. Năm 2003, Donoho và Elad [@donohoelad2003] cùng với Gribonval và Nielsen [@gribonvalnielsen2003] xét các từ điển tổng quát. Từ *spark* đến từ bài báo của Donoho và Elad. Tropp đưa ra điều kiện cho phương pháp tham lam năm 2004 [@tropp2004].

Phương pháp các hướng tối ưu ra đời năm 1999 [@engan1999], và K-SVD năm 2006 [@aharonelad2006].

## Đi tiếp từ đây

Các định lý về hai phương pháp cho phép nhiều nhất khoảng $\frac{1}{2\mu}$ thành phần khác không. Với $N \ge 2m$, số này nhiều nhất cỡ $\sqrt m$, theo cận Welch. Chương 10 lấy các ma trận ngẫu nhiên và thay độ kết hợp bằng một điều kiện trên mọi tập gồm $k$ cột. Khi đó $k$ có thể tăng gần như $m$.

## Sách khác

[@mallat2009, Chapters 9, 11 and 12] trình bày phép xấp xỉ, nhiễu và các từ điển cho sóng con, với các tốc độ cho nhiều lớp hàm. [@foucartrauhut2013, Chapters 2 to 5] cho lý thuyết về các nghiệm thưa, các phương pháp tham lam, theo đuổi cơ sở và độ kết hợp. [@elad2010] thêm các ứng dụng vào hình ảnh.

Mathlib có nhiều công cụ trong số này [@mathlib2026]. Bước cuối của @thm:sprs-stechkin là `four_mul_le_sq_add`, và @exr:sprs-lean là `sq_sum_le_card_mul_sum_sq`. Ma trận gồm mọi tích vô hướng của một họ là `Matrix.gram`, và `norm_inner_le_norm` cho $\mu \le 1$. Định thức trong @exr:sprs-vandermonde là `Matrix.det_vandermonde`, với `Matrix.det_vandermonde_ne_zero_iff` cho các số khác nhau từng đôi. Chúng tôi không tìm thấy spark, độ kết hợp tương hỗ và theo đuổi cơ sở trong Mathlib.
