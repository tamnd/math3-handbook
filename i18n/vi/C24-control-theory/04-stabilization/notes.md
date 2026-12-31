---
title: Ghi chú
source: content/C24-control-theory/04-stabilization/notes.md
source_hash: "37b878f3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của Sontag [@sontag1998, Section 5.10, p. 256] kể lại lịch sử của phép đặt cực điểm. Với một đầu vào, chứng minh được tìm ra vào cuối thập niên 1950, và Kalman ghi công cho J. Bertram, khoảng năm 1959. Với nhiều đầu vào trên trường số phức, Langenhop đã cho chứng minh đầu tiên, và Popov tìm ra một chứng minh một cách độc lập khoảng năm 1964. Trên trường số thực, Wonham đã cho một chứng minh đầy đủ năm 1967 [@wonham1967]. Phép đưa về một đầu vào, con đường của @sec:stbz-pole-placement, xuất hiện trong một bình luận năm 1968 [@heymannwonham1968]. Sontag trích dẫn nó dưới tên của Heymann, và Crossref ghi Heymann và Wonham là các tác giả. Công thức mang tên Ackermann, người có bài báo về thiết kế các hệ điều khiển tuyến tính xuất hiện năm 1972 [@ackermann1972]. Sontag phát biểu công thức này ở Bài tập 5.1.12, trang 188.

Ở trang 344 Sontag viết rằng các bộ quan sát bắt đầu với J. E. Bertram và R. W. Bass. Theo cùng trang đó, cách trình bày có hệ thống đầu tiên là của Luenberger vào đầu thập niên 1960. Bài báo của Luenberger về các bộ quan sát cho các hệ nhiều biến xuất hiện năm 1966 [@luenberger1966]. Blondel và Tsitsiklis đã chứng minh năm 1997 rằng bài toán tĩnh với các cận cho độ lợi là NP-khó [@blondeltsitsiklis1997].

## Đi tiếp đến đâu

Mục 5.6 dùng @thm:stbz-linearization. Chương 6 tìm một độ lợi từ một phương trình Riccati và cần @thm:stbz-stabilizable. Chương 7 đặt bộ lọc Kalman vào chỗ của bộ quan sát và dùng @thm:stbz-separation. Các Chương 7 và 8 xây dựng trên các bộ điều khiển của @thm:stbz-output-feedback.

Chứng minh của @thm:stbz-ackermann dùng định lý Cayley-Hamilton của A2, Chương 5, và các ma trận đồng hành xuất hiện ở A2, Chương 7. Các Mục 4.7 và 4.8 dùng phép tuyến tính hóa và các hàm Lyapunov của N4, các Chương 9 và 10. Bất đẳng thức ma trận của @prop:stbz-lmi dẫn tới các bài toán quy hoạch nửa xác định của C4, Chương 9.

## Sách khác

Các Chương 5 và 7 trong sách của Sontag [@sontag1998] trình bày phép đặt cực điểm, ổn định hóa, các bộ quan sát và phản hồi động, gần với chương này. Sách của Trentelman, Stoorvogel và Hautus [@trentelmanstoorvogelhautus2001] trình bày ổn định hóa và các bộ quan sát bằng các không gian con bất biến.

Trong Mathlib [@mathlib2026], `Matrix.charpoly` là đa thức đặc trưng. `Matrix.aeval_self_charpoly` là định lý Cayley-Hamilton, bước $p(A + bK) = 0$ trong chứng minh của @thm:stbz-ackermann. `Matrix.charpoly_transpose` nói rằng $A^{\mathsf T}$ và $A$ có cùng đa thức đặc trưng; sự kiện này biến các bộ quan sát thành các độ lợi. `Matrix.PosDef` là điều kiện $P > 0$ của @prop:stbz-lmi.
