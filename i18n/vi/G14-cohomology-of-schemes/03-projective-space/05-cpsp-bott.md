---
title: "Công thức Bott"
source: content/G14-cohomology-of-schemes/03-projective-space/05-cpsp-bott.md
source_hash: "aa8408f2"
translator: agent
reviewed_by: ""
---

## Các dạng vi phân với hệ số

Trên $\mathbb{P}^2$, hãy xét ba biểu thức
$$ x_0\,dx_1 - x_1\,dx_0 , \qquad x_0\,dx_2 - x_2\,dx_0 , \qquad x_1\,dx_2 - x_2\,dx_1 . $$ {#eq:cpsp-three-forms}
Mỗi biểu thức có ảnh bằng $0$ qua $\delta(dx_j) = x_j$. Vậy theo dãy Euler @eq:cpsp-euler-sequence, chúng là các lát cắt toàn cục của $\Omega^1(2)$: các hệ số của $dx_j$ là các lát cắt của $\mathcal{O}(1) = \mathcal{O}(-1) \otimes \mathcal{O}(2)$. Có còn lát cắt nào khác không? Và các nhóm bậc cao của $\Omega^p(m)$ là gì? Câu trả lời là một bảng có ba trường hợp.

Cho $A$ là một vành, $n \geq 1$ và $V = S_1$ với cơ sở $dx_0, \dots, dx_n$, như trong Mục 3.3. Đặt $\mathcal{K}_p = \Lambda^pV \otimes_A \mathcal{O}(-p)$. Phép co @eq:cpsp-contraction cho ta các ánh xạ $\delta : \mathcal{K}_p \to \mathcal{K}_{p-1}$. Trên các mảnh phân bậc, đây là [[koszul-complex|phức Koszul]] của $x_0, \dots, x_n$ trong A10 (@eq:exto-koszul-d). Ta có $\Omega^0 = \mathcal{O}$, $\Omega^{n+1} = 0$, và $\Omega^p \subseteq \mathcal{K}_p$.

::: lemma lem:cpsp-koszul (Các dạng vi phân trong phức Koszul) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $A$ là một vành và $n \geq 1$. Với $1 \leq p \leq n + 1$, dãy
$$ 0 \to \Omega^p \to \Lambda^pV \otimes_A \mathcal{O}(-p) \xrightarrow{\ \delta\ } \Omega^{p-1} \to 0 $$ {#eq:cpsp-koszul}
là khớp trên $\mathbb{P}^n_A$. Vậy phức $0 \to \mathcal{K}_{n+1} \to \dots \to \mathcal{K}_1 \to \mathcal{K}_0 \to 0$ là khớp, và $\Omega^p$ là hạt nhân của $\mathcal{K}_p \to \mathcal{K}_{p-1}$.
:::

::: proof
Ta làm việc trên $U_i$. Lát cắt $\varepsilon = x_i^{-1}dx_i$ của $\mathcal{K}_1$ có $\delta(\varepsilon) = 1$. Vậy $\mathcal{K}_1 = \Omega^1 \oplus \mathcal{O}\varepsilon$, và cả ba bó đều tự do (@thm:smo-euler). Lấy một cơ sở của $\Omega^1$ và thêm $\varepsilon$. Theo @thm:talg-exterior-basis, các tích của $p$ phần tử cơ sở là một cơ sở của $\mathcal{K}_p$. Các tích không chứa $\varepsilon$ sinh ra $\Omega^p$. Vậy
$$ \mathcal{K}_p = \Omega^p \oplus (\varepsilon \wedge \Omega^{p-1}) . $$
Từ @eq:cpsp-contraction, ta được $\delta(u) = 0$ với $u \in \Omega^p$, vì $\delta = 0$ trên $\Omega^1$, và $\delta(\varepsilon \wedge u) = u$ với $u \in \Omega^{p-1}$. Do đó hạt nhân của $\delta$ là $\Omega^p$ và ảnh của nó là $\Omega^{p-1}$.
:::

Với $p = 1$, đây là dãy Euler. Với $p = n + 1$, bổ đề nói rằng $\delta : \Lambda^{n+1}V \otimes \mathcal{O}(-n-1) \to \Omega^n$ là một đẳng cấu, và đó lại là @lem:cpsp-sigma. Sau một phép xoắn với $m$, các số hạng ở giữa là các tổng của các bản sao của $\mathcal{O}(m - p)$, và ta đã biết đối đồng điều của chúng.

## Ba trường hợp

::: theorem thm:cpsp-bott (Công thức Bott) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $k$ là một trường, $n \geq 1$, $0 \leq p \leq n$ và $m \in \mathbb{Z}$. Số chiều $h^q(\mathbb{P}^n_k, \Omega^p(m))$ bằng

1. số $\displaystyle\binom{m + n - p}{m}\binom{m - 1}{p}$ nếu $q = 0$ và $m > p$;
2. số $1$ nếu $q = p$ và $m = 0$;
3. số $\displaystyle\binom{p - m}{-m}\binom{-m - 1}{n - p}$ nếu $q = n$ và $m < p - n$;

và bằng $0$ trong mọi trường hợp khác.
:::

Đây là **công thức Bott**. Các trường hợp không chồng lên nhau, vì $m$ dương trong trường hợp thứ nhất, bằng $0$ trong trường hợp thứ hai và âm trong trường hợp thứ ba. Với $p = 0$ và với $p = n$, khi đó $\Omega^n \cong \mathcal{O}(-n-1)$, công thức cho ta các số của @cor:cpsp-numbers. Trong @fig:cpsp-bott có cả ba trường hợp với $n = 3$.

::: figure fig:cpsp-bott {fig=g14-cpsp-bott width=0.95}
Các vị trí có $h^q(\mathbb{P}^3, \Omega^p(m)) \neq 0$ với $-6 \leq m \leq 6$, mỗi $p$ ứng với một khung. Trong mỗi khung, hàng $q = 0$ khác không với $m > p$ và hàng $q = 3$ khác không với $m < p - 3$. Vị trí có màu thứ ba là $q = p$, $m = 0$. Các số trong hàng $q = 0$ đối với $p$ là các số trong hàng $q = 3$ đối với $3 - p$, đọc từ phía bên kia.
:::

::: proof
Ta dùng dãy @eq:cpsp-koszul sau phép xoắn:
$$ 0 \to \Omega^p(m) \to \Lambda^pV \otimes \mathcal{O}(m - p) \to \Omega^{p-1}(m) \to 0 \qquad (1 \leq p \leq n) . $$ {#eq:cpsp-koszul-twist}
Các nhóm $H^i$ của số hạng ở giữa bằng $0$ với $i \neq 0, n$.

*Một đồng nhất thức.* Với các số nguyên $m \geq 1$ và $1 \leq p \leq n$, đặt $b_p(m) = \binom{m+n-p}{m}\binom{m-1}{p}$, và cũng đặt như vậy với $p = 0$. Khi đó
$$ b_p(m) + b_{p-1}(m) = \binom{n+1}{p}\binom{m - p + n}{n} . $$ {#eq:cpsp-identity}
Nếu $m < p$ thì cả ba số hạng đều bằng $0$. Với $m \geq p$, đặt $c = \frac{(m+n-p)!\,(m-1)!}{m!\,(n-p+1)!\,p!\,(m-p)!}$. Các số hạng ở vế trái là $c\,(n-p+1)(m-p)$ và $c\,(m+n-p+1)\,p$. Tổng của chúng là $c\,m\,(n+1)$, và đó là vế phải.

*Trường hợp $q = 0$.* Theo @eq:cpsp-koszul-twist, $H^0(\Omega^p(m))$ là hạt nhân của $\delta : \Lambda^pV \otimes S_{m-p} \to \Lambda^{p-1}V \otimes S_{m-p+1}$, tức là nhóm các chu trình bậc $p$ của phức Koszul của $x_0, \dots, x_n$ trên $S$, ở bậc toàn phần $m$. Với $m \leq 0$, nhóm này bằng $0$ nếu $p \geq 1$, và là $S_m$ nếu $p = 0$. Điều này phù hợp với khẳng định. Cho $m \geq 1$. Các biến là một dãy chính quy. Vậy theo @thm:exto-koszul-regular, phức này là khớp ở bậc toàn phần $m$, vì đồng điều duy nhất của nó là $S/(x_0, \dots, x_n) = k$ ở bậc toàn phần $0$. Nếu $z_p$ là số chiều của nhóm các chu trình thì $z_p + z_{p-1} = \binom{n+1}{p}\dim S_{m-p}$ với $p \geq 1$, và $z_0 = \binom{m+n}{n} = b_0(m)$. Theo @eq:cpsp-identity và bằng quy nạp theo $p$, ta được $z_p = b_p(m)$. Số này bằng $0$ với $m \leq p$ và $p \geq 1$.

*Trường hợp $0 < q < n$.* Với $p = 0$, nhóm này bằng $0$. Cho $p \geq 1$. Nếu $q \geq 2$ thì $H^{q-1}$ và $H^q$ của số hạng ở giữa trong @eq:cpsp-koszul-twist bằng $0$. Vậy
$$ H^q(\Omega^p(m)) \cong H^{q-1}(\Omega^{p-1}(m)) . $$
Nếu $q = 1$ thì $H^1(\Omega^p(m))$ là đối hạt nhân của $\Lambda^pV \otimes S_{m-p} \to H^0(\Omega^{p-1}(m))$. Đây là đồng điều Koszul ở bậc $p - 1$ và bậc toàn phần $m$. Nhóm này là $k$ với $p = 1$, $m = 0$, và bằng $0$ trong các trường hợp khác. Bây giờ ta giảm đồng thời $p$ và $q$. Với $p < q$, ta dừng ở một nhóm $H^{q-p}(\mathcal{O}(m))$ với $0 < q - p < n$, và nhóm này bằng $0$. Với $p \geq q$, ta dừng ở $H^1(\Omega^{p-q+1}(m))$, và nhóm này là $k$ với $p = q$, $m = 0$, và bằng $0$ trong các trường hợp khác.

*Trường hợp $q = n$.* Với $n = 1$, các bó là $\mathcal{O}(m)$ và $\mathcal{O}(m - 2)$, và khẳng định là @cor:cpsp-numbers. Cho $n \geq 2$ và đặt $y_p = h^n(\Omega^p(m))$. Nhóm $H^{n-1}$ của số hạng ở giữa bằng $0$. Vậy với $1 \leq p \leq n$, @eq:cpsp-koszul-twist cho ta dãy khớp
$$ 0 \to H^{n-1}(\Omega^{p-1}(m)) \to H^n(\Omega^p(m)) \to \Lambda^pV \otimes H^n(\mathcal{O}(m - p)) \to H^n(\Omega^{p-1}(m)) \to 0 . $$
Theo trường hợp trước, nhóm thứ nhất là $k$ với $p = n$, $m = 0$, và bằng $0$ trong các trường hợp khác. Với $m \geq 0$, nhóm thứ ba bằng $0$, vì $m - p \geq -n$, và $y_0 = 0$. Vậy mọi $y_p$ bằng $0$, chỉ trừ trường hợp $m = 0$, khi đó $y_n = 1$. Với $m = -M < 0$, ta được $y_p + y_{p-1} = \binom{n+1}{p}\binom{M + p - 1}{n}$ và $y_0 = \binom{M-1}{n} = b_n(M)$. Đồng nhất thức @eq:cpsp-identity với $M$ và $n - p + 1$ nói rằng $b_{n-p}(M) + b_{n-p+1}(M)$ cũng là số đó. Vậy $y_p = b_{n-p}(M)$ bằng quy nạp theo $p$. Đây là trường hợp thứ ba, và số này bằng $0$ với $M \leq n - p$ nếu $p < n$. Với $p = n$, mọi $M \geq 1$ thỏa mãn $m < p - n$.
:::

Chứng minh không chia cho số nguyên nào trong trường $k$. Vậy các số này như nhau trong mọi đặc số. Chương trình có công thức này, và các phép thử của nó so sánh công thức với hạng của các ánh xạ Koszul trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$:

```go file=examples/G14/projective/projective.go region=bott
// Bott returns the dimension of H^q(P^n, Omega^p(m)) by Bott's formula, for n at least 1 and p, q from 0 to n.
func Bott(n, p, q, m int) int {
    switch {
    case q == 0 && m > p:
        return Binomial(m+n-p, m) * Binomial(m-1, p)
    case q == p && m == 0:
        return 1
    case q == n && m < p-n:
        return Binomial(p-m, -m) * Binomial(-m-1, n-p)
    }
    return 0
}
```

::: example ex:cpsp-bott (Một vài giá trị)

1. Ta có $h^0(\mathbb{P}^2, \Omega^1(2)) = \binom{3}{2}\binom{1}{1} = 3$. Vậy các dạng vi phân @eq:cpsp-three-forms là một cơ sở. Chúng là $\delta(dx_i \wedge dx_j)$.
2. Tương tự, $h^0(\mathbb{P}^3, \Omega^1(2)) = \binom{4}{2} = 6$, và $h^0(\mathbb{P}^3, \Omega^2(3)) = \binom{4}{3}\binom{2}{2} = 4$ với cơ sở $\delta(dx_i \wedge dx_j \wedge dx_l)$.
3. Ta có $h^2(\mathbb{P}^2, \Omega^1(-2)) = \binom{3}{2}\binom{1}{1} = 3$. Trên $\mathbb{P}^2$, bảng của $\Omega^1(m)$ đối xứng qua $m = 0$:

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $3$ | $8$ |
| $h^1$ | $0$ | $0$ | $0$ | $1$ | $0$ | $0$ | $0$ |
| $h^2$ | $8$ | $3$ | $0$ | $0$ | $0$ | $0$ | $0$ |
:::

Với $m = 0$, định lý cho ta $h^q(\Omega^p) = 1$ với $q = p$ và $h^q(\Omega^p) = 0$ với $q \neq p$. Đây là *các số Hodge* $h^{p,q}$ của $\mathbb{P}^n$. Trong Chương 10, chúng cho ta đối đồng điều de Rham của $\mathbb{P}^n$.

::: corollary cor:cpsp-tangent (Phân thớ tiếp xúc không phân rã) {lean="none: phát biểu dùng bó vi phân của một cấu xạ lược đồ, mà Mathlib không có"}
Cho $n \geq 2$. Bó $\Omega^1$ trên $\mathbb{P}^n_k$ không đẳng cấu với một tổng trực tiếp của các bó $\mathcal{O}(a_i)$. Bó tiếp xúc $\mathcal{T} = (\Omega^1)^\vee$ của $\mathbb{P}^n_k$ cũng không phải là một tổng như vậy. Với $n = 2$, ta có $\mathcal{T} \cong \Omega^1(3)$.
:::

::: proof
Với một tổng của các bó $\mathcal{O}(a_i)$, nhóm $H^1$ bằng $0$, vì $n \geq 2$. Nhưng $h^1(\Omega^1) = 1$. Nếu $\mathcal{T}$ là một tổng của các bó $\mathcal{O}(a_i)$ thì $\Omega^1$ là tổng của các bó $\mathcal{O}(-a_i)$. Với $n = 2$, tích $\Omega^1 \times \Omega^1 \to \Omega^2$, $(u, v) \mapsto u \wedge v$, là hoàn hảo trên mỗi tập mà trên đó $\Omega^1$ là tự do. Vậy $(\Omega^1)^\vee \cong \Omega^1 \otimes (\Omega^2)^\vee \cong \Omega^1(3)$.
:::

::: check chk:cpsp-bott

1. Liệt kê mọi cặp $(q, m)$ có $h^q(\mathbb{P}^3, \Omega^2(m)) \neq 0$ với $-3 \leq m \leq 4$, cùng với các số đó.
2. Lát cắt $\delta(dx_0 \wedge dx_1 \wedge dx_2)$ của $\Omega^2(3)$ trên $\mathbb{P}^3$ là lát cắt nào? Kiểm tra rằng $\delta$ của nó bằng $0$.
3. Tính $h^i(\mathbb{P}^2, \mathcal{T})$ với mọi $i$.
4. Vì sao @eq:cpsp-koszul là khớp trên $\mathbb{P}^n_A$, mặc dù phức Koszul của $x_0, \dots, x_n$ trên $S$ không khớp?
:::
