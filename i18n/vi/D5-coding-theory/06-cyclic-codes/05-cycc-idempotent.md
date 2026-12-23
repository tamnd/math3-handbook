---
title: "Lũy đẳng"
source: content/D5-coding-theory/06-cyclic-codes/05-cycc-idempotent.md
source_hash: "04981bd8"
translator: agent
reviewed_by: ""
---

Khi $\gcd(n, q) = 1$, mỗi mã cyclic còn chứa một từ tác động lên mã như số 1.

## Vành như một tích các trường

::: proposition prop:cycc-crt (Vành như một tích các trường)
Cho $\gcd(n, q) = 1$, và cho $x^n - 1 = f_1 f_2 \cdots f_s$ là phép phân tích thành các đa thức monic bất khả quy phân biệt trên $\mathbb{F}_q$. Khi đó
$$ R_n \cong \mathbb{F}_q[x]/(f_1) \times \dots \times \mathbb{F}_q[x]/(f_s) , \qquad c \mapsto (c \bmod f_1, \dots, c \bmod f_s) , $$
và nhân tử thứ $i$ là một trường có $q^{\deg f_i}$ phần tử. Một mã cyclic với đa thức sinh $g$ trở thành tập mọi bộ bằng 0 tại mỗi $i$ mà $f_i$ chia hết $g$.
:::

::: proof
Với $i \ne j$, các đa thức $f_i$ và $f_j$ có ước chung lớn nhất bằng 1, nên các iđêan $(f_i)$ đôi một nguyên tố cùng nhau (@prop:ufd-pid-bezout). Giao của chúng gồm các bội chung, nên nó bằng $(x^n - 1)$. [[ring-chinese-remainder|Định lý phần dư Trung Hoa cho vành]] cho đẳng cấu này (@thm:rcrt-crt). Mỗi nhân tử là một trường, vì $f_i$ bất khả quy (@prop:rquo-irreducible-maximal). Một từ $c$ thuộc $C$ đúng khi $g$ chia hết $c(x)$. Vì $g$ là tích của các $f_i$ phân biệt, điều này xảy ra đúng khi mỗi đa thức đó chia hết $c(x)$.
:::

::: lean prop:cycc-crt
:::

Với $\gcd(n, q) > 1$, mệnh đề không còn đúng. Chẳng hạn, $1 + x$ khác 0 trong $R_2$ trên $\mathbb{F}_2$, nhưng bình phương $1 + x^2$ của nó bằng 0. Điều này không thể xảy ra trong một tích các trường. Với $n = 7$ và $q = 2$, xem @fig:cycc-crt.

::: figure fig:cycc-crt {fig=d5-cycc-crt width=0.95}
Vành $R_7$ trên $\mathbb{F}_2$ như một tích các trường có 2, 8 và 8 phần tử. Mỗi hàng là một từ lũy đẳng cùng ba thành phần của nó. Chỉ số của $\theta$ là số mũ nhỏ nhất trong lớp kề ứng với nhân tử của nó. Hàng cuối, tổng của hàng thứ nhất và hàng thứ ba, sinh ra mã $[7, 4]$ với $g = 1 + x + x^3$.
:::

## Lũy đẳng sinh

Một [[idempotent-element|phần tử lũy đẳng]] của một vành là một phần tử $e$ với $e^2 = e$.

::: theorem thm:cycc-idempotent (Mỗi mã cyclic có một phần tử đơn vị)
Cho $\gcd(n, q) = 1$, và cho $C$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$. Có đúng một $e \in C$ với $ec = c$ với mọi $c \in C$. Phần tử này lũy đẳng và sinh ra $C$ như một iđêan, và không có lũy đẳng nào khác sinh ra $C$. Một từ $c \in R_n$ thuộc $C$ đúng khi $ec = c$.
:::

::: proof
Gọi $g$ và $h$ là đa thức sinh và đa thức kiểm tra. Vì $gh = x^n - 1$ không có nhân tử lặp, $g$ và $h$ có ước chung lớn nhất bằng 1. Vậy có $a, b \in \mathbb{F}_q[x]$ với $ag + bh = 1$ (@prop:ufd-pid-bezout). Gọi $e$ là lớp của $ag$, lớp này nằm trong $C$. Với một từ mã $c = mg$,
$$ e c = (1 - bh) m g = mg - bm \cdot gh = c \quad \text{trong } R_n . $$

Nếu $e'$ có cùng tính chất thì $e = e' e$, vì $e \in C$, và $e e' = e'$, vì $e' \in C$. Vậy $e = e'$.

