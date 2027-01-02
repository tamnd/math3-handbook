---
title: "Mẫu chính xác bằng ghép cặp từ quá khứ"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/07-mcmc-cftp.md
source_hash: "931a7fb1"
translator: agent
reviewed_by: ""
---

Các bộ lấy mẫu của @sec:mcmc-colourings và @sec:mcmc-hardcore dừng sau một số bước cố định. Đầu ra của chúng có phân phối gần $\pi$, và sai số phụ thuộc vào một cận đã được chứng minh của thời gian trộn. Propp và Wilson [@proppwilson1996] đã tìm ra một cách để có một mẫu có phân phối đúng bằng $\pi$, hoàn toàn không cần cận nào của thời gian trộn. Cách này được gọi là **ghép cặp từ quá khứ**. Cái giá phải trả là một thời gian chạy ngẫu nhiên.

## Các ánh xạ ngẫu nhiên

Cho $P$ là một ma trận chuyển trên một tập hữu hạn $S$. Một ánh xạ ngẫu nhiên cho $P$ là một hàm $f(x, u)$ của $x \in S$ và của một đầu vào ngẫu nhiên $u$, sao cho $\mathbb{P}(f(x, U) = y) = P(x, y)$ với mọi $x, y$ khi $U$ có một phân phối cố định. Cho $U_{-1}, U_{-2}, \dots$ độc lập với phân phối này, đặt $f_t = f(\cdot, U_t)$, và với $T \ge 1$ đặt
$$
F^{0}_{-T} = f_{-1} \circ f_{-2} \circ \cdots \circ f_{-T} .
$$
Vậy $F^{0}_{-T}(x)$ là trạng thái tại thời điểm $0$ của xích bắt đầu tại $x$ ở thời điểm $-T$. Xích dùng đầu vào $U_t$ cho bước từ thời điểm $t$ tới thời điểm $t + 1$. Chúng ta viết $F^{-s}_{-T}$ theo cùng cách cho các bước từ $-T$ tới $-s$. Với mô hình Ising, chúng ta dùng $U = (v, K)$ với $v$ là một đỉnh theo phân phối đều và $K$ có phân phối đều trên $[0, 1)$, và ánh xạ đặt spin tại $v$ bằng $+1$ nếu $K < p_v(\sigma)$ và bằng $-1$ trong trường hợp ngược lại.

::: algorithm alg:mcmc-cftp (Ghép cặp từ quá khứ) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Đầu vào: một ánh xạ ngẫu nhiên $f$ cho $P$ và một cách rút các đầu vào của nó. Đầu ra: một trạng thái của $S$.

1. Rút $U_{-1}$ và đặt $T = 1$.
2. Tính $F^{0}_{-T}(x)$ với mọi $x \in S$.
3. Nếu $F^{0}_{-T}$ là hằng, đưa ra giá trị của nó và dừng.
4. Rút $U_{-T-1}, \dots, U_{-2T}$, giữ $U_{-1}, \dots, U_{-T}$, đặt $T = 2T$ và quay lại bước 2.
:::

Đây là một thuật toán Las Vegas: nếu nó dừng, thì đầu ra của nó có phân phối $\pi$, và chỉ thời gian chạy của nó là ngẫu nhiên. Các đầu vào của các thời điểm gần $0$ được rút một lần và được dùng trong mọi lượt. Điều này là cốt yếu. Nếu mỗi lượt rút các đầu vào mới, thì nói chung đầu ra bị lệch [@levin2017, Remark 25.1]. Chạy các bản sao tiến từ thời điểm $0$ cho tới khi chúng gặp nhau, rồi đưa ra trạng thái nơi chúng gặp nhau, cũng bị lệch (@exr:mcmc-forward).

::: theorem thm:mcmc-cftp (Ghép cặp từ quá khứ là chính xác) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $P$ tối giản và không tuần hoàn với phân phối dừng $\pi$. Giả sử $p = \mathbb{P}(F^{0}_{-L} \text{ là hằng}) > 0$ với một $L \ge 1$ nào đó. Khi đó @alg:mcmc-cftp dừng với xác suất $1$, và đầu ra của nó có phân phối $\pi$.
:::

