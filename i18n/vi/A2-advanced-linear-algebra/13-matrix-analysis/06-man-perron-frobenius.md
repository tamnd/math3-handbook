---
title: Ma trận không âm
source: content/A2-advanced-linear-algebra/13-matrix-analysis/06-man-perron-frobenius.md
source_hash: "d0f4bda1"
translator: agent
reviewed_by: ""
---

A1 đã dùng định lý Perron cho các ma trận ngẫu nhiên có phần tử dương, @thm:perron-positive, và để phần chứng minh lại cho tập này. Ở đây ta chứng minh một dạng mạnh hơn, của Perron [@perron1907] và Frobenius [@frobenius1912], cho các ma trận không âm mà các phần tử có thể bằng không.

Ta viết $A \ge 0$ khi mọi phần tử của $A$ ít nhất bằng $0$, và $A > 0$ khi mọi phần tử đều dương. Các dấu này cũng dùng cho vectơ, và $|x|$ là vectơ gồm các độ lớn $|x_i|$. Nếu $A \ge 0$ và $x \ge y$, thì $Ax \ge Ay$. Mẫu hình các số không của $A$ là một đồ thị có hướng trên các đỉnh $1, \dots, n$, với một cạnh $j \to i$ khi $a_{ij} > 0$. Khi đó phần tử $(i, j)$ của $A^k$ dương đúng khi đồ thị có một đường đi độ dài $k$ từ $j$ tới $i$.

::: definition def:man-irreducible (Ma trận bất khả quy)
Ta gọi một ma trận vuông $A \ge 0$ là một **ma trận bất khả quy** nếu với mọi $i$ và $j$, kể cả với $i = j$, đồ thị của nó có một đường đi độ dài ít nhất 1 từ $j$ tới $i$.
:::

::: lean def:man-irreducible
:::

::: definition def:man-primitive (Ma trận nguyên thủy)
Ta gọi một ma trận vuông $A \ge 0$ là một **ma trận nguyên thủy** nếu $A^m > 0$ với một $m \ge 1$ nào đó.
:::

::: lean def:man-primitive
:::

Một ma trận nguyên thủy là bất khả quy, vì $A^m > 0$ cho một đường đi độ dài $m$ giữa hai đỉnh bất kỳ. Điều ngược lại không đúng. Phép dịch vòng $C = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ là bất khả quy, nhưng các lũy thừa của nó là $C$ và $I$, và chúng luôn có số không. Các trị riêng $1$ và $-1$ của nó có cùng độ lớn. Với một ma trận ngẫu nhiên, nguyên thủy có nghĩa là chính quy theo nghĩa của @def:regular-chain.

::: lemma lem:man-irreducible-positive (Một lũy thừa dương) {lean="none: chứng minh cần các đường đi trong đồ thị của một ma trận bất khả quy và một phép đếm độ dài của chúng, và nó dài"}
Nếu một ma trận $n \times n$ $A \ge 0$ là bất khả quy, thì $(I + A)^{n - 1} > 0$.
:::

::: proof
$(I + A)^{n - 1}$ là tổng các số hạng $\binom{n-1}{k} A^k$ với $0 \le k \le n - 1$. Với $i \ne j$, một đường đi ngắn nhất từ $j$ tới $i$ không qua đỉnh nào hai lần, nên độ dài $k$ của nó không quá $n - 1$, và $(A^k)_{ij} > 0$. Với $i = j$, số hạng $k = 0$ cho $1$.
:::

Với $x \ge 0$ và $x \ne 0$, cho $r(x)$ là số nhỏ nhất trong các thương $(Ax)_i / x_i$ trên các $i$ có $x_i > 0$. Khi đó $r(x)$ là số $t$ lớn nhất với $Ax \ge t x$, và $r(cx) = r(x)$ với $c > 0$. L. Collatz [@collatz1942] và H. Wielandt [@wielandt1950] đã dùng hàm này để tìm trị riêng Perron dưới dạng một giá trị lớn nhất.

::: theorem thm:man-perron-frobenius (Perron và Frobenius)
Cho $A \ge 0$ là một ma trận bất khả quy $n \times n$ và $r = \rho(A)$.

1. $r > 0$, và $r$ là một trị riêng của $A$ với một vectơ riêng $x > 0$.
2. Trị riêng $r$ có bội đại số 1.
3. Mọi vectơ riêng $y \ge 0$ của $A$ là một bội của $x$.
4. Nếu $A$ nguyên thủy, mọi trị riêng $\lambda \ne r$ thỏa $|\lambda| < r$.
:::

