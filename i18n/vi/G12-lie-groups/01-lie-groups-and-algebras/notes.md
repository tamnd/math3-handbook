---
title: "Ghi chú"
source: content/G12-lie-groups/01-lie-groups-and-algebras/notes.md
source_hash: "342c99d7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lie nghiên cứu các nhóm phép biến đổi ở gần phép đồng nhất, qua các phép biến đổi vô cùng bé của chúng [@lie1888]. Cùng năm đó, Killing bắt đầu phép phân loại các đại số Lie đơn trên $\mathbb{C}$ [@killing1888]. Các nhóm $GL(n)$, $SL(n)$, $O(n)$ và $Sp(2n)$ có tên là các nhóm cổ điển theo nhan đề cuốn sách của Weyl [@weyl1939]. Cuốn sách của Chevalley [@chevalley1946] xét toàn bộ một nhóm Lie như một đa tạp, nên các câu hỏi về các thành phần và về tâm có chỗ của chúng ở đó. Hawkins mô tả những năm đầu [@hawkins2000].

Schur tìm ra các đại số ma trận giao hoán lớn nhất vào năm 1905 [@schur1905b]. Chứng minh ngắn của @exr:gliea-schur-commuting là của Mirzakhani [@mirzakhani1998]. Bianchi liệt kê các đại số Lie có số chiều 3 thành chín kiểu, vì ông tìm các không gian có số chiều 3 với một nhóm các phép dời hình [@bianchi1898].

## Đi tiếp từ đây

Chương 2 tìm tích ở gần $e$ từ móc. Chương 3 xét các nhóm con và các đại số con, và Chương 4 xét các nhóm có một đại số Lie đã cho. Đường tròn $S^1$ và mặt cầu $S^3$ là các nhóm Lie, và tập $S^0$ gồm hai điểm cũng vậy. Chỉ các mặt cầu này có tính chất đó. Một bài tập của Chương 5 chứng minh điều này. Chương 10 dùng các dạng thực compact.

## Sách khác

[@hall2015, Chapters 1 and 3] có các nhóm cổ điển và các đại số Lie của chúng, cho các nhóm ma trận. [@lee2013, Chapters 7 and 8] xét các nhóm Lie tổng quát. [@knapp2023, Chapter I] có tích nửa trực tiếp và các dạng thực. [@broeckertomdieck1985, Sections I.1 to I.3] là một phần mở đầu ngắn hướng tới các nhóm compact.

Mathlib có móc của các trường bất biến trái với tên `GroupLieAlgebra.bracket_def` [@mathlib2026]. Với các nhóm tôpô, nó có `Subgroup.isOpen_of_mem_nhds`: một nhóm con là lân cận của một điểm của nó thì mở. Tổng nửa trực tiếp của các đại số Lie nằm trong tệp `Algebra/Lie/SemiDirect.lean`.
