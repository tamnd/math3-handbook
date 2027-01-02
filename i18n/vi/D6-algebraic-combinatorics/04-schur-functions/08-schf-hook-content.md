---
title: "Móc và số nội dung"
source: content/D6-algebraic-combinatorics/04-schur-functions/08-schf-hook-content.md
source_hash: "e8944c91"
translator: agent
reviewed_by: ""
---

Giờ ta đặt $x_i = q^{i-1}$ với $i = 1, \dots, n$. Đa thức $s_\lambda(1, q, \dots, q^{n-1})$ đếm các bảng Young có hình dạng $\lambda$ với các số không quá $n$ theo tổng các số của chúng. Một bảng Young $T$ cho $q^{\sum (T(c) - 1)}$, trong đó $T(c)$ là số trong ô $c$. Ta viết các q-số nguyên của D2 (@def:qan-q-integer) là $[m] = [m]_q$, và với $m < 0$ ta đặt $[m] = 0$. Số nội dung của ô $c = (i, j)$ là $\operatorname{ct}(c) = j - i$. Độ dài móc $h(c)$ của nó cho bởi @eq:ptab-hook, và ta đặt $n(\lambda) = \sum_i (i - 1) \lambda_i$.

Lấy $\lambda = (2, 1)$ và $n = 3$. Tám bảng Young của @sec:schf-opening có tổng các số là $4, 5, 5, 6, 6, 7, 7, 8$. Sau khi trừ đi $\lvert \lambda \rvert = 3$, ta được

$$ s_{21}(1, q, q^2) = q + 2q^2 + 2q^3 + 2q^4 + q^5 = q (1 + q)^2 (1 + q^2) = q \, [4] \, [2] . $$

Các ô $(1, 1)$, $(1, 2)$ và $(2, 1)$ có các độ dài móc $3, 1, 1$ và các số nội dung $0, 1, -1$. Vậy $n + \operatorname{ct}(c)$ nhận các giá trị $3, 4, 2$, và với $n(\lambda) = 1$

$$ q^{n(\lambda)} \prod_{c \in \lambda} \frac{[n + \operatorname{ct}(c)]}{[h(c)]} = q \, \frac{[3] \, [4] \, [2]}{[3] \, [1] \, [1]} = q \, [4] \, [2] . $$

Định lý của mục này, **công thức móc và nội dung**, nói rằng điều này xảy ra với mọi $\lambda$ và $n$. Cốt lõi của nó là một bổ đề về các móc của một hàng.

::: lemma lem:schf-row-hooks (Các móc của một hàng) {lean="none: một phát biểu về độ dài móc của biểu đồ Young, chưa có trong Mathlib"}
Cho $\ell(\lambda) \le n$, và đặt $l_k = \lambda_k + n - k$ với $k = 1, \dots, n$. Cố định $i \le n$. Khi đó $\lambda_i$ độ dài móc $h(i, j)$ với $1 \le j \le \lambda_i$, cùng với $n - i$ số $l_i - l_k$ với $i < k \le n$, chính là các số $1, 2, \dots, l_i$, mỗi số đúng một lần.
:::

