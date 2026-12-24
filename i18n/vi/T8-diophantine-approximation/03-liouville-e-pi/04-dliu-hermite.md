---
title: "Tích phân Hermite"
source: content/T8-diophantine-approximation/03-liouville-e-pi/04-dliu-hermite.md
source_hash: "5b301a17"
translator: agent
reviewed_by: ""
---

Ta muốn có các số nguyên $q, p_1, \dots, p_m$ mà với chúng mọi số $qe^k - p_k$ đều nhỏ. Phép tích phân từng phần lặp lại nhiều lần tạo ra chúng.

Với một đa thức $f$ có hệ số phức, đặt
$$ F(z) = f(z) + f'(z) + f''(z) + \dots $$ {#eq:dliu-sum-derivatives}
Tổng này hữu hạn. Định nghĩa cho $F - F' = f$.

::: lemma lem:dliu-hermite-identity (Đồng nhất thức Hermite) {lean="none: exercise exr:dliu-lean proves the real case"}
Cho $f \in \mathbb{C}[x]$ và $t \in \mathbb{C}$. Lấy tích phân dọc theo đoạn thẳng từ $0$ đến $t$. Khi đó
$$ I(t) = \int_0^te^{t-u}f(u)\,du = e^tF(0) - F(t) . $$ {#eq:dliu-hermite-identity}
Nếu $\lvert f(u)\rvert \leq M$ trên đoạn thẳng này, thì $\lvert I(t)\rvert \leq \lvert t\rvert e^{\lvert t\rvert}M$.
:::

::: proof
Đặt $G(u) = -e^{t-u}F(u)$. Khi đó $G'(u) = e^{t-u}(F(u) - F'(u)) = e^{t-u}f(u)$. Vậy $G$ là một nguyên hàm của hàm dưới dấu tích phân trên $\mathbb{C}$, và theo @thm:cint-primitive-integral, $I(t) = G(t) - G(0) = -F(t) + e^tF(0)$. Trên đoạn thẳng này, $\lvert t - u\rvert \leq \lvert t\rvert$, nên $\lvert e^{t-u}\rvert \leq e^{\lvert t\rvert}$. Ước lượng theo độ dài (@thm:cint-estimate) cho cận cần tìm.
:::

Vế trái của @eq:dliu-hermite-identity có thể nhỏ, và vế phải có dạng $qe^t - p$. Nếu $f$ có hệ số nguyên và $t$ là một số nguyên, thì $q = F(0)$ và $p = F(t)$ là các số nguyên. Làm thế nào để tích phân nhỏ? Ta có thể chia cho một ước chung của $F(0)$ và $F(t)$. Một không điểm cấp cao của $f$ tạo ra một ước như vậy.

::: lemma lem:dliu-factorials (Không điểm cho giai thừa) {lean="none: Mathlib has it inside LindemannWeierstrass.exp_polynomial_approx"}
Cho $f \in \mathbb{Z}[x]$ và $k \in \mathbb{Z}$.

1. Nếu $f(x + k) = \sum_jc_jx^j$, thì $F(k) = \sum_jj!\,c_j$.
2. Nếu $(x - k)^s$ là ước của $f$ trong $\mathbb{Z}[x]$, thì $s!$ là ước của $F(k)$.
:::

::: proof
(1) Theo công thức Taylor cho đa thức, $f^{(j)}(k) = j!\,c_j$. Cộng các số này lại. (2) Với điều kiện này, $c_j = 0$ khi $j < s$. Với $j \geq s$, số $s!$ là ước của $j!$.
:::

## Các phân số cho các lũy thừa của $e$

