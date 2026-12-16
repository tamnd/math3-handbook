---
title: Số phức và hàm chỉnh hình
source: content/N5-complex-analysis/01-holomorphic/index.md
source_hash: "526d694a"
translator: agent
reviewed_by: ""
---

Hàm $f(z) = z^2$ của một biến phức $z = x + iy$ là ánh xạ $(x, y) \mapsto (x^2 - y^2, 2xy)$ của mặt phẳng. @fig:hol-opening cho thấy nó làm gì với một lưới ô vuông. Các đường của lưới biến thành các parabol, và các parabol vẫn cắt nhau theo góc vuông. Mỗi ô vuông nhỏ của lưới biến thành một ô vuông cong, gần với một hình vuông bị quay và co giãn. Đó là dấu hiệu của một hàm có đạo hàm phức, và cả cuốn sách nghiên cứu các hàm như vậy.

::: figure fig:hol-opening {fig=n5-hol-opening width=1}
(a) Lưới các đường $x = k/4$ và $y = k/4$, $k = 0, \dots, 6$, trong mặt phẳng $z$. (b) Ảnh của nó qua $z \mapsto z^2$. Đường $x = a$ biến thành parabol $u = a^2 - v^2/4a^2$, và đường $y = b$ biến thành parabol $u = v^2/4b^2 - b^2$. Điểm $1 + i$ biến thành $2i$, tại đó ảnh của $x = 1$ và của $y = 1$ cắt nhau theo góc vuông.
:::

Chương này xây dựng số phức như các cặp số thực, với một phép nhân vừa quay vừa co giãn, và thêm một điểm ở vô cùng để biến mặt phẳng thành một mặt cầu compact. Sau đó chương định nghĩa đạo hàm phức bằng tỉ sai phân của N1 với một số gia phức. Sự tồn tại của nó tương đương với các phương trình Cauchy-Riemann, các phương trình này nói rằng đạo hàm thực là một phép quay và một phép co giãn.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với số phức ở dạng đại số và dạng lượng giác, tìm các căn bậc $n$ của một số, và dùng các quy tắc của môđun và số phức liên hợp;
- giải thích vì sao $\mathbb{C}$ không có thứ tự, và vì sao acgumen chính không thể liên tục trên $\mathbb{C} \setminus \{0\}$;
- dùng mặt phẳng như một không gian mêtric, nhận ra các miền, và nối các điểm của một miền bằng các đường gấp khúc;
- tính phép chiếu nổi và khoảng cách dây cung, và chứng minh rằng phép chiếu nổi biến đường tròn và đường thẳng thành đường tròn trên mặt cầu;
- xác định nơi một hàm khả vi phức bằng các phương trình Cauchy-Riemann hoặc đạo hàm Wirtinger $\partial / \partial \bar z$;
- chứng minh rằng một hàm chỉnh hình trên một miền có đạo hàm bằng không, môđun không đổi hoặc phần thực không đổi thì là hàm hằng;
- vẽ ảnh của các lưới và các đường mức của một hàm chỉnh hình bằng một chương trình, và giải thích vì sao các đường cong cắt nhau theo góc vuông.

## Kiến thức cần có

Từ N3 bạn cần không gian mêtric, tập mở, tính đầy đủ, tính compact và tính liên thông trong $\mathbb{R}^2$ (@def:ms-ball, @def:mtop-open-set, @prop:cmpl-rm-complete, @thm:cpt-heine-borel, @thm:mcon-open-path-connected). Từ N2 bạn cần đạo hàm toàn phần và ma trận Jacobi, các đạo hàm riêng liên tục, định lý Schwarz và hàm điều hòa (@def:total-derivative, @thm:jacobian-represents-derivative, @thm:c1-implies-differentiable, @thm:schwarz, @def:harmonic). Từ N1 bạn cần đạo hàm và các quy tắc của nó, và hàm sin và côsin với các công thức cộng của chúng (@def:derivative, @thm:derivative-rules, @thm:chain-rule, @prop:elem-addition, @prop:elem-circle).