::: proof
*Thuật toán dừng.* Với $k \ge 1$, đặt $G_k = F^{-(k-1)L}_{-kL}$, ánh xạ của khối các thời điểm từ $-kL$ tới $-(k-1)L$. Các khối dùng các tập đầu vào rời nhau, nên $G_1, G_2, \dots$ độc lập, và mỗi ánh xạ có phân phối của $F^{0}_{-L}$. Nếu $G_k$ là hằng, thì với mỗi $T \ge kL$, ánh xạ
$$
F^{0}_{-T} = F^{0}_{-(k-1)L} \circ G_k \circ F^{-kL}_{-T}
$$
cũng là hằng, với $F^{-kL}_{-kL}$ là ánh xạ đồng nhất. Biến cố mà không $G_k$ nào với $k \le m$ là hằng có xác suất $(1 - p)^m$, và số này tiến tới $0$. Vậy với xác suất $1$, các ánh xạ $F^{0}_{-T}$ là hằng với mọi $T$ lớn, và việc nhân đôi đạt tới một $T$ như vậy.

*Phân phối.* Cho $M$ là giá trị của $T$ khi thuật toán dừng, và $Y$ là đầu ra. Cố định $x \in S$ và $t \ge 1$. Trạng thái $F^{0}_{-t}(x)$ đến từ $t$ bước của xích xuất phát từ $x$ với các đầu vào độc lập, nên nó có phân phối $P^t(x, \cdot)$. Nếu $M \le t$, thì $F^{0}_{-t} = F^{0}_{-M} \circ F^{-M}_{-t}$ là hằng với giá trị $Y$, nên $F^{0}_{-t}(x) = Y$. Do đó, với mỗi $y$,
$$
\big|\mathbb{P}(Y = y) - P^t(x, y)\big| \le \mathbb{P}(M > t).
$$
Khi $t \to \infty$, vế phải tiến tới $0$ theo phần thứ nhất, và $P^t(x, y) \to \pi(y)$ theo định lý hội tụ (@thm:markov-convergence). Vậy $\mathbb{P}(Y = y) = \pi(y)$.
:::

## Các xích đơn điệu

Bước 2 chạy một bản sao của xích từ mỗi trạng thái. Với mô hình Ising trên $100$ đỉnh, đó là $2^{100}$ bản sao. Thứ tự giúp ích ở đây.

::: definition def:mcmc-monotone-coupling (Ánh xạ ngẫu nhiên đơn điệu) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $\preceq$ là một thứ tự bộ phận trên $S$ với một phần tử nhỏ nhất $\hat 0$ và một phần tử lớn nhất $\hat 1$. Một ánh xạ ngẫu nhiên $f$ là đơn điệu nếu $x \preceq y$ kéo theo $f(x, u) \preceq f(y, u)$ với mọi đầu vào $u$. Cách ghép cặp các bản sao bằng một ánh xạ đơn điệu được gọi là **ghép cặp đơn điệu**.
:::

::: proposition prop:mcmc-monotone (Hai bản sao là đủ) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Nếu $f$ đơn điệu, thì mỗi ánh xạ $F^{0}_{-T}$ đơn điệu, và nó là hằng khi và chỉ khi $F^{0}_{-T}(\hat 0) = F^{0}_{-T}(\hat 1)$.
:::

::: proof
Nếu $g$ và $h$ giữ thứ tự, thì $x \preceq y$ cho $h(x) \preceq h(y)$ và sau đó $g(h(x)) \preceq g(h(y))$. Bằng quy nạp theo $T$, hợp $F^{0}_{-T}$ giữ thứ tự. Nếu $F^{0}_{-T}(\hat 0) = F^{0}_{-T}(\hat 1) = z$, thì với mỗi $x$ ta có $\hat 0 \preceq x \preceq \hat 1$, nên $z \preceq F^{0}_{-T}(x) \preceq z$, và $F^{0}_{-T}(x) = z$ theo tính phản xứng. Chiều ngược lại là hiển nhiên.
:::

Vậy bước 2 của @alg:mcmc-cftp chỉ chạy bản sao trên từ $\hat 1$ và bản sao dưới từ $\hat 0$.

::: proposition prop:mcmc-ising-monotone (Bể nhiệt Ising là đơn điệu) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $\beta \ge 0$, và sắp thứ tự các vectơ spin bởi $\sigma \preceq \tau$ nếu $\sigma_v \le \tau_v$ với mọi $v$. Khi đó ánh xạ ngẫu nhiên của động lực học Glauber cho mô hình Ising là đơn điệu, và @thm:mcmc-cftp áp dụng được với $L = n$.
:::