Cho $m \geq 1$ và $s \geq 1$. Ta chọn một đa thức có không điểm cấp $s$ tại mỗi điểm $1, \dots, m$ và có không điểm cấp $s - 1$ tại $0$:
$$ f(x) = x^{s-1}(x-1)^s(x-2)^s \cdots (x-m)^s . $$ {#eq:dliu-hermite-function}
@fig:dliu-hermite-function cho thấy một trường hợp. Hàm này phẳng ở gần các không điểm và nhỏ ở giữa chúng.

::: figure fig:dliu-hermite-function {fig=t8-dliu-hermite-function width=0.8}
Đa thức $f(x) = x^2(x-1)^3(x-2)^3$, trường hợp $m = 2$, $s = 3$. Diện tích tô màu là $I(1)$ khi hàm dưới dấu tích phân chưa được nhân với $e^{1-u}$.
:::

::: proposition prop:dliu-hermite-fractions (Các phân số Hermite) {lean="none: Mathlib has the version LindemannWeierstrass.exp_polynomial_approx"}
Cho $f$ như trong @eq:dliu-hermite-function, và đặt
$$ Q = \frac{F(0)}{(s-1)!}, \qquad P_k = \frac{F(k)}{(s-1)!} \qquad (1 \leq k \leq m) . $$

1. Các số $Q$ và $P_1, \dots, P_m$ là số nguyên, và mỗi $P_k$ chia hết cho $s$.
2. Ta có $Q \equiv \bigl((-1)^mm!\bigr)^s$ theo môđun $s$.
3. Ta có $\displaystyle\lvert Qe^k - P_k\rvert \leq ke^k\frac{m^{(m+1)s-1}}{(s-1)!}$, và với $m$ cố định, vế phải tiến đến $0$ khi $s \to \infty$.
:::

::: proof
(1) Theo @lem:dliu-factorials, $F(0)$ chia hết cho $(s-1)!$, và $F(k)$ chia hết cho $s!$ với $1 \leq k \leq m$. (2) Viết $f = \sum_jc_jx^j$. Khi đó $F(0) = \sum_{j \geq s-1}j!\,c_j$. Các số hạng với $j \geq s$ chia hết cho $s!$. Hệ số đầu tiên là giá trị của $\prod_k(x-k)^s$ tại $0$, nên $c_{s-1} = ((-1)^mm!)^s$. Chia cho $(s-1)!$.

(3) Theo @lem:dliu-hermite-identity, vế trái là $\lvert I(k)\rvert/(s-1)!$. Trên $[0, m]$, mỗi thừa số trong $(m+1)s - 1$ thừa số bậc nhất của $f$ có giá trị tuyệt đối không quá $m$. Vậy ở đó $\lvert f\rvert \leq m^{(m+1)s-1}$. Giai thừa tăng nhanh hơn mỗi lũy thừa $C^s$.
:::

Các số nguyên này có một mẫu số chung $Q$, đúng như @prop:dliu-criterion cần. Phần 2 sẽ cho số nguyên khác không.

::: example ex:dliu-first-fractions (Các phân số đầu tiên cho $e$)
Cho $m = 1$. Với $s = 2$, ta có $f(x) = x(x-1)^2 = x^3 - 2x^2 + x$ và
$$ F(x) = (x^3 - 2x^2 + x) + (3x^2 - 4x + 1) + (6x - 4) + 6 = x^3 + x^2 + 3x + 3 . $$
Vậy $Q = F(0) = 3$, $P_1 = F(1) = 8$ và $3e - 8 = 0.1548\ldots$.

Với $s = 3$, ta có $f(x) = x^2(x-1)^3 = x^5 - 3x^4 + 3x^3 - x^2$. Theo @lem:dliu-factorials, $F(0) = 120 - 72 + 18 - 2 = 64$. Với $F(1)$, ta dùng $f(x+1) = (x+1)^2x^3 = x^5 + 2x^4 + x^3$, nên $F(1) = 120 + 48 + 6 = 174$. Chia cho $2! = 2$, ta được $Q = 32$, $P_1 = 87$ và $32e - 87 = -0.0149\ldots$. Các phân số $\frac83$ và $\frac{87}{32}$ là các phân số hội tụ của $e$.
:::

::: example ex:dliu-hermite-two (Các phân số cho $e$ và $e^2$)
Cho $m = 2$ và $s = 5$. Khi đó
$$ Q = 1214222672, \qquad P_1 = 3300599425, \qquad P_2 = 8971959440 , $$
và hai dạng $Qe - P_1$ và $Qe^2 - P_2$ vào khoảng $0.00059$ và $0.0015$. Cả hai tử số đều tận cùng bằng $0$ hoặc $5$, đúng như phần 1 nói.
:::

Các số này đến từ một chương trình ngắn. Nó làm việc với các hệ số của $f(x+k)$, như trong @lem:dliu-factorials.

```go file=examples/T8/hermite/dliu_fractions.go region=values
// DerivativeSum returns F(k) = f(k) + f'(k) + ... for the coefficients c of f.
func DerivativeSum(c []*big.Int, k int64) *big.Int {
    c, x := append([]*big.Int(nil), c...), big.NewInt(k)
    sum, fact := new(big.Int), big.NewInt(1)
    for i := range c {
        for j := len(c) - 2; j >= i; j-- {
            c[j] = new(big.Int).Add(c[j], new(big.Int).Mul(x, c[j+1]))
        }
        sum.Add(sum, new(big.Int).Mul(fact, c[i])) // c[i] belongs to x^i in f(x+k)
        fact.Mul(fact, big.NewInt(int64(i+1)))
    }
    return sum
}
```

## Bốn bước

Chứng minh của Hermite có một dạng còn trở lại trong các Chương 4 đến 9. Mỗi chứng minh tính siêu việt ở đó có bốn bước, được vẽ trong @fig:dliu-four-steps.

1. Giả sử có một hệ thức. Chọn một **hàm phụ trợ**, tức là một đa thức hoặc một hàm giải tích có nhiều không điểm cấp cao.
2. Giải tích cho thấy rằng một số nào đó lập từ hàm này là nhỏ.
3. Số học hoặc đại số cho thấy rằng số này khác không.
4. Một số nguyên khác không có giá trị tuyệt đối ít nhất là $1$, và một số đại số khác không có một cận dưới tương tự. Điều này mâu thuẫn với bước 2.

::: figure fig:dliu-four-steps {fig=t8-dliu-four-steps width=0.95}
Bốn bước cho một số $N$. Các cận trong bước 2 và bước 4 mâu thuẫn với nhau.
:::

Ở đây, hàm phụ trợ là $f$ trong @eq:dliu-hermite-function, và ta viết được nó ra. Trong các Chương 5 đến 9, không ai viết được nó ra. Ở đó, nguyên lý chuồng bồ câu hoặc một định thức cho thấy rằng nó tồn tại, và bước 3 trở thành bước khó nhất.

::: check chk:dliu-hermite
1. Tính $F$ và $I(t)$ cho $f(x) = x^2$.
2. Cho $m = 1$ và $s = 1$. Các số $Q$ và $P_1$ là gì, và $Qe - P_1$ bằng bao nhiêu?
3. Phần 2 của @prop:dliu-hermite-fractions cho $Q$ theo môđun $s$. Nếu $m = 2$, thì với những $s$ nào phần này cho thấy rằng $s \nmid Q$?
:::
