---
title: Các iđêan nguyên tố cùng nhau
source: content/A4-rings/07-chinese-remainder-rings/01-rcrt-coprime.md
source_hash: "496ddb78"
translator: agent
reviewed_by: ""
---

Trong F1 hai số nguyên $m$ và $n$ nguyên tố cùng nhau khi $\gcd(m, n) = 1$. Khi đó đẳng thức Bézout cho các số nguyên $u$ và $v$ với $um + vn = 1$. Theo ngôn ngữ iđêan, $um$ nằm trong $m\mathbb{Z}$, $vn$ nằm trong $n\mathbb{Z}$, và tổng của chúng bằng $1$. Vậy $m\mathbb{Z} + n\mathbb{Z}$ chứa $1$, và nó là toàn bộ $\mathbb{Z}$. Dạng này của điều kiện có nghĩa trong mọi vành.

## Định nghĩa

::: definition def:rcrt-coprime (Các iđêan nguyên tố cùng nhau)
Cho $R$ là một vành giao hoán. Hai iđêan $I$ và $J$ của $R$ là **các iđêan nguyên tố cùng nhau** khi $I + J = R$. Các iđêan $I_1, \dots, I_k$ đôi một nguyên tố cùng nhau khi $I_i + I_j = R$ với mọi $i \neq j$.
:::

::: lean def:rcrt-coprime
:::