::: proof
Cho $\sigma \preceq \tau$ và cho đầu vào là $(v, K)$. Mỗi láng giềng của $v$ có spin trong $\sigma$ không quá spin của nó trong $\tau$, nên $s_v(\sigma) \le s_v(\tau)$. Vì $r = e^{2\beta} \ge 1$, xác suất $p_v = 1 - 1/(r^{s} + 1)$ không giảm theo $s$. Vậy $K < p_v(\sigma)$ kéo theo $K < p_v(\tau)$: nếu $\sigma$ nhận $+1$ tại $v$, thì $\tau$ cũng vậy. Các spin khác không thay đổi, nên $f(\sigma, (v, K)) \preceq f(\tau, (v, K))$ (@fig:mcmc-ising).

Xích tối giản, vì mỗi trạng thái có thể đi tới trạng thái có mọi spin bằng $-1$ và quay lại, mỗi lần một spin, và $P(\sigma, \sigma) > 0$, nên nó không tuần hoàn. Đặt $p^{*} = r^{\Delta}/(r^{\Delta} + 1) < 1$. Với một xác suất dương, các đầu vào của các thời điểm $-n, \dots, -1$ ghé qua cả $n$ đỉnh và đều có $K \ge p^{*}$. Khi đó mỗi đỉnh nhận $-1$ trong lần ghé cuối cùng của nó, bất kể điểm xuất phát, và $F^{0}_{-n}$ là hằng.
:::

::: figure fig:mcmc-ising {fig=d15-mcmc-ising width=0.85}
Một bước của bể nhiệt trên đường đi $P_6$ với $r = 2$, áp dụng cho hai vectơ spin $\sigma \preceq \tau$ với cùng một đầu vào: đỉnh $3$ và $K = 20$, có phân phối đều trong $\{0, \dots, 29\}$. Trong $\sigma$, các láng giềng của $3$ có tổng spin bằng $0$, và $3$ nhận $+1$ nếu $K < 15$. Trong $\tau$, tổng bằng $2$, và $3$ nhận $+1$ nếu $K < 24$. Vậy $\sigma$ vẫn bằng $-1$ tại $3$, $\tau$ nhận $+1$, và thứ tự được giữ.
:::

Với $r = 2$ trên một đường đi, các xác suất $p_v$ là $\frac15, \frac13, \frac12, \frac23, \frac45$, đều là bội của $\frac{1}{30}$. Vậy chương trình rút $K$ theo phân phối đều trong $\{0, \dots, 29\}$ và đặt $+1$ nếu $K < 30 p_v$. Đây là cùng một ánh xạ, và nó chính xác trong các số nguyên.

```go file=examples/D15/mcmc/cftp.go region=cftp
// MonotoneCFTP runs coupling from the past for the heat bath: the moves of the times -1, -2, ... are drawn once
// and kept. For T = 1, 2, 4, ... it runs the top state (all +1) and the bottom state (all -1) from time -T to 0
// with the same moves, and it stops when the two agree at time 0. It returns the common value, the last T and the
// number of moves applied to the two copies together.
func MonotoneCFTP(g *Graph, d int, rng *rand.Rand) (sample, T, steps int) {
    var moves []Move
    top := 1<<g.N - 1
    for T = 1; ; T *= 2 {
        for len(moves) < T {
            moves = append(moves, Move{rng.IntN(g.N), rng.IntN(d)})
        }
        up, lo := top, 0
        for t := T; t >= 1; t-- {
            up = HeatBath(g, d, up, moves[t-1])
            lo = HeatBath(g, d, lo, moves[t-1])
        }
        steps += 2 * T
        if up == lo {
            return up, T, steps
        }
    }
}
```

::: example ex:mcmc-cftp-p4 (Một lần chạy trên đường đi có bốn đỉnh)
Chúng ta chạy chương trình trên $P_4$ với $r = 2$ và bộ sinh `rand.NewPCG(2026, 92)`, trong `TestNumbersCFTPPath4`. Với $T = 1, 2, 4$, bản sao trên kết thúc với $4$ spin $+1$ và bản sao dưới kết thúc với $1$ spin $+1$ hoặc không có spin $+1$ nào. Với $T = 8$, hai bản sao gặp nhau tại thời điểm $-3$, cả hai đều có mọi spin bằng $-1$. Ba đầu vào cuối cùng khi đó cho mẫu $(-1, -1, -1, +1)$ (@fig:mcmc-cftp).
:::

