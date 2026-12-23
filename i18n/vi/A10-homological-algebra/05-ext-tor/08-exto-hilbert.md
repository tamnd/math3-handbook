---
title: "Định lý syzygy của Hilbert"
source: content/A10-homological-algebra/05-ext-tor/08-exto-hilbert.md
source_hash: "94f8e3c2"
translator: agent
reviewed_by: ""
---

## Các giải thức phân bậc tối tiểu

Cho $k$ là một trường và $S = k[x_1, \dots, x_n]$, với mỗi biến ở bậc $1$. Một $S$-môđun *phân bậc* là một môđun $M = \bigoplus_{j \in \mathbb{Z}} M_j$ với $x_iM_j \subseteq M_{j+1}$. Các đồng cấu của các môđun phân bậc giữ bậc. Môđun $S(-a)$ là $S$ với phần tử sinh ở bậc $a$, nên $S(-a)_j = S_{j-a}$. Đặt $\mathfrak{m} = (x_1, \dots, x_n)$, nên $k = S/\mathfrak{m}$.

::: definition def:exto-graded-resolution (Giải thức tự do phân bậc) {lean="none: Mathlib không có các giải thức tự do phân bậc"}
Một **giải thức tự do phân bậc** của một môđun phân bậc $M$ là một giải thức $F \to M$ bằng các đồng cấu của các môđun phân bậc, trong đó mỗi $F_i$ là một tổng trực tiếp của các môđun $S(-a)$. Nó *tối tiểu* khi $d(F_i) \subseteq \mathfrak{m}F_{i-1}$ với mọi $i \geq 1$.
:::

Cho $M$ là một môđun phân bậc hữu hạn sinh. Nếu $M = \mathfrak{m}M$, thì $M = 0$: một phần tử có bậc nhỏ nhất trong $M$ không thể nằm trong $\mathfrak{m}M$. Đây là dạng phân bậc của bổ đề Nakayama. Áp dụng nó cho $M/M'$, trong đó $M'$ sinh bởi các phần tử thuần nhất có các lớp lập thành một cơ sở của $M/\mathfrak{m}M$. Suy ra các phần tử này sinh ra $M$.

::: proposition prop:exto-minimal-graded (Giải thức phân bậc tối tiểu và Tor) {lean="none: phát biểu dùng các giải thức tự do phân bậc, mà Mathlib không có"}
Cho $M$ là một $S$-môđun phân bậc hữu hạn sinh.