Với $c = e$, ta được $e^2 = e$. Mỗi $c \in C$ bằng $ec$, nên $C$ nằm trong iđêan của $e$, và iđêan này nằm trong $C$. Nếu $ec = c$ thì $c \in C$, vì nó là một bội của $e$. Cuối cùng, cho $f$ là một lũy đẳng sinh ra $C$. Mỗi $c \in C$ bằng $uf$ với một $u$ nào đó, nên $fc = uf^2 = uf = c$. Theo tính duy nhất, $f = e$.
:::

::: lean thm:cycc-idempotent
:::

Với mã không, $e = 0$, và với toàn không gian, $e = 1$.

::: definition def:cycc-idempotent (Lũy đẳng sinh)
Cho $\gcd(n, q) = 1$. **Lũy đẳng sinh** của một mã cyclic $C$ là lũy đẳng $e$ trong @thm:cycc-idempotent.
:::

::: lean def:cycc-idempotent
:::

::: algorithm alg:cycc-idempotent (Lũy đẳng sinh)
1. đầu vào: $\gcd(n, q) = 1$, và đa thức sinh $g$ của một mã cyclic độ dài $n$ trên $\mathbb{F}_q$
2. $h \leftarrow (x^n - 1)/g$
3. tìm $a$ và $b$ với $ag + bh = 1$ bằng thuật toán Euclid (@alg:ffc-poly)
4. trả về $ag \bmod (x^n - 1)$
:::

::: lean alg:cycc-idempotent
:::

::: example ex:cycc-idempotent-seven (Lũy đẳng của mã độ dài 7)
Cho $g = 1 + x + x^3$, khi đó $h = 1 + x + x^2 + x^4$. Ở đây $x \cdot g + 1 \cdot h = 1$, nên $a = x$ và $e = x g = x + x^2 + x^4$. Quả thật $e^2 = x^2 + x^4 + x^8 = e$, vì $x^8 = x$. Mã $[7, 4]$ còn lại, với $g = 1 + x^2 + x^3$, có lũy đẳng $x^3 + x^5 + x^6$.
:::

## Biến đổi của lũy đẳng

Gọi $T$ là tập xác định của $C$ và $E$ là biến đổi của $e$. Theo @prop:ffc-convolution, từ $e^2 = e$ ta được $E_j^2 = E_j$, nên mỗi $E_j$ bằng 0 hoặc 1. Vì $e \in C$, ta có $E_j = 0$ với $j \in T$. Với $j \notin T$, ta có $g(\alpha^j) \ne 0$, và từ $eg = g$ ta được $E_j = 1$. Phép biến đổi ngược (@thm:ffc-fourier-inverse) cho một công thức của các chữ cái của $e$:
$$ e_i = \frac{1}{n} \sum_{j \notin T} \alpha^{-ij} . $$ {#eq:cycc-idempotent-zeros}

Trong ví dụ trên, $E_0 = e(1) = 3 = 1$ trong $\mathbb{F}_2$. Cũng vậy, $E_1 = \alpha + \alpha^2 + \alpha^4 = 0$, vì $\alpha^4 = \alpha + \alpha^2$. Với $j = 3$, giá trị bằng 1. Điều này khớp với $T = \{1, 2, 4\}$.

Để đi theo chiều ngược lại, ta dùng một ước chung lớn nhất. Trong các nghiệm $\alpha^j$ của $x^n - 1$, những nghiệm với $j \in T$ là các nghiệm của $e(x)$. Vậy
$$ g = \gcd(e(x), x^n - 1) . $$ {#eq:cycc-gcd}

## Tổng của các lũy đẳng

Gọi $\theta_i \in R_n$ là phần tử bằng 1 trong trường thứ $i$ của @prop:cycc-crt và bằng 0 trong các trường còn lại. Nó sinh ra mã của $(x^n - 1)/f_i$. Đây là một iđêan tối tiểu: không có iđêan nào nằm thực sự giữa nó và $\{0\}$. Lũy đẳng $e$ bằng 1 trong các trường thuộc về $C$ và bằng 0 trong các trường còn lại, nên $e$ là tổng của các $\theta_i$ đó. Với độ dài 7, ba phần tử $\theta_i$ là $1 + x + \dots + x^6$, $1 + x + x^2 + x^4$ và $1 + x^3 + x^5 + x^6$ (@fig:cycc-crt).

::: check chk:cycc-idempotent
1. Tìm lũy đẳng sinh của mã lặp nhị phân độ dài lẻ $n$, và lũy đẳng sinh của mã trọng số chẵn.
2. Cho $\gcd(n, q) = 1$, và cho $e$ là lũy đẳng sinh của $C$. Mã nào có lũy đẳng $1 - e$?
3. Phần tử $1 + x$ có phải là một lũy đẳng của $R_3$ trên $\mathbb{F}_2$ không? Nó sinh ra mã cyclic nào?
:::
