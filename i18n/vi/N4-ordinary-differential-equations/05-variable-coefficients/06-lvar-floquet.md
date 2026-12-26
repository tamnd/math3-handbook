---
title: Hệ số tuần hoàn
source: content/N4-ordinary-differential-equations/05-variable-coefficients/06-lvar-floquet.md
source_hash: "76dc1c1b"
translator: agent
reviewed_by: ""
---

Nhiều hệ được dẫn động bởi một lực tuần hoàn: một chiếc xích đu được nhún, một con lắc trên một giá đỡ rung lắc, mặt trăng dưới lực hút tuần hoàn của mặt trời. Trong xấp xỉ tuyến tính, chúng dẫn tới $\mathbf{x}' = A(t)\mathbf{x}$ với một ma trận tuần hoàn. Định lý Floquet nói rằng một hệ như vậy là một hệ hệ số hằng nhìn qua một phép đổi tọa độ tuần hoàn.

Trong mục này, $A \colon \mathbb{R} \to \mathbb{R}^{n \times n}$ liên tục và có chu kỳ $T > 0$: $A(t + T) = A(t)$ với mọi $t$. Ta viết $\Phi(t) = \Phi(t, 0)$ cho ma trận nghiệm chính với $\Phi(0) = I$.

## Ma trận đơn đạo

