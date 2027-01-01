---
title: "Vành đa thức xoắn và mặt phẳng lượng tử"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/index.md
source_hash: "fe3ec8b4"
translator: agent
reviewed_by: ""
---

Trong một vành đa thức xoắn, biến $x$ đổi chỗ với một hệ số $r$ theo quy tắc $x r = \sigma(r) x + \delta(r)$. Các đại số Weyl, các vành toán tử sai phân và mặt phẳng lượng tử $y x = q x y$ đều có dạng này. @fig:skpl-family cho thấy các ví dụ.

::: figure fig:skpl-family {fig=a18-skpl-family width=0.9}
Các ví dụ của chương. Vành $R[x; \sigma]$ có $\delta = 0$, và vành $R[x; \delta]$ có $\sigma = 1$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng vành $R[x; \sigma, \delta]$ và dùng tính chất phổ dụng của vành này;
- quyết định phép chia có dư thực hiện được ở phía nào;
- chứng minh định lý cơ sở Hilbert cho $R[x; \sigma, \delta]$ khi $\sigma$ là một tự đẳng cấu;
- tìm tâm của mặt phẳng lượng tử, và quyết định khi nào hình xuyến lượng tử là vành đơn;
- khai triển $(x + y)^n$ bằng các hệ số nhị thức Gauss khi $y x = q x y$;
- quyết định khi nào $R[x; \delta]$ là vành đơn, và áp dụng điều này cho các đại số Weyl.

## Kiến thức cần có

Từ A4, bạn cần [[polynomial-ring|vành đa thức]] và phép chia cho một đa thức monic (A4, @thm:pring-division). Bạn cũng cần [[ring-homomorphism|đồng cấu vành]], [[division-ring|vành chia]], và [[noetherian-ring|vành Noether]] cùng định lý cơ sở Hilbert (A4, @thm:noeth-equivalent, @thm:noeth-hilbert-basis). Từ A6, bạn cần [[simple-ring|vành đơn]] và [[free-algebra|đại số tự do]]. Từ Chương 1, bạn cần [[weyl-algebra|đại số Weyl]] (@def:weya-weyl-algebra, @prop:weya-basis, @thm:weya-simple). Từ Chương 2, bạn cần vành $K[t; \sigma]$ (@prop:oreq-one-sided) và @prop:oreq-noetherian-domain. Từ Chương 3, bạn cần [[prime-ring|vành nguyên tố]] và iđêan nguyên tố (@def:prsr-prime, @prop:prsr-elements). Từ Chương 6, bạn cần các quaternion dưới dạng một đại số cyclic (@ex:divr-hamilton). Ta định nghĩa các hệ số nhị thức Gauss và cấp của một căn của đơn vị ở nơi ta dùng chúng.
