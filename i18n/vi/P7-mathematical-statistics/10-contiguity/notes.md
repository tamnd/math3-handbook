---
title: "Ghi chú"
source: content/P7-mathematical-statistics/10-contiguity/notes.md
source_hash: "b949b720"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần lịch sử này dựa theo bài tổng quan của Aad van der Vaart về công trình của Le Cam [@vandervaart2002]. Lucien Le Cam đưa ra tính chuẩn tiệm cận địa phương và tính liền kề trong một bài báo năm 1960 [@lecam1960a]. Bài báo đó có chứa bổ đề thứ nhất và bổ đề thứ ba, nhưng không tách thành các bổ đề riêng. Chúng trở nên nổi tiếng nhờ cuốn sách năm 1967 của Jaroslav Hájek và Zbyněk Šidák [@hajeksidak1967]; hai tác giả này dùng chúng để tìm lực của các kiểm định hạng. Giới hạn của các thí nghiệm là chủ đề của bài báo năm 1972 của Le Cam [@lecam1972]. Năm 1991, Van der Vaart phát biểu kết quả chính của bài báo đó với các ước lượng ngẫu nhiên hóa [@vandervaart1991], như ông kể trong [@vandervaart1997].

## Đi tiếp từ đây

Chương 11 dùng tính liền kề cho các phân phối hậu nghiệm, và Chương 12 dùng thí nghiệm giới hạn cho các cận của ước lượng.

## Sách khác

Cuốn sách của Van der Vaart [@vandervaart1998] có các chương về tính liền kề, tính chuẩn tiệm cận địa phương, giới hạn của các thí nghiệm và hiệu quả của các kiểm định. Cuốn sách của Le Cam [@lecam1986] trình bày các thí nghiệm ở dạng tổng quát hơn nhiều [@vandervaart2002].

## Lean

Mathlib có mật độ `MeasureTheory.Measure.rnDeriv`, tính khả tích đều `MeasureTheory.UniformIntegrable` và sự hội tụ theo xác suất `MeasureTheory.TendstoInMeasure` [@mathlib2026]. Tính liền kề, các bổ đề của Le Cam và tính chuẩn tiệm cận địa phương chưa có ở đó.