::: proof
Đặt $B = (I + A)^{n - 1}$. Khi đó $B > 0$ theo @lem:man-irreducible-positive, và $B$ giao hoán với $A$. Ta đi qua năm bước.

*Bước 1: một giá trị lớn nhất.* Cho $\Delta$ là tập các $x \ge 0$ có tổng các phần tử bằng $1$. Nếu $Ax \ge tx$, thì $A Bx = B Ax \ge t Bx$, nên $r(Bx) \ge r(x)$. Tập $B(\Delta)$ compact và chỉ chứa các vectơ dương, và $r$ liên tục trên nó. Vậy $r$ có một giá trị lớn nhất $s$ trên $B(\Delta)$ tại một $z > 0$ nào đó, và $r(x) \le r(Bx) \le s$ với mọi $x \in \Delta$.

*Bước 2: một vectơ riêng.* Ta có $Az - sz \ge 0$. Nếu $Az - sz \ne 0$, thì $B(Az - sz) > 0$, nên $A(Bz) > s Bz$ và $r(Bz) > s$, điều này sai. Vậy $Az = sz$. Ngoài ra $s > 0$, vì $Az = 0$ với $z > 0$ sẽ cho $A = 0$. Lập luận này còn cho thấy nhiều hơn: nếu $w \ge 0$, $w \ne 0$ và $Aw \ge sw$, thì $Aw = sw$.

*Bước 3: $s = r$.* Cho $Aw = \lambda w$ với $w \ne 0$. Bất đẳng thức tam giác cho $|\lambda| \, |w| = |Aw| \le A|w|$, nên $|\lambda| \le r(|w|) \le s$. Vậy $s = \rho(A) = r$, và phần 1 đúng với $x = z$.

*Bước 4: một vectơ riêng duy nhất.* Cho $Aw = rw$ với $w$ thực và không phải là một bội của $x$. Đổi dấu $w$ nếu cần, để $w$ có một phần tử dương, và lấy $t$ lớn nhất với $x - tw \ge 0$. Khi đó $v = x - tw$ là một vectơ riêng ứng với $r$ có một phần tử bằng không, nhưng $v = Bv / (1 + r)^{n - 1} > 0$, điều này sai. Với một $w$ phức, áp dụng điều này cho phần thực và phần ảo. Vậy không gian riêng của $r$ là đường thẳng của $x$. Bây giờ $A^{\mathsf T}$ cũng bất khả quy, nên nó có một vectơ riêng $u > 0$ với $u^{\mathsf T} A = r u^{\mathsf T}$. Nếu $r$ có bội đại số ít nhất 2, dạng Jordan sẽ cho một $v$ với $(A - rI) v = x$, và khi đó $u^{\mathsf T} x = u^{\mathsf T} (A - rI) v = 0$. Nhưng $u^{\mathsf T} x > 0$. Điều này chứng minh phần 2. Với phần 3, cho $Ay = \mu y$ với $y \ge 0$, $y \ne 0$. Khi đó $r u^{\mathsf T} y = u^{\mathsf T} A y = \mu u^{\mathsf T} y$, và $u^{\mathsf T} y > 0$, nên $\mu = r$.

*Bước 5: trường hợp nguyên thủy.* Cho $A^m > 0$, $Aw = \lambda w$, $w \ne 0$ và $|\lambda| = r$. Bước 3 cho $A|w| \ge r|w|$, nên $A|w| = r|w|$ theo bước 2, và $|w| = c x > 0$. Khi đó $|A^m w| = r^m |w| = A^m |w|$. Ở hàng $i$, điều này nói rằng $|\sum_j (A^m)_{ij} w_j| = \sum_j (A^m)_{ij} |w_j|$, với mọi $(A^m)_{ij} > 0$. Đẳng thức trong bất đẳng thức tam giác buộc mọi $w_j$ có cùng argumen, nên $w = e^{i\theta} |w|$. Khi đó $\lambda w = e^{i\theta} A|w| = r w$, và $\lambda = r$.
:::

::: lean thm:man-perron-frobenius
:::

Ta gọi $r = \rho(A)$ là **nghiệm Perron** của $A$. Vectơ riêng dương $x$ có tổng các phần tử bằng $1$ là vectơ Perron. Bước 1 đã tìm ra $r$ như giá trị lớn nhất của $r(x)$, và vectơ trái $u$ của bước 4 cho một cận trên tương ứng.

