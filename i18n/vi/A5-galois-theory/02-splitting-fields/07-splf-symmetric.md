---
title: Đa thức đối xứng
source: content/A5-galois-theory/02-splitting-fields/07-splf-symmetric.md
source_hash: "b630643f"
translator: agent
reviewed_by: ""
---

Cho $\alpha$ và $\beta$ là các nghiệm của $x^2 + bx + c$. S15 đã chỉ ra rằng $\alpha + \beta = -b$ và $\alpha\beta = c$ ([[vieta-formulas|hệ thức Vi-ét]], @thm:vieta-formulas). Nó cũng chỉ ra rằng mọi [[symmetric-expression|biểu thức đối xứng]] của $\alpha$ và $\beta$, chẳng hạn $\alpha^2 + \beta^2 = b^2 - 2c$, có thể tính được từ $b$ và $c$ (@prop:vieta-symmetric). Lagrange thấy rằng điều đó cũng đúng với một số nghiệm bất kỳ, và ông lấy nó làm điểm xuất phát cho nghiên cứu của mình về phương trình. Vì một K-tự đẳng cấu hoán vị các nghiệm, một biểu thức không thay đổi dưới mọi hoán vị của các nghiệm là một ứng viên tự nhiên cho một phần tử của $K$. Mục này chứng minh rằng nó đúng là như vậy.

## Đa thức đối xứng và đa thức đối xứng sơ cấp

Cho $R$ là một vành giao hoán và $R[x_1, \dots, x_n]$ là vành đa thức theo $n$ biến (A4, @sec:pring-several). Một hoán vị $\pi \in S_n$ tác động lên vành này bằng cách hoán vị các biến:
$$ (\pi p)(x_1, \dots, x_n) = p(x_{\pi(1)}, \dots, x_{\pi(n)}) . $$

::: definition def:splf-symmetric (Đa thức đối xứng)
Một đa thức $p \in R[x_1, \dots, x_n]$ là một **đa thức đối xứng** khi $\pi p = p$ với mọi $\pi \in S_n$. Các **đa thức đối xứng sơ cấp** là
$$ e_k = \sum_{i_1 < i_2 < \dots < i_k} x_{i_1}x_{i_2}\cdots x_{i_k}, \qquad k = 1, \dots, n , $$
với $e_0 = 1$ và $e_k = 0$ với $k > n$. Các **tổng lũy thừa** là $p_k = x_1^k + x_2^k + \dots + x_n^k$ với $k \geq 1$.
:::

::: lean def:splf-symmetric
:::

