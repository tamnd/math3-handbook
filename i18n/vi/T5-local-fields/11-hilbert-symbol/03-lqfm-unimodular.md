---
title: "Trường hữu hạn và dạng khả nghịch"
source: content/T5-local-fields/11-hilbert-symbol/03-lqfm-unimodular.md
source_hash: "766f3e3e"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với các trường dễ nhất sau $\mathbb{R}$ và $\mathbb{C}$. Cho $k$ là một trường hữu hạn có $q$ phần tử, và cho $q$ lẻ. Các bình phương lập thành một nhóm con chỉ số $2$ trong $k^\times$. Vậy $k^\times/k^{\times 2}$ có hai lớp.

::: proposition prop:lqfm-finite (Dạng toàn phương trên một trường hữu hạn) {lean="none: Mathlib không có sự phân loại các dạng toàn phương trên một trường hữu hạn"}
Cho $k$ là một trường hữu hạn có số phần tử $q$ lẻ.

1. Mọi dạng không suy biến có hạng ít nhất $2$ đều là dạng phổ dụng.
2. Mọi dạng không suy biến có hạng ít nhất $3$ đều là dạng đẳng hướng.
3. Một dạng không suy biến $Q$ có hạng $n \geq 1$ tương đương với $\langle 1, \dots, 1, d \rangle$ với $d = d(Q)$. Hai dạng tương đương khi và chỉ khi chúng có cùng hạng và cùng biệt thức.
:::

::: proof
1. Chỉ cần xét $\langle a, b \rangle$. Cho $c \in k^\times$. Mỗi biểu thức $ax^2$ và $c - by^2$ nhận $\frac{q + 1}2$ giá trị. Tổng cộng có $q + 1 > q$ giá trị, nên có $x$ và $y$ với $ax^2 = c - by^2$.

2. Cho $Q = \langle a, b, c, \dots \rangle$. Theo phần 1, $\langle a, b \rangle$ biểu diễn $-c$. Vậy $\langle a, b, c \rangle$ đẳng hướng theo @cor:lqfm-represents.

3. Nếu $n \geq 2$ thì $Q$ biểu diễn $1$, và $Q \cong \langle 1 \rangle \perp Q'$ với $d(Q') = d(Q)$ theo @eq:lqfm-split. Ta tiếp tục với $Q'$ cho đến khi hạng bằng $1$. Phần còn lại là $\langle d \rangle$. Các dạng tương đương có cùng hạng và cùng biệt thức.
:::

Vậy với mỗi hạng $n \geq 1$ có hai lớp.

## Dạng khả nghịch

