---
title: "Ghi chú"
source: content/P4-stochastic-processes/13-donsker/notes.md
source_hash: "ba5cc7f7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Erdős và Mark Kac (1946) nghiên cứu các phân phối giới hạn của các phiếm hàm của tổng các biến độc lập, chẳng hạn như cực đại [@erdoskac1946]. Trong chương này, ta đi theo kế hoạch mang tên “nguyên lý bất biến”: chứng minh rằng giới hạn là như nhau với mọi loại bước, rồi tính nó cho một loại bước. Monroe Donsker (1951) chứng minh một định lý giới hạn cho các quỹ đạo [@donsker1951]. Yuri Prokhorov (1956) gắn sự hội tụ yếu trên các không gian mêtric với tính compact [@prokhorov1956]. Cũng trong năm đó, Anatoliy Skorokhod nghiên cứu các quỹ đạo có bước nhảy [@skorokhod1956].

Luật lôgarit lặp cho các bước độc lập cùng phân phối có phương sai hữu hạn là kết quả của Philip Hartman và Aurel Wintner (1941) [@hartmanwintner1941]. Volker Strassen (1964) chứng minh một nguyên lý bất biến cho luật này [@strassen1964]. Chứng minh trong @sec:dnsk-lil bằng một phép nhúng thuộc loại này.

## Đi tiếp từ đây

P7 dùng sự hội tụ của quá trình thực nghiệm cho các kiểm định và cho các dải tin cậy. P6 cần các giới hạn của quỹ đạo cho những xấp xỉ rời rạc của các quá trình khuếch tán. Ở đó, giới hạn là nghiệm của một phương trình vi phân ngẫu nhiên. Kế hoạch của chứng minh vẫn như vậy: trước hết là tính chặt, rồi đến các phân phối hữu hạn chiều hoặc một cách mô tả khác của giới hạn.

## Sách khác

Cuốn sách của Patrick Billingsley là tài liệu chuẩn về sự hội tụ yếu trong $C[0, 1]$ và trong không gian $D[0, 1]$ các quỹ đạo có bước nhảy [@billingsley1999]. Cuốn sách của Peter Mörters và Yuval Peres trình bày chuyển động Brown chi tiết hơn [@morters2010].

## Lean

Mathlib có các tập độ đo chặt (`MeasureTheory.IsTightMeasureSet`), và có định lý Prokhorov theo cả hai chiều: `isCompact_closure_of_isTightMeasureSet` và `MeasureTheory.isTightMeasureSet_of_isCompact_closure`. Sự hội tụ yếu của các độ đo xác suất được mô tả bởi `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_tendsto`, và các tập compact gồm các hàm được mô tả bởi `BoundedContinuousFunction.arzela_ascoli`. Theo như ta biết, Mathlib chưa có phiên bản nào của định lý Donsker, phép nhúng Skorokhod hay luật lôgarit lặp [@mathlib2026].
