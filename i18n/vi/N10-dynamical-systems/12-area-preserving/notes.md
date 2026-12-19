---
title: Ghi chú
source: content/N10-dynamical-systems/12-area-preserving/notes.md
source_hash: "6819ca16"
translator: agent
reviewed_by: ""
---

## Lịch sử

Công trình của Poincaré về bài toán ba vật [@poincare1890] đưa vào các lát cắt của dòng, sự hồi quy và các điểm đồng luân. Bài báo cuối cùng của ông [@poincare1912] phát biểu định lý điểm bất động cho các ánh xạ xoắn của hình vành khăn, mà Birkhoff đã chứng minh [@birkhoff1913a]; cuốn sách của Birkhoff [@birkhoff1927] tìm các quỹ đạo bi-a tuần hoàn bằng cách làm cực đại chu vi. Kolmogorov [@kolmogorov1954] công bố sự tồn tại bền vững của các xuyến bất biến, Arnold [@arnold1963] chứng minh nó cho các hàm Hamilton giải tích và Moser [@moser1962] cho các ánh xạ xoắn trơn. Hénon và Heiles [@henon1964] quan sát sự vỡ của các xuyến trên máy tính. Chirikov [@chirikov1979] nghiên cứu ánh xạ chuẩn và sự chồng lấn của các cộng hưởng, và Greene [@greene1979] xác định vị trí của đường tròn vàng cuối cùng. MacKay và Percival [@mackay1985] và Mather [@mather1984] chứng minh các chặn mà vượt quá chúng thì không còn đường tròn bất biến nào. Bunimovich [@bunimovich1979] chứng minh bàn sân vận động là ergodic. Meiss tổng quan về chủ đề này [@meiss1992].

## Đi tiếp đến đâu

C20 Toán học của Trái Đất và bầu trời áp dụng định lý KAM cho chuyển động của các hành tinh. Lý thuyết ergodic của bàn sân vận động và của các bàn bi-a hyperbolic là một phần của N16.

## Các sách khác

[@arnold1989] trình bày cơ học Hamilton, hình học symplectic và định lý KAM. [@moser1973] chứng minh định lý xoắn cùng với các chuyển động ổn định và ngẫu nhiên. [@katok1995] trình bày ánh xạ xoắn và bi-a, [@tabachnikov2005] trình bày bi-a, và [@guckenheimer1983] trình bày ánh xạ Poincaré của các bộ dao động cưỡng bức.

Trong Mathlib [@mathlib2026], `Matrix.symplecticGroup` là nhóm của @def:apm-symplectic-matrix, với $J$ ngược dấu. `SymplecticGroup.mem_iff'` cho điều kiện $M^{\mathsf T} J M = J$, và `SymplecticGroup.symplectic_det` nói rằng $\det M$ là một phần tử khả nghịch. `Matrix.det_fin_two` và `Matrix.det_fin_two_of` tính các định thức $2 \times 2$ (@exr:apm-lean). @thm:apm-recurrence là `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem`, và chặn của nó cho $n$ là `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem_of_measure_univ_lt_mul_measure`. @thm:apm-generating-function và @thm:apm-kam chưa có trong Mathlib.
