---
title: "Số đồng dư và định lý Tunnell"
source: content/T4-elliptic-curves/11-congruent-numbers/index.md
source_hash: "1ff4830a"
translator: agent
reviewed_by: ""
---

Những số nguyên nào là diện tích của các tam giác vuông có các cạnh hữu tỉ? Tam giác 3, 4, 5 có diện tích 6. Các tam giác có diện tích 5 và 7 có các cạnh là phân số, và @fig:cnum-opening vẽ cả ba tam giác theo đúng tỉ lệ. Không có tam giác nào như vậy có diện tích 1, 2 hay 3.

::: figure fig:cnum-opening {fig=t4-cnum-opening width=0.95}
Các tam giác vuông có các cạnh $3/2$, $20/3$, $41/6$ (diện tích 5), $3$, $4$, $5$ (diện tích 6) và $35/12$, $24/5$, $337/60$ (diện tích 7), vẽ theo cùng một tỉ lệ. Dưới mỗi tam giác có diện tích $n$ là ba số chính phương $(c/2)^2 - n$, $(c/2)^2$, $(c/2)^2 + n$: bình phương của $31/12$, $41/12$, $49/12$; của $1/2$, $5/2$, $7/2$; và của $113/120$, $337/120$, $463/120$.
:::

Câu hỏi này đã có hơn một nghìn năm, và tính đến tháng 12 năm 2026 vẫn chưa có câu trả lời đầy đủ nào đã được bình duyệt. Chương này biến nó thành một câu hỏi về một đường cong eliptic, $y^2 = x^3 - n^2x$. Một tam giác có diện tích $n$ chính là một điểm của đường cong này với $y \neq 0$, và $n$ là số đồng dư đúng khi hạng dương. Phần xoắn của đường cong luôn là bốn điểm có cấp không quá 2, nên một tam giác cho vô số tam giác.

Sau đó các công cụ của các chương trước gặp nhau. Việc đếm điểm trên $\mathbb{F}_p$ cho thấy mỗi đường cong là một dạng xoắn của $y^2 = x^3 - x$. Số gốc (root number) dự đoán rằng mọi $n \equiv 5, 6, 7 \pmod 8$ đều là số đồng dư. Định lý Tunnell biến câu hỏi thành việc đếm các điểm nguyên trên hai elipxoit, và nó giải quyết trường hợp $n = 17$, nơi phép xuống thang của Chương 5 thất bại.

## Mục tiêu

Sau chương này, bạn có thể:

- chuyển qua lại giữa các tam giác vuông có diện tích $n$ và các điểm của $y^2 = x^3 - n^2x$, theo cả hai chiều, bằng số học chính xác;
- chứng minh rằng $n$ là số đồng dư đúng khi đường cong có hạng dương, và rằng phần xoắn của nó có cấp 4;
- đếm số điểm của $y^2 = x^3 - n^2x$ trên $\mathbb{F}_p$ từ số điểm của $y^2 = x^3 - x$ và một ký hiệu Legendre;
- tính các số đếm của Tunnell cho một $n$ cho trước, và dùng chúng để chứng minh rằng $n$ không là số đồng dư;
- nói rõ những kết quả nào về số đồng dư đã được chứng minh, những kết quả nào được chứng minh với điều kiện thừa nhận một giả thuyết, và những kết quả nào còn mở.

## Kiến thức cần có

Từ T1, Chương 9 bạn cần [[congruent-number|số đồng dư]] (@sec:dio-descent), định lý tam giác vuông của Fermat (@thm:dio-right-triangle) và các bộ ba Pythagore (@thm:dio-pythagorean). Từ T1 bạn cũng cần [[legendre-symbol|ký hiệu Legendre]] (@def:qres-legendre) và định lý Dirichlet về số nguyên tố trong cấp số cộng (@thm:cheb-dirichlet).

Từ Chương 3 bạn cần định lý Nagell-Lutz (@thm:tors-nagell-lutz) và [[reduction-of-curve|đường cong rút gọn]] theo môđun $p$ (@thm:tors-reduction-injective). Từ Chương 4 bạn cần [[rank-of-elliptic-curve|hạng của đường cong eliptic]] (@def:mord-rank). Từ Chương 5 bạn cần phép xuống thang 2 cho $y^2 = x^3 - n^2x$ (@sec:tdsc-examples) và [[selmer-group|nhóm Selmer]] (@sec:tdsc-selmer). Từ Chương 6 bạn cần số điểm của $y^2 = x^3 - x$ (@prop:ecff-x3-minus-x).

Từ A1 bạn cần các [[quadratic-form|dạng toàn phương]]. Từ N5, Chương 12 bạn cần [[theta-function|hàm theta]] (@def:gz-theta), mà Mục 11.5 chỉ dùng để giải thích các số đếm của Tunnell đến từ đâu.
