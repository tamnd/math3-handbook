---
title: "Chuỗi Laurent xoắn"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/07-divr-laurent.md
source_hash: "8b780d1f"
translator: agent
reviewed_by: ""
---

Các chuỗi Laurent theo một biến $t$ với $t a = \sigma(a) t$ tạo thành một vành chia. Tâm và bậc của vành chia này phụ thuộc vào cấp của $\sigma$, và nó cho các đại số chia có mọi bậc.

## Vành các chuỗi

Cho $K$ là một trường và $\sigma$ là một tự đẳng cấu của $K$ có cấp bất kỳ. Một **chuỗi Laurent xoắn** là một tổng hình thức $f = \sum_{i \geq m} a_i t^i$ với $a_i \in K$ và một $m \in \mathbb{Z}$ nào đó, nên chỉ có hữu hạn lũy thừa âm xuất hiện. Cho $K((t; \sigma))$ là tập các chuỗi này. Ta cộng chúng theo từng hệ số và nhân chúng theo quy tắc
$$ \Bigl( \sum_i a_i t^i \Bigr) \Bigl( \sum_j b_j t^j \Bigr) = \sum_k \Bigl( \sum_{i + j = k} a_i \, \sigma^i(b_j) \Bigr) t^k . $$ {#eq:divr-laurent-product}
Nếu $a_i = 0$ với $i < m$ và $b_j = 0$ với $j < m'$, thì tổng bên trong chạy trên $m \leq i \leq k - m'$, nên nó là tổng hữu hạn. Ở đây, với $i < 0$, $\sigma^i$ là một lũy thừa của $\sigma^{-1}$. Nói riêng, $t a = \sigma(a) t$, và $t$ là một phần tử khả nghịch với nghịch đảo $t^{-1}$. Hệ số của $t^k$ trong một tích của ba chuỗi là $\sum_{i + j + l = k} a_i \, \sigma^i(b_j) \, \sigma^{i+j}(c_l)$ với cả hai cách nhóm các nhân tử, như trong Chương 2 với $K[t; \sigma]$. Vậy $K((t; \sigma))$ là một vành, với $K$ là một vành con. @fig:divr-laurent cho thấy phép nhân.

::: figure fig:divr-laurent {fig=a18-divr-laurent width=0.8}
Các số hạng $a_i \sigma^i(b_j)$ của @eq:divr-laurent-product với hai chuỗi bắt đầu tại $t^{-1}$ và $t^0$. Hệ số của $t^k$ là tổng dọc theo đường $i + j = k$, và mỗi đường như vậy chỉ chứa hữu hạn số hạng.
:::

Với $f \neq 0$, *cấp* $\operatorname{ord}(f)$ là số $i$ nhỏ nhất với $a_i \neq 0$, và $a_i$ là hệ số dẫn đầu. Nếu $f$ và $g$ có các số hạng dẫn đầu $a t^m$ và $b t^{m'}$, thì $f g$ có số hạng dẫn đầu $a \, \sigma^m(b) \, t^{m + m'} \neq 0$. Vậy $\operatorname{ord}(fg) = \operatorname{ord}(f) + \operatorname{ord}(g)$, và $K((t; \sigma))$ không có ước của không.

::: proposition prop:divr-laurent (Chuỗi Laurent xoắn) {lean="none: Mathlib has Laurent series but no twisted Laurent series"}
Cho $K$ là một trường và $\sigma$ là một tự đẳng cấu của $K$, và cho $F = \{ a \in K : \sigma(a) = a \}$.

1. $K((t; \sigma))$ là một vành chia.
2. Nếu $\sigma$ có cấp $n$, thì tâm của $K((t; \sigma))$ là $F((t^n))$, tức là tập các chuỗi $\sum_k f_k t^{nk}$ với $f_k \in F$. Với $s = t^n$,
$$ K((t; \sigma)) \cong \bigl( K((s)) / F((s)), \sigma, s \bigr) , $$
trong đó $\sigma$ tác động lên các hệ số của $K((s))$. Vậy $K((t; \sigma))$ là một đại số chia tâm bậc $n$ trên $F((s))$.
3. Nếu $\sigma$ có cấp vô hạn, thì tâm của $K((t; \sigma))$ là $F$, và $K((t; \sigma))$ có số chiều vô hạn trên $F$.
:::

::: proof
*Phần 1.* Cho $f \neq 0$ có số hạng dẫn đầu $a t^m$. Khi đó $h = t^{-m} a^{-1} f$ có cấp $0$ và hệ số dẫn đầu $1$, nên $h = 1 - g$ với $\operatorname{ord}(g) \geq 1$. Lũy thừa $g^k$ có cấp ít nhất là $k$, nên chỉ có $g^0, \dots, g^j$ góp phần vào hệ số của $t^j$ trong tổng $w = \sum_{k \geq 0} g^k$, và $w$ là một chuỗi được xác định tốt. Chuỗi $(1 - g) \sum_{k > j} g^k$ có cấp lớn hơn $j$. Vậy hệ số của $t^j$ trong $(1 - g) w$ bằng hệ số của $t^j$ trong $(1 - g) \sum_{k \leq j} g^k = 1 - g^{j+1}$. Hệ số này bằng $1$ với $j = 0$ và bằng $0$ với $j > 0$, nên $(1 - g) w = 1$, và theo cùng cách đó, $w (1 - g) = 1$. Do đó $h$ là một phần tử khả nghịch, và $f = a t^m h$ cũng vậy, với $f^{-1} = w \, t^{-m} a^{-1}$.

*Tâm.* Cho $z = \sum_i z_i t^i$ là một phần tử tâm. Với $a \in K$, ta có $z a = \sum_i z_i \sigma^i(a) t^i$ và $a z = \sum_i a z_i t^i$, nên $z_i (\sigma^i(a) - a) = 0$ với mọi $a$. Vậy $z_i = 0$ trừ khi $\sigma^i = 1$. Ngoài ra, $t z = \sum_i \sigma(z_i) t^{i+1}$ và $z t = \sum_i z_i t^{i+1}$, nên $\sigma(z_i) = z_i$, và mỗi $z_i$ nằm trong $F$.

*Phần 2.* Cho $\sigma$ có cấp $n$. Theo phép tính ở trên, một phần tử tâm $z$ nằm trong $F((t^n))$. Ngược lại, cho $z = \sum_k f_k t^{nk}$ với $f_k \in F$, và cho $y = \sum_j b_j t^j$. Theo @eq:divr-laurent-product, hệ số của $t^l$ trong $z y$ là $\sum_{nk + j = l} f_k \, \sigma^{nk}(b_j) = \sum f_k b_j$, và hệ số đó trong $y z$ là $\sum b_j \, \sigma^j(f_k) = \sum b_j f_k$. Hai hệ số này bằng nhau, nên $z$ là phần tử tâm.

Cho $s = t^n$, $Z = F((s))$ và $L = K((s))$, tập các chuỗi theo $s$ có hệ số trong $K$. Vì $\sigma^n = 1$, các phần tử của $L$ giao hoán với nhau, và $L$ là trường các chuỗi Laurent trên $K$. Quy tắc $\sigma(\sum_k a_k s^k) = \sum_k \sigma(a_k) s^k$ là một tự đẳng cấu cấp $n$ của $L$, có trường cố định $Z$. Mỗi chuỗi $f = \sum_i a_i t^i$ viết được một cách duy nhất dưới dạng
$$ f = \sum_{r=0}^{n-1} f_r \, t^r , \qquad f_r = \sum_k a_{nk + r} \, s^k \in L , $$
vì $a_{nk+r} t^{nk+r} = a_{nk+r} s^k t^r$. Theo @eq:divr-laurent-product, $t \ell = \sigma(\ell) t$ với $\ell \in L$, và $t^n = s \in Z^\times$. Vậy $\sum_r \ell_r u^r \mapsto \sum_r \ell_r t^r$ là một đẳng cấu từ đại số cyclic $(L/Z, \sigma, s)$ lên $K((t; \sigma))$. Theo phần 1 và @thm:divr-crossed-product, $K((t; \sigma))$ là một đại số chia tâm có số chiều $n^2$ trên $Z$.

*Phần 3.* Nếu $\sigma$ có cấp vô hạn, thì $\sigma^i = 1$ chỉ khi $i = 0$. Vậy một phần tử tâm $z$ bằng $z_0 \in F$. Ngược lại, mỗi phần tử của $F$ giao hoán với $K$ và với $t$, và do đó giao hoán với mọi chuỗi theo @eq:divr-laurent-product. Các lũy thừa $t^i$, $i \geq 0$, độc lập trên $F$, nên số chiều là vô hạn.
:::

## Đại số chia có mọi bậc

Cho $k$ là một trường, $n \geq 1$, và $K = k(x_1, \dots, x_n)$ là trường các hàm hữu tỉ. Phép dịch vòng $\sigma$ với
$$ x_1 \mapsto x_2 \mapsto \cdots \mapsto x_n \mapsto x_1 $$
là một tự đẳng cấu cấp $n$ của $K$. Cho $F$ là trường cố định của $\sigma$. Theo @prop:divr-laurent, $K((t; \sigma))$ là một đại số chia tâm bậc $n$ trên $F((t^n))$. Vậy với mọi $n$, có một đại số chia tâm bậc $n$ trên một trường nào đó.

::: example ex:divr-laurent-inverse (Hai nghịch đảo)
Trong mọi $K((t; \sigma))$, phần tử $t$ giao hoán với chính nó, nên $(1 - t)^{-1} = 1 + t + t^2 + \cdots$, như với các chuỗi thông thường. Bây giờ cho $K = \mathbb{C}$ và $\sigma$ là phép liên hợp phức, nên $n = 2$, và tâm là $\mathbb{R}((t^2))$. Vì $(it)(it) = i \, \sigma(i) \, t^2 = t^2$, ta có
$$ (1 - it)(1 + it) = 1 - t^2 , \qquad (1 - it)^{-1} = (1 + it)(1 + t^2 + t^4 + \cdots) , $$
vì $1 - t^2$ là phần tử tâm. Một phép kiểm tra trong `examples/A18/cyclic` kiểm tra cả hai tích với $1 - it$ tới $t^{20}$.
:::

::: check chk:divr-laurent

1. Trong $\mathbb{C}((t; \sigma))$, với $\sigma$ là phép liên hợp phức, tính $t i t^{-1}$ và $(1 + t)^{-1}$.
2. Tìm cấp của phép dịch vòng của $x_1, x_2, x_3$ trên $k(x_1, x_2, x_3)$, và cho một phần tử của trường cố định của phép dịch vòng này mà không nằm trong $k$.
3. Vì sao $\operatorname{ord}(f^{-1}) = -\operatorname{ord}(f)$?
:::
