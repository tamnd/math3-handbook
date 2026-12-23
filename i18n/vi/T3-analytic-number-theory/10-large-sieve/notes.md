---
title: "Ghi chú"
source: content/T3-analytic-number-theory/10-large-sieve/notes.md
source_hash: "7d72a5d3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Yu. V. Linnik công bố sàng lớn vào năm 1941 trong một bài ngắn ba trang [@linnik1941]. Năm 1948, A. Rényi dùng nó để chứng minh rằng mọi số chẵn từ 4 trở đi là tổng của một số nguyên tố và một số có số thừa số nguyên tố bị chặn [@renyi1948]. Năm 1965, E. Bombieri chứng minh một dạng mạnh cho các đặc trưng, và từ đó suy ra định lý của Chương 11 [@bombieri1965]. H. Davenport và H. Halberstam phát biểu bất đẳng thức cho các điểm tùy ý với khoảng cách nhỏ nhất cho trước [@davenporthalberstam1966b]. P. X. Gallagher tìm ra chứng minh ngắn của Mục 10.2 [@gallagher1967]. H. L. Montgomery và R. C. Vaughan chứng minh các dạng tốt nhất [@montgomeryvaughan1973; @montgomeryvaughan1974].

V. Brun dùng sàng Eratosthenes cho các số nguyên tố sinh đôi vào năm 1915 [@brun1915]. E. C. Titchmarsh dùng phương pháp của Brun cho các số nguyên tố trong một cấp số cộng vào năm 1930 [@titchmarsh1930].

## Đi tiếp từ đây

Chương 11 dùng @thm:anls-bilinear và @thm:anls-brun-titchmarsh cho định lý Bombieri và Vinogradov. Chương 12 dùng các giá trị trung bình cho các không điểm của $\zeta(s)$.

## Sách khác

Bài [@montgomery1978] là một bài tổng quan về bất đẳng thức, các chứng minh và các hằng số của nó. Cuốn [@davenport2000, Chương 27] ngắn và gần với các Mục 10.2 đến 10.5. Cuốn [@iwanieckowalski2004, Chương 7] có nguyên lý tổng quát và nhiều họ khác thay cho các đặc trưng.

Mathlib [@mathlib2026] có ánh xạ liên hợp của một ánh xạ tuyến tính, `ContinuousLinearMap.adjoint`, với cùng chuẩn. Đây là @lem:anls-duality trong trường hợp tổng quát. Nó cũng có sàng Selberg, với tên `SelbergSieve`. Theo như ta biết, ở đó chưa có bất đẳng thức sàng lớn. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch10LargeSieve.lean`. Điều mới trong đó sẽ là @thm:anls-additive và @thm:anls-brun-titchmarsh.