Cho $K$ là một trường địa phương mà trường thặng dư $k$ có số phần tử $q$ lẻ. Khi đó $2$ khả nghịch trong $\mathcal{O}_K$. Một *dạng khả nghịch* hạng $n$ là một dạng toàn phương
$$ Q(x) = \sum_{i, j} s_{ij}x_ix_j , \qquad s_{ij} = s_{ji} \in \mathcal{O}_K , \qquad \det(s_{ij}) \in U_K . $$ {#eq:lqfm-unit-form}
Các sách gọi một dạng như vậy là *unimodular*. Ta nói rằng hai dạng khả nghịch $Q$ và $Q'$ tương đương *trên* $\mathcal{O}_K$ nếu $Q'(x) = Q(Px)$ với một ma trận $P$ có các phần tử thuộc $\mathcal{O}_K$ và có định thức khả nghịch. Khi đó $\det(s_{ij}') = \det(P)^2\det(s_{ij})$. Vậy lớp của định thức trong $U_K/U_K^2$ là một bất biến. Ta vẫn ký hiệu nó là $d(Q)$. Nếu lấy các hệ số modulo $\pi$ thì ta được một dạng không suy biến $\bar Q$ trên $k$.

::: proposition prop:lqfm-unimodular (Các dạng khả nghịch) {lean="none: chứng minh cần bổ đề Hensel cho các dạng trên vành các số nguyên, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương mà trường thặng dư có số phần tử lẻ, và cho $Q$ là một dạng khả nghịch hạng $n \geq 1$.

1. Trên $\mathcal{O}_K$, dạng $Q$ tương đương với $\langle 1, \dots, 1, d \rangle$, trong đó $d$ là một phần tử khả nghịch thuộc lớp $d(Q)$. Hai dạng khả nghịch tương đương trên $\mathcal{O}_K$ khi và chỉ khi chúng có cùng hạng và cùng biệt thức. Với mỗi hạng có hai lớp.
2. Nếu $n \geq 2$ thì với mỗi $c \in U_K$ có một $x \in \mathcal{O}_K^n$ sao cho $Q(x) = c$.
3. Nếu $n \geq 3$ thì $Q$ đẳng hướng. Nếu $n = 2$ thì $Q$ đẳng hướng khi và chỉ khi $-d(Q)$ là bình phương của một phần tử khả nghịch.
4. Dạng $Q$ đẳng hướng trên $K$ khi và chỉ khi $\bar Q$ đẳng hướng trên $k$.
:::

::: proof
*Bước 1: một dạng chéo.* Ta tìm một vectơ $v$ thuộc một cơ sở của $\mathcal{O}_K^n$ với $Q(v) \in U_K$. Nếu một $s_{ii}$ nào đó khả nghịch, ta lấy vectơ cơ sở $v = e_i$. Nếu không thì có một $s_{ij}$ khả nghịch với $i \neq j$, vì định thức khả nghịch. Khi đó $Q(e_i + e_j) = s_{ii} + 2s_{ij} + s_{jj}$ khả nghịch, vì $2$ khả nghịch. Vectơ $v = e_i + e_j$ có thể thay cho $e_i$ trong cơ sở.

Cho $v, w_2, \dots, w_n$ là cơ sở mới. Ta thay $w_i$ bằng $w_i - \frac{B(w_i, v)}{Q(v)}v$. Các hệ số này thuộc $\mathcal{O}_K$, nên ta lại được một cơ sở của $\mathcal{O}_K^n$, trong đó $n - 1$ vectơ cuối trực giao với $v$. Vậy trên $\mathcal{O}_K$, dạng $Q$ tương đương với $\langle a_1 \rangle \perp Q'$, trong đó $a_1 = Q(v)$ và $Q'$ là một dạng khả nghịch. Bằng quy nạp, $Q$ tương đương với $\langle a_1, \dots, a_n \rangle$ với các phần tử khả nghịch $a_i$.

*Bước 2: các giá trị.* Cho $n \geq 2$ và $c \in U_K$. Theo @prop:lqfm-finite, có $x, y \in \mathcal{O}_K$ với $a_1x^2 + a_2y^2 \equiv c \pmod \pi$. Một trong hai phần tử này khả nghịch, vì $c$ khả nghịch. Vậy một trong các đạo hàm $2a_1x$ và $2a_2y$ khả nghịch. Ta cố định biến kia, và theo @prop:lhen-newton ta có thể sửa biến này để được một nghiệm của $a_1x^2 + a_2y^2 = c$ trong $\mathcal{O}_K$. Đây là phần 2.

*Bước 3: dạng chuẩn tắc.* Cho $n \geq 2$. Theo bước 2, có một $v = (x, y, 0, \dots, 0)$ với $Q(v) = 1$, và $x$ hoặc $y$ khả nghịch. Vậy $v$ thuộc một cơ sở của $\mathcal{O}_K^n$. Như trong bước 1, ta được $\langle 1 \rangle \perp Q'$ với một dạng khả nghịch $Q'$ có hạng $n - 1$. Bằng quy nạp, ta được $\langle 1, \dots, 1, d \rangle$, trong đó $d$ được xác định modulo $U_K^2$. Theo bổ đề Hensel, một phần tử khả nghịch là một bình phương khi và chỉ khi lớp của nó trong $k$ là một bình phương. Vậy $U_K/U_K^2$ có hai phần tử, và phần 1 được chứng minh.

*Bước 4: các nghiệm.* Nếu $n \geq 3$ thì $\langle a_1, a_2 \rangle$ nhận giá trị $-a_3$ theo bước 2. Từ đó có một nghiệm. Với $n = 2$, ta dùng @prop:lqfm-isotropic. Nếu phần tử khả nghịch $-d$ là bình phương của một phần tử của $K$ thì phần tử này khả nghịch. Phần 3 được chứng minh.

Phần 4 là rõ ràng với $n = 1$, khi không có nghiệm nào, và với $n \geq 3$, khi cả hai bên đều có nghiệm. Với $n = 2$, cả hai điều kiện đều nói rằng lớp của $-d$ trong $k$ là một bình phương.
:::

Một dạng chéo trên $K$ có các hệ số $\pi^mu$ với $u$ khả nghịch, và ta có thể bỏ các bình phương trong $\pi^m$. Vậy mỗi dạng trên $K$ được tạo thành từ hai dạng khả nghịch.

::: corollary cor:lqfm-two-parts (Hai dạng khả nghịch quyết định) {lean="none: chứng minh cần các dạng đơn vị, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương mà trường thặng dư có số phần tử lẻ. Mọi dạng không suy biến trên $K$ đều tương đương với $Q_0 \perp \pi Q_1$, trong đó $Q_0$ và $Q_1$ là các dạng khả nghịch và là dạng chéo. Nó đẳng hướng khi và chỉ khi $\bar Q_0$ hoặc $\bar Q_1$ đẳng hướng trên $k$. Vậy mọi dạng có hạng ít nhất $5$ đều đẳng hướng.
:::

::: proof
Ta đưa các hệ số có định giá chẵn của một dạng chéo vào $Q_0$, và các hệ số khác vào $\pi Q_1$. Nếu $\bar Q_0$ hoặc $\bar Q_1$ đẳng hướng thì $Q_0$ hoặc $Q_1$ đẳng hướng theo phần 4 của @prop:lqfm-unimodular, và tổng cũng vậy.

Bây giờ cho $\bar Q_0$ và $\bar Q_1$ không đẳng hướng, và giả sử $Q_0(x) + \pi Q_1(y) = 0$ với một vectơ nguyên thủy $(x, y)$. Modulo $\pi$, ta được $\bar Q_0(\bar x) = 0$, nên $x$ chia hết cho $\pi$. Khi đó $Q_0(x)$ chia hết cho $\pi^2$, nên $Q_1(y)$ chia hết cho $\pi$, và $y$ cũng chia hết cho $\pi$. Điều này mâu thuẫn.

Nếu hạng ít nhất bằng $5$ thì $Q_0$ hoặc $Q_1$ có hạng ít nhất $3$, và @prop:lqfm-finite cho một nghiệm.
:::

::: example ex:lqfm-three-squares (Ba bình phương)
Dạng $x^2 + y^2 + z^2$ là một dạng khả nghịch trên $\mathbb{Z}_p$ với mỗi $p$ lẻ. Vậy nó có nghiệm trong $\mathbb{Q}_p$.

- Với $p = 3$: ta có $1 + 1 + 1 \equiv 0 \pmod 3$. Số $-2 \equiv 1$ là một bình phương trong $\mathbb{Z}_3$, và nghiệm là $(1, 1, \sqrt{-2})$.
- Với $p = 5$: nghiệm là $(1, \sqrt{-1}, 0)$, trong đó $\sqrt{-1} \equiv 2$.
- Với $p = 7$: ta có $1 + 4 + 9 = 14 \equiv 0$, và $-5 \equiv 9 \pmod 7$ là một bình phương. Nghiệm là $(1, 2, \sqrt{-5})$.

Với $p = 2$, không có nghiệm nào, theo lập luận với các số dư modulo $4$ trong @sec:lqfm-opening.
:::

::: example ex:lqfm-two-parts (Một phép kiểm tra trong một dòng)
Dạng $Q = \langle 2, 5, 14, 21 \rangle$ có đẳng hướng trên $\mathbb{Q}_7$ không? Ở đây $Q_0 = \langle 2, 5 \rangle$ và $Q_1 = \langle 2, 3 \rangle$. Các bình phương modulo $7$ là $1, 2, 4$. Ta có $-d(Q_0) = -10 \equiv 4$, và đây là một bình phương. Vậy $Q_0$ có nghiệm, và $Q$ cũng có nghiệm.

Đối với $Q' = \langle 1, 1, 7, 7 \rangle$, cả hai phần đều có $-d = -1 \equiv 6$, và đây không phải là một bình phương modulo $7$. Vậy $Q'$ không đẳng hướng.
:::

::: pitfall pit:lqfm-two (Số nguyên tố $2$ thì khác)
Trên $\mathbb{Z}_2$, hầu như mọi bước của mục này đều không còn đúng. Dạng $x^2 + y^2 + z^2$ có hạng $3$ và biệt thức $1$, nhưng nó không có nghiệm trong $\mathbb{Q}_2$. Dạng $2xy$ có ma trận với các hàng $(0, 1)$ và $(1, 0)$, có định thức $-1$, nhưng mọi giá trị của nó đều chẵn. Vậy trên $\mathbb{Z}_2$ nó không tương đương với một dạng chéo có các hệ số khả nghịch. Hơn nữa, một phần tử khả nghịch chỉ có thể là một bình phương khi nó bằng $1$ modulo $8$, nên lớp của nó trong $\mathbb{F}_2$ không cho biết gì.
:::

::: check chk:lqfm-unimodular
1. Dạng $\langle 1, 2 \rangle$ có đẳng hướng trên $\mathbb{F}_3$, $\mathbb{F}_5$, $\mathbb{F}_7$ và $\mathbb{F}_{11}$ không?
2. Trong các dạng $\langle 1, 1, 5 \rangle$, $\langle 1, 2, 5 \rangle$ và $\langle 1, 2, 5, 5 \rangle$, những dạng nào đẳng hướng trên $\mathbb{Q}_5$?
3. Tìm mọi $c \in \mathbb{Q}_7^\times$ mà $\langle 1, 1 \rangle$ biểu diễn được.
:::