::: proof
Có $\lambda_i + n - i = l_i$ số. Vậy chỉ cần chỉ ra rằng chúng nằm trong $\{1, \dots, l_i\}$ và đôi một khác nhau. Nhắc lại rằng $h(i, j) = (\lambda_i - j) + (\lambda'_j - i) + 1$.

Miền giá trị. Ta có $h(i, j) \ge 1$, và $h(i, j) \le (\lambda_i - 1) + (n - i) + 1 = l_i$, vì $j \ge 1$ và $\lambda'_j \le \ell(\lambda) \le n$. Tiếp theo, $l_i - l_k = (\lambda_i - \lambda_k) + (k - i) \ge 1$ với $k > i$. Ngoài ra $l_i - l_k \le l_i$, vì $l_k \ge 0$.

Đôi một khác nhau. Các số $l_k$ giảm ngặt theo $k$, nên các $l_i - l_k$ đôi một khác nhau. Các móc $h(i, j)$ giảm ngặt theo $j$, vì $\lambda_i - j$ giảm ngặt và $\lambda'_j$ không tăng. Còn phải chỉ ra rằng $h(i, j) \ne l_i - l_k$. Cố định $j \le \lambda_i$ và cho $m = \lambda'_j$ là độ dài của cột $j$. Khi đó $m \ge i$.

1. Cho $i < k \le m$. Ô $(k, j)$ nằm trong $\lambda$, nên $\lambda_k \ge j$. Khi đó $l_i - l_k = \lambda_i - \lambda_k + k - i \le \lambda_i - j + m - i < h(i, j)$.
2. Cho $k > m$. Ô $(k, j)$ không nằm trong $\lambda$, nên $\lambda_k \le j - 1$. Khi đó $l_i - l_k \ge \lambda_i - (j - 1) + (m + 1) - i = h(i, j) + 1$.

Vậy không có $l_i - l_k$ nào bằng $h(i, j)$.
:::

Với $\lambda = (4, 3, 1)$ và $n = 3$, ta có $l = (6, 4, 1)$. Hàng $1$ có các móc $6, 4, 3, 1$, và $l_1 - l_2 = 2$ và $l_1 - l_3 = 5$ lấp các chỗ trống trong $1, \dots, 6$. Hàng $2$ có các móc $4, 2, 1$, và $l_2 - l_3 = 3$ lấp chỗ trống trong $1, \dots, 4$. Hàng $3$ có móc $1$. @fig:schf-hooks cho các móc và các số nội dung của hình dạng này. Chương trình kiểm thử của chúng tôi đã kiểm tra bổ đề với mọi $n \le 7$ và $\lvert \lambda \rvert \le 11$.

::: figure fig:schf-hooks {fig=d6-schf-hooks width=0.8}
Hình dạng $(4, 3, 1)$ vẽ hai lần. Bên trái: mỗi ô ghi số nội dung $j - i$ của nó, từ $-2$ đến $3$. Bên phải: mỗi ô ghi độ dài móc của nó. Hàng đầu có các móc $6, 4, 3, 1$, hàng thứ hai có $4, 2, 1$, và hàng thứ ba có $1$.
:::

::: theorem thm:schf-hook-content (Công thức móc và nội dung) {lean="none: dựa trên đa thức Schur và q-số nguyên, chưa có trong Mathlib"}
Cho $n \ge 1$ và cho $\lambda$ là một phân hoạch. Trong $\mathbb{Z}[q]$,

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} [h(c)] = q^{n(\lambda)} \prod_{c \in \lambda} [n + \operatorname{ct}(c)] . $$ {#eq:schf-hook-content}

Vậy $s_\lambda(1, q, \dots, q^{n-1}) = q^{n(\lambda)} \prod_{c \in \lambda} [n + \operatorname{ct}(c)]/[h(c)]$. Với $\ell(\lambda) > n$, cả hai vế đều bằng $0$.
:::

::: proof
Kế hoạch của chứng minh gồm bốn bước:

1. Tính các định thức luân phiên tại $1, q, \dots, q^{n-1}$ như các định thức Vandermonde.
2. Dùng @lem:schf-row-hooks để viết $\prod_{i<k} [l_i - l_k]$ bằng các q-giai thừa và các móc.
3. Kết hợp hai bước trên cho $\lambda$ và cho hình dạng rỗng.
4. Xét trường hợp $\ell(\lambda) > n$.

Bước 1. Cho $\ell(\lambda) \le n$ và $l = \lambda + \delta$, nên $l_k = \lambda_k + n - k$. Theo @thm:schf-bialternant, $s_\lambda \, a_\delta = a_l$ là một đẳng thức đa thức, nên ta có thể đặt $x_i = q^{i-1}$. Với $\alpha \in \mathbb{N}^n$, ma trận của $a_\alpha(1, q, \dots, q^{n-1})$ có các phần tử $(q^{\alpha_j})^{i-1}$. Theo @eq:invol-vandermonde và @prop:det-transpose,

$$ a_\alpha(1, q, \dots, q^{n-1}) = \prod_{1 \le i < k \le n} (q^{\alpha_k} - q^{\alpha_i}) = \prod_{1 \le i < k \le n} q^{\alpha_k} (1 - q) \, [\alpha_i - \alpha_k] $$

nếu $\alpha$ giảm ngặt. Ở đây ta đã dùng $q^{\alpha_k} - q^{\alpha_i} = q^{\alpha_k} (1 - q^{\alpha_i - \alpha_k})$. Với $\alpha = l$, lũy thừa của $q$ là $\sum_k (k - 1) l_k = n(\lambda) + \sum_k (k - 1)(n - k)$. Với $\alpha = \delta$, nó là $\sum_k (k - 1)(n - k)$. Cả hai đều có nhân tử $(1 - q)^{\binom{n}{2}}$. Ta giản ước các nhân tử chung, vì $\mathbb{Z}[q]$ là một miền nguyên, và được

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{i < k} [k - i] = q^{n(\lambda)} \prod_{i < k} [l_i - l_k] . $$ {#eq:schf-hook-step}

Bước 2. Theo @lem:schf-row-hooks, tích của các $[h(i, j)]$ theo hàng $i$, nhân với tích của các $[l_i - l_k]$ theo $k > i$, bằng $[1] [2] \cdots [l_i] = [l_i]!$ (@def:qan-q-factorial). Nhân theo $i = 1, \dots, n$:

$$ \prod_{c \in \lambda} [h(c)] \prod_{i < k} [l_i - l_k] = \prod_{i=1}^{n} [l_i]! . $$

Bước 3. Với hình dạng rỗng, $l_i = n - i$ và không có móc nào, nên $\prod_{i < k} [k - i] = \prod_i [n - i]!$. Nhân @eq:schf-hook-step với $\prod_c [h(c)]$ và dùng bước 2 cho cả hai vế:

$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} [h(c)] \prod_{i=1}^{n} [n - i]! = q^{n(\lambda)} \prod_{i=1}^{n} [l_i]! . $$

Bây giờ $[l_i]! = [n - i]! \cdot [n - i + 1] \cdots [n - i + \lambda_i]$, và nhân tử $[n - i + j]$ thuộc về ô $(i, j)$, với $n + \operatorname{ct}(c) = n - i + j$. Giản ước nhân tử $\prod_i [n - i]!$, là một nhân tử khác 0, ta được @eq:schf-hook-content.

Bước 4. Cho $\ell(\lambda) > n$. Khi đó $s_\lambda(x_1, \dots, x_n) = 0$ theo @lem:schf-first-column. Ô $(n + 1, 1)$ nằm trong $\lambda$ và có số nội dung $-n$, nên nhân tử $[n + \operatorname{ct}(c)] = [0] = 0$ xuất hiện ở vế phải.
:::

Gói này kiểm tra công thức với số bảng Young đếm được. Nó lập cả hai vế như các đa thức theo $q$.

```go file=examples/D6/schur/hooks.go region=hook-content
num := make(QPoly, lam.N()+1)
num[lam.N()] = 1
den := QPoly{1}
for i := 1; i <= len(lam); i++ {
    for j := 1; j <= lam.Part(i); j++ {
        num = num.Mul(QInt(n + j - i)) // the content of (i, j) is j - i
        den = den.Mul(QInt(lam.Hook(i, j)))
    }
}
q, ok := num.Div(den)
```

::: corollary cor:schf-stable-hook (Hai phép đặc biệt hóa) {lean="none: dựa trên công thức móc và nội dung"}
Cho $\lambda$ là một phân hoạch.

1. Với mỗi $n \ge 1$, số bảng Young có hình dạng $\lambda$ với các số không quá $n$ là
$$ s_\lambda(1^n) = \prod_{c \in \lambda} \frac{n + \operatorname{ct}(c)}{h(c)} . $$ {#eq:schf-hook-content-one}
2. Trong $\mathbb{Z}[\![q]\!]$,
$$ s_\lambda(1, q, q^2, \dots) = \frac{q^{n(\lambda)}}{\prod_{c \in \lambda} (1 - q^{h(c)})} . $$ {#eq:schf-stable-hook}
:::

::: proof
1. Đặt $q = 1$ trong đẳng thức đa thức @eq:schf-hook-content. Khi đó $s_\lambda(1^n)$ là số bảng Young, vì mỗi bảng Young cho đơn thức $1$. Nếu $\ell(\lambda) \le n$, mọi $n + \operatorname{ct}(c)$ ít nhất là $1$, và $[m]$ trở thành $m$ với $m \ge 0$. Nếu $\ell(\lambda) > n$, cả hai vế của @eq:schf-hook-content-one đều bằng $0$, vì ô $(n + 1, 1)$ cho nhân tử $n + \operatorname{ct}(c) = 0$.
2. Cho $n \ge \ell(\lambda)$. Mọi số nội dung ít nhất là $1 - \ell(\lambda)$, nên mọi $n + \operatorname{ct}(c)$ ít nhất là $M = n + 1 - \ell(\lambda) \ge 1$. Nhân cả hai vế của @eq:schf-hook-content với $(1 - q)^{\lvert \lambda \rvert}$. Vì $(1 - q) [m] = 1 - q^m$ với $m \ge 0$, ta được
$$ s_\lambda(1, q, \dots, q^{n-1}) \prod_{c \in \lambda} (1 - q^{h(c)}) = q^{n(\lambda)} \prod_{c \in \lambda} (1 - q^{n + \operatorname{ct}(c)}) . $$
Vế phải bằng $q^{n(\lambda)}$ modulo $q^M$. Ở vế trái, một đơn thức của $s_\lambda$ chứa một $x_i$ nào đó với $i > n$ trở thành một lũy thừa $q^e$ với $e \ge n$ trong $s_\lambda(1, q, q^2, \dots)$ (@def:symf-principal). Một đơn thức như vậy chỉ tồn tại khi $\lambda \ne \varnothing$, và khi đó $n \ge M$. Vậy vế trái khớp modulo $q^M$ với $s_\lambda(1, q, q^2, \dots) \prod_c (1 - q^{h(c)})$. Do đó chuỗi này và $q^{n(\lambda)}$ có cùng các hệ số của $q^e$ với $e < M$. Khi $n$ tăng, $M$ tăng không bị chặn, nên chúng bằng nhau. Tích $\prod_c (1 - q^{h(c)})$ là một phần tử khả nghịch trong $\mathbb{Z}[\![q]\!]$, và ta được @eq:schf-stable-hook.
:::

Với bậc thang $\delta$, phần 1 cho số đếm $2^{n(n-1)/2}$ của @sec:schf-bialternant theo một cách thứ hai, và @exr:schf-staircase yêu cầu các chi tiết.

Phần 1 cho số đếm của D2 (@thm:lgv-tableau-count) dưới dạng một tích. Công thức độ dài móc của A8 (@thm:ytab-hook-length) là cái bóng mũ của nó. Thật vậy, cho $d = \lvert \lambda \rvert$. Theo @eq:schf-kostka, $s_\lambda(1^n) = \sum_\mu K_{\lambda\mu} m_\mu(1^n)$. Ở đây $m_\mu(1^n)$ đếm các cách sắp xếp lại $\mu$ với $n$ thành phần, một đa thức theo $n$ có bậc $\ell(\mu)$. Chỉ có $\mu = (1^d)$ có bậc $d$, với $m_{(1^d)}(1^n) = \binom{n}{d}$ và $K_{\lambda, (1^d)} = f^\lambda$. Vậy hệ số cao nhất của $s_\lambda(1^n)$ là $f^\lambda/d!$. Trong @eq:schf-hook-content-one, hệ số cao nhất là $1/\prod_c h(c)$, nên $f^\lambda = d!/\prod_c h(c)$.

::: check chk:schf-hook-content
1. Tính $s_{(2,2)}(1^3)$ từ @eq:schf-hook-content-one, và liệt kê các bảng Young.
2. Tìm các móc và các số nội dung của $(3, 1)$, và viết $s_{31}(1, q, q^2)$ thành một tích các q-số nguyên.
3. Vì sao ô $(n + 1, 1)$ có số nội dung $-n$?
:::
