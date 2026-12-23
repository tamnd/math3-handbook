---
title: Hợp và tích của các họ
source: content/F3-set-theory/06-cardinals/06-crd-sums-products.md
source_hash: "2f97fcda"
translator: agent
reviewed_by: ""
---

Tổng và tích của hai bản số mở rộng cho một họ bất kỳ các bản số. Tổng của một họ là lực lượng của một hợp rời, và tích là lực lượng của một tích các tập. Mục này dùng chúng để chặn lực lượng của một hợp, và chỉ ra tiên đề chọn tham gia ở đâu.

## Tổng và tích của các họ

Cho $(\kappa_i)_{i \in I}$ là một họ các bản số, đánh chỉ số bởi một tập $I$, như trong Chương 2.

::: definition def:crd-family-sum (Tổng và tích của một họ)
Tổng và tích của một họ $(\kappa_i)_{i \in I}$ các bản số là

$$
\sum_{i \in I} \kappa_i = \Bigl|\bigcup_{i \in I} \kappa_i \times \{i\}\Bigr|, \qquad \prod_{i \in I} \kappa_i = \Bigl|\prod_{i \in I} \kappa_i\Bigr|.
$$

Trong tích ở bên phải, $\prod_{i \in I} \kappa_i$ là tập các hàm $f$ trên $I$ với $f(i) \in \kappa_i$ với mỗi $i$.
:::

::: lean def:crd-family-sum
:::

Với $I = \{0, 1\}$ chúng là $\kappa_0 + \kappa_1$ và $\kappa_0 \cdot \kappa_1$. Nếu mỗi $\kappa_i$ là cùng một bản số $\kappa$, thì tổng là $|I \times \kappa| = |I| \cdot \kappa$, và tích là $\kappa^{|I|}$. Tích của một họ các tập khác rỗng là khác rỗng theo tiên đề chọn, @def:zfc-choice. Vậy một tích các bản số khác không là khác không.

::: proposition prop:crd-sum-sup (Lực lượng của một tổng)
Cho $(\kappa_i)_{i \in I}$ là một họ các bản số khác không, với $I$ hoặc một $\kappa_i$ nào đó vô hạn. Đặt $\kappa = \sup_{i \in I} \kappa_i$. Khi đó

$$
\sum_{i \in I} \kappa_i = |I| \cdot \kappa = \max(|I|, \kappa).
$$
:::

::: proof
Mỗi $\kappa_i \times \{i\}$ là một tập con của $\kappa \times I$, nên tổng nhiều nhất là $|I| \cdot \kappa$. Theo chiều ngược lại, tổng ít nhất là $|I|$, theo đơn ánh $i \mapsto (0, i)$, và ít nhất là mỗi $\kappa_i$. Vậy nó ít nhất là $\max(|I|, \kappa_i)$ với mỗi $i$. Cận trên nhỏ nhất của một tập các bản số là một bản số. Nó là phần tử lớn nhất của tập, hoặc là cận trên nhỏ nhất của vô hạn aleph, là một aleph theo @prop:crd-alephs. Vậy tổng ít nhất là $\max(|I|, \kappa)$. Theo @prop:crd-max, $\max(|I|, \kappa) = |I| \cdot \kappa$.
:::

::: lean prop:crd-sum-sup
:::

## Lực lượng của một hợp

Một hợp không nhất thiết rời, và nó chỉ có thể nhỏ hơn một hợp rời. Chứng minh điều này cần tiên đề chọn.

::: theorem thm:crd-union-bound (Cận của một hợp)
Cho $(A_i)_{i \in I}$ là một họ các tập, với $|A_i| \le \kappa$ với mỗi $i \in I$. Khi đó

$$
\Bigl|\bigcup_{i \in I} A_i\Bigr| \le |I| \cdot \kappa.
$$
:::

::: proof
Bỏ đi các tập rỗng $A_i$, vốn không thêm gì. Với mỗi $i$, tập $S_i$ các ánh xạ từ $\kappa$ lên $A_i$ khác rỗng, vì $0 < |A_i| \le \kappa$. Theo tiên đề chọn có một hàm $i \mapsto f_i$ với $f_i \in S_i$ với mỗi $i$.

