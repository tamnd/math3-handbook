---
title: Hàm điều hòa của một xích
source: content/P4-stochastic-processes/03-harmonic-drift/02-drift-harmonic.md
source_hash: "83b56bcd"
translator: agent
reviewed_by: ""
---

Trong suốt chương, $P$ là một ma trận chuyển trên một tập đếm được $S$, với các phân phối $\mathbb{P}_x$ và các thời điểm chạm $\tau_A$ của @sec:cmc-hitting. Với một hàm $f$ trên $S$, ta viết $Pf(x) = \sum_y P(x, y) f(y)$, tức là trung bình của $f$ sau một bước từ $x$.

::: definition def:drift-harmonic (Hàm điều hòa của xích)
Cho $D \subseteq S$. Một hàm $f : S \to \mathbb{R}$ là điều hòa trên $D$ nếu $\sum_y P(x, y) |f(y)| < \infty$ và $Pf(x) = f(x)$ với mỗi $x \in D$. Nếu $D = S$ thì $f$ là một **hàm điều hòa của xích** với ma trận $P$.
:::

::: lean def:drift-harmonic
:::

Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}^d$, điều kiện này nói rằng $f(x)$ là trung bình các giá trị của $f$ tại $2d$ điểm lân cận của $x$. Một [[harmonic-function|hàm điều hòa]] trên một tập mở của $\mathbb{R}^d$ bằng trung bình của nó trên mỗi quả cầu nhỏ nằm trong tập đó, và điều này giải thích cái tên.

P3 đã cho thấy các hàm như vậy làm gì dọc theo một quỹ đạo. Nếu $f$ bị chặn và điều hòa trên $S$ thì $f(X_n)$ là một martingale (@prop:mkv-chain-martingale). Nếu $f$ bị chặn và điều hòa ngoài một tập $A$ thì $f(X_{n \wedge \tau_A})$ là một martingale. Nếu thêm vào đó $\tau_A < \infty$ hầu chắc chắn thì $f(x) = \mathbb{E}_x[f(X_{\tau_A})]$ (@prop:mkv-harmonic-hitting).

::: example ex:drift-two-ends (Một bước ngẫu nhiên giữa hai đầu)
Một bước ngẫu nhiên trên $\{0, \ldots, 20\}$ bước lên với xác suất $p$ và bước xuống với xác suất $1 - p$, và nó dừng lại tại $0$ và $20$. Hàm $f(x) = \mathbb{P}_x(\tau_{20} < \tau_0)$ điều hòa trên $\{1, \ldots, 19\}$, với $f(0) = 0$ và $f(20) = 1$. Với $p = \frac12$, điều này cho $f(x) = x/20$. Với $p = 0.6$ và $r = (1 - p)/p = \frac23$, nó cho $f(x) = (1 - r^x)/(1 - r^{20})$, theo bài toán phá sản của con bạc trong P1. @fig:drift-harmonic cho thấy cả hai trường hợp.
:::

::: figure fig:drift-harmonic {fig=p4-drift-harmonic width=1.0}
Xác suất đạt tới $20$ trước $0$ từ $x$, cho bước ngẫu nhiên của @ex:drift-two-ends. Với $p = \frac12$, mỗi giá trị là trung bình của hai giá trị kề nó. Với $p = 0.6$, vòng tròn rỗng nằm ở vị trí $0.6$ quãng đường đi lên dọc theo dây cung nét đứt từ $f(2)$ đến $f(4)$, và nó có độ cao $f(3)$.
:::

Trên một tập vô hạn, các phương trình thường có nhiều nghiệm, và xích có thể không bao giờ chạm $A$. Khi đó nghiệm đúng là nghiệm nhỏ nhất.

## Nghiệm nhỏ nhất

