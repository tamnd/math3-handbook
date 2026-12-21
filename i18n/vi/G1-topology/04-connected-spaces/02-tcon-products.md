---
title: Tích
source: content/G1-topology/04-connected-spaces/02-tcon-products.md
source_hash: "681cd948"
translator: agent
reviewed_by: ""
---

Mặt phẳng là liên thông, và mỗi $\mathbb{R}^n$ cũng vậy. Lý do là một tính chất của tích, và nó đúng cho mọi họ không gian liên thông trong tôpô tích của @def:spq-product.

::: theorem thm:tcon-products (Tích của các không gian liên thông)
Cho $(X_i)_{i \in I}$ là các không gian liên thông. Khi đó $\prod_i X_i$ liên thông.
:::

::: proof
Nếu có $X_i$ rỗng thì tích rỗng và liên thông. Nếu không, cho $X = \prod_i X_i$.

*Hai nhân tử.* Cố định $b \in X_2$. Với $x \in X_1$, tập $T_x = (X_1 \times \{ b \}) \cup (\{ x \} \times X_2)$ là hợp của hai tập liên thông gặp nhau tại $(x, b)$. Mỗi tập là một bản sao đồng phôi của một nhân tử, vì ánh xạ $y \mapsto (x, y)$ là một phép nhúng. Vậy $T_x$ liên thông theo @thm:tcon-union. Mọi tập $T_x$ đều chứa đường $X_1 \times \{ b \}$, và hợp của chúng là $X_1 \times X_2$. Vậy $X_1 \times X_2$ liên thông. Bằng quy nạp, mỗi tích hữu hạn là liên thông.

*Một họ bất kỳ.* Cố định một điểm $a \in X$. Với một tập hữu hạn $F \subseteq I$, cho $X_F$ là tập các điểm $x \in X$ với $x_i = a_i$ với mỗi $i \notin F$. Đây là một bản sao đồng phôi của $\prod_{i \in F} X_i$, nên nó liên thông, và nó chứa $a$. Theo @thm:tcon-union, hợp $D$ của mọi tập $X_F$ là liên thông. Một tập mở cơ sở $\prod_i U_i$ ràng buộc các tọa độ trong một tập hữu hạn $F$, và nó giao $X_F$, nên nó giao $D$. Vậy $D$ trù mật trong $X$, và $X = \overline{D}$ liên thông theo @thm:tcon-closure.
:::

::: lean thm:tcon-products
:::

Bước cuối dùng tôpô tích: một tập mở cơ sở chỉ ràng buộc hữu hạn tọa độ. Trong tôpô hộp của @def:spq-box, điều này không còn đúng, và định lý cũng vậy.

::: proposition prop:tcon-box (Tôpô hộp)
Không gian $\mathbb{R}^\omega$ với tôpô hộp không liên thông.
:::

::: proof
Cho $U$ là tập các dãy bị chặn và $V$ là tập các dãy không bị chặn. Chúng rời nhau, khác rỗng và phủ $\mathbb{R}^\omega$. Với $x \in \mathbb{R}^\omega$, hộp $B = \prod_n (x_n - 1, x_n + 1)$ là mở. Mỗi $y \in B$ có $\lvert y_n - x_n \rvert < 1$ với mọi $n$, nên $y$ bị chặn đúng khi $x$ bị chặn. Vậy $B \subseteq U$ khi $x \in U$, và $B \subseteq V$ khi $x \in V$, và $U$ và $V$ là mở.
:::

Trong tôpô tích, các tập đó không mở: một tập mở cơ sở quanh $0$ chứa những dãy không bị chặn, vì nó để tự do mọi tọa độ trừ hữu hạn tọa độ.

::: check chk:tcon-products
1. Chứng tỏ rằng tích của không gian Sierpiński với $[0, 1]$ là liên thông.
2. $X \times Y$ có liên thông không khi $X$ liên thông và $Y$ là một không gian rời rạc có hai điểm?
3. Chứng tỏ rằng tập các dãy bằng $0$ kể từ một chỉ số nào đó trở đi là trù mật trong $\mathbb{R}^\omega$ với tôpô tích, và không trù mật với tôpô hộp.
:::
