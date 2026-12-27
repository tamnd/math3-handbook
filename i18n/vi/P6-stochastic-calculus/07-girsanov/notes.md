---
title: Ghi chú
source: content/P6-stochastic-calculus/07-girsanov/notes.md
source_hash: "e49f37c7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1944, Cameron và Martin chứng minh rằng độ đo Wiener tịnh tiến theo một hàm có đạo hàm bình phương khả tích có mật độ đối với độ đo Wiener, và họ tính được mật độ đó [@cameronmartin1944]; đây là @thm:girs-cameron-martin. Năm 1960, Girsanov xét cả các độ trôi phụ thuộc vào quỹ đạo, và tìm ra mật độ dưới dạng một hàm mũ ngẫu nhiên [@girsanov1960]. Năm 1971, Beneš chứng minh rằng một độ trôi có tăng trưởng tuyến tính cho một martingale, và dùng phép đổi độ đo để xây dựng các quá trình khuếch tán có điều khiển [@benes1971]; đây là @exr:girs-benes. Novikov tìm ra tiêu chuẩn @thm:girs-novikov năm 1972 [@novikov1972], còn Kazamaki tìm ra điều kiện yếu hơn trên $e^{L/2}$ năm 1977 [@kazamaki1977]. Năm 1974, Zvonkin khử một độ trôi Borel bị chặn khỏi một phương trình một chiều bằng một phép đổi biến không gian, từ đó có tính duy nhất theo quỹ đạo [@zvonkin1974]. Năm 1981, Veretennikov chứng minh điều tương tự trong mọi số chiều [@veretennikov1981].

## Đi tiếp từ đây

Chương 8 chứng tỏ rằng mọi martingale đối với bộ lọc của một chuyển động Brown đều liên tục. Khi đó, theo @prop:girs-exponential-form, mọi phép đổi độ đo tương đương trên bộ lọc ấy đều được cho bởi một hàm mũ ngẫu nhiên, và định lý Girsanov mô tả tất cả các phép đổi đó. Chương 11 dùng @cor:girs-brownian để tìm độ đo mà dưới đó giá chiết khấu là martingale. Chương 12 tính lại $\mathbb{E} \exp(-\int_0^1 B_s^2 \, ds)$ từ một phương trình vi phân và đối chiếu với Mục 7.5.

## Sách khác

[@karatzasshreve1991, Section 3.5] chứng minh định lý Girsanov và tiêu chuẩn Novikov, còn [@karatzasshreve1991, Section 5.3] xây dựng nghiệm yếu bằng một phép đổi độ đo. [@revuzyor1999, Chapter VIII] trình bày phép đổi độ đo cho các martingale địa phương liên tục, tiêu chuẩn Kazamaki và không gian Cameron-Martin. [@legall2016, Chapter 5] cho một chứng minh ngắn của định lý và của công thức Cameron-Martin. [@oksendal2003, Section 8.6] phát biểu định lý cho các quá trình Itô và áp dụng nó vào các phương trình và vào tài chính.

Mathlib có đạo hàm Radon-Nikodym `MeasureTheory.Measure.rnDeriv` cùng với `MeasureTheory.Measure.withDensity_rnDeriv_eq`, phân phối chuẩn `ProbabilityTheory.gaussianReal`, và `integral_gaussian`, được dùng trong @exr:girs-lean. Mathlib không có tích phân ngẫu nhiên và không có định lý Girsanov tại commit được dùng cho quyển này [@mathlib2026]. Bên ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber xây dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho xây dựng tích phân Itô dựa trên công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai đều là bản thảo chưa qua phản biện.