1. $M$ có một giải thức tự do phân bậc tối tiểu $F$ với các $F_i$ hữu hạn sinh.
2. Với mọi $F$ như vậy, số $\beta_{ij}$ các hạng tử $S(-j)$ của $F_i$ là
$$ \beta_{ij} = \dim_k \operatorname{Tor}_i^S(k, M)_j = \dim_k H_i(x_1, \dots, x_n; M)_j . $$ {#eq:exto-betti}
:::

::: proof
Chọn các phần tử thuần nhất $m_1, \dots, m_r$ trong $M$ có các lớp lập thành một cơ sở của $M/\mathfrak{m}M$. Chúng cho một toàn ánh $F_0 = \bigoplus_l S(-\deg m_l) \to M$, và nó là một đẳng cấu modulo $\mathfrak{m}$. Vậy hạt nhân của nó nằm trong $\mathfrak{m}F_0$. Hạt nhân là phân bậc, và nó hữu hạn sinh, vì $S$ là vành Noether (@cor:noeth-polynomials). Lặp lại với hạt nhân.

Các vi phân của $k \otimes_S F$ là $0$, nên $\operatorname{Tor}_i^S(k, M) = k \otimes_S F_i$. Môđun này có $\beta_{ij}$ phần tử cơ sở ở bậc $j$. Đẳng thức thứ hai là @cor:exto-koszul-tor, trong đó các phần tử $e_i$ có bậc $1$, để mọi đẳng cấu giữ bậc.
:::

Các số $\beta_{ij}$ là *các số Betti phân bậc* của $M$. Vế phải của @eq:exto-betti là đại số tuyến tính ở từng bậc, không cần một giải thức.

::: algorithm alg:exto-betti (Các số Betti phân bậc từ đồng điều Koszul)
Đầu vào: một số nguyên tố $p$, các phần tử sinh thuần nhất của một iđêan $I$ của $S = \mathbb{F}_p[x_1, \dots, x_n]$, và một cận $D$. Đầu ra: $\beta_{ij}$ của $S/I$ với $j \leq D$.

1. Với mỗi $d \leq D$, rút gọn các tích bậc $d$ của các đơn thức và các phần tử sinh bằng phép khử Gauss. Các đơn thức không là phần tử trụ là một cơ sở $B_d$ của $(S/I)_d$.
2. Với $1 \leq i \leq j$ viết ánh xạ @eq:exto-koszul-d từ $\Lambda^i(\mathbb{F}_p^n) \otimes (S/I)_{j-i}$ đến $\Lambda^{i-1}(\mathbb{F}_p^n) \otimes (S/I)_{j-i+1}$ trong các cơ sở $e_S \otimes b$, và cho $r_{ij}$ là hạng của nó.
3. Với $r_{0j} = 0$ trả về $\beta_{ij} = \binom{n}{i}\,|B_{j-i}| - r_{ij} - r_{i+1,j}$.
:::

```go file=examples/A10/exto/betti.go region=betti
// Betti returns the numbers beta(i, j) of the summands S(-j) in the terms
// i = 0, ..., n of the minimal graded resolution of S/I.
func (q Quotient) Betti(j int) []int {
    beta := make([]int, q.n+1)
    r := 0 // the rank of the map that starts at i
    for i := 0; i <= min(q.n, j); i++ {
        next := q.rank(i+1, j)
        beta[i] = binomial(q.n, i)*len(q.basis[j-i]) - r - next
        r = next
    }
    return beta
}
```

## Định lý

::: theorem thm:exto-hilbert-graded (Định lý syzygy phân bậc) {lean="none: phát biểu dùng các giải thức tự do phân bậc, mà Mathlib không có"}
Cho $M$ là một môđun phân bậc hữu hạn sinh trên $S = k[x_1, \dots, x_n]$. Mỗi giải thức tự do phân bậc tối tiểu $F$ của $M$ có $F_i = 0$ với $i > n$.
:::

::: proof
Phức Koszul không có số hạng ở bậc $-i$ với $i > n$. Vậy @eq:exto-betti cho $\beta_{ij} = 0$ với mọi $j$.
:::

Với một môđun không có phân bậc, @thm:exto-polynomial-ring cho các giải thức xạ ảnh có độ dài không quá $n$. Để được các môđun tự do có hạng hữu hạn, ta làm cho môđun trở thành phân bậc với một biến nữa.

::: theorem thm:exto-hilbert (Định lý syzygy của Hilbert) {lean="none: chứng minh cần định lý syzygy của Hilbert, mà Mathlib không có"}
Cho $N$ là một môđun hữu hạn sinh trên $S = k[x_1, \dots, x_n]$. Khi đó có một dãy khớp
$$ 0 \to F_n \to \cdots \to F_1 \to F_0 \to N \to 0 $$
với các $S$-môđun tự do hữu hạn sinh $F_i$. Đây là **định lý syzygy của Hilbert**.
:::

::: proof
*Một môđun phân bậc trên $T = S[t]$.* Viết $N = S^r/U$. Với $v \neq 0$ trong $S^r$ cho $\deg v$ là bậc lớn nhất của các thành phần của nó, và cho $v^h = t^{\deg v}v(x_1/t, \dots, x_n/t) \in T^r$. Các thành phần của $v^h$ là thuần nhất bậc $\deg v$, và $t = 1$ cho lại $v$. Đặt $0^h = 0$. Cho $U^h \subseteq T^r$ sinh bởi mọi $v^h$ với $v \in U$, và đặt $M = T^r/U^h$. Đây là một $T$-môđun phân bậc hữu hạn sinh. Phép thế $t = 1$ đưa $T^r$ lên toàn bộ $S^r$ và đưa $U^h$ vào $U$.

*Phép nhân với $t$ là đơn ánh trên $M$.* Cho $tw \in U^h$. Ta có thể giả sử $w \neq 0$ là thuần nhất, có bậc $e$. Đặt $t = 1$ trong $tw$. Suy ra $v = w(x_1, \dots, x_n, 1)$ nằm trong $U$. Ở đây $v \neq 0$ và $\deg v \leq e$, và $w = t^{e - \deg v}v^h$. Vậy $w \in U^h$.

*$M/(t - 1)M \cong N$.* Cho $w \in T^r$ đi đến $v \in U$. Modulo $(t - 1)T^r$ ta có $w \equiv v \equiv v^h$, nên $w \in U^h + (t - 1)T^r$.

*Phép nhân với $t - 1$ là đơn ánh trên mỗi $T$-môđun phân bậc.* Nếu $m \neq 0$ có thành phần $m_j \neq 0$ ở bậc nhỏ nhất, thì $(t - 1)m$ có thành phần $-m_j$ ở bậc $j$.

*Giải thức.* Cho $F \to M$ là một giải thức tự do phân bậc tối tiểu trên $T$, và cho $s$ là $t$ hoặc $t - 1$. Phép nhân với $s$ là đơn ánh trên $F$ và trên $M$. Dãy khớp dài của $0 \to F \xrightarrow{s} F \to F/sF \to 0$ cho thấy $H_i(F/sF) = 0$ với $i > 0$ và $H_0(F/sF) = M/sM$. Vậy $F/sF$ là một giải thức tự do của $M/sM$ trên $T/(s) \cong S$.

Với $s = t$ giải thức này là phân bậc, và nó tối tiểu, vì các phần tử của các ma trận của $d$ nằm trong $(x_1, \dots, x_n, t)$. Theo @thm:exto-hilbert-graded $F_i/tF_i = 0$ với $i > n$, do đó $F_i = 0$. Với $s = t - 1$ ta được một giải thức tự do của $N$ có độ dài không quá $n$.
:::

Trong @fig:exto-homogenize giải thức là $T(-2) \to T$ với ma trận $(x - t)(x - 2t)$.

::: figure fig:exto-homogenize {fig=a10-exto-homogenize width=0.95}
Chứng minh với $n = 1$ và $N = k[x]/((x - 1)(x - 2))$. Mặt nón trên hai điểm là môđun phân bậc $k[x, t]/((x - t)(x - 2t))$. Đường thẳng $t = 1$ cho $N$, và đường thẳng $t = 0$ cho $k[x]/(x^2)$. Cùng một giải thức dùng được cho cả ba.
:::

Theo một định lý của Quillen và Suslin, mỗi môđun xạ ảnh hữu hạn sinh trên $S$ là tự do. Ta đã không cần đến nó.

## Đếm bằng một giải thức

Cho $M$ là một môđun phân bậc hữu hạn sinh. *Chuỗi Hilbert* của $M$ là $\sum_j \dim_k(M_j)\,u^j$. Với $S(-a)$ nó là $u^a/(1 - u)^n$. Các dãy khớp cho các tổng đan dấu (@prop:chcx-euler ở từng bậc), nên
$$ \sum_j \dim_k(M_j)\,u^j = \frac{\sum_{i,j} (-1)^i\beta_{ij}u^j}{(1 - u)^n} . $$ {#eq:exto-hilbert-series}

::: example ex:exto-cubic (Đường bậc ba xoắn)
Cho $S = k[x, y, z, w]$, và cho $I$ sinh bởi
$$ q_1 = xz - y^2, \qquad q_2 = xw - yz, \qquad q_3 = yw - z^2 . $$
Ta khẳng định rằng giải thức tự do phân bậc tối tiểu của $S/I$ là
$$ 0 \to S(-3)^2 \xrightarrow{\begin{pmatrix} z & w \\ -y & -z \\ x & y \end{pmatrix}} S(-2)^3 \xrightarrow{(q_1\ q_2\ q_3)} S . $$ {#eq:exto-cubic}

*Nó là một phức.* Ta tính $zq_1 - yq_2 + xq_3 = 0$ và $wq_1 - zq_2 + yq_3 = 0$. Các định thức con $2 \times 2$ của ma trận thứ nhất là $\pm q_1, \pm q_2, \pm q_3$. Chúng khác $0$, nên ánh xạ này là đơn ánh.

*Kích thước của $S/I$.* Modulo $I$ ta có thể thay $y^2$ bằng $xz$, $yz$ bằng $xw$ và $z^2$ bằng $yw$. Mỗi bước làm giảm bậc theo $y$ và $z$. Vậy các đơn thức $x^aw^b$, $x^ayw^b$ và $x^azw^b$ sinh ra $S/I$, và có $(j + 1) + j + j = 3j + 1$ đơn thức bậc $j$. Đồng cấu $S \to k[s, t]$ với $x, y, z, w \mapsto s^3, s^2t, st^2, t^3$ là $0$ trên $I$. Ở bậc $j$ ảnh của nó có cơ sở gồm cả $3j + 1$ đơn thức bậc $3j$. Vậy $\dim (S/I)_j = 3j + 1$.

*Tính khớp ở giữa.* Chuỗi Hilbert của $S/I$ là $\sum_j (3j + 1)u^j = (1 + 2u)/(1 - u)^2$. Tổng đan dấu của ba môđun tự do là $(1 - 3u^2 + 2u^3)/(1 - u)^4$, và hai biểu thức này bằng nhau, vì $1 - 3u^2 + 2u^3 = (1 - u)^2(1 + 2u)$. Vậy đồng điều ở giữa có số chiều $0$ ở từng bậc. Mọi phần tử của các ma trận nằm trong $\mathfrak{m}$, nên giải thức là tối tiểu.
:::

Các hạng là $1, 3, 2$, như trong @fig:exto-cubic.

::: figure fig:exto-cubic {fig=a10-exto-cubic width=0.95}
Các bậc trong giải thức của đường bậc ba xoắn. Trái: các phần tử sinh của $S$, $S(-2)^3$ và $S(-3)^2$ tại các bậc của chúng. Phải: các số chiều $3j + 1$ của $S/I$ là các tổng đan dấu của các số chiều của các môđun tự do.
:::

::: check chk:exto-hilbert
1. Cho $f \in S$ là thuần nhất bậc $a > 0$. Tìm giải thức tự do phân bậc tối tiểu và chuỗi Hilbert của $S/(f)$.
2. Tìm các số Betti phân bậc của $k$ trên $k[x, y, z]$.
3. Những $\beta_{ij}$ nào của $S/I$ trong @ex:exto-cubic khác $0$?
:::
