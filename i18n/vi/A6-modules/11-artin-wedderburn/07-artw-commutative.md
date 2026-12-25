---
title: Trường hợp giao hoán
source: content/A6-modules/11-artin-wedderburn/07-artw-commutative.md
source_hash: "7cca6850"
translator: agent
reviewed_by: ""
---

## Tích của các trường

Với một vành giao hoán, định lý Artin-Wedderburn nói ít hơn, và nó dễ dùng hơn. Các vành ma trận biến mất, và các vành chia trở thành các trường.

::: theorem thm:artw-commutative (Các vành nửa đơn giao hoán)
1. Một vành nửa đơn giao hoán là một tích hữu hạn của các trường, duy nhất sai khác thứ tự và đẳng cấu.
2. Một vành Artin giao hoán không có phần tử lũy linh nào khác $0$ là một tích hữu hạn của các trường.
3. Cho $k$ là một trường và $f \in k[x]$ có bậc ít nhất $1$. Khi đó $k[x]/(f)$ là nửa đơn đúng khi $f$ không có nhân tử bình phương. Nếu $f = c \, p_1 \cdots p_m$ với các $p_i$ monic bất khả quy phân biệt và $c \in k^\times$, thì $k[x]/(f) \cong \prod_{i=1}^{m} k[x]/(p_i)$.
:::

::: proof
1. Theo @thm:artw-artin-wedderburn, $R \cong \prod M_{n_i}(D_i)$. Mỗi nhân tử đều giao hoán. Nếu $n_i \geq 2$, thì $E_{12} E_{21} = E_{11}$ và $E_{21} E_{12} = E_{22}$ khác nhau, nên $n_i = 1$. Khi đó $D_i$ là một vành chia giao hoán, tức một trường. Tính duy nhất là một phần của @thm:artw-artin-wedderburn.

2. Một iđêan $I$ với $I^m = 0$ gồm các phần tử lũy linh, nên $I = 0$. Theo @thm:artw-no-nilpotent vành là nửa đơn, và phần 1 áp dụng được.

3. Cho $f = c \, p_1 \cdots p_m$ với các $p_i$ phân biệt. Các iđêan $(p_i)$ đôi một nguyên tố cùng nhau, vì một nhân tử chung của $p_i$ và $p_j$ sẽ là một phần tử khả nghịch. Theo @thm:rcrt-crt, $k[x]/(f) \cong \prod k[x]/(p_i)$, một tích của các trường, và nó nửa đơn theo @prop:ssm-matrix-ring. Nếu $p^2$ chia hết $f$ với một $p$ nào đó có bậc ít nhất $1$, đặt $g = f/p$. Khi đó $g \notin (f)$ và $g^2 = f \cdot (f/p^2) \in (f)$. Vậy lớp của $g$ là một phần tử lũy linh khác không, và iđêan mà nó sinh ra là lũy linh. Theo điều ngược lại trong @thm:artw-no-nilpotent, $k[x]/(f)$ không nửa đơn.
:::

::: lean thm:artw-commutative
:::

Phần 3 cho các ví dụ nhanh. Trên $\mathbb{Q}$, $x^3 - x = x(x - 1)(x + 1)$, nên $\mathbb{Q}[x]/(x^3 - x) \cong \mathbb{Q}^3$. Trên $\mathbb{R}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, nên $\mathbb{R}[x]/(x^4 - 1) \cong \mathbb{R} \times \mathbb{R} \times \mathbb{C}$, chính là $\mathbb{R}[C_4]$. Trên $\mathbb{F}_2$, $x^3 + 1 = (x + 1)(x^2 + x + 1)$, nên $\mathbb{F}_2[x]/(x^3 + 1) \cong \mathbb{F}_2 \times \mathbb{F}_4$. Vành $\mathbb{Z}/12$ là vành Artin, và nó không là tích của các trường, vì $6^2 = 36 \equiv 0$. Chứng minh như trong phần 3 cũng dùng được trên $\mathbb{Z}$: vì $2^2$ chia hết $12$, lớp của $12/2 = 6$ là một phần tử lũy linh khác không.

Trong đặc số $p$, đa thức $x^p - 1 = (x - 1)^p$ có một nhân tử bình phương. Vành $\mathbb{F}_p[C_p] \cong \mathbb{F}_p[x]/((x - 1)^p)$ có phần tử lũy linh khác không $x - 1$, nên nó không nửa đơn. Đây là trường hợp $\operatorname{char} k \mid n$ của @thm:ssm-cyclic-group.

Điều kiện trong phần 3 là “không có nhân tử bình phương”, yếu hơn “không có nghiệm bội”. Trên $\mathbb{Q}$ hai điều kiện trùng nhau, và phép thử bằng $\gcd(f, f')$ của @alg:ssm-test quyết định cả hai. Trên $k = \mathbb{F}_p(t)$, đa thức $f = x^p - t$ bất khả quy, nên $k[x]/(f)$ là một trường. Tuy vậy $f' = 0$, và $f$ có một nghiệm duy nhất với bội $p$ trên một trường phân rã (@ex:sepn-xp-t). @pit:ssm-derivative-char-p gặp cùng ví dụ này cho các toán tử.

Các lũy đẳng của một tích các trường dễ liệt kê. Trong $K_1 \times \dots \times K_m$, một phần tử $e$ với $e^2 = e$ có mỗi tọa độ bằng $0$ hoặc $1$, nên có $2^m$ lũy đẳng. Với $\mathbb{Q}[x]/(x^3 - x)$, ba lũy đẳng nguyên thủy là các đa thức Lagrange
$$ e_0 = 1 - x^2 , \qquad e_1 = \tfrac{1}{2}(x^2 + x) , \qquad e_{-1} = \tfrac{1}{2}(x^2 - x) , $$
với $e_a(b) = 1$ nếu $b = a$ và bằng $0$ tại các nghiệm khác $b$ của $x^3 - x$. Tổng của chúng bằng $1$.

::: check chk:artw-commutative
1. Hãy viết $\mathbb{Q}[x]/(x^4 - 1)$ và $\mathbb{C}[x]/(x^4 - 1)$ thành tích của các trường.
2. $\mathbb{F}_3[x]/(x^2 + 1)$ có nửa đơn không? Còn $\mathbb{F}_2[x]/(x^2 + 1)$ thì sao?
3. Với những $n$ nào thì $\mathbb{Z}/n$ là một vành nửa đơn?
:::