Với $n = 3$, với các biến $x, y, z$:
$$ e_1 = x + y + z, \qquad e_2 = xy + xz + yz, \qquad e_3 = xyz . $$
Tổng và tích của các đa thức đối xứng là đối xứng, nên các đa thức đối xứng tạo thành một vành con. Vành con này chứa mọi đa thức theo $e_1, \dots, e_n$. Các đa thức đối xứng sơ cấp là các hệ số của đa thức có các nghiệm $x_1, \dots, x_n$. Khai triển tích cho
$$ (t - x_1)(t - x_2)\cdots(t - x_n) = t^n - e_1t^{n-1} + e_2t^{n-2} - \dots + (-1)^n e_n , $$ {#eq:splf-vieta}
vì hệ số của $t^{n-k}$ gom một tích của $k$ trong các $x_i$ cho mỗi cách chọn $k$ nhân tử. Đây là hệ thức Vi-ét cho $n$ nghiệm. Với một đa thức monic $f = x^n + a_{n-1}x^{n-1} + \dots + a_0$ tách được hoàn toàn dưới dạng $\prod(x - \alpha_i)$, nó nói rằng $e_k(\alpha_1, \dots, \alpha_n) = (-1)^k a_{n-k}$.

## Định lý cơ bản

Chứng minh sắp thứ tự các đơn thức. Viết $x^a = x_1^{a_1}\cdots x_n^{a_n}$ với $a = (a_1, \dots, a_n)$. Sắp các số mũ theo thứ tự từ điển: $a > b$ khi phần tử khác không đầu tiên của $a - b$ là dương. Vậy $x^3 > x^2y^5 > x^2y > xyz$. Đây là một thứ tự toàn phần, và nó tôn trọng phép nhân: nếu $a > b$ thì $a + c > b + c$. Hạng tử cao nhất của một $p$ khác không là hạng tử $c\,x^a$ của nó với $a$ lớn nhất. Hạng tử cao nhất của một tích là tích của các hạng tử cao nhất. Điều này cần tích của các hệ số cao nhất khác không, điều đúng khi $R$ là một miền nguyên, hoặc khi một trong các hệ số đó bằng 1.

Hai sự kiện về hạng tử cao nhất dẫn dắt chứng minh.

1. Nếu $p$ đối xứng với hạng tử cao nhất $c\,x^a$, thì $a_1 \geq a_2 \geq \dots \geq a_n$. Thật vậy, nếu $a_i < a_{i+1}$, thì đổi chỗ $x_i$ và $x_{i+1}$ cho hạng tử $c\,x^{a'}$ của $p$ với $a_i$ và $a_{i+1}$ đổi chỗ. Khi đó $a' > a$, mâu thuẫn với cách chọn $a$.
2. Hạng tử cao nhất của $e_k$ là $x_1x_2\cdots x_k$. Vậy hạng tử cao nhất của $e_1^{b_1}e_2^{b_2}\cdots e_n^{b_n}$ là
$$ x_1^{b_1 + b_2 + \dots + b_n}\, x_2^{b_2 + \dots + b_n} \cdots x_n^{b_n} . $$

Cho $a_1 \geq \dots \geq a_n$, cách chọn $b_i = a_i - a_{i+1}$ (với $a_{n+1} = 0$) làm cho hạng tử cao nhất này bằng $x^a$. Vậy trừ $c\,e_1^{b_1}\cdots e_n^{b_n}$ khỏi $p$ sẽ loại bỏ hạng tử cao nhất của nó.

::: theorem thm:splf-symmetric-fundamental (Định lý cơ bản về đa thức đối xứng)
Mọi đa thức đối xứng $p \in R[x_1, \dots, x_n]$ là một đa thức theo $e_1, \dots, e_n$ với hệ số trong $R$: có $q \in R[y_1, \dots, y_n]$ với $p = q(e_1, \dots, e_n)$. Đa thức $q$ là duy nhất.
:::

::: proof
Sự tồn tại. Cho $p \neq 0$ đối xứng có bậc toàn phần $d$, với hạng tử cao nhất $c\,x^a$. Theo sự kiện 1, $a_1 \geq \dots \geq a_n$. Với $b_i = a_i - a_{i+1}$, đặt $p' = p - c\,e_1^{b_1}\cdots e_n^{b_n}$. Theo sự kiện 2, $p'$ không có hạng tử $x^a$, nên nó bằng không hoặc số mũ cao nhất của nó nhỏ hơn $a$. Nó đối xứng, và bậc toàn phần của nó nhiều nhất là $d$, vì $e_1^{b_1}\cdots e_n^{b_n}$ thuần nhất bậc $b_1 + 2b_2 + \dots + nb_n = a_1 + \dots + a_n \le d$. Có hữu hạn số mũ có bậc toàn phần nhiều nhất là $d$, nên lặp lại bước này sẽ đi tới 0 sau hữu hạn bước. Cộng các hạng tử đã trừ đi viết $p$ thành một đa thức theo các $e_k$.

Tính duy nhất. Chỉ cần chỉ ra rằng $q(e_1, \dots, e_n) \neq 0$ với $q \neq 0$. Cho $q = \sum c_b\,y^b$. Theo sự kiện 2, $b \mapsto (b_1 + \dots + b_n, b_2 + \dots + b_n, \dots, b_n)$ là số mũ cao nhất của $e^b = e_1^{b_1}\cdots e_n^{b_n}$, và ánh xạ này là đơn ánh. Vậy các tích $e^b$ với $c_b \neq 0$ có các số mũ cao nhất phân biệt. Số mũ lớn nhất trong chúng chỉ xuất hiện trong một $e^b$, với hệ số $c_b \neq 0$, và không số hạng nào khác triệt tiêu nó.
:::

::: lean thm:splf-symmetric-fundamental
:::

Chứng minh là một thuật toán. @fig:splf-symmetric-reduction chạy nó trên $x^3 + y^3 + z^3$.

::: algorithm alg:splf-symmetric-reduce (Một đa thức đối xứng theo các đa thức đối xứng sơ cấp)
1. đặt $q = 0$
2. trong khi $p \neq 0$
3. | cho $c\,x^a$ là hạng tử cao nhất của $p$, với $a_1 \geq \dots \geq a_n$
4. | đặt $b_i = a_i - a_{i+1}$ với $i = 1, \dots, n$, với $a_{n+1} = 0$
5. | cộng $c\,y_1^{b_1}\cdots y_n^{b_n}$ vào $q$, và trừ $c\,e_1^{b_1}\cdots e_n^{b_n}$ khỏi $p$
6. trả về $q$
:::

::: example ex:splf-sum-cubes (Tổng của ba lập phương)
Cho $p = x^3 + y^3 + z^3$. Hạng tử cao nhất của nó là $x^3$, với $a = (3, 0, 0)$ và $b = (3, 0, 0)$. Vì $e_1^3 = p + 3\sum x^2y + 6xyz$, trong đó $\sum x^2y$ là tổng của sáu hạng tử $x^2y, x^2z, y^2x, y^2z, z^2x, z^2y$,
$$ p - e_1^3 = -3\textstyle\sum x^2y - 6xyz . $$
Hạng tử cao nhất của nó là $-3x^2y$, với $a = (2, 1, 0)$ và $b = (1, 1, 0)$. Vì $e_1e_2 = \sum x^2y + 3xyz$,
$$ p - e_1^3 + 3e_1e_2 = 3xyz = 3e_3 . $$
Vậy $x^3 + y^3 + z^3 = e_1^3 - 3e_1e_2 + 3e_3$.
:::

::: figure fig:splf-symmetric-reduction {fig=a5-splf-symmetric-reduction width=0.95}
Thuật toán hạng tử cao nhất trên $x^3 + y^3 + z^3$. Các số mũ $(a_1, a_2, a_3)$ bậc 3 với $a_1 \geq a_2 \geq a_3$ được liệt kê theo thứ tự từ điển từ trái sang phải: $(3,0,0)$, $(2,1,0)$, $(1,1,1)$. Mỗi bước loại bỏ hạng tử cao nhất, và hạng tử cao nhất tiếp theo nhỏ hơn. Ba bước trừ đi $e_1^3$, $-3e_1e_2$ và $3e_3$.
:::

Hàm `Reduce` của gói `symmetric` chạy thuật toán với các hệ số hữu tỉ chính xác, và ghi lại mỗi bước.

```go file=examples/A5/symmetric/symmetric.go region=reduce
for !p.IsZero() {
    a, c := Lead(p) // a_1 >= a_2 >= ... >= a_n, since p is symmetric
    b := make([]int, n)
    term := Monomial(c, make([]int, n))
    for i := 0; i < n; i++ {
        b[i] = a[i]
        if i+1 < n {
            b[i] -= a[i+1]
        }
        term = Mul(term, Pow(es[i], b[i]))
    }
    out.add(b, c)
    steps = append(steps, Step{Lead: a, Coeff: new(big.Rat).Set(c), Exps: b})
    p = Add(p, big.NewRat(-1, 1), term) // the leading term cancels
}
```

Định lý có hệ quả mà Lagrange đã dùng.

::: corollary cor:splf-symmetric-roots (Hàm đối xứng của các nghiệm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f \in K[x]$ monic bậc $n$, và giả sử nó tách được hoàn toàn trên $L$ dưới dạng $\prod(x - \alpha_i)$. Nếu $p \in K[x_1, \dots, x_n]$ đối xứng, thì $p(\alpha_1, \dots, \alpha_n) \in K$.
:::

::: proof
Viết $p = q(e_1, \dots, e_n)$ với $q$ trên $K$ theo @thm:splf-symmetric-fundamental. Theo @eq:splf-vieta, mỗi $e_k(\alpha_1, \dots, \alpha_n) = (-1)^k a_{n-k}$ nằm trong $K$, nên $p(\alpha_1, \dots, \alpha_n) = q(-a_{n-1}, a_{n-2}, \dots)$ nằm trong $K$.
:::

Chẳng hạn, các nghiệm của $x^3 - 2$ có $e_1 = e_2 = 0$ và $e_3 = 2$. Vậy tổng các lập phương của chúng là $0 - 0 + 3 \cdot 2 = 6$, điều cũng suy ra từ $\alpha^3 = 2$ với mỗi nghiệm.

## Hằng đẳng thức Newton

Các tổng lũy thừa là đối xứng, nên mỗi $p_k$ là một đa thức theo các $e_i$. Newton đã tìm ra một hệ thức truy hồi cho chúng, nay được gọi là **hằng đẳng thức Newton**, tránh được thuật toán tổng quát.

::: proposition prop:splf-newton-identities (Hằng đẳng thức Newton)
Trong $R[x_1, \dots, x_n]$, với mọi $m \geq 1$,
$$ p_m - e_1p_{m-1} + e_2p_{m-2} - \dots + (-1)^{m-1}e_{m-1}p_1 + (-1)^m m\,e_m = 0 , $$
với $e_k = 0$ với $k > n$.
:::

::: proof
Cho $E(t) = \prod_{i=1}^n (1 - x_it)$. Khai triển tích như với @eq:splf-vieta cho $E(t) = \sum_{k=0}^n (-1)^k e_k t^k$. Đạo hàm của nó theo $t$ là
$$ -E'(t) = \sum_{i=1}^n x_i \prod_{j \neq i}(1 - x_jt) . $$
Cố định $m$, và tính theo modulo $t^{m+1}$. Vì $(1 - x_it)(1 + x_it + \dots + x_i^m t^m) = 1 - x_i^{m+1}t^{m+1}$,
$$ \prod_{j \neq i}(1 - x_jt) \equiv E(t)\,(1 + x_it + \dots + x_i^mt^m) \pmod{t^{m+1}} . $$
Nhân với $x_it$ và lấy tổng theo $i$. Ta được
$$ -tE'(t) \equiv E(t)\,(p_1t + p_2t^2 + \dots + p_mt^m) \pmod{t^{m+1}} . $$
Hệ số của $t^m$ ở vế trái là $-m(-1)^m e_m$. Ở vế phải nó là $\sum_{k=0}^{m-1}(-1)^k e_k p_{m-k}$. Chuyển mọi thứ về một vế cho đẳng thức cần chứng minh.
:::

::: lean prop:splf-newton-identities
:::

Các trường hợp $m = 1, 2, 3$ là
$$ p_1 = e_1, \qquad p_2 = e_1p_1 - 2e_2 = e_1^2 - 2e_2, \qquad p_3 = e_1p_2 - e_2p_1 + 3e_3 = e_1^3 - 3e_1e_2 + 3e_3 . $$
Đẳng thức cuối khớp với @ex:splf-sum-cubes. Với $m > n$ số hạng cuối bằng 0, và mỗi $p_m$ là một tổ hợp của $n$ tổng đứng trước. Đọc theo chiều ngược lại, các hằng đẳng thức cho $e_m$ từ $p_1, \dots, p_m$ khi ta chia được cho $m$ trong $R$, như trong $\mathbb{Q}$.

::: algorithm alg:splf-newton (Tổng lũy thừa từ các đa thức đối xứng sơ cấp)
1. đặt $p_0 = n$
2. với $m = 1, 2, \dots, k$
3. | đặt $p_m = \sum_{i=1}^{m-1} (-1)^{i-1}e_ip_{m-i} + (-1)^{m-1}m\,e_m$, với $e_i = 0$ với $i > n$
4. trả về $p_1, \dots, p_k$
:::

Hàm `PowerSums` nhận các số $e_1, \dots, e_n$, các hệ số của một đa thức với dấu như trong @eq:splf-vieta, và trả về các tổng lũy thừa của các nghiệm của nó mà không cần tìm các nghiệm.

```go file=examples/A5/symmetric/symmetric.go region=newton
for m := 1; m <= k; m++ {
    s := new(big.Rat)
    for i := 1; i <= m && i <= n; i++ {
        t := new(big.Rat)
        if i == m {
            t.Mul(big.NewRat(int64(m), 1), e[i])
        } else {
            t.Mul(e[i], p[m-i])
        }
        if i%2 == 0 {
            t.Neg(t)
        }
        s.Add(s, t)
    }
    p[m] = s
}
```

::: example ex:splf-newton-123 (Tổng lũy thừa của 1, 2, 3)
Các nghiệm $1, 2, 3$ của $(x - 1)(x - 2)(x - 3) = x^3 - 6x^2 + 11x - 6$ có $e_1 = 6$, $e_2 = 11$ và $e_3 = 6$. Hằng đẳng thức Newton cho
$$ p_1 = 6, \quad p_2 = 36 - 22 = 14, \quad p_3 = 84 - 66 + 18 = 36, \quad p_4 = 216 - 154 + 36 = 98 . $$
Tính trực tiếp, $1 + 4 + 9 = 14$, $1 + 8 + 27 = 36$ và $1 + 16 + 81 = 98$. Hàm `Elementaries` chạy các hằng đẳng thức theo chiều ngược lại và tìm lại $6, 11, 6$ từ $6, 14, 36$.
:::

## Kết thức

Một hàm đối xứng của các nghiệm của hai đa thức cho biết chúng có nghiệm chung hay không, và tìm ra một đa thức cho $\alpha + \beta$.

::: definition def:splf-resultant (Kết thức)
Cho $f = a\prod_{i=1}^m(x - \alpha_i)$ và $g = b\prod_{j=1}^n(x - \beta_j)$ có bậc $m, n \geq 1$, với mọi nghiệm nằm trong một trường $L \supseteq K$. **Kết thức** của $f$ và $g$ là
$$ \operatorname{Res}(f, g) = a^n\prod_{i=1}^m g(\alpha_i) = a^nb^m\prod_{i=1}^m\prod_{j=1}^n(\alpha_i - \beta_j) . $$
:::

::: lean def:splf-resultant
:::

Tích $\prod_i g(\alpha_i)$ là một đa thức đối xứng theo các $\alpha_i$ với hệ số trong $K$. Vậy $\operatorname{Res}(f, g)$ nằm trong $K$, theo @cor:splf-symmetric-roots áp dụng cho $f/a$. Nó bằng 0 đúng khi có một $\alpha_i$ bằng một $\beta_j$, tức là khi $f$ và $g$ có một nghiệm chung. Chẳng hạn $\operatorname{Res}((x - 1)(x - 2), x^2 + 1) = g(1)g(2) = 2 \cdot 5 = 10$.

Kết thức có thể tính được mà không cần các nghiệm. Ma trận Sylvester của $f = \sum_0^m a_ix^i$ và $g = \sum_0^n b_jx^j$ là một ma trận vuông cỡ $m + n$. $n$ hàng đầu của nó chứa các hệ số $a_m, \dots, a_0$ của $f$, mỗi hàng dịch sang phải một chỗ so với hàng trên. $m$ hàng cuối của nó chứa $b_n, \dots, b_0$ theo cùng cách. Với $m = n = 2$:
$$ S(f, g) = \begin{pmatrix} a_2 & a_1 & a_0 & 0 \\ 0 & a_2 & a_1 & a_0 \\ b_2 & b_1 & b_0 & 0 \\ 0 & b_2 & b_1 & b_0 \end{pmatrix} . $$
Khi đó $\operatorname{Res}(f, g) = \det S(f, g)$ (@exr:splf-sylvester). Vậy kết thức là một đa thức theo các hệ số của $f$ và $g$ với hệ số nguyên, và nó có nghĩa khi các hệ số nằm trong một vành như $K[y]$.

::: proposition prop:splf-resultant-sum (Một đa thức cho tổng của hai nghiệm) {lean="none: công thức tích cho kết thức của f(x) và g(y - x) dài và được để lại cho một lượt sau"}
Cho $f, g \in K[x]$ monic có bậc $m$ và $n$, với các nghiệm $\alpha_1, \dots, \alpha_m$ và $\beta_1, \dots, \beta_n$. Khi đó
$$ h(y) = \operatorname{Res}_x\bigl(f(x), g(y - x)\bigr) = \prod_{i=1}^m\prod_{j=1}^n(y - \alpha_i - \beta_j) . $$
Nó là một đa thức monic trong $K[y]$ có bậc $mn$, và mỗi tổng $\alpha_i + \beta_j$ là một nghiệm của nó.
:::

::: proof
Làm việc trong trường $L(y)$ các hàm hữu tỉ trên một trường $L$ trong đó $f$ và $g$ tách được hoàn toàn. Như một đa thức theo $x$, $G(x) = g(y - x)$ có bậc $n$ và có các nghiệm $y - \beta_j$. Vì $f$ là monic, định nghĩa cho
$$ \operatorname{Res}_x(f, G) = \prod_{i=1}^m G(\alpha_i) = \prod_{i=1}^m g(y - \alpha_i) = \prod_{i=1}^m\prod_{j=1}^n(y - \alpha_i - \beta_j) . $$
Vế phải là monic bậc $mn$ theo $y$. Các hệ số của nó là các đa thức trên $K$ theo các $\alpha_i$ và $\beta_j$, đối xứng theo từng tập riêng rẽ. Dùng @thm:splf-symmetric-fundamental một lần cho các $\beta_j$, với hệ số trong $K[x_1, \dots, x_m]$. Theo tính duy nhất, kết quả vẫn đối xứng theo các $x_i$, nên định lý áp dụng thêm một lần nữa, cho các $\alpha_i$. Khi đó mỗi hệ số là một đa thức trên $K$ theo các hệ số của $f$ và $g$, nên nó nằm trong $K$.
:::

::: example ex:splf-resultant-sqrt23 (Một đa thức cho √2 + √3)
Lấy $f = x^2 - 2$ và $g = x^2 - 3$. Khi đó
$$ h(y) = \prod_{\pm, \pm}(y \mp \sqrt 2 \mp \sqrt 3) = \bigl((y - \sqrt 2)^2 - 3\bigr)\bigl((y + \sqrt 2)^2 - 3\bigr) = (y^2 - 1)^2 - 8y^2 = y^4 - 10y^2 + 1 , $$
đa thức tối tiểu của $\sqrt 2 + \sqrt 3$ trong @ex:fext-minpoly-examples. Định thức Sylvester cho cùng đa thức đó mà không có căn bậc hai nào xuất hiện.
:::

Hàm `ResultantY` tính $\operatorname{Res}_x(f(x), g(x, y))$ như một đa thức theo $y$. Bậc của nó theo $y$ nhiều nhất là $D = \deg f \cdot \deg_y g$. Vậy hàm tính giá trị của định thức Sylvester tại $y = 0, 1, \dots, D$ trên $\mathbb{Q}$, rồi nội suy.

::: algorithm alg:splf-resultant (Kết thức trên Q[y] bằng cách tính giá trị)
1. đặt $D = \deg f \cdot \deg_y g$
2. với $k = 0, 1, \dots, D$
3. | lập $g(x, k) \in \mathbb{Q}[x]$, và dừng nếu bậc của nó theo $x$ giảm
4. | tính $r_k = \det S(f, g(x, k))$ bằng phép khử Gauss
5. trả về đa thức bậc nhiều nhất là $D$ đi qua các điểm $(k, r_k)$
:::

```go file=examples/A5/symmetric/symmetric.go region=resultant
for k := 0; k <= d; k++ {
    y := big.NewRat(int64(k), 1)
    gy := g.at(y)
    if gy.Degree() != n {
        return nil, fmt.Errorf("symmetric: the degree of g in x drops at y = %d", k)
    }
    xs = append(xs, y)
    vs = append(vs, Resultant(f, gy))
}
```

@exr:splf-resultant-sextic chạy nó trên $\sqrt 2 + \sqrt[3]{3}$.

::: pitfall pit:splf-resultant-not-minimal (Kết thức không nhất thiết bất khả quy)
Đa thức $h$ của @prop:splf-resultant-sum có nghiệm $\alpha + \beta$, nhưng nó có thể có các nhân tử lặp lại hoặc thừa. Với $f = g = x^2 - 2$ nó là $y^2(y^2 - 8)$, với các nghiệm $0, 0, \pm 2\sqrt 2$. Đa thức tối tiểu của $\sqrt 2 + \sqrt 2$ là nhân tử $y^2 - 8$.
:::

::: check chk:splf-symmetric
1. Viết $x^2y + xy^2$ theo $e_1$ và $e_2$ với $n = 2$.
2. Các nghiệm của $x^3 - x - 1$ có $e_1 = 0$, $e_2 = -1$, $e_3 = 1$. Tính $p_2$ và $p_3$.
3. Tính $\operatorname{Res}(x^2 - 1, x^2 - 4)$ từ định nghĩa.
4. $x^2 + y^2 + z^2 - xy$ có đối xứng không?
:::
