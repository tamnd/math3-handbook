---
title: "Ghi chú"
source: content/A18-noncommutative-rings/02-rings-of-fractions/notes.md
source_hash: "41a5db35"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, O. Ore đưa ra điều kiện hai phần tử khác không bất kỳ có một bội chung khác không, trong một bài báo về phương trình tuyến tính trên vành chia [@ore1931]. Theo A. Malcev, câu hỏi liệu mọi miền có nằm trong một vành chia hay không đã được nêu trong cuốn Moderne Algebra năm 1930 của van der Waerden. Năm 1937, Malcev trả lời câu hỏi đó bằng @thm:oreq-malcev [@malcev1937]. Cùng bài báo đó dựng một nửa nhóm thỏa luật giản ước không nằm trong nhóm nào, và như vậy chỉ ra rằng một chứng minh đã công bố năm 1935 của A. Suschkewitsch là sai. Năm 1969, A. V. Jategaonkar chứng minh lưỡng phân này trong một bài báo ngắn dài hai trang [@jategaonkar1969]. Năm 1983, L. Makar-Limanov tìm ra một đại số tự do trong $D_1(k)$ với mọi trường $k$ có đặc số $0$ [@makarlimanov1983].

## Đi tiếp từ đây

Các Chương 3 và 4 hỏi những vành nào có một vành các thương nửa đơn, và định lý Goldie trả lời câu hỏi đó cho các vành Noether. Chương 7 dựng $K[t; \sigma]$ và các vành đa thức xoắn khác trong trường hợp tổng quát. Chương 10 đo sự tăng trưởng của một đại số. Một miền có chiều Gelfand-Kirillov hữu hạn trên một trường không chứa đại số tự do nào trên hai chữ cái, nên theo @thm:oreq-jategaonkar, nó là Ore về cả hai phía.

## Sách khác

[@goodearlwarfield2004, Chapters 6 and 10] chứng minh định lý Ore và dựng các vành các thương của các vành Noether. [@mcconnellrobson2001, Chapter 2] trình bày các tập mẫu số với dạng bên phải của cùng hai điều kiện. [@lam1999, Sections 9 to 11] có nhiều ví dụ và các dạng bên phải. Mathlib có phép dựng này dưới tên `OreLocalization`, với lớp `OreLocalization.OreSet` cho các tập mẫu số trái của một vị nhóm [@mathlib2026].