Nếu $X(t)$ là một ma trận cơ bản thì $Y(t) = X(t + T)$ cũng vậy, vì $Y'(t) = A(t + T) X(t + T) = A(t) Y(t)$. Với $X = \Phi$, điều này cho một quy tắc cho phép dịch một chu kỳ. Các ma trận cơ bản $\Phi(t + T)$ và $\Phi(t)\Phi(T)$ là nghiệm của cùng một phương trình ma trận và bằng nhau tại $t = 0$, nên
$$ \Phi(t + T) = \Phi(t) M , \qquad M = \Phi(T) . $$ {#eq:lvar-shift}

::: definition def:lvar-monodromy (Ma trận đơn đạo)
Ma trận $M = \Phi(T, 0)$ là **ma trận đơn đạo** của hệ $T$-tuần hoàn @eq:lvar-homogeneous.
:::

::: lean def:lvar-monodromy
:::

Nghiệm với $\mathbf{x}(0) = \boldsymbol{\xi}$ có $\mathbf{x}(T) = M\boldsymbol{\xi}$, và theo @eq:lvar-shift, $\mathbf{x}(kT) = M^k \boldsymbol{\xi}$ với mỗi số nguyên $k$. Vậy ánh xạ ghi lại trạng thái một lần trong mỗi chu kỳ, tại các thời điểm $0, T, 2T, \dots$, là ánh xạ tuyến tính $M$. Với $t = kT + \tau$, $0 \le \tau < T$, ta có $\mathbf{x}(t) = \Phi(\tau) M^k \boldsymbol{\xi}$, và các ma trận $\Phi(\tau)$ và $\Phi(\tau)^{-1}$ bị chặn trên $[0, T]$. Vậy dáng điệu của mọi nghiệm khi $t$ lớn là dáng điệu của các lũy thừa $M^k$.

Ma trận $M$ phụ thuộc vào thời điểm bắt đầu. Với $\Phi(t + s, s)$ thay cho $\Phi(t, 0)$, ta được $M_s = \Phi(s, 0) M \Phi(s, 0)^{-1}$, một ma trận đồng dạng với $M$. Vậy các trị riêng, vết và định thức của nó không phụ thuộc vào $s$. Theo công thức Abel,
$$ \det M = \exp \int_0^T \operatorname{tr} A(t) \, dt . $$ {#eq:lvar-det-m}

@fig:lvar-monodromy vẽ $M$ cho một phương trình Mathieu, mà @sec:lvar-hill nghiên cứu. Nó biến đường tròn các giá trị ban đầu thành một elip có cùng diện tích, vì $\operatorname{tr} A = 0$ nên $\det M = 1$.

::: figure fig:lvar-monodromy {fig=n4-lvar-monodromy width=0.6}
Ma trận đơn đạo của $y'' + (1 - 0.6 \cos 2t) y = 0$, với chu kỳ $\pi$, tác động trong mặt phẳng $(y, y')$. Đường tròn đơn vị các giá trị ban đầu (nét đứt) được biến thành elip (nét liền). Hai đường thẳng là các vectơ riêng của $M$, gần với các đường chéo. Các nhân tử của chúng là $-1.594$ và $-0.627$: một hướng bị kéo giãn và đảo chiều, hướng kia bị co lại và đảo chiều. Tích các nhân tử bằng $1$.
:::

## Lôgarit của một ma trận

Với một ma trận hằng, $M = e^{TA}$. Để viết một $M$ tổng quát dưới dạng này, ta cần một lôgarit. A2 không có lôgarit của ma trận, nhưng dạng Jordan cho ta một lôgarit.

::: lemma lem:lvar-log (Lôgarit của một ma trận khả nghịch)
Với mỗi ma trận phức khả nghịch $M$ cỡ $n \times n$, có một ma trận phức $C$ với $e^C = M$.
:::

::: proof
Theo @cor:jor-complex, $M = S J S^{-1}$ với một ma trận Jordan $J$. Nếu $e^{L} = J$ thì $e^{S L S^{-1}} = S e^{L} S^{-1} = M$. Hàm mũ của một ma trận chéo khối là ma trận chéo khối với các hàm mũ của các khối, nên chỉ cần tìm một lôgarit của một khối Jordan $J_k(\lambda) = \lambda I + N$, với $N^k = 0$. Vì $M$ khả nghịch nên $\lambda \ne 0$.

Viết $J_k(\lambda) = \lambda (I + K)$ với $K = N/\lambda$, nên $K^k = 0$. Cho $\ln \lambda$ là một số phức bất kỳ với $e^{\ln \lambda} = \lambda$, và đặt
$$ L = (\ln \lambda) I + \sum_{j=1}^{k-1} \frac{(-1)^{j+1}}{j} K^j , $$
chuỗi của $\ln(1 + x)$ với $K$ thay cho $x$, chuỗi này dừng vì $K^k = 0$. Hai phần của $L$ giao hoán, nên $e^L = \lambda \, e^{P(K)}$, trong đó $P(x) = \sum_{j=1}^{k-1} (-1)^{j+1} x^j / j$. Đẳng thức chuỗi lũy thừa $\exp(\ln(1 + x)) = 1 + x$ đúng với $|x| < 1$, nên chuỗi lũy thừa của $e^{P(x)}$ trùng với $1 + x$ cho tới số hạng $x^{k-1}$. Vì $P(K)$ không có hạng tử tự do, $e^{P(K)} = \sum_{m < k} P(K)^m / m!$ là một tổng hữu hạn, và nó là đa thức của $e^{P(x)}$ tới bậc $k - 1$ với $K$ thay cho $x$. Mọi lũy thừa cao hơn của $K$ đều bằng không. Vậy $e^{P(K)} = I + K$ và $e^L = \lambda(I + K) = J_k(\lambda)$.
:::

Một ma trận thực không nhất thiết có lôgarit thực. Với $M = \operatorname{diag}(-1, 2)$, phương trình $e^C = M$ không có nghiệm thực $C$, vì $\det e^C = e^{\operatorname{tr} C} > 0$. Vì vậy ta cho phép các ma trận phức. Có thể chứng minh rằng $M^2$ luôn có một lôgarit thực khi $M$ thực và khả nghịch [@teschl2012, Section 3.6], nên với chu kỳ $2T$ thay cho $T$, mọi điều dưới đây có thể làm trên $\mathbb{R}$.

## Định lý Floquet

::: theorem thm:lvar-floquet (Định lý Floquet)
Có một ma trận $B \in \mathbb{C}^{n \times n}$ với $e^{TB} = M$ và một hàm $P \colon \mathbb{R} \to \mathbb{C}^{n \times n}$ thuộc lớp $C^1$, khả nghịch tại mỗi $t$ và có chu kỳ $T$, sao cho
$$ \Phi(t) = P(t) \, e^{tB} \qquad \text{với mọi } t \in \mathbb{R} . $$ {#eq:lvar-floquet}
:::

::: proof
Theo @lem:lvar-log, có một ma trận $C$ với $e^C = M$. Đặt $B = C/T$ và $P(t) = \Phi(t) e^{-tB}$. Khi đó $P$ thuộc lớp $C^1$ và khả nghịch, và @eq:lvar-floquet đúng. Vì $e^{-(t + T)B} = e^{-TB} e^{-tB} = M^{-1} e^{-tB}$, @eq:lvar-shift cho
$$ P(t + T) = \Phi(t) M M^{-1} e^{-tB} = P(t) . $$
:::

Thừa số $P(t)$ bị chặn, với nghịch đảo bị chặn, nên sự tăng của các nghiệm là sự tăng của $e^{tB}$. Trong các tọa độ mới $\mathbf{y} = P(t)^{-1}\mathbf{x}$, hệ trở thành $\mathbf{y}' = B\mathbf{y}$ (@exr:lvar-lyapunov-change). Chứng minh không cho $B$ hay $P$ dưới dạng đóng: ta cần $M$, và $M$ được tìm bằng cách giải hệ trên một chu kỳ.

## Nhân tử và số mũ

::: definition def:lvar-floquet-multiplier (Nhân tử Floquet và số mũ Floquet)
Các trị riêng $\rho$ của ma trận đơn đạo là các **nhân tử Floquet** của hệ tuần hoàn. Một số phức $\mu$ với $e^{\mu T} = \rho$ là một **số mũ Floquet** ứng với $\rho$.
:::

::: lean def:lvar-floquet-multiplier
:::

Các số mũ chỉ được xác định sai khác các bội của $2\pi i/T$, nhưng phần thực $\frac1T \ln |\rho|$ của chúng được xác định. Các trị riêng của ma trận $B$ trong @thm:lvar-floquet là các số mũ, vì $e^{TB} = M$. Theo @eq:lvar-det-m, tích các nhân tử là $\exp \int_0^T \operatorname{tr} A$, và tổng các số mũ là $\frac1T \int_0^T \operatorname{tr} A$, sai khác một bội của $2\pi i/T$.

::: proposition prop:lvar-floquet-solution (Nghiệm Floquet)
Cho $\rho = e^{\mu T}$ là một nhân tử với vectơ riêng $\mathbf{v}$. Nghiệm $\mathbf{x}(t) = \Phi(t)\mathbf{v}$ thỏa mãn $\mathbf{x}(t + T) = \rho \, \mathbf{x}(t)$, và
$$ \mathbf{x}(t) = e^{\mu t} \mathbf{p}(t) $$
với một hàm $\mathbf{p}$ có chu kỳ $T$. Nói riêng, một nhân tử $1$ cho một nghiệm có chu kỳ $T$, và một nhân tử $-1$ cho một nghiệm có chu kỳ $2T$.
:::

::: proof
Theo @eq:lvar-shift, $\mathbf{x}(t + T) = \Phi(t) M \mathbf{v} = \rho \Phi(t)\mathbf{v} = \rho \, \mathbf{x}(t)$. Đặt $\mathbf{p}(t) = e^{-\mu t}\mathbf{x}(t)$. Khi đó $\mathbf{p}(t + T) = e^{-\mu t} e^{-\mu T} \rho \, \mathbf{x}(t) = \mathbf{p}(t)$. Với $\rho = -1$, $\mathbf{x}(t + 2T) = \mathbf{x}(t)$.
:::

::: lean prop:lvar-floquet-solution
:::

@fig:lvar-floquet vẽ một nghiệm Floquet với một nhân tử thực $\rho > 1$: một hàm tuần hoàn nhân với một hàm mũ tăng.

::: figure fig:lvar-floquet {fig=n4-lvar-floquet width=0.75}
Nghiệm Floquet của $y'' + (-0.2 - \cos 2t) y = 0$ với $y(0) = 1$ và $y'(0) = 0.447$, một vectơ riêng của ma trận đơn đạo với nhân tử $\rho = 2.531$. Đường cong nét liền là $y(t)$ trên $[0, 3\pi]$. Đường cong nét đứt là $p(t) = e^{-\mu t} y(t)$ với $\mu = \frac1\pi \ln 2.531 = 0.296$, có chu kỳ $\pi$. Các đường chấm đánh dấu các chu kỳ.
:::

## Tính ổn định từ các nhân tử

::: proposition prop:lvar-multiplier-stability (Tính ổn định từ các nhân tử) {lean="none: chứng minh cần dạng chuẩn Jordan của ma trận đơn đạo, mà thư viện này chưa phát biểu"}
Với hệ $T$-tuần hoàn @eq:lvar-homogeneous:

1. Mọi nghiệm dần tới $\mathbf{0}$ khi $t \to \infty$ đúng khi mọi nhân tử có $|\rho| < 1$.
2. Mọi nghiệm bị chặn trên $[0, \infty)$ đúng khi mọi nhân tử có $|\rho| \le 1$, và mỗi nhân tử với $|\rho| = 1$ chỉ có các khối Jordan cỡ $1$.
3. Nếu một nhân tử có $|\rho| > 1$ thì có một nghiệm với $\lVert \mathbf{x}(kT) \rVert = |\rho|^k \lVert \mathbf{x}(0) \rVert \to \infty$.
:::

::: proof
Theo nhận xét sau @def:lvar-monodromy, một nghiệm bị chặn trên $[0, \infty)$ hay dần tới $\mathbf{0}$ đúng khi dãy $M^k \boldsymbol{\xi}$ cũng vậy. Vậy mọi nghiệm bị chặn, hay mọi nghiệm dần tới $\mathbf{0}$, đúng khi các lũy thừa $M^k$ bị chặn, hay dần tới $0$. Viết $M = S J S^{-1}$ (@cor:jor-complex). Theo @prop:jor-power, các phần tử của $J_m(\rho)^k$ là $\binom{k}{j} \rho^{k-j}$ với $0 \le j < m$. Chúng dần tới $0$ với mọi $j$ khi $|\rho| < 1$, điều này cho phần 1 cùng với phần 2 của @cor:jor-stability. Khi $|\rho| = 1$, chúng vẫn bị chặn với $m = 1$, và phần tử $k \rho^{k-1}$ không bị chặn với $m \ge 2$. Khi $|\rho| > 1$, các phần tử đường chéo $\rho^k$ không bị chặn. Điều này cho phần 2. Với phần 3, lấy nghiệm của @prop:lvar-floquet-solution, nghiệm này có $\mathbf{x}(kT) = \rho^k \mathbf{x}(0)$.
:::

Với một ma trận hằng $A$, các nhân tử là $e^{T\lambda}$ với các trị riêng $\lambda$ của $A$, và $|e^{T\lambda}| < 1$ đúng khi $\operatorname{Re} \lambda < 0$. Rất dễ bị cám dỗ để kết luận rằng một hệ tuần hoàn ổn định khi mỗi ma trận đóng băng $A(t)$ có các trị riêng với phần thực âm. Ví dụ tiếp theo cho thấy điều này sai.

::: example ex:lvar-frozen (Ma trận đóng băng ổn định, hệ không ổn định)
Đặt $c = \cos t$, $s = \sin t$ và
$$ A(t) = \begin{bmatrix} -1 + \frac32 c^2 & 1 - \frac32 cs \\ -1 - \frac32 cs & -1 + \frac32 s^2 \end{bmatrix} , $$
ma trận này có chu kỳ $\pi$. Với mỗi $t$, $\operatorname{tr} A(t) = -\frac12$ và $\det A(t) = \frac12$, nên các trị riêng của $A(t)$ là $\frac14(-1 \pm i\sqrt7)$, với phần thực $-\frac14$. Nhưng một phép tính trực tiếp cho thấy
$$ \mathbf{x}_1(t) = e^{t/2} \begin{bmatrix} -\cos t \\ \sin t \end{bmatrix} , \qquad \mathbf{x}_2(t) = e^{-t} \begin{bmatrix} \sin t \\ \cos t \end{bmatrix} $$
là các nghiệm. Nghiệm thứ nhất tăng. Vì $\mathbf{x}_1(\pi) = -e^{\pi/2}\mathbf{x}_1(0)$ và $\mathbf{x}_2(\pi) = -e^{-\pi}\mathbf{x}_2(0)$, các nhân tử là $-e^{\pi/2} = -4.810$ và $-e^{-\pi} = -0.043$. Tích của chúng là $e^{-\pi/2} = \exp \int_0^\pi \operatorname{tr} A$, như @eq:lvar-det-m khẳng định.
:::

Vậy các nhân tử phải được tính từ cả chu kỳ. Nói chung, việc này cần một nghiệm số.

::: algorithm alg:lvar-monodromy (Ma trận đơn đạo)
1. đầu vào: hàm ma trận $A$ có chu kỳ $T$, số chiều $n$, số bước $N$
2. đặt $X = I$ và $h = T/N$
3. với $k = 0, 1, \dots, N - 1$: thực hiện một bước của phương pháp Runge-Kutta cổ điển cho $X' = A(t)X$ từ $t = kh$
4. trả về $X$, một xấp xỉ của $M = \Phi(T, 0)$
:::

Hàm `Monodromy` của gói `floquet`, trong `examples/N4/floquet/floquet.go`, áp dụng bước của @alg:foe-rk4 cho ma trận $X$:

```go file=examples/N4/floquet/floquet.go region=monodromy
x := make([][]float64, n)
for i := range x {
    x[i] = make([]float64, n)
    x[i][i] = 1
}
h := period / float64(steps)
for k := 0; k < steps; k++ {
    t := float64(k) * h
    k1 := mul(a(t), x)
    k2 := mul(a(t+h/2), add(x, h/2, k1))
    k3 := mul(a(t+h/2), add(x, h/2, k2))
    k4 := mul(a(t+h), add(x, h, k3))
    for i := range x {
        for j := range x[i] {
            x[i][j] += h / 6 * (k1[i][j] + 2*k2[i][j] + 2*k3[i][j] + k4[i][j])
        }
    }
}
return x
```

Sai số của kết quả có cấp $h^4$ theo @thm:dep-global-error. Các bài kiểm thử của gói kiểm tra ví dụ trên: với $2000$ bước, vết của $M$ tính được khớp với $-e^{\pi/2} - e^{-\pi}$ tới $10^{-8}$, và định thức của nó khớp với $e^{-\pi/2}$ tới $10^{-10}$.

::: check chk:lvar-floquet
1. Ma trận đơn đạo và các nhân tử của $x' = (1 + \cos t) x$, với chu kỳ $2\pi$, là gì?
2. Một hệ có chu kỳ $T$ trong $\mathbb{R}^2$ có các nhân tử $\frac12$ và $3$. Nghiệm không có ổn định không? Có nghiệm nào dần tới $\mathbf{0}$ không?
3. Vì sao vết của ma trận đơn đạo không phụ thuộc vào thời điểm bắt đầu?
:::