::: figure fig:mcmc-cftp {fig=d15-mcmc-cftp width=0.9}
Bốn lượt của @ex:mcmc-cftp-p4. Trong mỗi lượt, đường phía trên là số spin $+1$ của bản sao trên và đường phía dưới là số đó của bản sao dưới, từ thời điểm $-T$ tới thời điểm $0$. Trong các lượt với $T = 1, 2, 4$, hai đường kết thúc ở hai giá trị khác nhau. Trong lượt với $T = 8$, hai đường gặp nhau tại thời điểm $-3$ và đi cùng nhau từ đó.
:::

::: example ex:mcmc-cftp-p6 (Nhiều lần chạy trên đường đi có sáu đỉnh)
Trên $P_6$ với $r = 2$, ta có $\pi(\sigma) = \frac{16}{243} \, 2^{-d(\sigma)}$, trong đó $d(\sigma)$ đếm các cạnh có hai spin khác nhau. Chương trình `TestNumbersCFTPPath6` chạy $10^5$ lần với bộ sinh `rand.NewPCG(2026, 91)`. Thống kê khi bình phương của các số đếm của $64$ trạng thái so với $\pi$ là $59.51$ với $63$ bậc tự do, và phân vị $95\%$ của phân phối này là $82.53$. Trạng thái có mọi spin bằng $+1$ có xác suất $\frac{16}{243} \approx 0.0658$, và nó xuất hiện trong một tỉ lệ $0.0666 \pm 0.0015$ các lần chạy (một khoảng tin cậy $95\%$). $T$ cuối cùng có trung bình $36.57 \pm 0.13$ và không quá $256$. Hai bản sao cùng nhau thực hiện trung bình $144.26 \pm 0.54$ nước đi. Để so sánh, thời gian trộn chính xác của xích là $t_{\mathrm{mix}}(\frac14) = 14$.
:::

Thuật toán chạy mất bao lâu? Cho $\ell$ là độ dài của xích (dãy tăng ngặt) dài nhất trong thứ tự, chẳng hạn $\ell = n$ với các spin. Cho $T^{*}$ là thời điểm đầu tiên mà các bản sao chạy tiến từ $\hat 0$ và $\hat 1$ gặp nhau. Nó có cùng phân phối với $T$ nhỏ nhất sao cho $F^{0}_{-T}$ là hằng, vì các đầu vào độc lập và có cùng một phân phối. Propp và Wilson chứng minh $\mathbb{P}(T^{*} > k) \le \ell \, \bar d(k)$ [@proppwilson1996, Theorem 5]. Từ đó suy ra $\mathbb{E} T^{*} < 2 T_{\mathrm{mix}} \lceil 1 + \ln \ell \rceil$, trong đó $T_{\mathrm{mix}}$ là $k$ nhỏ nhất sao cho $\bar d(k) \le 1/e$ (@exr:mcmc-cftp-time). Việc nhân đôi dừng tại một $T$ cuối cùng nhỏ hơn hai lần $T$ nhỏ nhất như vậy, và các lượt cộng lại thực hiện ít hơn $2T$ nước đi của mỗi bản sao. Vậy số nước đi của mỗi bản sao nhỏ hơn bốn lần $T$ nhỏ nhất như vậy. Thuật toán cũng không cần cận nào của $t_{\mathrm{mix}}$, nhưng nó có thể chậm khi xích chậm [@levin2017, Section 25.2].

Một thời điểm đạt phân phối dừng mạnh của P4 (@def:mixt-sst) cũng cho một mẫu chính xác: dừng một lần chạy tiến tại thời điểm này. Nó cũng cho một cận của thời gian trộn (@thm:mixt-sst-bound). Nhưng ta phải tìm một thời điểm như vậy cho mỗi xích. Ghép cặp đơn điệu từ quá khứ cần một quy tắc cập nhật đơn điệu cùng một trạng thái nhỏ nhất và một trạng thái lớn nhất. Ghép cặp từ quá khứ tổng quát chỉ cần ánh xạ $F^{0}_{-L}$ là hằng với xác suất dương với một $L$ nào đó.

::: check chk:mcmc-cftp

1. Trong @ex:mcmc-cftp-p4, các bản sao của lượt với $T = 8$ gặp nhau tại thời điểm $-3$. Tại sao đầu ra không phải là trạng thái chung của chúng tại thời điểm này?
2. Tại sao thuật toán giữ $U_{-1}, \dots, U_{-T}$ khi nó nhân đôi $T$?
:::