Tổng $I + J$ là một iđêan (@prop:rng-ideal-operations), và một iđêan chứa $1$ là toàn bộ vành. Vậy $I$ và $J$ nguyên tố cùng nhau khi và chỉ khi có các phần tử $a \in I$ và $b \in J$ với
$$ a + b = 1 . $$ {#eq:rcrt-one}
Các phần tử $a$ và $b$ là công cụ của cả chương. Modulo $I$ phần tử $b = 1 - a$ bằng $1$, và modulo $J$ nó bằng $0$. Tương tự $a$ bằng $0$ modulo $I$ và bằng $1$ modulo $J$.

::: example ex:rcrt-coprime-z (Các iđêan nguyên tố cùng nhau của vành số nguyên)
Trong $\mathbb{Z}$ tổng $m\mathbb{Z} + n\mathbb{Z}$ bằng $d\mathbb{Z}$ với $d = \gcd(m, n)$ (@prop:rng-ideal-operations). Vậy $m\mathbb{Z}$ và $n\mathbb{Z}$ nguyên tố cùng nhau khi và chỉ khi $\gcd(m, n) = 1$, và định nghĩa khớp với F1. Với $m = 6$ và $n = 35$ ta có thể lấy $a = 36$ và $b = -35$, vì $36 - 35 = 1$.
:::

@fig:rcrt-coprime vẽ hai iđêan của ví dụ và tổng của chúng trên trục số.

::: figure fig:rcrt-coprime {fig=a4-rcrt-coprime width=0.95}
Các iđêan $6\mathbb{Z}$ và $35\mathbb{Z}$ trên hai đường phía trên, và tổng của chúng trên đường dưới cùng, giữa $-6$ và $42$. Các đường nét đứt bắt đầu tại $36$ trong $6\mathbb{Z}$ và tại $35$ trong $35\mathbb{Z}$, và chúng gặp nhau tại $36 - 35 = 1$. Vì tổng chứa $1$, nó chứa mọi số nguyên.
:::

::: example ex:rcrt-coprime-poly (Các iđêan nguyên tố cùng nhau của vành đa thức)
1. Cho $F$ là một trường, và cho $a \neq b$ trong $F$. Các iđêan $(x - a)$ và $(x - b)$ của $F[x]$ nguyên tố cùng nhau, vì $(x - a) - (x - b) = b - a$ là một phần tử khả nghịch của $F$. Chia cho $b - a$ để được dạng @eq:rcrt-one.
2. Tổng quát hơn, $F[x]$ là một PID, và $(f) + (g) = (\gcd(f, g))$ theo @prop:ufd-pid-bezout. Vậy $(f)$ và $(g)$ nguyên tố cùng nhau khi và chỉ khi $f$ và $g$ không có nhân tử chung bậc dương.
3. Trong $\mathbb{Z}[x]$ các iđêan $(x)$ và $(x - 1)$ nguyên tố cùng nhau, vì $x - (x - 1) = 1$. Các iđêan $(x)$ và $(x - 2)$ không nguyên tố cùng nhau. Tổng của chúng là $(x, 2)$, và mọi phần tử của $(x, 2)$ có hệ số tự do chẵn.
:::

Phần 3 cho thấy một sự khác biệt giữa các vành. Các đa thức $x$ và $x - 2$ không có nhân tử chung trong $\mathbb{Z}[x]$ ngoài $\pm 1$, nhưng các iđêan mà chúng sinh ra không nguyên tố cùng nhau.

::: pitfall pit:rcrt-gcd (Ước chung lớn nhất bằng 1 là chưa đủ)
Trong một PID, $(a) + (b) = (\gcd(a, b))$, nên các iđêan nguyên tố cùng nhau cũng chính là các phần tử có ước chung lớn nhất bằng $1$. Trong các vành khác điều này không đúng. Trong $\mathbb{Z}[x]$ các phần tử $2$ và $x$ có ước chung lớn nhất bằng $1$, vì $\mathbb{Z}[x]$ là một UFD và chúng không có nhân tử bất khả quy chung. Nhưng $(2) + (x) = (2, x)$ không phải toàn bộ $\mathbb{Z}[x]$. Không có đa thức $u$ và $v$ nào cho $2u + xv = 1$, vì hệ số tự do của vế trái là số chẵn.
:::

## Nguyên tố cùng nhau với một tích

Các iđêan tối đại cho nhiều cặp nguyên tố cùng nhau. Một tích các iđêan mà mỗi iđêan nguyên tố cùng nhau với $I$ thì cũng nguyên tố cùng nhau với $I$.

::: lemma lem:rcrt-coprime-product (Tổng và tích của các iđêan nguyên tố cùng nhau)
Cho $I$, $J$, $J_1, \dots, J_k$ là các iđêan của một vành giao hoán $R$.

1. Hai iđêan tối đại khác nhau thì nguyên tố cùng nhau.
2. Nếu $I$ nguyên tố cùng nhau với mỗi iđêan $J_1, \dots, J_k$, thì $I$ nguyên tố cùng nhau với tích $J_1 J_2 \cdots J_k$ và với giao $J_1 \cap \dots \cap J_k$.
3. Nếu $I$ và $J$ nguyên tố cùng nhau, thì $I^m$ và $J^n$ nguyên tố cùng nhau với mọi $m, n \geq 1$.
:::

::: proof
1. Cho $M \neq N$ là các iđêan tối đại. Khi đó $M \subseteq M + N$. Nếu $M + N = M$, thì $N \subseteq M$, và $N = M$ vì $N$ tối đại. Vậy $M + N$ là một iđêan chứa $M$ và lớn hơn $M$, và $M + N = R$ theo định nghĩa của iđêan tối đại (@def:rquo-maximal-ideal).
2. Với mỗi $i$ viết $1 = a_i + b_i$ với $a_i \in I$ và $b_i \in J_i$. Nhân $k$ phương trình này:
   $$ 1 = (a_1 + b_1)(a_2 + b_2) \cdots (a_k + b_k) . $$
   Khai triển tích. Mỗi số hạng trừ $b_1 b_2 \cdots b_k$ đều có một nhân tử $a_i$, nên nó nằm trong $I$. Số hạng $b_1 \cdots b_k$ nằm trong $J_1 \cdots J_k$. Vậy $1 \in I + J_1 \cdots J_k$. Tích nằm trong giao (@prop:rng-ideal-operations), nên $1 \in I + (J_1 \cap \dots \cap J_k)$ cũng đúng.
3. Áp dụng phần 2 cho $I$ và $n$ bản sao của $J$: khi đó $I$ và $J^n$ nguyên tố cùng nhau. Áp dụng phần 2 lần nữa cho $J^n$ và $m$ bản sao của $I$.
:::

::: lean lem:rcrt-coprime-product
:::

## Tích và giao

Với mọi iđêan, $IJ \subseteq I \cap J$ (@prop:rng-ideal-operations). Bao hàm này có thể là thực sự. Trong $\mathbb{Z}$, $4\mathbb{Z} \cdot 6\mathbb{Z} = 24\mathbb{Z}$, trong khi $4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$, các bội của bội chung nhỏ nhất. Với các iđêan nguyên tố cùng nhau, hai tập này bằng nhau.

::: proposition prop:rcrt-product-inter (Tích và giao của các iđêan nguyên tố cùng nhau)
Cho $I$ và $J$ là các iđêan nguyên tố cùng nhau của một vành giao hoán $R$. Khi đó $IJ = I \cap J$. Tổng quát hơn, nếu $I_1, \dots, I_k$ đôi một nguyên tố cùng nhau, thì
$$ I_1 I_2 \cdots I_k = I_1 \cap I_2 \cap \dots \cap I_k . $$
:::

::: proof
Ta biết $IJ \subseteq I \cap J$. Cho $c \in I \cap J$, và viết $1 = a + b$ với $a \in I$ và $b \in J$. Khi đó
$$ c = c \cdot 1 = ca + cb . $$
Số hạng $ca = ac$ nằm trong $IJ$, vì $a \in I$ và $c \in J$. Số hạng $cb$ nằm trong $IJ$, vì $c \in I$ và $b \in J$. Vậy $c \in IJ$.

Với $k$ iđêan ta dùng quy nạp theo $k$. Trường hợp $k = 2$ đã xong. Cho $k \geq 3$, và giả sử $I_1 \cdots I_{k-1} = I_1 \cap \dots \cap I_{k-1}$. Theo @lem:rcrt-coprime-product, $I_k$ nguyên tố cùng nhau với tích $I_1 \cdots I_{k-1}$. Trường hợp $k = 2$ cho
$$ I_1 \cdots I_{k-1} I_k = (I_1 \cdots I_{k-1}) \cap I_k = I_1 \cap \dots \cap I_k . $$
:::

::: lean prop:rcrt-product-inter
:::

Trong $\mathbb{Z}$ mệnh đề nói rằng $\operatorname{lcm}(m, n) = mn$ khi $\gcd(m, n) = 1$. Trong $F[x]$ nó nói rằng nếu $f$ và $g$ không có nhân tử chung, thì mọi bội chung của $f$ và $g$ đều là bội của $fg$.

::: check chk:rcrt-coprime
1. Tìm $a \in 15\mathbb{Z}$ và $b \in 22\mathbb{Z}$ với $a + b = 1$.
2. Các iđêan $(x^2 + 1)$ và $(x + 1)$ của $\mathbb{Q}[x]$ có nguyên tố cùng nhau không? Các iđêan $(x^2 - 1)$ và $(x + 1)$ thì sao?
3. Trong $\mathbb{Z}$, tính $IJ$ và $I \cap J$ với $I = 10\mathbb{Z}$ và $J = 15\mathbb{Z}$, và với $I = 10\mathbb{Z}$ và $J = 21\mathbb{Z}$.
:::
