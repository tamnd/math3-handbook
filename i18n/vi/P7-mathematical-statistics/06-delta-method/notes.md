---
title: "Ghi chú"
source: content/P7-mathematical-statistics/06-delta-method/notes.md
source_hash: "06ec7a48"
translator: agent
reviewed_by: ""
---

## Lịch sử

Samuel Wilks công bố định lý của ông về tỉ số hợp lý năm 1938 [@wilks1938]. Hai kiểm định còn lại có trong bài báo năm 1943 của Abraham Wald [@wald1943] và bài báo năm 1948 của C. R. Rao [@rao1948]. Cùng năm 1948, Wassily Hoeffding nghiên cứu các thống kê $U$ [@hoeffding1948]. Jaroslav Hájek dùng các phép chiếu cho các thống kê hạng năm 1968 [@hajek1968]. Herman Chernoff nghiên cứu các giả thuyết nằm trên biên năm 1954 [@chernoff1954]. Bradley Efron đưa ra bootstrap năm 1979 [@efron1979], còn Peter Bickel và David Freedman chứng minh tính vững của bootstrap trong nhiều trường hợp [@bickel1981].

## Đi tiếp từ đây

Mục 7.6 mở rộng phương pháp delta cho các hàm của cả một hàm phân phối. Mục 10.7 so sánh lực của các kiểm định này.

## Sách khác

Sách của van der Vaart [@vandervaart1998] có các chương về phương pháp delta, thống kê $U$, thống kê hạng, kiểm định tỉ số hợp lý, kiểm định khi bình phương, phân vị và bootstrap.

## Lean

Mathlib có hội tụ theo phân phối `MeasureTheory.TendstoInDistribution`, định lý ánh xạ liên tục `TendstoInDistribution.continuous_comp` và định lý giới hạn trung tâm `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` [@mathlib2026]. Phương pháp delta và định lý Wilks không có ở đó.
