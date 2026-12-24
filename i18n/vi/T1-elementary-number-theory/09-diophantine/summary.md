---
title: Tóm tắt
source: content/T1-elementary-number-theory/09-diophantine/summary.md
source_hash: "da705ba4"
translator: agent
reviewed_by: ""
---

- Một phương trình Diophantus hỏi về các nghiệm nguyên hoặc nghiệm hữu tỉ (@def:dio-diophantine). Các công cụ đầu tiên là phân tích nhân tử, đồng dư và các cận về độ lớn.
- Các bộ ba Pythagore nguyên thủy với $b$ chẵn là $(m^2 - n^2, 2mn, m^2 + n^2)$ với $m > n > 0$ nguyên tố cùng nhau và khác tính chẵn lẻ (@thm:dio-pythagorean). Các đường thẳng qua $(-1, 0)$ cho mọi điểm hữu tỉ của đường tròn đơn vị (@prop:dio-rational-circle), và ba ánh xạ của Berggren xếp các bộ ba nguyên thủy thành một cây (@alg:dio-triples).
- Phương pháp xuống thang vô hạn chứng tỏ một tập nghiệm là rỗng khi mỗi nghiệm cho một nghiệm nhỏ hơn (@prop:dio-descent). Nó chứng minh rằng $x^4 + y^4 = z^2$ không có nghiệm dương (@thm:dio-fermat-four), nên định lý lớn Fermat đúng với $n = 4$ (@prop:dio-flt4), và rằng không có số chính phương nào là số đồng dư (@thm:dio-right-triangle).
- Một đường cônic có một điểm hữu tỉ thì có vô hạn điểm hữu tỉ, được cắt ra bởi các đường thẳng qua điểm đó (@prop:dio-conic-line). Định lý Legendre quyết định $ax^2 + by^2 + cz^2 = 0$ có nghiệm khác không hay không bằng dấu và thặng dư bậc hai (@thm:dio-legendre).
- Tính phân tích duy nhất trong $\mathbb{Z}[\sqrt{-2}]$ cho thấy $y^2 = x^3 - 2$ chỉ có các điểm $(3, \pm 5)$ (@prop:dio-mordell-minus-two), và một lập luận về thặng dư bậc hai cho thấy $y^2 = x^3 + 7$ không có điểm nào (@prop:dio-lebesgue).
- Định lý lớn Fermat (@def:dio-flt) được chứng minh cho từng số mũ riêng lẻ bởi Euler, Dirichlet, Legendre và Lamé, cho các số nguyên tố chính quy bởi Kummer, và đầy đủ bởi Wiles và Taylor năm 1995.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(\mathbb{Q})$ | tập các điểm hữu tỉ của đường cong $C$ | @sec:dio-conics |
| $\mathbb{Z}[\sqrt{-2}]$ | vành các số $a + b \sqrt{-2}$ với $a$ và $b$ nguyên | @sec:dio-cubic |
