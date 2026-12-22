---
title: "Ghi chú"
source: content/N13-harmonic-analysis/04-singular-integrals/notes.md
source_hash: "f5e278b8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1928 M. Riesz công bố cận của ông cho biến đổi Hilbert trên $L^p$, với một chứng minh bằng các hàm giải tích [@riesz1928]. Tricomi nghiên cứu các tích phân kỳ dị hai biến năm 1928, và Giraud cùng Mikhlin nghiên cứu các tích phân như vậy trước năm 1952. Năm 1952 Calderón và Zygmund chứng minh các cận trên $L^p$ bằng cách cắt một hàm ở một độ cao [@calderonzygmund1952]. Bài báo năm 1956 của hai ông có phương pháp quay và xử lý các nhân không có độ trơn nào [@calderonzygmund1956]. Hörmander tìm ra điều kiện tích phân trên nhân năm 1960 [@hormander1960].

Bất đẳng thức cho tích phân bị cắt cực đại ra đời năm 1955 [@cotlar1955]. Benedek, Calderón và Panzone xử lý các giá trị trong các không gian Banach năm 1962 [@benedek1962]. David và Journé tìm ra định lý T1 năm 1984 [@davidjourne1984].

## Đi tiếp từ đây

Chương 5 dùng định lý với các giá trị trong một không gian Hilbert, và Chương 6 dùng điều kiện Hörmander cho các nhân tử. Chương 7 và Chương 8 xử lý hai đầu mút $p = \infty$ và $p = 1$, và Chương 9 thêm các hàm trọng. N11 dùng cận của các đạo hàm cấp hai.

## Sách khác

Tài liệu kinh điển là [@stein1970, Chapters II and III]. Cuốn [@duoandikoetxea2001, Chapters 4 and 5] bắt đầu từ phương pháp quay và có định lý T1 trong chương 9 của sách đó. Trong [@grafakos2014, Chapter 5] có nhiều hằng số. Cuốn [@stein1993, Chapter I] làm việc trên các không gian với một độ đo nhân đôi, như trong @exr:hcz-doubling.

Mathlib có các nhân tử của các phân bố ôn hòa. Nhưng vào lúc viết sách này nó không có tích phân kỳ dị, không có $L^p$ yếu và không có phép phân tích này [@mathlib2026]. Dự án Carleson chứng minh trong Lean phép phân tích và một cận yếu trên các không gian nhân đôi.
