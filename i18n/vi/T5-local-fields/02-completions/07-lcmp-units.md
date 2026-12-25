---
title: "Nhóm nhân"
source: content/T5-local-fields/02-completions/07-lcmp-units.md
source_hash: "f111f3d5"
translator: agent
reviewed_by: ""
---

## Các lũy thừa của một phần tử đơn trị hóa và các phần tử khả nghịch

Cho $K$ có định giá rời rạc, và gọi $U_K = \mathcal{O}_K^\times$ là nhóm các phần tử khả nghịch, tức là các $x$ có $\lvert x \rvert = 1$. Với $n \geq 1$, đặt
$$ U_K^{(n)} = 1 + \pi^n\mathcal{O}_K , \qquad U_K^{(0)} = U_K . $$ {#eq:lcmp-unit-groups}
Các tập này là các nhóm con của $U_K$: nếu $\lvert x - 1 \rvert \leq \lvert \pi \rvert^n$ và $\lvert y - 1 \rvert \leq \lvert \pi \rvert^n$ thì $xy - 1 = x(y - 1) + (x - 1)$ và $x^{-1} - 1 = -x^{-1}(x - 1)$ có cùng cận đó. $K^\times$ là một nhóm tôpô, vì
$$ \bigl\lvert x^{-1} - y^{-1} \bigr\rvert = \frac{\lvert x - y \rvert}{\lvert x \rvert \lvert y \rvert} $$ {#eq:lcmp-inverse-distance}
cho thấy phép lấy nghịch đảo là liên tục. Các đĩa $U_K^{(n)}$ là một cơ sở lân cận của 1.

::: proposition prop:lcmp-units (Cấu trúc của $K^\times$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ có định giá rời rạc với phần tử đơn trị hóa $\pi$.

1. Ánh xạ $\mathbb{Z} \times U_K \to K^\times$, $(n, u) \mapsto \pi^nu$, là một đẳng cấu của các nhóm tôpô, trong đó $\mathbb{Z}$ là rời rạc.
2. $U_K$ vừa mở vừa đóng trong $K$, và mỗi $U_K^{(n)}$ cũng vậy.
3. Nếu $K$ là một trường địa phương thì $U_K$ và mọi $U_K^{(n)}$ là compact, $U_K^{(n)}$ có chỉ số hữu hạn trong $U_K$, và $K^\times$ là compact địa phương.
:::

::: proof
1. Mỗi $x \in K^\times$ là $\pi^nu$ với $n = v_K(x)$ và $u = x\pi^{-n} \in U_K$, và $x$ xác định $n$ và $u$. Ánh xạ này là một đồng cấu liên tục. Ánh xạ ngược liên tục, vì $v_K$ không đổi trên đĩa gồm các $y$ có $\lvert y - x \rvert < \lvert x \rvert$.

2. $U_K$ là hợp của các lớp mở $a + \mathfrak{m}_K$ với $a \notin \mathfrak{m}_K$, và nó là tập $\lvert x \rvert = 1$, một tập đóng. Với $n \geq 1$, tập $U_K^{(n)}$ là một đĩa.

3. Các tập này đóng trong không gian compact $\mathcal{O}_K$. Các lớp kề của $U_K^{(n)}$ là một phủ mở của $U_K$ gồm các tập rời nhau, nên chỉ có hữu hạn lớp kề. Các tập $\pi^nU_K$ là mở và compact, và chúng phủ $K^\times$.
:::

@fig:lcmp-units vẽ $K^\times$ như một dãy các hình vành khăn. Mỗi hình vành khăn là một bản sao của $U_K$, và $U_K$ có $q - 1$ lớp modulo $\pi$. Đẳng cấu này phụ thuộc vào cách chọn $\pi$, và không có cách chọn nào tốt hơn các cách khác.

::: figure fig:lcmp-units {fig=t5-lcmp-units width=0.95}
(a) Nhóm $K^\times$ với $K = \mathbb{Q}_5$ là hợp của các hình vành khăn $v_K(x) = n$ với $n = -1, 0, 1, 2$. Còn có các hình vành khăn khác ở bên trong và ở bên ngoài. (b) Hình vành khăn $v_K(x) = 0$ là $U_K$. Nó có bốn lớp 1, 2, 3, 4 modulo 5. Lớp của 1 là $U_K^{(1)}$, và nó có năm lớp 1, 6, 11, 16, 21 modulo 25.
:::

::: example ex:lcmp-unit-index (Các phần tử khả nghịch của $\mathbb{Q}_5$ modulo 25)
Số 50 là $5^2 \cdot 2$, và $-\frac{3}{10} = 5^{-1} \cdot (-\frac32)$. Các lớp phần tử khả nghịch modulo 25 là $25 - 5 = 20$ lớp các số nguyên nguyên tố cùng nhau với 5. Vậy $U_K^{(2)}$ có chỉ số 20 trong $U_K$. Phần tử khả nghịch $-\frac32$ nằm trong lớp của 11, vì $2 \cdot 11 = 22 \equiv -3 \pmod{25}$.
:::

## Các nhóm con mở và đóng

Lý thuyết trường lớp sẽ cần các nhóm con có chỉ số hữu hạn trong $K^\times$. Tôpô giúp ta phân loại chúng.

::: lemma lem:lcmp-open-subgroups (Nhóm con mở và nhóm con đóng)
Cho $G$ là một nhóm tôpô và $H$ là một nhóm con.

1. Nếu $H$ mở thì $H$ đóng. Nếu ngoài ra $G$ compact thì $H$ có chỉ số hữu hạn.
2. Nếu $H$ đóng và có chỉ số hữu hạn thì $H$ mở.
:::

::: proof
Phép nhân với $g$ cho thấy các lớp kề $gH$ đồng phôi với $H$. Phần bù của $H$ là hợp của các lớp kề khác. Nếu $H$ mở thì hợp này mở, nên $H$ đóng. Nếu $G$ compact thì phủ mở gồm các lớp kề chỉ có hữu hạn tập. Nếu $H$ đóng với chỉ số hữu hạn thì phần bù là hợp của hữu hạn tập đóng, nên nó đóng.
:::

::: lean lem:lcmp-open-subgroups
:::

Vậy một nhóm con mở $H$ của $K^\times$ chứa một $U_K^{(n)}$ nào đó, và một phép tính modulo $\pi^n$ cho biết một phần tử khả nghịch có thuộc $H$ hay không. Chẳng hạn, nhóm các bình phương trong $\mathbb{Q}_2^\times$ có chỉ số 8 và chứa $U_K^{(3)}$, tức là các phần tử khả nghịch đồng dư với 1 modulo 8 (@prop:padl-squares).

::: example ex:lcmp-squares-char-two (Các bình phương trong đặc số 2)
Xét $K = \mathbb{F}_2((t))$. Trong đặc số 2, ta có $(\sum a_it^i)^2 = \sum a_it^{2i}$. Vậy các bình phương là các chuỗi chỉ chứa các lũy thừa chẵn của $t$. Tập các chuỗi này là đóng. Phần tử khả nghịch $1 + t^{2n + 1}$ không phải là một bình phương, và nó tiến tới 1 khi $n \to \infty$. Vậy nhóm các bình phương trong $K^\times$ không mở. Theo bổ đề, chỉ số của nó là vô hạn. Trong $\mathbb{Q}_2$, chỉ số là 8.
:::

::: pitfall pit:lcmp-finite-index (Một nhóm con có chỉ số hữu hạn mà không mở)
Trong phần 2 của @lem:lcmp-open-subgroups, từ "đóng" là cần thiết. Xét $K = \mathbb{F}_2((t))$ và gọi $V$ là tập các chuỗi có hữu hạn số hạng, một không gian con của không gian vectơ $K$ trên $\mathbb{F}_2$. Vì $V \neq K$, có một ánh xạ tuyến tính $\lambda \colon K \to \mathbb{F}_2$ bằng 0 trên $V$ và không đồng nhất bằng 0 trên $K$: ta mở rộng một cơ sở của $V$ thành một cơ sở của $K$. Hạt nhân của $\lambda$ là một nhóm con có chỉ số 2 của nhóm cộng của $K$. Nó chứa tập trù mật $V$, nên nó không đóng.
:::

::: check chk:lcmp-units
1. Viết $\frac{18}{25}$ thành $\pi^nu$ trong $\mathbb{Q}_3$ với $\pi = 3$ và với $\pi = -3$.
2. Chỉ số của $U_K^{(1)}$ trong $U_K$ là bao nhiêu đối với một trường địa phương mà trường thặng dư có $q$ phần tử?
3. Nhóm con $\{5^n : n \in \mathbb{Z}\}$ của $\mathbb{Q}_5^\times$ có đóng không? Có mở không?
:::
