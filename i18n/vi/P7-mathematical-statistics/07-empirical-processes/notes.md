---
title: "Ghi chú"
source: content/P7-mathematical-statistics/07-empirical-processes/notes.md
source_hash: "5e0785b6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kolmogorov đưa ra phân phối giới hạn của khoảng cách lớn nhất năm 1933 [@kolmogorov1933b], và Smirnov công bố một bảng của phân phối này năm 1948 [@smirnov1948]. Bài báo năm 1952 của Donsker có định lý cho hàm phân phối thực nghiệm [@donsker1952]. Dudley nghiên cứu các lớp tập hợp tổng quát năm 1978 [@dudley1978]. Bài báo năm 1989 của Gill nói về phương pháp delta với các đạo hàm dọc theo các hướng hội tụ [@gill1989].

## Đi tiếp từ đây

Mục 8.8 nghiên cứu sai số lớn nhất trong nhiều sai số của một ước lượng đường cong. Các cuốn P15 đến P17 dùng các lớp này.

## Sách khác

Các chương 18 đến 21 trong sách của Van der Vaart gần với chương này [@vandervaart1998]. Sách của Van der Vaart và Wellner trình bày chi tiết lý thuyết này [@vandervaartwellner1996], và tập bài giảng của Pollard cũng trình bày chủ đề này [@pollard1990].

## Lean

Mathlib có `ProbabilityTheory.cdf`, các số phủ (`Metric.coveringNumber`) và số chiều VC của một họ hữu hạn (`Finset.vcDim`) [@mathlib2026]. Phép đối xứng hóa và cả hai loại lớp hàm không có ở đó.
