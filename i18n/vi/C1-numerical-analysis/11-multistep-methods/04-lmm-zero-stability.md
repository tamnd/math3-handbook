---
title: Phương trình sai phân và tính ổn định không
source: content/C1-numerical-analysis/11-multistep-methods/04-lmm-zero-stability.md
source_hash: "2a14037d"
translator: agent
reviewed_by: ""
---

Áp dụng một phương pháp cho $y' = 0$. Khi đó $f = 0$, và @eq:lmm-method trở thành $\sum_j \alpha_j y_{n + j} = 0$, một hệ thức truy hồi với hệ số hằng cho các $y_n$. Nghiệm đúng là hằng, và phương pháp phải giữ các giá trị của nó bị chặn với mọi thay đổi nhỏ của các giá trị khởi đầu. Mục này tìm mọi nghiệm của các hệ thức truy hồi như vậy.

## Phương trình sai phân tuyến tính

Một **phương trình sai phân tuyến tính** cấp $k$ với hệ số hằng là
$$ \sum_{j = 0}^{k} \alpha_j x_{n + j} = 0 \qquad (n = 0, 1, 2, \dots) , $$ {#eq:lmm-difference}
với $\alpha_k = 1$, cho một dãy số phức $x_0, x_1, \dots$. Đa thức đặc trưng của nó là $\rho(\zeta) = \sum_j \alpha_j \zeta^{j}$. Nếu $\rho(\zeta) = 0$ thì $x_n = \zeta^{n}$ là một nghiệm, vì vế trái của @eq:lmm-difference bằng $\zeta^{n} \rho(\zeta)$. Một nghiệm kép cho một nghiệm thứ hai: từ $\rho(\zeta) = \rho'(\zeta) = 0$,
$$ \sum_{j} \alpha_j (n + j) \zeta^{n + j} = \zeta^{n} \big( n \rho(\zeta) + \zeta \rho'(\zeta) \big) = 0 , $$
nên $x_n = n \zeta^{n}$ cũng là một nghiệm. Định lý nói rằng đây là tất cả các nghiệm.

::: theorem thm:lmm-difference-equation (Nghiệm của một phương trình sai phân tuyến tính) {lean="none: Mathlib có các nghiệm dạng cấp số nhân của một hệ thức truy hồi tuyến tính, nhưng không có nghiệm tổng quát khi đa thức đặc trưng có nghiệm bội"}
Cho $\alpha_0 \ne 0$, và cho $\rho$ có các nghiệm phân biệt $\zeta_1, \dots, \zeta_r$ với các bội $m_1, \dots, m_r$. Một dãy là nghiệm của @eq:lmm-difference khi và chỉ khi
$$ x_n = \sum_{i = 1}^{r} p_i(n) \, \zeta_i^{n} \qquad (n \ge 0) $$ {#eq:lmm-general-solution}
với các đa thức $p_i$ có bậc nhỏ hơn $m_i$. $k$ dãy $n^{l} \zeta_i^{n}$ với $0 \le l < m_i$ là một cơ sở của không gian nghiệm.
:::

::: proof
Một nghiệm được xác định bởi $x_0, \dots, x_{k - 1}$, vì @eq:lmm-difference cho $x_{n + k}$ từ $k$ giá trị đứng trước nó, và mọi giá trị khởi đầu đều được phép. Vậy các nghiệm tạo thành một không gian vectơ $V$ có số chiều $k$. Đặt $X_n = (x_n, \dots, x_{n + k - 1})^{T}$. Khi đó $X_{n + 1} = A X_n$ với
$$ A = \begin{bmatrix} 0 & 1 & & \\ & \ddots & \ddots & \\ & & 0 & 1 \\ -\alpha_0 & -\alpha_1 & \cdots & -\alpha_{k - 1} \end{bmatrix} , $$ {#eq:lmm-companion}
là chuyển vị của [[companion-matrix|ma trận đồng hành]] $C(\rho)$ của @def:rcf-companion. Vậy đa thức đặc trưng của $A$ là $\rho$ (A2, Chương 7), và mỗi $\zeta_i$ là một [[eigenvalue|trị riêng]] có bội đại số $m_i$. Không gian riêng của nó có số chiều 1: nếu $A v = \zeta v$, $k - 1$ hàng đầu cho $v_{j + 1} = \zeta v_j$, nên $v$ là một bội của $(1, \zeta, \dots, \zeta^{k - 1})$. Theo @thm:jor-existence, $A = S J S^{-1}$, trong đó $J$ có đúng một [[jordan-block|khối Jordan]] $J_{m_i}(\zeta_i)$ cho mỗi nghiệm, có cỡ $m_i$.

Bây giờ $x_n$ là phần tử đầu tiên của $X_n = A^{n} X_0 = S J^{n} S^{-1} X_0$, nên nó là một tổ hợp của các phần tử của $J^{n}$. Phần tử $(a, a + l)$ của $J_m(\zeta)^{n}$ là $\binom{n}{l} \zeta^{n - l}$, theo định lý nhị thức cho $(\zeta I + N)^{n}$ với $N^{l}$ là ma trận có các số 1 trên đường chéo thứ $l$ phía trên đường chéo chính. Vì $\rho(0) = \alpha_0 \ne 0$ nên mỗi $\zeta_i \ne 0$, và $\binom{n}{l} \zeta^{n - l} = \zeta^{-l} \binom{n}{l} \zeta^{n}$, trong đó $\binom{n}{l} = n (n - 1) \cdots (n - l + 1)/l!$ là một đa thức bậc $l$ theo $n$, bằng không khi $n < l$. Ở đây $l < m_i$. Vậy mọi nghiệm nằm trong bao tuyến tính $W$ của $k$ dãy $n^{l} \zeta_i^{n}$. Khi đó $V \subseteq W$, $\dim W \le k = \dim V$, nên $V = W$, và $k$ dãy này độc lập tuyến tính.
:::

Nếu $\alpha_0 = 0$, nghiệm 0 thêm vào các nghiệm bằng không kể từ một $n$ nào đó; với các phương pháp Adams, $\rho(\zeta) = \zeta^{k - 1} (\zeta - 1)$, và chỉ $y_{n + k - 1}$ và $y_{n + k}$ xuất hiện ở vế trái. Định lý cho thấy mỗi nghiệm tác động ra sao. Một nghiệm với $\lvert \zeta \rvert < 1$ cho các nghiệm tắt dần, ngay cả khi có một thừa số đa thức. Một nghiệm đơn trên đường tròn đơn vị cho một nghiệm bị chặn. Một nghiệm bội trên đường tròn cho một sự tăng kiểu đa thức, và một nghiệm bên ngoài cho một sự tăng kiểu mũ. @fig:lmm-difference cho thấy ba trường hợp.

::: figure fig:lmm-difference {fig=c1-lmm-difference width=0.95}
Các nghiệm $x_0, \dots, x_{30}$ của ba phương trình sai phân cấp 2: (a) $x_{n + 2} - 1.8 \cos(0.5) x_{n + 1} + 0.81 x_n = 0$, các nghiệm $0.9 e^{\pm 0.5 i}$, một dao động tắt dần; (b) $x_{n + 2} - 2 x_{n + 1} + x_n = 0$, nghiệm kép 1, đường thẳng $x_n = 1 + 0.1 n$; (c) $x_{n + 2} - 1.6 x_{n + 1} + 0.55 x_n = 0$, các nghiệm $1.1$ và $0.5$, tăng như $1.1^{n}$.
:::

## Điều kiện nghiệm

::: definition def:lmm-root-condition (Điều kiện nghiệm)
Một đa thức $\rho$ thỏa mãn **điều kiện nghiệm** nếu mọi nghiệm của nó nằm trong đĩa đơn vị đóng $\lvert \zeta \rvert \le 1$, và các nghiệm trên đường tròn $\lvert \zeta \rvert = 1$ là nghiệm đơn.
:::

::: lean def:lmm-root-condition
:::

::: definition def:lmm-zero-stable (Phương pháp có tính ổn định không)
Một phương pháp đa bước tuyến tính có **tính ổn định không** nếu đa thức đặc trưng thứ nhất của nó thỏa mãn điều kiện nghiệm.
:::

::: lean def:lmm-zero-stable
:::

Theo @thm:lmm-difference-equation, tính ổn định không có nghĩa là mọi nghiệm của $\sum_j \alpha_j y_{n + j} = 0$ đều bị chặn. Tên gọi chỉ $h = 0$: khi $h \to 0$, vế phải của @eq:lmm-method biến mất, và phương pháp tiến về hệ thức truy hồi này. Các phương pháp Adams có tính ổn định không, vì các nghiệm của $\zeta^{k - 1} (\zeta - 1)$ là 0 và 1. BDF2 có các nghiệm 1 và $\frac{1}{3}$, và phương pháp Milne-Simpson có các nghiệm đơn 1 và $-1$, nên cả hai đều có tính ổn định không. Một phương pháp nhất quán luôn có nghiệm 1, và tính ổn định không làm cho nghiệm này là nghiệm đơn, nên $\rho'(1) \ne 0$. Chương trình tìm các nghiệm bằng phương pháp số và kiểm tra điều kiện với một dung sai. Với các phương pháp trong chương này, các nghiệm ở đủ xa đường tròn, hoặc nằm đúng trên nó, nên cách làm này an toàn.

```go file=examples/C1/multistep/multistep.go region=root-condition
z := Roots(m)
for i, zi := range z {
    r := cmplx.Abs(zi)
    if r > 1+1e-6 {
        return false // a root outside the unit circle
    }
    if r < 1-1e-6 {
        continue
    }
    for j, zj := range z {
        if j != i && cmplx.Abs(zi-zj) < 1e-6 {
            return false // a multiple root on the circle
        }
    }
}
return true
```

::: proposition prop:lmm-unstable-example (Một phương pháp bậc 3 không ổn định)
Phương pháp $y_{n + 2} + 4 y_{n + 1} - 5 y_n = h (4 f_{n + 1} + 2 f_n)$ có bậc 3 và hằng số sai số $\frac{1}{36}$, và nó không có tính ổn định không. Trên $y' = 0$ với $y_0 = 0$ và $y_1 = \varepsilon$, nó cho
$$ y_n = \frac{\varepsilon}{6} \big( 1 - (-5)^{n} \big) . $$
:::

::: proof
Bậc và hằng số $C_4 = \frac{1}{6}$ đã được tính trong @sec:lmm-general, và $\sigma(1) = 6$. Các nghiệm của $\rho(\zeta) = (\zeta - 1)(\zeta + 5)$ là 1 và $-5$. Theo @thm:lmm-difference-equation, $y_n = c_1 + c_2 (-5)^{n}$, và $c_1 + c_2 = 0$, $c_1 - 5 c_2 = \varepsilon$ cho $c_2 = -\varepsilon/6$ và $c_1 = \varepsilon/6$.
:::

::: lean prop:lmm-unstable-example
:::

Một sai số $10^{-16}$ trong $y_1$ tăng lên $5^{40}/6 \approx 1.5 \cdot 10^{27}$ lần sau 40 bước. Trên $y' = y$ cũng xảy ra như vậy: mỗi sai số địa phương cỡ $h^{4}$ khởi đầu một nghiệm tăng gần 5 lần ở mỗi bước. Bước nhỏ hơn có nghĩa là nhiều bước hơn để đến $t = 1$ và do đó tăng nhiều hơn, và đó là @fig:lmm-opening. Bậc và độ chính xác của một bước không giúp gì khi hệ thức truy hồi khuếch đại sai số.

## Lũy thừa bị chặn của ma trận đồng hành

Chứng minh sự hội tụ cần tính ổn định không ở một dạng dùng được cho các hệ và cho các hệ thức truy hồi bị nhiễu. Đó là một khẳng định về ma trận @eq:lmm-companion.

::: lemma lem:lmm-companion-norm (Ma trận đồng hành và điều kiện nghiệm) {lean="none: chứng minh cần dạng Jordan của ma trận đồng hành, và nó dài"}
Cho $A$ là ma trận @eq:lmm-companion của $\rho$. Các khẳng định sau là tương đương:

1. $\rho$ thỏa mãn điều kiện nghiệm;
2. các lũy thừa $A^{n}$, $n \ge 0$, bị chặn;
3. có một ma trận phức khả nghịch $S$ với $\lVert S^{-1} A S \rVert_\infty \le 1$.

Trong trường hợp 3, chuẩn $\lVert x \rVert_* = \lVert S^{-1} x \rVert_\infty$ trên $\mathbb{C}^{k}$ có $\lVert A x \rVert_* \le \lVert x \rVert_*$.
:::

::: proof
Từ 1 suy ra 3. Cho $A = S_0 J S_0^{-1}$ là dạng Jordan trong chứng minh của @thm:lmm-difference-equation, với một khối cho mỗi nghiệm. Một khối cỡ 1 là số $\zeta$, với $\lvert \zeta \rvert \le 1$. Một khối cỡ $m \ge 2$ thuộc về một nghiệm bội, nên theo điều kiện nghiệm, $\lvert \zeta \rvert < 1$. Đặt $\varepsilon = 1 - \lvert \zeta \rvert > 0$ và $D = \operatorname{diag}(1, \varepsilon, \dots, \varepsilon^{m - 1})$. Khi đó $D^{-1} J_m(\zeta) D$ có $\zeta$ trên đường chéo và $\varepsilon$ ngay phía trên nó, nên mỗi hàng có tổng các độ lớn không quá $\lvert \zeta \rvert + \varepsilon = 1$. Gọi $D$ là ma trận chéo khối gồm các phép đổi tỉ lệ này, với 1 cho các khối cỡ 1, và $S = S_0 D$. Khi đó $S^{-1} A S = D^{-1} J D$ có tổng các độ lớn theo hàng không quá 1, và đây là [[operator-norm|chuẩn toán tử]] $\lVert \cdot \rVert_\infty$.

Từ 3 suy ra 2. Trong chuẩn $\lVert \cdot \rVert_*$, $\lVert A^{n} x \rVert_* \le \lVert x \rVert_*$ với mọi $n$, và mọi chuẩn trên $\mathbb{C}^{k}$ đều tương đương.

Từ 2 suy ra 1. Nếu $A v = \zeta v$ với $v \ne 0$ và $\lvert \zeta \rvert > 1$ thì $A^{n} v = \zeta^{n} v$ không bị chặn. Nếu $\lvert \zeta \rvert = 1$ là một nghiệm bội, dạng Jordan có một khối $J_m(\zeta)$ với $m \ge 2$, và phần tử $n \zeta^{n - 1}$ của lũy thừa bậc $n$ của nó không bị chặn. Khi đó $J^{n} = S_0^{-1} A^{n} S_0$ và do đó $A^{n}$ không bị chặn.
:::

@fig:lmm-companion-powers cho thấy $\lVert A^{n} \rVert_\infty$ với bốn phương pháp. Cận trong trường hợp 2 có thể lớn ngay cả với một phương pháp có tính ổn định không. Với BDF6, các lũy thừa vẫn bị chặn, nhưng chuẩn của chúng đạt 17.4, nên một sai số trong các giá trị khởi đầu có thể bị khuếch đại theo thừa số này.

::: figure fig:lmm-companion-powers {fig=c1-lmm-companion-powers width=0.8}
Chuẩn $\lVert A^{n} \rVert_\infty$ với $n = 0, \dots, 40$, trên thang lôgarit, cho các ma trận đồng hành của bốn phương pháp. Milne-Simpson có các nghiệm $\pm 1$ và chuẩn 1 với mọi $n$. BDF6 vẫn bị chặn, đến 17.4. Với $\rho(\zeta) = (\zeta - 1)^{2}$, một nghiệm kép trên đường tròn, chuẩn là $2n + 1$. Đường cuối cùng là phương pháp của @prop:lmm-unstable-example với nghiệm $-5$; chuẩn của nó tăng như $5^{n}$, đến khoảng $10^{28}$ tại $n = 40$.
:::

::: check chk:lmm-zero-stability
1. Giải $x_{n + 2} - x_{n + 1} - x_n = 0$ với $x_0 = 0$, $x_1 = 1$.
2. Hãy xét xem phương pháp với $\rho(\zeta) = \zeta^{3} - \zeta$ có tính ổn định không. Còn với $\rho(\zeta) = \zeta^{3} - \zeta^{2} - \zeta + 1$ thì sao?
3. Viết ma trận @eq:lmm-companion cho BDF2 và cho biết các trị riêng của nó.
:::