Cho $A \subseteq S$. Mỗi bước trước thời điểm $\tau_A$ tốn chi phí $c(X_k)$, và việc đến được $A$ tốn chi phí $\varphi(X_{\tau_A})$. Tổng chi phí trung bình là
$$ u(x) = \mathbb{E}_x\Big[ \sum_{k < \tau_A} c(X_k) + \varphi(X_{\tau_A}) \mathbf{1}_{\{\tau_A < \infty\}} \Big] \in [0, \infty] . $$ {#eq:drift-cost}

::: theorem thm:drift-minimal-solution (Nghiệm không âm nhỏ nhất) {lean="none: thư viện này có nghiệm nhỏ nhất, nhưng chưa có giá trị của nó dưới dạng chi phí trung bình"}
Cho $A \subseteq S$, và cho $c : S \setminus A \to [0, \infty)$ và $\varphi : A \to [0, \infty)$. Hàm $u$ của @eq:drift-cost thỏa mãn
$$ u = \varphi \ \text{trên } A , \qquad u = c + Pu \ \text{trên } S \setminus A . $$ {#eq:drift-system}
Nếu $w : S \to [0, \infty]$ thỏa mãn $w \ge \varphi$ trên $A$ và $w \ge c + Pw$ trên $S \setminus A$ thì $w \ge u$ trên $S$.
:::

::: proof
Kế hoạch: cắt chi phí tại thời điểm $n$, rồi so sánh từng bước một.

Với $x \in A$ ta có $\tau_A = 0$ và $u(x) = \varphi(x)$. Cho $x \notin A$. Dưới $\mathbb{P}_x$, chi phí bằng $c(x)$ cộng với chi phí của quỹ đạo từ thời điểm $1$ trở đi. Theo tính Markov tại thời điểm $1$, trung bình của phần thứ hai là $\sum_y P(x, y) u(y) = Pu(x)$. Điều này chứng minh @eq:drift-system.

Gọi $u_n(x)$ là chi phí trung bình trước thời điểm $n$,
$$ u_n(x) = \mathbb{E}_x\Big[ \sum_{k < \min(\tau_A, n)} c(X_k) + \varphi(X_{\tau_A}) \mathbf{1}_{\{\tau_A < n\}} \Big] . $$
Khi đó $u_0 = 0$. Cũng bước lập luận như trên cho $u_{n+1} = \varphi$ trên $A$ và $u_{n+1} = c + Pu_n$ ngoài $A$. Bây giờ ta có $w \ge 0 = u_0$. Nếu $w \ge u_n$ thì $w \ge \varphi = u_{n+1}$ trên $A$ và $w \ge c + Pw \ge c + Pu_n = u_{n+1}$ ngoài $A$. Vậy $w \ge u_n$ với mỗi $n$, theo quy nạp. Khi $n \to \infty$, các chi phí tăng đến chi phí toàn phần, nên $u_n \uparrow u$ theo định lý hội tụ đơn điệu, và $w \ge u$.
:::

Vậy $u$ là **nghiệm không âm nhỏ nhất** của hệ @eq:drift-system, trong số mọi nghiệm có giá trị trong $[0, \infty]$. Có hai trường hợp được gặp đi gặp lại. Với $c = 0$ và $\varphi = 1$, hàm $u$ là xác suất chạm $h(x) = \mathbb{P}_x(\tau_A < \infty)$. Với $c = 1$ và $\varphi = 0$, nó là thời gian chạm trung bình $\mathbb{E}_x[\tau_A]$. P1 đã chứng minh hai trường hợp này cho các nghiệm của hệ (@thm:first-step-analysis). Ta sẽ cần đến câu cuối của định lý, ở đó $w$ chỉ thỏa mãn các bất đẳng thức.

::: example ex:drift-walk-minimal (Bước ngẫu nhiên trên các số tự nhiên)
Một bước ngẫu nhiên trên $\mathbb{N}$ bước lên với xác suất $p$ và bước xuống với xác suất $q = 1 - p$. Ta tìm $h(x) = \mathbb{P}_x(\tau_0 < \infty)$. Hệ phương trình là $h(0) = 1$ và $h(x) = p h(x + 1) + q h(x - 1)$ với $x \ge 1$. Với $r = q/p \ne 1$, các nghiệm của hệ là $h(x) = 1 - B + B r^x$ với các số thực $B$.

Nếu $p > \frac12$ thì $r < 1$. Nghiệm không âm khi và chỉ khi $B \le 1$, và $B = 1$ cho nghiệm nhỏ nhất: $h(x) = r^x$ (@fig:drift-minimal). Với $p = 0.6$, bước ngẫu nhiên từ $5$ có lúc chạm $0$ với xác suất $(\frac23)^5 \approx 0.1317$. Nếu $p < \frac12$ thì $r > 1$, và nghiệm chỉ không âm khi $B \ge 0$. Nghiệm nhỏ nhất là $h = 1$. Với $p = \frac12$, các nghiệm là $1 + Bx$, và một lần nữa $h = 1$.

Hệ phương trình không dùng đến việc bước ngẫu nhiên làm gì tại $0$. Vì vậy bước ngẫu nhiên ở lại $0$ mãi mãi và bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk có cùng một hàm $h$. Bước ngẫu nhiên phản xạ với $p = 0.6$ quay lại $0$ với xác suất $q + p h(1) = 0.4 + 0.6 \cdot \frac23 = 0.8$.
:::

::: figure fig:drift-minimal {fig=p4-drift-minimal width=1.0}
Bốn nghiệm $1 - B + B(\frac23)^x$ của hệ cho việc chạm $0$, với bước ngẫu nhiên có $p = 0.6$. Xác suất chạm là nghiệm với $B = 1$, nghiệm nhỏ nhất trong các nghiệm không âm ở mọi nơi. Nghiệm nét đứt với $B = 1.3$ nhỏ hơn, nhưng nó xuống dưới $0$.
:::

## Tính nghiệm nhỏ nhất

Cho xích di chuyển trên $\mathbb{N}$ theo các bước độ dài $1$, từ mỗi $x \ge 1$ lên với xác suất $p_x$ và xuống với xác suất $1 - p_x$, trong đó $0 < p_x < 1$. Ta cắt hệ tại một trạng thái $N$ và giải tìm $h_N(x) = \mathbb{P}_x(\tau_0 < \tau_N)$, với $h_N(0) = 1$ và $h_N(N) = 0$. Đây là một hệ hữu hạn có nghiệm duy nhất. Xích rời khỏi $\{1, \ldots, N - 1\}$ hầu chắc chắn, nên với $x \le N$, tính Markov mạnh tại $\tau_N$ cho
$$ h(x) = h_N(x) + \big(1 - h_N(x)\big) h(N) . $$
Cho $\psi \ge 0$ thỏa mãn $\psi(0) \ge 1$ và $P\psi \le \psi$ trên $\{1, 2, \ldots\}$. Theo @thm:drift-minimal-solution, $h(N) \le \psi(N)$. Vậy
$$ h_N(x) \le h(x) \le h_N(x) + \big(1 - h_N(x)\big) \psi(N) . $$ {#eq:drift-truncation}

::: algorithm alg:drift-hitting (Xác suất chạm trên một không gian trạng thái bị cắt cụt)
```go file=examples/P4/drift/drift.go region=hitting
// HitZero returns h[x] = P_x(tau_0 < tau_N) for x = 0, ..., N, for a chain on {0, 1, 2, ...} that steps from x >= 1
// up with the probability up(x) and down with the probability 1 - up(x), 0 < up(x) < 1. It solves h[0] = 1, h[N] = 0,
// and h[x] = up(x) h[x+1] + (1 - up(x)) h[x-1] by elimination: h[x] = a[x] h[x+1] + b[x], with a[0] = 0 and b[0] = 1.
// The probability to hit 0 from x lies between h[x] and h[x] + (1 - h[x]) psi(N), for each function psi >= 0 with
// psi(0) >= 1 that satisfies up(x) psi(x+1) + (1 - up(x)) psi(x-1) <= psi(x) at each x >= 1.
func HitZero(up func(x int) float64, N int) []float64 {
    a, b := make([]float64, N+1), make([]float64, N+1)
    b[0] = 1
    for x := 1; x < N; x++ {
        p, q := up(x), 1-up(x)
        a[x] = p / (1 - q*a[x-1])
        b[x] = q * b[x-1] / (1 - q*a[x-1])
    }
    h := make([]float64, N+1)
    for x := N - 1; x >= 0; x-- {
        h[x] = a[x]*h[x+1] + b[x]
    }
    return h
}
```
:::

::: lean alg:drift-hitting
:::

Với bước ngẫu nhiên có $p = 0.6$, hàm $\psi(x) = 0.8^x$ dùng được, vì $0.6 \cdot 0.8 + 0.4 / 0.8 = 0.98 \le 1$. Với $N = 20$, `HitZero` và @eq:drift-truncation đặt $h(5)$ giữa $0.13142$ và $0.14145$. Với $N = 60$, hai cận chênh nhau ít hơn $1.4 \cdot 10^{-6}$.

::: pitfall pit:drift-boundary (Giá trị biên tại chỗ cắt)
Giả sử ta đặt $h_N(N) = 1$ thay cho $0$. Khi đó hệ bị cắt có nghiệm $h_N = 1$ với mỗi $N$, và một $N$ lớn hơn không sửa được điều đó. Chương trình sẽ tính xác suất chạm $0$ hoặc $N$. Nghiệm nhỏ nhất là giới hạn xuất phát từ giá trị $0$ tại chỗ cắt.
:::

::: check chk:drift-harmonic
1. Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}^2$, hàm $f(x) = x_1 x_2$ có điều hòa không? Hàm $f(x) = x_1^2$ thì sao?
2. Trong @ex:drift-walk-minimal, cho $p = 0.75$. Hãy tìm $h(2)$, và xác suất để bước ngẫu nhiên phản xạ quay lại $0$.
3. Những hàm chi phí $c$ và $\varphi$ nào cho số lần thăm trung bình đến một trạng thái $y \notin A$ trước $\tau_A$?
:::
