---
title: "Ghi chú"
source: content/P7-mathematical-statistics/08-minimax-bounds/notes.md
source_hash: "76574045"
translator: agent
reviewed_by: ""
---

## Lịch sử

Murray Rosenblatt nghiên cứu các ước lượng của một mật độ năm 1956 [@rosenblatt1956], và Emanuel Parzen trình bày các ước lượng hạch năm 1962 [@parzen1962]. Lucien Le Cam liên hệ tốc độ của các ước lượng với kiểm định và khoảng cách Hellinger năm 1973 [@lecam1973]. Bài báo của M. Stone về kiểm định chéo ra đời năm 1974 [@stone1974]. Charles Stone tìm ra tốc độ tốt nhất tại một điểm cho các lớp hàm trơn năm 1980 [@stone1980]. Sách của Ibragimov và Has'minskii trình bày các tốc độ cho các lớp hàm [@ibragimovhasminskii1981]. Bài viết ngắn của Patrice Assouad ra đời năm 1983 [@assouad1983]. David Donoho và Iain Johnstone chứng minh bất đẳng thức oracle cho các ngưỡng năm 1994 [@donohojohnstone1994].

## Đi tiếp từ đây

Mục 9.8 dùng các ngưỡng để tìm một số ít hiệu ứng trong nhiều hiệu ứng. Mục 11.3 dùng kiểm định để tìm tốc độ của một phân phối hậu nghiệm. Cuốn P5 chứng minh bất đẳng thức Fano ở dạng tổng quát, và trình bày phương pháp nhiều giả thuyết bằng ngôn ngữ của thông tin. Cuốn P15 xét các mô hình có nhiều tham số mà chỉ một số ít khác $0$, và cuốn P17 xét các tiên nghiệm trên các hàm.

## Sách khác

Sách của Tsybakov dành riêng cho chủ đề của chương này [@tsybakov2009]. Bin Yu so sánh ba phương pháp tìm cận dưới [@yu1997]. Sách của Van der Vaart có một chương về ước lượng mật độ [@vandervaart1998].

## Lean

Mathlib có rủi ro minimax `ProbabilityTheory.minimaxRisk` và bất đẳng thức `ProbabilityTheory.bayesRisk_le_minimaxRisk`, tức là con đường đi từ các tiên nghiệm đến các cận dưới. Mathlib cũng có bất đẳng thức xử lý dữ liệu cho entropy tương đối, `InformationTheory.klDiv_map_le`, và khoảng cách giữa các từ `hammingDist` [@mathlib2026]. Ba phương pháp của chương này chưa có ở đó.
