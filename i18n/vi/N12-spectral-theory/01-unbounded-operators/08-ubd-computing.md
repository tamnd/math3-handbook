---
title: "Tính toán với các bản cắt cụt"
source: content/N12-spectral-theory/01-unbounded-operators/08-ubd-computing.md
source_hash: "27e4eed4"
translator: agent
reviewed_by: ""
---

Máy tính nhìn một toán tử qua một ma trận. Với đạo hàm trên $[0, 1]$, ma trận tự nhiên là một tỉ sai phân trên một lưới, và các trị riêng của nó dễ tìm. Mục này cho thấy chúng nói gì về các phổ của @prop:ubd-spectrum-examples, và chúng đánh lừa ta ở đâu.

## Các ma trận sai phân

Cho $N \ge 1$, đặt $x_j = j / N$, và cho một vectơ $u = (u_1, \dots, u_N)$ chứa các giá trị tại $x_1, \dots, x_N$. Với $\alpha \in \mathbb{C}$, cho $D_\alpha$ là ma trận $N \times N$ với
$$ (D_\alpha u)_j = N (u_j - u_{j-1}) , \qquad j = 1, \dots, N , \qquad u_0 = \alpha u_N . $$ {#eq:ubd-difference}
Đây là đạo hàm với điều kiện $u(0) = \alpha u(1)$. Với $\alpha = 0$ nó là toán tử $A_0$, và với $\alpha = 1$ nó là $A_{per}$. Ma trận $D_0$ có $N$ trên đường chéo và $-N$ ngay dưới đường chéo, và $D_\alpha$ có thêm phần tử $-N \alpha$ ở góc $(1, N)$.

::: proposition prop:ubd-difference-eigenvalues (Trị riêng của các ma trận sai phân)
1. $D_0$ có trị riêng duy nhất $N$, với vectơ riêng duy nhất $e_N$, sai khác một bội. $D_0 - N$ lũy linh: $(D_0 - N)^N = 0 \ne (D_0 - N)^{N-1}$.
2. Với $\alpha \ne 0$, cho $r$ là một căn bậc $N$ của $\alpha$ và $\omega = e^{2 \pi i / N}$. Các trị riêng của $D_\alpha$ là
$$ \lambda_k = N (1 - r \omega^k) , \qquad k = 0, \dots, N - 1 , $$ {#eq:ubd-difference-eigenvalues}
với các vectơ riêng $v_j = (r \omega^k)^{-j}$.
:::

::: proof
1. $D_0 - N = -N S$, trong đó $S$ là phép dịch $S e_j = e_{j+1}$, $S e_N = 0$. Vậy $(D_0 - N)^m = (-N)^m S^m$, bằng $0$ khi $m = N$ và khác $0$ khi $m = N - 1$. Hạt nhân của $S$ sinh bởi $e_N$.
2. Đặt $q = r \omega^k$, nên $q^N = \alpha$, và $v_j = q^{-j}$ với $j = 0, \dots, N$. Khi đó $v_0 = 1 = \alpha q^{-N} = \alpha v_N$, nên $v$ thỏa điều kiện biên, và $N (v_j - v_{j-1}) = N (1 - q) v_j$. Có $N$ số $q$ khác nhau, nên đây là $N$ trị riêng của ma trận $N \times N$.
:::

Hai phần trông giống nhau khi $\alpha$ nhỏ, nhưng chúng không giống nhau. Với $D_1$, @eq:ubd-difference-eigenvalues cho $\lambda_k = N (1 - e^{2 \pi i k / N})$, các điểm của đường tròn tâm $N$ bán kính $N$, và một khai triển Taylor cho
$$ \lambda_k = -2 \pi i k + \frac{2 \pi^2 k^2}{N} + O\Big( \frac{k^3}{N^2} \Big) . $$ {#eq:ubd-periodic-error}
Vậy với $k$ cố định, các trị riêng tiến gần tới $-2 \pi i k$, và khi lấy $N - k$ thay cho $k$ cũng tiến gần tới $2 \pi i k$: đó là phổ $2 \pi i \mathbb{Z}$ của $A_{per}$. Với $D_0$, trị riêng duy nhất là $N$, và nó chạy ra vô cùng, phù hợp với phổ rỗng của $A_0$.

::: algorithm alg:ubd-difference-spectrum (Trị riêng của ma trận sai phân)
1. đầu vào: cỡ $N$ và số $\alpha$
2. đặt $r = \alpha^{1/N}$, căn chính, với $r = 0$ khi $\alpha = 0$
3. với $k = 0, \dots, N - 1$: đặt $\omega_k = e^{2 \pi i k / N}$ và $\lambda_k = N (1 - r \omega_k)$
4. trả về $\lambda_0, \dots, \lambda_{N-1}$
:::

```go file=examples/N12/unbounded/unbounded.go region=spectrum
r := cmplx.Pow(alpha, complex(1/float64(n), 0))
for k := 0; k < n; k++ {
    w := cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n))
    eig[k] = complex(float64(n), 0) * (1 - r*w)
}
```

Các kiểm thử so sánh các công thức này với các ma trận, và kiểm tra @eq:ubd-periodic-error tới $1\%$ với $N = 64, 512$ và $k \le 3$. @fig:ubd-truncation cho thấy cả hai phổ với $N = 8, 16, 32$.

::: figure fig:ubd-truncation {fig=n12-ubd-truncation width=0.9}
Các trị riêng của $D_1$ (chấm) và của $D_0$ (ô vuông) với $N = 8, 16, 32$. Các trị riêng của $D_1$ nằm trên đường tròn tâm $N$ bán kính $N$, và ở gần $0$ chúng tiến gần tới các điểm $2 \pi i k$ (dấu chéo). Trị riêng $N$ của $D_0$ nằm ở tâm, cũng là một điểm của đường tròn ứng với $N / 2$.
:::

## Giải thức của ma trận

Trị riêng $N$ của $D_0$ không nói gì về $A_0$. Giải thức thì có. Nghịch đảo của $D_0$ là $\frac1N$ nhân với ma trận tam giác dưới gồm các số $1$, một tổng Riemann của toán tử Volterra, nên $(z - D_0)^{-1}$ sẽ xấp xỉ giải thức @eq:ubd-volterra-resolvent của $A_0$ khi $z$ ở xa $N$. Chuẩn của nó là giá trị kỳ dị lớn nhất, tức căn bậc hai của trị riêng lớn nhất của $R^* R$, mà phương pháp lũy thừa tìm ra. Mỗi bước giải hai hệ tam giác, một hệ thế xuôi cho $R = (z - D_0)^{-1}$ và một hệ thế ngược cho $R^*$, và tốn $O(N)$.

::: algorithm alg:ubd-resolvent-norm (Chuẩn của giải thức rời rạc)
1. đầu vào: cỡ $N$, một điểm $z \ne N$ và số bước $m$
2. đặt $x = (1, \dots, 1)/\sqrt N$
3. lặp lại $m$ lần: giải $(z - D_0) y = x$ bằng thế xuôi; giải $(z - D_0)^* w = y$ bằng thế ngược; đặt $s = \lVert y \rVert$ và $x = w / \lVert w \rVert$
4. trả về $s$, ước lượng của $\lVert (z - D_0)^{-1} \rVert$
:::

```go file=examples/N12/unbounded/unbounded.go region=resolvent
for it := 0; it < iters; it++ {
    y := solve(z, x)        // y = R x
    w := solveAdjoint(z, y) // w = R^* R x
    s = norm(y)             // |R x| for the unit vector x
    nw := complex(norm(w), 0)
    for j := range x {
        x[j] = w[j] / nw
    }
}
```

Tại $z = 0$, chuẩn là $1 / (2 N \sin \frac{\pi}{4N + 2})$, và thuật toán trả về nó với sai số $10^{-9}$. Nó dần tới $2/\pi$, chuẩn của toán tử Volterra, và bằng $0.636931$ với $N = 1024$. Với $N = 4096$, đầu ra khớp với chuẩn của giải thức liên tục của @fig:ubd-resolvent tới $0.5\%$ khi $\operatorname{Re} z$ đi từ $-1$ tới $3$, trên và ngoài đường thẳng thực.

::: pitfall
Các trị riêng của các ma trận không chuẩn tắc thì không ổn định. Đổi phần tử ở góc của $D_0$ từ $0$ thành $-N \alpha$ với $\alpha = 10^{-16}$, nhỏ hơn sai số làm tròn của một số kiểu double. Theo @eq:ubd-difference-eigenvalues, trị riêng $N$ tách thành $N$ trị riêng ở khoảng cách $N |\alpha|^{1/N}$ tới $N$, khoảng $10.1$ với $N = 32$, nên một chương trình số tìm trị riêng có thể trả về những điểm như vậy cho $D_0$. Một thay đổi $E$ của ma trận làm thay đổi $R(z)$ nhiều nhất khoảng $\lVert R(z) \rVert^2 \lVert E \rVert$, và lượng này rất nhỏ ở nơi $\lVert R(z) \rVert$ vừa phải. Hãy tin giải thức, đừng tin các trị riêng.
:::

::: check chk:ubd-computing
1. Vì sao mọi ma trận $N \times N$ phải có một trị riêng, trong khi $A_0$ không có trị riêng nào?
2. Tính $\lambda_k$ của @eq:ubd-difference-eigenvalues với $N = 4$ và $\alpha = 1$.
3. Các trị riêng của $D_\alpha$ nằm ở đâu khi $\alpha = e$, và chúng tiến gần tới điều gì khi $N \to \infty$?
:::
