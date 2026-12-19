---
title: Ghi chú
source: content/P3-probability-theory/05-weak-convergence/notes.md
source_hash: "9ae63988"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1912, Eduard Helly chứng minh định lý chọn của ông cho các hàm có biến phân bị chặn trên một khoảng, trong một bài báo về phiếm hàm tuyến tính [@helly1912]. Paul Lévy dùng hàm phân phối và hàm đặc trưng để nghiên cứu giới hạn của các phân phối trong cuốn sách năm 1925 của ông, và khoảng cách của @def:wconv-levy-distance mang tên ông [@levy1925]. Năm 1925, Evgeny Slutsky nghiên cứu sự hội tụ theo xác suất của các hàm của biến ngẫu nhiên [@slutsky1925]. Bổ đề mang tên ông là một dạng muộn hơn của các kết quả đó.

Alexandr Aleksandrov phát triển lý thuyết hội tụ yếu của các độ đo trên các không gian tổng quát trong một loạt bài báo từ 1940 đến 1943, với các dạng trên tập đóng và tập mở của @thm:wconv-portmanteau [@aleksandrov1943]. Năm 1956, Yuri Prokhorov chứng minh @thm:wconv-prokhorov trên một không gian mêtric khả li đầy đủ, và đưa ra mêtric của @def:wconv-levy-prokhorov [@prokhorov1956]. Trong cùng tập của cùng tạp chí đó, Anatoliy Skorokhod chứng minh @thm:wconv-skorokhod và đưa ra không gian các quỹ đạo có bước nhảy [@skorokhod1956]. Cuốn sách năm 1968 của Patrick Billingsley tập hợp lý thuyết này và biến nó thành công cụ chuẩn cho các định lý giới hạn của quá trình [@billingsley1968].

## Đi tiếp từ đây

Chương 6 chứng minh định lý liên tục Lévy: các phân phối hội tụ yếu khi và chỉ khi các hàm đặc trưng của chúng hội tụ. Chứng minh của nó dùng @thm:wconv-helly và @prop:wconv-tight-real, và nó cho chứng minh tổng quát của @thm:clt đã hứa trong P1. Chương 7 chứng minh định lý Lindeberg và Feller, và cận Berry-Esseen của @prop:berry-esseen, cận này chặn khoảng cách Kolmogorov của @ex:wconv-distances. Chương 13 dựng chuyển động Brown. P4 chứng minh định lý Donsker, sự hội tụ theo phân phối của các bước ngẫu nhiên tới chuyển động Brown trong không gian $C[0, 1]$. Ở đó, tính chặt được kiểm tra bằng định lý Arzelà và Ascoli của N3, và định lý Prokhorov cho các dãy con hội tụ.

## Sách khác

Lần xuất bản thứ hai của cuốn sách của Billingsley chứng minh mọi kết quả của chương này trên các không gian mêtric, với biểu diễn Skorokhod và mêtric Lévy-Prokhorov trong Mục 6 [@billingsley1999]. Rick Durrett (2019) trình bày hội tụ yếu trên đường thẳng, định lý Helly, tính chặt và khoảng cách Lévy [@durrett2019, Section 3.2]. Billingsley (1995) đưa ra cùng các kết quả trên đường thẳng, với biểu diễn Skorokhod bằng phân vị [@billingsley1995, Section 25].

## Lean

Trong Mathlib, các phân phối trên một không gian tôpô $\Omega$ lập thành kiểu `MeasureTheory.ProbabilityMeasure Ω`, và tôpô của nó là tôpô của hội tụ yếu (@def:wconv-weak). `ProbabilityMeasure.tendsto_iff_forall_integral_tendsto` nói rằng một dãy hội tụ khi và chỉ khi tích phân của các hàm liên tục bị chặn hội tụ. Hội tụ theo phân phối của các biến ngẫu nhiên là `MeasureTheory.TendstoInDistribution`.

Định lý portmanteau nằm trong `Mathlib.MeasureTheory.Measure.Portmanteau`: `ProbabilityMeasure.limsup_measure_closed_le_of_tendsto` (tập đóng), `ProbabilityMeasure.le_liminf_measure_open_of_tendsto` (tập mở), `ProbabilityMeasure.tendsto_measure_of_null_frontier_of_tendsto` (tập liên tục) và `tendsto_iff_forall_lipschitz_integral_tendsto` (hàm Lipschitz). @exr:wconv-lean dùng kết quả thứ nhất trong số này.

Họ chặt là `MeasureTheory.IsTightMeasureSet`. Định lý Prokhorov là `isCompact_closure_of_isTightMeasureSet` và `isTightMeasureSet_of_isCompact_closure`, và mêtric của @def:wconv-levy-prokhorov là `MeasureTheory.LevyProkhorov`, trong tệp `LevyProkhorovMetric.lean`. Bổ đề Slutsky xuất hiện dưới tên `MeasureTheory.TendstoInDistribution.prodMk_of_tendstoInMeasure_const`. Định lý chọn Helly và biểu diễn Skorokhod chưa được tìm thấy trong Mathlib.
