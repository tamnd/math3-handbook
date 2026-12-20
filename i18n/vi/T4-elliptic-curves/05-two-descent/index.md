---
title: Tính hạng bằng phép xuống thang 2
source: content/T4-elliptic-curves/05-two-descent/index.md
source_hash: "ab9b1dee"
translator: agent
reviewed_by: ""
---

Số 6 là diện tích của tam giác vuông có các cạnh 3, 4 và 5. Trên đường cong $y^2 = x^3 - 36x$, tam giác này trở thành điểm $(-3, 9)$. Đường cong cũng có ba điểm cấp 2, nơi nó cắt trục $x$ (@fig:tdsc-opening). Phải chăng $(-3, 9)$ là nguồn duy nhất của các điểm hữu tỉ, sai khác phần xoắn? Nói cách khác, hạng của đường cong này có bằng 1 không?

::: figure fig:tdsc-opening {fig=t4-tdsc-opening width=0.95}
Đường cong $y^2 = x^3 - 36x$ của số đồng dư 6. Ba điểm cấp 2 của nó là $(-6, 0)$, $(0, 0)$ và $(6, 0)$. Điểm $P = (-3, 9)$ đến từ tam giác có các cạnh 3, 4 và 5, và $2P = (25/4, -35/8)$ nằm trên nhánh bên phải.
:::

Chương 4 chứng minh rằng $E(\mathbb{Q})$ hữu hạn sinh (@thm:mord-mordell), nên $E(\mathbb{Q}) \cong E(\mathbb{Q})_{\mathrm{tors}} \times \mathbb{Z}^r$. Chương 3 tính phần xoắn. Chương này tính hạng $r$, cho các đường cong có ba điểm cấp 2 đều hữu tỉ.

Công cụ là một đồng cấu $\delta$ từ $E(\mathbb{Q})$ vào các cặp lớp bình phương, với hạt nhân $2E(\mathbb{Q})$. Ảnh của nó có $2^{r+2}$ phần tử, và nằm trong một danh sách hữu hạn các cặp $(d_1, d_2)$ mà ta viết ra được. Một cặp nằm trong ảnh đúng khi một đường cong nhất định, một phủ cấp 2, có một điểm hữu tỉ.

Vậy hạng đến từ hai cuộc tìm kiếm. Các phép thử trên $\mathbb{R}$ và trên các số $p$-adic loại các cặp ra, và các điểm tìm được đưa các cặp vào. Khi hai bên gặp nhau, hạng được biết. Khi chúng không gặp nhau, khoảng trống được đo bằng nhóm Selmer và nhóm Tate-Shafarevich. Chúng dẫn tới giả thuyết Birch và Swinnerton-Dyer ở Chương 12.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa ánh xạ xuống thang $\delta$, và chứng minh rằng nó là một đồng cấu với hạt nhân $2E(K)$;
- liệt kê các cặp ứng viên $(d_1, d_2)$ và viết ra phủ cấp 2 của mỗi cặp;
- loại một phủ bằng các điểm thực của nó hoặc bằng các đồng dư modulo 8 hay modulo một số nguyên tố lẻ;
- tính hạng của $y^2 = x^3 - n^2x$ với $n$ nhỏ, và quyết định $n$ có phải là số đồng dư hay không;
- chạy phép xuống thang qua đẳng giống bậc 2 của @sec:mord-weak như một phép tính;
- định nghĩa nhóm Selmer và nhóm Tate-Shafarevich, và giải thích vì sao phép xuống thang có thể không tìm ra hạng.

## Kiến thức cần có

Từ Chương 4 bạn cần định lý Mordell (@thm:mord-mordell), hạng (@def:mord-rank), và các ánh xạ $\alpha$ và $\bar{\alpha}$ của đẳng giống bậc 2 cùng công thức chỉ số (@prop:mord-alpha-hom, @prop:mord-index-formula). Từ Chương 3 bạn cần các điểm cấp 2 (@prop:tors-order-two). Từ Chương 2 bạn cần luật nhóm (@def:glaw-group, @thm:glaw-group-law) và các điểm thực (@prop:glaw-real-components). Từ A3 bạn cần cấu trúc của các nhóm abel hữu hạn sinh (@thm:fab-structure). Từ T1 bạn cần [[hensel-lifting|nâng nghiệm Hensel]] (@thm:zn-hensel), [[legendre-symbol|ký hiệu Legendre]] (@def:qres-legendre), các bình phương lẻ modulo $2^k$ (@prop:qres-mod-2k), định lý Legendre về các conic (@thm:dio-legendre) và [[congruent-number|các số đồng dư]]. Từ N3 bạn cần [[p-adic-number|các số $p$-adic]] (@def:cmpl-p-adic-numbers).
