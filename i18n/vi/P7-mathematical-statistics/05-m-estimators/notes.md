---
title: "Ghi chú"
source: content/P7-mathematical-statistics/05-m-estimators/notes.md
source_hash: "1e9a14ff"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các thời gian của Newcomb được đo năm 1882, và năm 1977 Stigler dùng chúng để so sánh các ước lượng bền vững trên dữ liệu thật [@stigler1977]. Abraham Wald chứng minh định lý của ông về tính vững năm 1949 [@wald1949]. Bài báo năm 1964 của Peter Huber đã có ước lượng, lân cận và định lý minimax [@huber1964]. Năm 1967, ông xét phương pháp hợp lý cực đại trong các mô hình sai [@huber1967], và cuốn sách năm 1981 của ông tập hợp lý thuyết này [@huber1981]. Các bài báo năm 1971 và 1974 của Frank Hampel đưa ra điểm sụp đổ và hàm ảnh hưởng [@hampel1971; @hampel1974]. Câu hỏi ước lượng kỳ vọng với một $\delta$ nhỏ thì mới hơn: bài báo của Olivier Catoni ra đời năm 2012 [@catoni2012].

## Đi tiếp từ đây

Chương 6 phát triển các quy tắc tính toán với $o_P$ và $O_P$. Mục 7.7 và 7.8 xét các tiêu chuẩn không trơn cũng không lồi, và các tốc độ khác $1/\sqrt n$. Mục 11.6 trở lại với các mô hình sai, khi có một phân phối tiên nghiệm.

## Sách khác

Chương 5 trong sách của van der Vaart gần với chương này nhất, với các điều kiện yếu hơn [@vandervaart1998]. Sách của Huber trình bày lý thuyết về các ước lượng bền vững [@huber1981].

## Lean

Mathlib có luật mạnh số lớn `ProbabilityTheory.strong_law_ae`, hội tụ theo độ đo `MeasureTheory.TendstoInMeasure` và tính liên tục của các hàm lồi `ConvexOn.continuousOn` [@mathlib2026]. Các ước lượng M, hàm ảnh hưởng và điểm sụp đổ không có ở đó.
