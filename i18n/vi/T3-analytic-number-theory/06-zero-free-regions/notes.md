---
title: "Ghi chú"
source: content/T3-analytic-number-theory/06-zero-free-regions/notes.md
source_hash: "42039a11"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1896, de la Vallée Poussin chứng minh định lý số nguyên tố [@vallee1896]. Năm 1899, ông tìm ra miền của @thm:anzr-zeta và cùng với nó là số hạng sai số của Chương 7 [@vallee1899]. Chứng minh của ông dùng tích theo mọi không điểm [@davenport2000, Chương 13]. Con đường đi qua một cận của $\zeta(s)$ trong một đĩa là của Landau [@titchmarsh1986, Chương 3].

Năm 1918, Landau chứng minh @thm:anzr-landau bằng tích của $\zeta(s)$ và ba hàm L [@landau1918b]. Năm 1935, Page dùng ý tưởng này cho mọi môđun không vượt quá $Q$ [@page1935]. Cùng năm đó, Siegel chứng minh định lý của ông [@siegel1935], chủ đề của Chương 8.

Năm 1922, Littlewood thêm được thừa số $\log\log t$ [@ford2002b]. Năm 1958, Korobov [@korobov1958] và Vinogradov [@vinogradov1958] độc lập tìm ra miền ở hàng cuối của bảng trong Mục 6.8. Các con số trong @eq:anzr-kadiri và @eq:anzr-vinogradov-korobov là của Kadiri [@kadiri2005] và Ford [@ford2002b].

## Đi tiếp từ đây

Chương 7 biến miền cổ điển thành định lý số nguyên tố với một số hạng sai số. Chương 8 làm điều tương tự cho các số nguyên tố trong cấp số cộng. Chương 9 chứng minh cận mà miền của Littlewood cần, và Chương 12 dùng miền này cho các số nguyên tố trong các khoảng ngắn. Cuốn Hàm zeta Riemann đi tiếp từ Mục 6.8.

## Sách khác

Cuốn [@davenport2000, Các chương 13 và 14] có các miền này, chứng minh bằng tích theo các không điểm. Cuốn [@montgomeryvaughan2007, Các chương 6 và 11] dùng công thức địa phương, như chúng tôi làm ở đây, và có nhiều bài tập. Cuốn [@titchmarsh1986, Các chương 3 và 6] có định lý tổng quát và phương pháp Vinogradov. Cuốn [@iwanieckowalski2004, Chương 5] xét chung mọi hàm L.

Mathlib có @lem:anzr-borel-caratheodory là `Complex.borelCaratheodory_zero` và `Complex.borelCaratheodory` [@mathlib2026]. Kết quả không có không điểm với $\sigma \ge 1$ là `riemannZeta_ne_zero_of_one_le_re`, và với các đặc trưng là `DirichletCharacter.LFunction_ne_zero_of_one_le_re`. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch06ZeroFree.lean`.