Ánh xạ $F(i, \xi) = f_i(\xi)$ gửi $I \times \kappa$ lên hợp $U$. Với một thứ tự tốt trên $I \times \kappa$, gửi mỗi $u \in U$ tới cặp nhỏ nhất $p$ với $F(p) = u$. Ánh xạ này từ $U$ vào $I \times \kappa$ là đơn ánh, nên $|U| \le |I \times \kappa| = |I| \cdot \kappa$.
:::

::: lean thm:crd-union-bound
:::

@fig:crd-union-bound vẽ chứng minh cho đếm được tập đếm được. Phép chọn nằm ở bước đầu tiên. Mỗi $A_i$ có nhiều cách liệt kê, và định lý cần một cách cho mỗi $i$ cùng một lúc. F1 đã thực hiện cùng phép chọn đó trong @prop:card-countable-union, và @rem:card-axiom-of-choice đã ghi nhận điều này. Không có tiên đề chọn, ZF không chứng minh được trường hợp đếm được [@jech2003]. Chương 7 chứng minh định lý một lần nữa, bằng bổ đề Zorn.

::: figure fig:crd-union-bound {fig=f3-crd-union-bound width=0.6}
Một hợp của đếm được tập đếm được như một lưới. Hàng $n$ liệt kê tập $A_n$ bằng một cách liệt kê $f_n$, và chấm ở hàng $n$ cột $k$ là $f_n(k)$. Các vòng tròn đánh dấu bước cần tiên đề chọn: một cách liệt kê $f_n$ được cố định cho mỗi hàng cùng một lúc.
:::

## Bản số $\aleph_\omega$

Các aleph $\aleph_0 < \aleph_1 < \aleph_2 < \dots$ có cận trên nhỏ nhất $\aleph_\omega$, theo trường hợp 3 của @def:crd-aleph. Như một tập, $\omega_\omega$ là hợp của các tập $\omega_n$ với $n < \omega$. Vậy một tập có lực lượng $\aleph_\omega$ là một hợp của đếm được tập nhỏ hơn.

Theo @prop:crd-sum-sup, $\sum_{n < \omega} \aleph_n = \aleph_0 \cdot \aleph_\omega = \aleph_\omega$. Không $\aleph_n$ nào với $n \ge 1$ hữu hạn có tính chất này. Nếu $\aleph_{n + 1}$ là một hợp của đếm được tập có lực lượng nhiều nhất $\aleph_n$, thì cận của hợp cho lực lượng nhiều nhất $\aleph_0 \cdot \aleph_n = \aleph_n$, điều này sai. Chương 8 đặt tên cho sự khác biệt này. Các bản số $\aleph_{n + 1}$ là chính quy, còn $\aleph_\omega$ là kỳ dị, với độ đồng cuối $\aleph_0$.

::: example ex:crd-product-naturals (Một tích các số tự nhiên)
Tích $\prod_{n \ge 1} n = 1 \cdot 2 \cdot 3 \cdots$ là lực lượng của tập các dãy $(a_1, a_2, \dots)$ với $a_n < n$. Mỗi thừa số từ $n = 2$ trở đi ít nhất là $2$, nên tích ít nhất là $\prod_{n \ge 2} 2 = 2^{\aleph_0}$. Mỗi thừa số nhiều nhất là $\aleph_0$, nên tích nhiều nhất là $\aleph_0^{\aleph_0} = 2^{\aleph_0}$. Do đó nó là $\mathfrak{c}$.
:::

::: check chk:crd-sums-products
1. Tính $\sum_{n < \omega} n$ và $\sum_{n < \omega} \aleph_1$.
2. Chứng minh của @thm:crd-union-bound dùng tiên đề chọn ở đâu?
3. Chứng tỏ rằng $\prod_{n < \omega} 2 = 2^{\aleph_0}$.
:::
