---
title: "Công thức nhị thức"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/06-skpl-binomial.md
source_hash: "cf5e8495"
translator: agent
reviewed_by: ""
---

Khi $y x = q x y$, các hệ số của $(x + y)^n$ là các hệ số nhị thức Gauss lấy giá trị tại $q$. Với $q$ có cấp $l \geq 2$, mọi số hạng ở giữa của $(x + y)^l$ đều bằng $0$.

## Hệ số nhị thức Gauss

Tập D2 cũng trình bày các hệ số nhị thức Gauss. Ở đây ta định nghĩa chúng bằng một hệ thức truy hồi. Với các số nguyên $n \geq 0$ và $i$, hệ số nhị thức Gauss $\binom{n}{i}_{q}$ là đa thức trong $\mathbb{Z}[q]$ với $\binom{0}{0}_{q} = 1$, $\binom{n}{i}_{q} = 0$ khi $i < 0$ hoặc $i > n$, và
$$ \binom{n}{i}_{q} = \binom{n-1}{i-1}_{q} + q^i \binom{n-1}{i}_{q} \qquad (n \geq 1) . $$ {#eq:skpl-gauss-recursion}
Ví dụ, $\binom{n}{0}_{q} = \binom{n}{n}_{q} = 1$, $\binom{3}{1}_{q} = 1 + q + q^2$ và $\binom{4}{2}_{q} = 1 + q + 2 q^2 + q^3 + q^4$. Tại $q = 1$, hệ thức truy hồi là quy tắc Pascal, nên $\binom{n}{i}_{1}$ là hệ số nhị thức. Với một phần tử $q$ của một trường $k$, ta dùng giá trị trong $k$ của đa thức tại $q$.

Ta cũng cần các $q$-số nguyên $[m]_q = 1 + q + \dots + q^{m-1}$ và các tích của chúng $[m]_q! = [1]_q [2]_q \cdots [m]_q$, với $[0]_q! = 1$. Vì $[i]_q + q^i [n-i]_q = [n]_q$, phép quy nạp theo $n$ cùng với @eq:skpl-gauss-recursion cho
$$ \binom{n}{i}_{q} [i]_q! \, [n-i]_q! = [n]_q! \qquad (0 \leq i \leq n) $$ {#eq:skpl-gauss-factorial}
trong $\mathbb{Z}[q]$. Với $0 < i < n$, bước quy nạp là
$$ \binom{n}{i}_{q} [i]_q! \, [n-i]_q! = [n-1]_q! \, [i]_q + q^i \, [n-1]_q! \, [n-i]_q = [n]_q! , $$
trong đó hai số hạng đến từ hai số hạng của @eq:skpl-gauss-recursion và giả thiết quy nạp cho $n - 1$. Với $i = 0$ và $i = n$, cả hai vế đều bằng $[n]_q!$.

## Công thức

::: proposition prop:skpl-binomial (Công thức $q$-nhị thức) {lean="none: Mathlib has no q-binomial formula for skew-commuting elements"}
Cho $k$ là một trường, $q \in k$, và cho $x, y$ là các phần tử của một $k$-đại số với $y x = q x y$.

1. Với mọi $n \geq 0$, $(x + y)^n = \sum_{i=0}^{n} \binom{n}{i}_{q} x^i y^{n-i}$.
2. Nếu $q$ có cấp $l \geq 2$ trong $k^\times$, thì $(x + y)^l = x^l + y^l$.
:::

::: proof

1. Với $n = 0$, cả hai vế đều bằng $1$. Cho $n \geq 1$. Từ $y x = q x y$, ta được $y x^i = q^i x^i y$. Với công thức cho $n - 1$,
$$ \begin{aligned} (x + y)^n &= (x + y) \sum_i \binom{n-1}{i}_{q} x^i y^{n-1-i} \\ &= \sum_i \binom{n-1}{i}_{q} x^{i+1} y^{n-1-i} + \sum_i q^i \binom{n-1}{i}_{q} x^i y^{n-i} . \end{aligned} $$
Hệ số của $x^i y^{n-i}$ là $\binom{n-1}{i-1}_{q} + q^i \binom{n-1}{i}_{q} = \binom{n}{i}_{q}$, theo @eq:skpl-gauss-recursion.
2. Vì $q \neq 1$, ta có $[m]_q = (q^m - 1)/(q - 1)$. Với $1 \leq m < l$, giá trị này khác $0$, vì $q^m \neq 1$, và $[l]_q = 0$. Cho $0 < i < l$. Ta lấy giá trị của @eq:skpl-gauss-factorial tại $q$ với $n = l$. Vế phải là $[l]_q! = 0$. Ở vế trái, $[i]_q!$ và $[l-i]_q!$ là các tích của các thừa số $[m]_q$ với $1 \leq m < l$, nên chúng khác $0$. Vì $k$ là một trường, $\binom{l}{i}_{q} = 0$. Chỉ còn lại các số hạng $i = 0$ và $i = l$ của phần 1.
:::

Với $l = 1$, tức là $q = 1$, công thức của phần 2 là $x + y = x + y$ và không cho thông tin gì. Với $q = 1$ trong đặc số $p > 0$, có một công thức khác. Ở đây $[m]_1 = m$ bằng $0$ trong $k$ khi $m = p$, nhưng khác $0$ khi $1 \leq m < p$. Vậy chứng minh của phần 2 cho $(x + y)^p = x^p + y^p$.

::: example ex:skpl-cubes (Lập phương)
Theo phần 1, $(x + y)^3 = x^3 + [3]_q \, x^2 y + [3]_q \, x y^2 + y^3$, vì $\binom{3}{1}_{q} = \binom{3}{2}_{q} = 1 + q + q^2$.

1. Với $q = -1$, ta được $1 + q + q^2 = 1$, nên $(x + y)^3 = x^3 + x^2 y + x y^2 + y^3$. Ở đây $q$ có cấp $2$ trong đặc số $\neq 2$, và $(x + y)^2 = x^2 + y^2$ theo phần 2.
2. Với $q$ có cấp $3$, ta được $1 + q + q^2 = 0$, nên $(x + y)^3 = x^3 + y^3$.
:::

## Từ và diện tích

Ta khai triển $(x + y)^n$ mà không gộp các số hạng. Mỗi từ $w$ có $i$ chữ cái $x$ và $n - i$ chữ cái $y$ xuất hiện đúng một lần. Một bước $y x \to q x y$ làm số $\operatorname{inv}(w)$ các cặp trong đó một chữ $y$ đứng trước một chữ $x$ giảm đi $1$. Vậy $w = q^{\operatorname{inv}(w)} x^i y^{n-i}$. Trong mặt phẳng lượng tử trên trường $\mathbb{Q}(q)$ các hàm hữu tỉ, các $x^i y^{n-i}$ độc lập tuyến tính, và phần 1 cho
$$ \binom{n}{i}_{q} = \sum_{w} q^{\operatorname{inv}(w)} , $$ {#eq:skpl-gauss-words}
trong đó tổng lấy trên mọi từ có $i$ chữ cái $x$ và $n - i$ chữ cái $y$. Ta vẽ $w$ như một đường đi gồm các bước đơn vị, $x$ sang phải và $y$ đi lên. Khi đó $\operatorname{inv}(w)$ là số ô vuông đơn vị nằm giữa đường đi này và đường đi $x^i y^{n-i}$, như trong @fig:skpl-lattice.

::: figure fig:skpl-lattice {fig=a18-skpl-lattice width=0.7}
Từ $w = y x x y x y$ vẽ như một đường đi, $x$ sang phải và $y$ đi lên. Có $4$ ô vuông tô đậm nằm giữa $w$ và $x^3 y^3$, và $w = q^4 x^3 y^3$.
:::

::: check chk:skpl-binomial

1. Tính $\binom{4}{1}_{q}$ từ @eq:skpl-gauss-recursion, và lấy giá trị của nó tại $q = -1$.
2. Dùng @eq:skpl-gauss-words để tìm lại $\binom{3}{1}_{q}$.
3. Với $q = i$ trong $\mathbb{C}$, $(x + y)^4$ bằng bao nhiêu?
:::
