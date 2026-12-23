---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/03-area-coarea/notes.md
source_hash: "058804d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Schwarz tìm ra các khối đa diện của mình vào khoảng năm 1880 và công bố ví dụ này trong tuyển tập công trình của ông [@schwarz1890]. Nó cho thấy diện tích của các khối đa diện nội tiếp không nhất thiết hội tụ tới diện tích của mặt. Tích phân, độ dài và diện tích là ba từ trong nhan đề luận án năm 1902 của Lebesgue [@lebesgue1902].

Cauchy viết một công trình về độ dài của các đường cong và diện tích của các mặt cong [@cauchy2009]. Công thức của @sec:arco-cauchy mang tên ông. Bất đẳng thức của @sec:arco-eilenberg mang tên Samuel Eilenberg.

Federer có công thức đối diện tích cho các ánh xạ Lipschitz trong bài báo của ông về các độ đo độ cong [@federer1959]. Một năm sau, Fleming và Rishel đưa ra công thức cho các hàm có gradient là một độ đo [@flemingrishel1960]. Weyl tính thể tích của các ống quanh các đa tạp con vào năm 1939 [@weyl1939b].

## Đi tiếp từ đây

Chương 4 mở rộng cả hai công thức từ $\mathbb{R}^n$ sang các tập khả trường. Mục 6.4 chứng minh công thức đối diện tích cho các hàm có biến phân bị chặn. Mục 8.7 dùng các lát cắt để cắt các dòng.

## Sách khác

[@federer1969] có công thức diện tích, công thức đối diện tích và bất đẳng thức Eilenberg ở mức tổng quát cao. [@evansgariepy2015] chứng minh cả hai công thức cho các ánh xạ Lipschitz, và [@krantzparks2008] là một giáo trình thứ hai.

Thư viện Mathlib [@mathlib2026] có trường hợp $m = N$ của @cor:arco-change, cho một ánh xạ đơn ánh có đạo hàm tại mỗi điểm của một tập đo được. Tên của nó là `MeasureTheory.lintegral_image_eq_lintegral_abs_det_fderiv_mul`.
