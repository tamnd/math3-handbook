---
title: "Đại số Lie tự do"
source: content/A9-lie-algebras/10-enveloping-pbw/06-pbw-free.md
source_hash: "dea8268e"
translator: agent
reviewed_by: ""
---

## Cách dựng

Một đại số Lie tự do trên một tập hợp $X$ chứa các móc của các phần tử của $X$, không có hệ thức nào ngoài những hệ thức mà các tiên đề bắt buộc. Cho $B_1 = X$, và với $m \ge 2$ cho $B_m$ là tập hợp mọi cặp $(u, v)$ với $u \in B_p$, $v \in B_q$ và $p + q = m$. Một phần tử của $B_m$ là một cây nhị phân có $m$ lá, và mỗi lá mang một phần tử của $X$ (@fig:pbw-brackets). Cho $N(X)$ là không gian vectơ có cơ sở $\bigcup_m B_m$, và cho $u \cdot v = (u, v)$ trên các phần tử cơ sở. Điều này mở rộng thành một tích song tuyến tính trên $N(X)$, và tích ấy không kết hợp.

::: definition def:pbw-free (Đại số Lie tự do)
Cho $R$ là không gian con của $N(X)$ sinh bởi mọi phần tử có được từ
$$ a \cdot a , \qquad a \cdot (b \cdot c) + b \cdot (c \cdot a) + c \cdot (a \cdot b) \qquad (a, b, c \in N(X)) $$ {#eq:pbw-free-relators}
bằng một số bất kỳ phép nhân từ bên trái hoặc bên phải với các phần tử của $N(X)$. Khi đó **đại số Lie tự do** trên $X$ là thương $\mathcal{L}(X) = N(X)/R$, với móc $[a + R, b + R] = a \cdot b + R$.
:::

::: lean def:pbw-free
:::

Móc được xác định tốt, vì $R$ đóng dưới phép nhân với $N(X)$. Nó thay phiên và thỏa mãn đồng nhất thức Jacobi, vì các phần tử @eq:pbw-free-relators nằm trong $R$. Vậy $\mathcal{L}(X)$ là một đại số Lie, và nó sinh bởi các lớp của các phần tử của $X$.

Bậc được giữ lại. Cho $N_m$ là không gian sinh bởi $B_m$. Với $a = \sum_i a_i$ mà $a_i \in N_i$, $a \cdot a$ là tổng của các $a_i \cdot a_i$ và của các $a_i \cdot a_j + a_j \cdot a_i$ với $i < j$. Ở đây $a_i \cdot a_j + a_j \cdot a_i = (a_i + a_j)^2 - a_i^2 - a_j^2$ nằm trong $R$ và trong $N_{i+j}$. Tổng Jacobi tuyến tính theo mỗi biến $a$, $b$, $c$. Phép nhân với một phần tử của $N(X)$ là tổng của các phép nhân với các phần thuần nhất của nó. Vậy $R$ sinh bởi các phần tử thuần nhất, và
$$ \mathcal{L}(X) = \bigoplus_{m \ge 1} \mathcal{L}_m(X) , \qquad [\mathcal{L}_p(X), \mathcal{L}_q(X)] \subseteq \mathcal{L}_{p+q}(X) , $$ {#eq:pbw-free-grading}
trong đó $\mathcal{L}_m(X)$ là ảnh của $N_m$. Nếu $X$ hữu hạn, thì mỗi $B_m$ hữu hạn, nên mỗi $\mathcal{L}_m(X)$ có số chiều hữu hạn.

::: figure fig:pbw-brackets {fig=a9-pbw-brackets width=0.95}
Các móc của $x$ và $y$ dưới dạng cây nhị phân. Tám cây này cho một cơ sở của các phần có bậc từ $1$ đến $4$ của $\mathcal{L}(\{x, y\})$. Số cây là $2$, $1$, $2$, $3$.
:::

::: proposition prop:pbw-free-universal (Tính chất phổ dụng)
Cho $M$ là một đại số Lie và $g \colon X \to M$ là một ánh xạ bất kỳ. Có đúng một đồng cấu đại số Lie $\mathcal{L}(X) \to M$ đưa lớp của $x$ đến $g(x)$ với mỗi $x \in X$.
:::

::: proof
Định nghĩa $G$ trên các cây bằng $G(x) = g(x)$ và $G((u, v)) = [G(u), G(v)]$, theo quy nạp trên số lá, và mở rộng nó một cách tuyến tính ra $N(X)$. Khi đó $G(a \cdot b) = [G(a), G(b)]$. Các tiên đề của $M$ nói rằng $G$ đưa các phần tử @eq:pbw-free-relators đến $0$. Vậy nó đưa toàn bộ $R$ đến $0$, và nó cho một đồng cấu trên $\mathcal{L}(X)$. Nó là đồng cấu duy nhất, vì $X$ sinh ra $\mathcal{L}(X)$.
:::

::: lean prop:pbw-free-universal
:::

## Bên trong đại số kết hợp tự do

Trong định nghĩa này khó thấy khi nào một phần tử bằng $0$. Định lý PBW cho một hình ảnh tốt hơn. Trong đại số tự do $k\langle X \rangle$ (@def:talg-free-algebra) các từ lập thành một cơ sở, nên ở đó ta tính toán được.

::: theorem thm:pbw-free-envelope (Đại số bao của một đại số Lie tự do)
1. Có một đẳng cấu đại số $U(\mathcal{L}(X)) \cong k\langle X \rangle$ đưa lớp của $x$ đến $x$ với mỗi $x \in X$.
2. Đại số Lie tự do $\mathcal{L}(X)$ đẳng cấu với đại số con của đại số Lie $k\langle X \rangle$ sinh bởi $X$, trong đó móc là $[u, v] = uv - vu$.
:::

::: proof
1. Theo @prop:pbw-free-universal có một đồng cấu đại số Lie $j \colon \mathcal{L}(X) \to k\langle X \rangle$ với $x \mapsto x$. Theo @thm:pbw-universal nó mở rộng thành một đồng cấu đại số $F \colon U(\mathcal{L}(X)) \to k\langle X \rangle$. Theo chiều kia, $k\langle X \rangle$ là đại số tensor của không gian có cơ sở $X$. Vậy theo @thm:talg-universal có một đồng cấu $G \colon k\langle X \rangle \to U(\mathcal{L}(X))$ với $x \mapsto \iota(x)$. Đại số $U(\mathcal{L}(X))$ sinh bởi $\iota(\mathcal{L}(X))$. Vì $\iota$ là một đồng cấu đại số Lie, nó sinh bởi các phần tử $\iota(x)$ với $x \in X$. Cả $G \circ F$ và $F \circ G$ đều giữ cố định các phần tử sinh, nên chúng là các ánh xạ đồng nhất.
2. Ta có $j = F \circ \iota$. Ở đây $\iota$ là đơn ánh theo @cor:pbw-injective, và $F$ là song ánh. Vậy $j$ là đơn ánh. Ảnh của nó là đại số con sinh bởi $X$.
:::

::: lean thm:pbw-free-envelope
:::

Vậy ta có thể đọc $[x, [x, y]]$ là phần tử $xxy - 2xyx + yxx$ của $k\langle x, y \rangle$.

::: example ex:pbw-degree-four (Bậc bốn với hai chữ cái)
Đặt $w = [x, y]$. Theo đồng nhất thức Jacobi
$$ [x, [y, w]] - [y, [x, w]] = [[x, y], w] = [w, w] = 0 . $$
Vậy $\mathcal{L}_4$ sinh bởi $[x, [x, w]]$, $[y, [x, w]]$ và $[y, [y, w]]$: một móc $[u, v]$ với $u, v$ có bậc $2$ thì bằng $0$, và ở bậc $3$ chỉ có $[x, w]$ và $[y, w]$. Ba phần tử này có số chữ cái $x$ khác nhau. Không phần tử nào bằng $0$: các hệ số của $xxxy$, $xxyy$ và $xyyy$ trong chúng là $1$, $-1$ và $1$, theo thứ tự này. Vậy $\dim \mathcal{L}_4 = 3$.
:::

## Công thức Witt

Cho $X$ có $n$ phần tử, và cho $\ell_m = \dim \mathcal{L}_m(X)$. Việc đếm các đơn thức có thứ tự cho mọi $\ell_m$. Hàm Möbius $\mu(d)$ là $(-1)^s$ khi $d$ là tích của $s$ số nguyên tố khác nhau, nên $\mu(1) = 1$, và là $0$ khi bình phương của một số nguyên tố chia hết $d$.

::: proposition prop:pbw-witt (Công thức Witt) {lean="none: needs the PBW theorem for free Lie algebras and Möbius inversion; Mathlib does not state Witt's formula"}
Cho $X$ có $n \ge 1$ phần tử, trên một trường $k$ bất kỳ. Trong các chuỗi lũy thừa với hệ số nguyên
$$ \prod_{d \ge 1} \frac{1}{(1 - t^d)^{\ell_d}} = \frac{1}{1 - nt} . $$ {#eq:pbw-witt-product}
Với mỗi $m \ge 1$
$$ \sum_{d \mid m} d\,\ell_d = n^m \qquad \text{và} \qquad \ell_m = \frac1m \sum_{d \mid m} \mu(d)\, n^{m/d} . $$ {#eq:pbw-witt}
:::

::: proof
*Tích.* Chọn một cơ sở của mỗi $\mathcal{L}_d(X)$. Chúng hợp lại thành một cơ sở của $\mathcal{L}(X)$, và ta sắp thứ tự nó theo cách bất kỳ. Theo @thm:pbw-theorem các đơn thức có thứ tự là một cơ sở của $U(\mathcal{L}(X))$. Đẳng cấu với $k\langle X \rangle$ đưa một phần tử của $\mathcal{L}_d(X)$ đến một tổ hợp của các từ có độ dài $d$. Vậy các đơn thức có thứ tự mà các nhân tử có tổng các bậc bằng $m$ lập thành một cơ sở của không gian sinh bởi các từ có độ dài $m$. Không gian này có số chiều $n^m$, tức là hệ số của $t^m$ ở vế phải của @eq:pbw-witt-product (so sánh với @prop:talg-hilbert-series). Một đơn thức có thứ tự được xác định bởi số mũ $a_b \ge 0$ của mỗi phần tử cơ sở $b$. Vậy số các đơn thức này là hệ số của $t^m$ trong
$$ \prod_b (1 + t^{\deg b} + t^{2 \deg b} + \cdots) = \prod_{d \ge 1} \frac{1}{(1 - t^d)^{\ell_d}} . $$
Chỉ hữu hạn nhân tử với $d \le m$ có vai trò đối với hệ số này.

*Tổng theo các ước.* Với một chuỗi lũy thừa $F$ có số hạng hằng $1$, cho $D(F) = tF'/F$. Khi đó $D(FG) = D(F) + D(G)$. Ta có $D(1/(1 - t^d)) = d\,t^d/(1 - t^d)$. Áp dụng $D$ cho @eq:pbw-witt-product. Theo môđun $t^{m+1}$ chỉ các nhân tử với $d \le m$ có vai trò, nên
$$ \sum_{d \ge 1} \ell_d\, d\,(t^d + t^{2d} + t^{3d} + \cdots) = nt + n^2t^2 + n^3t^3 + \cdots . $$
Hệ số của $t^m$ ở vế trái là tổng của $d\,\ell_d$ theo các ước $d$ của $m$.

*Phép nghịch đảo.* Với $r > 1$ có $s$ ước nguyên tố khác nhau, $\sum_{d \mid r} \mu(d) = \sum_{i=0}^{s} \binom si (-1)^i = (1 - 1)^s = 0$. Với $r = 1$ tổng là $1$. Vậy
$$ \sum_{d \mid m} \mu(d)\, n^{m/d} = \sum_{d \mid m} \mu(d) \sum_{e \mid m/d} e\,\ell_e = \sum_{e \mid m} e\,\ell_e \sum_{d \mid m/e} \mu(d) = m\,\ell_m . $$
:::

Với $n = 2$ điều này cho $\ell_4 = \tfrac14(16 - 4) = 3$ và $\ell_6 = \tfrac16(64 - 8 - 4 + 2) = 9$. Các số chiều ở các bậc từ $1$ đến $6$ là $2, 1, 2, 3, 6, 9$ (@fig:pbw-free-dims).

::: figure fig:pbw-free-dims {fig=a9-pbw-free-dims width=0.8}
Các số chiều $\ell_m$ của các phần thuần nhất của đại số Lie tự do trên hai chữ cái với $m = 1, \dots, 6$. Dưới mỗi cột là tổng của các số $d\,\ell_d$ theo các ước $d$ của $m$, bằng $2^m$.
:::

Công thức thứ nhất trong @eq:pbw-witt tìm lần lượt các $\ell_m$ mà không cần $\mu$.

::: algorithm alg:pbw-witt (Số chiều của một đại số Lie tự do)
Đầu vào: số $n$ các chữ cái và một cận $T$. Đầu ra: $\ell_1, \dots, \ell_T$.

1. Với $m = 1, \dots, T$, bắt đầu với $r = n^m$.
2. Trừ $d\,\ell_d$ khỏi $r$ với mỗi ước $d < m$ của $m$.
3. Đặt $\ell_m = r/m$.
:::

```go file=examples/A9/pbw/pbw.go region=witt
l := make([]*big.Int, top+1)
power := big.NewInt(1)
for m := 1; m <= top; m++ {
    power.Mul(power, big.NewInt(n)) // n^m, the number of words
    rest := new(big.Int).Set(power)
    for d := 1; d < m; d++ {
        if m%d == 0 { // take away d l_d for the proper divisors
            rest.Sub(rest, new(big.Int).Mul(big.NewInt(int64(d)), l[d]))
        }
    }
    l[m] = rest.Div(rest, big.NewInt(int64(m)))
}
return l
```

::: check chk:pbw-free
1. $\mathcal{L}(X)$ là gì khi $X$ có một phần tử?
2. Tìm $\ell_1, \ell_2, \ell_3$ với $n = 3$.
3. Viết $[y, [x, y]]$ thành một tổ hợp của các từ trong $k\langle x, y \rangle$.
:::