::: corollary cor:man-collatz-wielandt (Collatz và Wielandt)
Cho $A \ge 0$ bất khả quy với nghiệm Perron $r$. Với mọi $x > 0$,
$$ \min_i \frac{(Ax)_i}{x_i} \le r \le \max_i \frac{(Ax)_i}{x_i} . $$
Nói riêng, $r$ nằm giữa tổng hàng nhỏ nhất và tổng hàng lớn nhất của $A$.
:::

::: proof
Cho $m$ và $M$ là hai cận, nên $mx \le Ax \le Mx$. Nhân với $u^{\mathsf T}$ với $u > 0$ như trong bước 4: $m \, u^{\mathsf T} x \le r \, u^{\mathsf T} x \le M \, u^{\mathsf T} x$. Chia cho $u^{\mathsf T} x > 0$. Với các tổng hàng, lấy $x = (1, \dots, 1)$.
:::

::: lean cor:man-collatz-wielandt
:::

@fig:man-perron-cone cho thấy hình học của điều này. Một ma trận dương biến nón $Q$ gồm các vectơ $x \ge 0$ vào chính nó, và các lũy thừa của nó kéo nón lại sát vào đường thẳng của vectơ Perron. Trên đường đi, hai cận của @cor:man-collatz-wielandt khép dần về $r$.

::: figure fig:man-perron-cone {fig=a2-man-perron-cone width=0.95}
(a) Với $A = \begin{bmatrix} 1 & 1 \\ 1/4 & 1 \end{bmatrix}$, có các trị riêng $3/2$ và $1/2$, các nón $A(Q) \supset A^2(Q) \supset A^3(Q)$ khép dần về đường thẳng của vectơ Perron $(2, 1)$. (b) Với một ma trận không âm $4 \times 4$ $M$ có $r \approx 3.548$, các cận của @cor:man-collatz-wielandt với $x = M^k (1, 1, 1, 1)$, $k = 0, \dots, 12$. Chúng bắt đầu tại các tổng hàng $3$ và $4$.
:::

Các cận cho một phép tính kèm theo thanh sai số của chính nó. `examples/A2/perron` chạy phương pháp lũy thừa của A1 trên $A + I$ và dừng khi hai cận khớp nhau trong một dung sai tương đối:

```go file=examples/A2/perron/perron.go region=power
x := make([]float64, n)
for i := range x {
    x[i] = 1 / float64(n)
}
y := make([]float64, n)
for step := 1; step <= maxSteps; step++ {
    sum := 0.0
    for i, row := range a {
        s := x[i] // the shift: (A + I)x
        for j, v := range row {
            s += v * x[j]
        }
        y[i] = s
        sum += s
    }
    for i := range x {
        x[i] = y[i] / sum
    }
    lo, hi := Bounds(a, x)
    if hi-lo <= tol*hi {
        return Result{Lower: lo, Upper: hi, X: x, Steps: step}, nil
    }
}
```

Phép dịch đi $I$ là quan trọng. Các trị riêng của $A + I$ là các $\lambda + 1$, và $|\lambda + 1| \le |\lambda| + 1 \le r + 1$, với dấu bằng chỉ khi $\lambda = r$. Vậy $r + 1$ lớn hơn về độ lớn so với mọi trị riêng khác của $A + I$, kể cả khi $A$ không nguyên thủy, như với phép dịch vòng.

Bây giờ chứng minh của @thm:perron-positive trở nên ngắn. Cho $P > 0$ là ma trận ngẫu nhiên. Khi đó $P$ nguyên thủy, và vectơ $(1, \dots, 1)$ là một vectơ riêng dương của $P^{\mathsf T}$ ứng với trị riêng $1$. Theo phần 3 cho $P^{\mathsf T}$, $\rho(P) = 1$. Khi đó các phần 1, 2 và 4 cho một trạng thái dừng dương $q$, bội 1 và cận $|\lambda| < 1$. Sự hội tụ $P^k x \to q$ là chủ đề của mục tiếp theo.

::: check chk:man-perron-frobenius
1. Trong các ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$, ma trận nào bất khả quy, và ma trận nào nguyên thủy?
2. Hãy chặn nghiệm Perron của $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 1 & 1 & 1 \end{bmatrix}$.
3. Tìm nghiệm Perron và vectơ Perron của $\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}$.
:::
