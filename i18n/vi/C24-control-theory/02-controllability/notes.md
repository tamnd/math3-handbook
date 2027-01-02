---
title: Ghi chú
source: content/C24-control-theory/02-controllability/notes.md
source_hash: "ab753aec"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kalman đã biến tính điều khiển được thành một đề tài riêng. Bài báo năm 1960 của ông về điều khiển tối ưu [@kalman1960b] và bài báo năm 1963 của ông về việc mô tả các hệ tuyến tính [@kalman1963] nằm trong số các công trình mà phần ghi chú của Sontag ở Mục 3.10 nêu tên cho bước tiến này. Các công trình về điều khiển trước đó chỉ dùng những điều kiện tương tự như các giả thiết phụ cho những kết quả về điều khiển tối ưu. Phần tóm tắt của bài báo năm 1963 phát biểu rằng các quan hệ giữa đầu vào và đầu ra chỉ xác định phần của một hệ vừa hoàn toàn điều khiển được vừa hoàn toàn quan sát được. Chương 3 trở lại điều này.

Tiêu chuẩn của @thm:ctrb-hautus mang tên Hautus [@hautus1969]. Theo phần ghi chú của Sontag ở Mục 3.10, tiêu chuẩn này xuất hiện lần đầu trong một cuốn sách của Popov và trong một cuốn sách của Belevitch. Cuốn sách của Popov ra đời bằng tiếng Romania năm 1966, và tiêu chuẩn là Định lý 1 ở trang 320 của bản dịch tiếng Anh. Hautus là người đầu tiên nhấn mạnh phạm vi áp dụng rộng của nó, và một bài báo sau đó của ông đã mở rộng nó cho bài toán ổn định hóa. Tên của Popov, Belevitch và Hautus cho tên gọi khác, tiêu chuẩn PBH.

Bài báo năm 1963 của Hermann về bài toán tính tiếp cận được [@hermann1963] hỏi một hệ phi tuyến tới được những trạng thái nào. Phần ghi chú của Sontag ở Mục 4.7 xếp nó vào số các công trình sớm mà việc nghiên cứu có hệ thống về tính điều khiển được phi tuyến vào đầu những năm 1970 đã dựa vào. Cũng phần ghi chú đó, ở Mục 3.10, truy nguồn gốc của @thm:ctrb-bounded và của tốc độ trong @prop:ctrb-short-time với một đầu vào về các bài báo năm 1980 và năm 1988.

## Đi tiếp đến đâu

Chương 3 xét tính quan sát được, tính chất đối ngẫu, và gặp lại ma trận Gram cho các đầu ra. Chương 4 đặt các nghiệm của đa thức $\det(sI - A - BK)$ vào những chỗ ta muốn, và làm được điều đó đúng với các cặp điều khiển được. Để ổn định hóa, chương đó dùng khối $A_{22}$ của @thm:ctrb-decomposition, tiêu chuẩn Hautus, và một ma trận Gram với $e^{-As}$. Mục 11.8 áp dụng @cor:ctrb-local dọc theo một đường cong không hằng.

## Sách khác

Chương 3 của sách của Sontag [@sontag1998] xét điều kiện hạng, tiêu chuẩn Hautus, các hệ thay đổi theo thời gian, tính điều khiển được địa phương và các điều khiển bị chặn, theo một thứ tự gần với chương này. Chương 3 của sách của Trentelman, Stoorvogel và Hautus [@trentelmanstoorvogelhautus2001] xét tính điều khiển được và các tiêu chuẩn của nó, trong một cuốn sách làm việc với các không gian con. Sách của Hespanha [@hespanha2018] xét tính điều khiển được và các ma trận Gram bằng ngôn ngữ của trạng thái. Phần 1 của sách của Coron [@coron2007] bắt đầu bằng một tổng quan về các hệ tuyến tính hữu hạn chiều, rồi chuyển sang các phương trình đạo hàm riêng.

Trong Mathlib [@mathlib2026], `Matrix.rank` là hạng của một ma trận, và `Matrix.rank_mul_eq_right_of_isUnit_det` nói rằng một thừa số khả nghịch không làm thay đổi hạng. Định lý Cayley-Hamilton là `Matrix.aeval_self_charpoly`. `Matrix.fromCols` đặt các khối cạnh nhau, như trong $[B, AB]$. Với @cor:ctrb-local, `HasStrictFDerivAt.map_nhds_eq_of_surj` nói rằng một ánh xạ có đạo hàm toàn ánh biến các lân cận thành các lân cận.
