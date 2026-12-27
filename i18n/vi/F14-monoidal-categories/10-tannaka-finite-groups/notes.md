---
title: "Ghi chú"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/notes.md
source_hash: "c10db7b8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1939, Tannaka chứng minh một định lý đối ngẫu cho các nhóm không nhất thiết giao hoán [@tannaka1939]. Theo [@etingof2015], về sau Cartier và trường phái của Grothendieck đã điều chỉnh đối ngẫu này cho các nhóm đại số, và điều đó dẫn tới các phạm trù Tannaka. Bài báo [@cartier1962] có một đối ngẫu giữa các lược đồ nhóm afin giao hoán và các nhóm hình thức giao hoán trên một trường. Các hàm tử thớ trên các phạm trù đối xứng là chủ đề của Mục 3 của [@delignemilne1982]. Trước năm 1990, người ta đã biết rằng một hàm tử monoidal đối xứng, khớp và trung thành từ một phạm trù đối xứng cứng đến các không gian cho một đại số Hopf giao hoán. Năm 1990, Ulbrich chỉ ra rằng khi không có phép đối xứng, ta vẫn được một đại số Hopf [@ulbrich1990]. @thm:tnfg-cocommutative là một trường hợp của một định lý của Cartier, Gabriel và Kostant, được [@etingof2015] chứng minh trong Mục 5.10.

## Đi tiếp từ đây

Chương 11 lấy các đại số Hopf giao hoán thay cho đại số $K^G$ và được các lược đồ nhóm afin. Mục cuối của chương ấy và Chương 12 hỏi khi nào một phạm trù đối xứng có một hàm tử thớ, đến các không gian vectơ hoặc đến các siêu không gian vectơ.

## Mathlib

Mathlib [@mathlib2026] có @thm:tnfg-tannaka trong `RepresentationTheory/Tannaka.lean`, cho một nhóm hữu hạn và một miền nguyên. Chứng minh ở đó dùng các hàm trên $G$ với tác động trong chứng minh thứ hai của @sec:tnfg-theorem. Chúng tôi không tìm thấy trong Mathlib dạng nào của @thm:tnfg-recognition, @thm:tnfg-cocommutative hay @prop:tnfg-twisted.

## Sách khác

Bài báo [@joyalstreet1991b] bắt đầu với các nhóm compact rồi đi tiếp tới các đại số Hopf và các phạm trù bện. Cuốn [@etingof2015] trình bày phép dựng lại trong các Mục 5.1 đến 5.4, trước hết cho trường hợp hữu hạn chiều.
