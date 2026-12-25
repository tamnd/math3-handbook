---
title: "Bước ngẫu nhiên bên trong một quỹ đạo Brown"
source: content/P4-stochastic-processes/13-donsker/06-dnsk-skorokhod.md
source_hash: "df906581"
translator: agent
reviewed_by: ""
---

Sự hội tụ theo phân phối không nói gì về một bước ngẫu nhiên riêng lẻ. Với các khẳng định đúng hầu chắc chắn, ta muốn bước ngẫu nhiên và chuyển động Brown nằm trên cùng một không gian xác suất và gần nhau. Vậy ta hỏi: liệu có một thời điểm ngẫu nhiên $\tau$ mà tại đó $B_\tau$ có phân phối của một bước $\xi$ cho trước hay không?

## Một bước

Nếu không thêm điều kiện nào thì câu trả lời rất đơn giản. Trước hết ta lấy ngẫu nhiên $\xi$, độc lập với $B$, rồi chờ đến khi $B$ đạt tới mức $\xi$. Nhưng theo @prop:ctm-first-passage, thời điểm này có trung bình vô hạn nếu $\xi \ne 0$, và nó không dùng được cho một bước ngẫu nhiên. Ta muốn một thời điểm có trung bình $\mathbb{E}[\xi^2]$.

Nếu $\xi$ chỉ có hai giá trị $u < 0 < v$ và có trung bình $0$, thời điểm thoát khỏi $(u, v)$ giải được bài toán. Theo @prop:brown-exit,
$$ \mathbb{P}(B_\tau = u) = \frac{v}{v - u} , \qquad \mathbb{P}(B_\tau = v) = \frac{-u}{v - u} , \qquad \mathbb{E}[\tau] = -uv . $$ {#eq:dnsk-two-levels}
Với một phân phối tổng quát, ta lấy hai mức một cách ngẫu nhiên.

::: theorem thm:dnsk-skorokhod-embedding (Phép nhúng Skorokhod) {lean="none: chứng minh dựa vào định lý dừng tùy chọn và tính Markov mạnh cho chuyển động Brown, mà Lean chưa có"}
Cho $\mu$ là một phân phối trên $\mathbb{R}$ với trung bình $0$ và phương sai $\sigma^2 \in (0, \infty)$.

1. Có một cặp biến ngẫu nhiên $(U, V)$, với $U < 0 < V$ hoặc $U = V = 0$, sao cho điều sau đúng. Cho $B$ là một chuyển động Brown độc lập với $(U, V)$, và đặt $\tau = \inf\{t \ge 0 : B_t \notin (U, V)\}$. Khi đó $B_\tau$ có phân phối $\mu$, và $\mathbb{E}[\tau] = \sigma^2$.
2. Trên một không gian xác suất nào đó, có một chuyển động Brown $B$ và các thời điểm ngẫu nhiên $0 = \tau_0 \le \tau_1 \le \tau_2 \le \cdots$, hữu hạn hầu chắc chắn, với tính chất sau. Các cặp $(\tau_k - \tau_{k-1}, \, B_{\tau_k} - B_{\tau_{k-1}})$, $k \ge 1$, là độc lập cùng phân phối, thành phần thứ nhất có trung bình $\sigma^2$, và thành phần thứ hai có phân phối $\mu$.

Cách dựng $\tau$ này là một **phép nhúng Skorokhod** của $\mu$ vào chuyển động Brown.
:::

::: proof
1. Đặt $c = \int v^+ \, \mu(dv)$. Vì $\mu$ có trung bình $0$, ta cũng có $c = \int u^- \, \mu(du)$, và $c > 0$ vì $\sigma^2 > 0$. Cho $(U, V)$ bằng $(0, 0)$ với xác suất $\mu(\{0\})$, và trên $\{u < 0 < v\}$ cho nó có phân phối
$$ \pi(du, dv) = \frac{v - u}{c} \, \mu(du) \, \mu(dv) . $$ {#eq:dnsk-pair-law}
Khối lượng toàn phần trên tập này là $\frac1c \big(c \, \mu(-\infty, 0) + c \, \mu(0, \infty)\big) = 1 - \mu(\{0\})$, nên đây là một phân phối. Nếu $U = V = 0$, thì $\tau = 0$. Nếu không, ta dùng @eq:dnsk-two-levels cho các mức đã cho. Với một hàm Borel $f \ge 0$, thừa số $v - u$ được giản ước, và
$$ \mathbb{E}[f(B_\tau)] = f(0) \mu(\{0\}) + \frac1c \int_{u < 0} \int_{v > 0} \big(v f(u) - u f(v)\big) \, \mu(dv) \, \mu(du) = \int f \, d\mu . $$
Tương tự,
$$ \mathbb{E}[\tau] = \frac1c \int_{u < 0} \int_{v > 0} (v - u)(-uv) \, \mu(dv) \, \mu(du) = \int_{v > 0} v^2 \, \mu(dv) + \int_{u < 0} u^2 \, \mu(du) = \sigma^2 . $$
2. Lấy các cặp độc lập $(U_k, V_k)$, có cùng phân phối như ở phần 1, và một chuyển động Brown $B$ độc lập với tất cả các cặp này. Đặt
$$ \tau_k = \inf\{t \ge \tau_{k-1} : B_t - B_{\tau_{k-1}} \notin (U_k, V_k)\} . $$
Trước hết cho các mức là những số cố định $u_k, v_k$. Ta chứng minh bằng quy nạp rằng $\tau_k$ là một thời điểm dừng hữu hạn hầu chắc chắn đối với $(\mathcal{F}_{t+})$. Giả sử điều này đúng với $\tau_{k-1}$. Nếu $u_k = v_k = 0$, thì $\tau_k = \tau_{k-1}$. Nếu không, quá trình $Y_t = B_t - B_{\tau_{k-1} \wedge t}$ liên tục và thích nghi với $(\mathcal{F}_{t+})$, và nó bằng $0$ cho đến $\tau_{k-1}$. Vậy $\tau_k$ là thời điểm đầu tiên mà $Y$ thuộc tập đóng $\mathbb{R} \setminus (u_k, v_k)$, và phần 1 của @prop:ctm-hitting-times áp dụng được. Theo tính Markov mạnh (@thm:ctm-strong-markov), $B_{\tau_{k-1} + t} - B_{\tau_{k-1}}$ là một chuyển động Brown độc lập với $\mathcal{F}_{\tau_{k-1}+}$. Cặp thứ $k$ gồm thời điểm thoát của chuyển động này khỏi $(u_k, v_k)$ và điểm thoát của nó. Vậy $\tau_k$ hữu hạn hầu chắc chắn, và cặp này độc lập với các cặp trước đó, vốn là $\mathcal{F}_{\tau_{k-1}+}$-đo được.

   Do đó, với các mức cố định, các cặp là độc lập. Cặp thứ $k$ có phân phối $Q_{u_k, v_k}$ của thời điểm thoát và điểm thoát của $B$ đối với $(u_k, v_k)$. Các cặp mức độc lập với $B$ và là độc lập cùng phân phối, nên theo định lý Fubini
$$ \mathbb{P}(\text{cặp } j \text{ thuộc } A_j \text{ với mọi } j \le k) = \prod_{j=1}^k \mathbb{E}\big[Q_{U_j, V_j}(A_j)\big] . $$
Vậy các cặp là độc lập cùng phân phối, mỗi cặp có phân phối của $(\tau, B_\tau)$ trong phần 1.
:::

Các giá trị $S_k = B_{\tau_k}$ tạo thành một bước ngẫu nhiên mà các bước có phân phối $\mu$ (@fig:dnsk-embedding). Thời điểm $\tau$ không phải là một hàm của quỹ đạo $B$, vì các mức được lấy ngẫu nhiên thêm vào. Có những cách dựng khác chỉ dùng quỹ đạo [@morters2010].

::: example ex:dnsk-three-values (Một phân phối có ba giá trị)
Cho $\mu$ có các giá trị $-1, 0, 2$ với các xác suất $0.4, 0.4, 0.2$. Trung bình là $0$ và phương sai là $0.4 + 0.8 = 1.2$. Ở đây $c = 0.4$. Cặp mức là $(0, 0)$ với xác suất $0.4$ và $(-1, 2)$ với xác suất $\frac{3}{0.4} \cdot 0.4 \cdot 0.2 = 0.6$. Quỹ đạo thoát khỏi $(-1, 2)$ tại $-1$ với xác suất $\frac23$, và thời gian thoát trung bình là $2$. Vậy $\mathbb{P}(B_\tau = -1) = 0.6 \cdot \frac23 = 0.4$ và $\mathbb{E}[\tau] = 0.6 \cdot 2 = 1.2$ (@fig:dnsk-skorokhod).
:::

::: figure fig:dnsk-skorokhod {fig=p4-dnsk-skorokhod width=1.0 panels=2}
Các phép nhúng Skorokhod với các mức ngẫu nhiên, mô phỏng từ hạt giống numpy $4$. (a) Phân phối của @ex:dnsk-three-values với các mức $-1$ và $2$: ba quỹ đạo cho đến thời điểm thoát của chúng. (b) Phân phối đều trên $[-1, 1]$: ba quỹ đạo, mỗi quỹ đạo có cặp mức riêng, vẽ cùng màu với quỹ đạo.
:::

::: algorithm alg:dnsk-embed (Nhúng một phân phối có hữu hạn giá trị) {lean="none: thư viện này chỉ có một đồng nhất thức của các trọng số, chưa có phép nhúng"}
Hàm `Pair` lấy ngẫu nhiên các mức theo @eq:dnsk-pair-law. Hàm `Embed` đi theo quỹ đạo cho đến khi nó thoát. Để phát hiện một lần chạm mức giữa hai thời điểm lưới, nó dùng phép thử của @alg:ctm-exit.

```go file=examples/P4/donsker/donsker.go region=embed
// Pair draws the two levels for the law with the values x and the
// probabilities p, which must have the mean 0. It returns 0, 0 with the
// probability of the value 0.
func Pair(rng *rand.Rand, x, p []float64) (u, v float64) {
    c := 0.0
    for i := range x {
        c += p[i] * max(x[i], 0)
    }
    r := rng.Float64()
    for i := range x {
        for j := range x {
            if x[i] < 0 && x[j] > 0 {
                if r -= p[i] * p[j] * (x[j] - x[i]) / c; r < 0 {
                    return x[i], x[j]
                }
            }
        }
    }
    return 0, 0
}

// Embed runs a Brownian path from 0 in steps of length h until it reaches u
// or v. It returns the end of the last step and the level.
func Embed(rng *rand.Rand, u, v, h float64) (t, level float64) {
    if u == 0 {
        return 0, 0
    }
    for a := 0.0; ; {
        b := a + math.Sqrt(h)*rng.NormFloat64()
        t += h
        if b >= v || b > u && crosses(rng, v-a, v-b, h) {
            return t, v
        }
        if b <= u || crosses(rng, a-u, b-u, h) {
            return t, u
        }
        a = b
    }
}
```
:::

Trong $20000$ lần chạy với bước thời gian $0.01$ và hạt giống $3$, các giá trị $-1, 0, 2$ xuất hiện với các tỉ lệ 0.4013, 0.4009 và 0.1977, và trung bình của $\tau$ là 1.199. Chương trình lấy điểm cuối của bước thời gian làm $\tau$, tức là muộn hơn một chút.

## Bước ngẫu nhiên được nhúng gần với quỹ đạo

::: proposition prop:dnsk-donsker-embedding (Định lý Donsker qua phép nhúng) {lean="none: chứng minh dựa vào phép nhúng Skorokhod, mà Lean chưa có"}
Cho $\sigma^2 = 1$, và cho $B$ và $\tau_k$ như trong phần 2 của @thm:dnsk-skorokhod-embedding. Gọi $\widetilde{W}_n$ là bước ngẫu nhiên co giãn của $S_k = B_{\tau_k}$, và đặt $B^{(n)}_t = B_{nt} / \sqrt n$. Khi đó mỗi $B^{(n)}$ là một chuyển động Brown, và
$$ \max_{0 \le t \le 1} \lvert \widetilde{W}_n(t) - B^{(n)}_t \rvert \to 0 \qquad \text{theo xác suất.} $$
:::

::: proof
Khẳng định đầu tiên là quy tắc co giãn (@thm:brown-invariance). Thời điểm $\tau_k$ là một tổng của $k$ biến độc lập cùng phân phối có trung bình $1$. Theo luật mạnh (@prop:slaw-iid-truncation), $\frac{\tau_k}{k} \to 1$ hầu chắc chắn, và do đó
$$ \frac1n \max_{k \le n} \lvert \tau_k - k \rvert \to 0 \qquad \text{hầu chắc chắn.} $$ {#eq:dnsk-times}
Cho $0 < \delta \le \frac12$ và $n \ge \frac1\delta$, và giả sử cực đại trong @eq:dnsk-times không vượt quá $\delta n$. Cho $\frac{k-1}{n} \le t \le \frac kn$. Giá trị $\widetilde{W}_n(t)$ nằm giữa các giá trị tại hai đầu của khoảng. Đó là các giá trị của $B^{(n)}$ tại các thời điểm $\frac{\tau_{k-1}}{n}$ và $\frac{\tau_k}{n}$. Cả hai thời điểm đều nằm trong $[0, 2]$, và khoảng cách từ chúng đến $t$ không vượt quá $\delta + \frac1n \le 2 \delta$. Vậy $\lvert \widetilde{W}_n(t) - B^{(n)}_t \rvert$ không vượt quá môđun liên tục của $B^{(n)}$ trên $[0, 2]$ tại $2 \delta$. Phân phối của môđun này là như nhau với mọi $n$. Do đó
$$ \limsup_{n \to \infty} \mathbb{P}\big(\lVert \widetilde{W}_n - B^{(n)} \rVert_\infty > \varepsilon\big) \le \mathbb{P}\big(\max\{\lvert B_s - B_t \rvert : s, t \le 2, \ \lvert s - t \rvert \le 2 \delta\} > \varepsilon\big) , $$
và vế phải tiến tới $0$ khi $\delta \to 0$, vì các quỹ đạo liên tục.
:::

Đây là một chứng minh thứ hai của @thm:dnsk-donsker. Mọi $B^{(n)}$ đều có phân phối của $B$, nên $\widetilde{W}_n \Rightarrow B$ theo @lem:dnsk-close. Phân phối của $\widetilde{W}_n$ là như nhau đối với bước ngẫu nhiên được nhúng và đối với mọi bước ngẫu nhiên khác mà các bước có phân phối $\mu$. Chứng minh này không dùng định lý giới hạn trung tâm, nên nó chứng minh lại định lý đó. Thay vào đó, nó dùng luật mạnh cho các thời điểm $\tau_k$.

::: figure fig:dnsk-embedding {fig=p4-dnsk-embedding width=1.0}
Một bước ngẫu nhiên với các bước $\pm 1$ bên trong một quỹ đạo Brown mô phỏng từ hạt giống numpy $12$. Mỗi điểm là $(\tau_k, B_{\tau_k})$ với $k \le 24$: quỹ đạo đã đi một khoảng $1$ kể từ điểm trước. Đường nét đứt là bước ngẫu nhiên, với điểm thứ $k$ đặt tại thời điểm $k$.
:::

::: pitfall pit:dnsk-embedding (Bước ngẫu nhiên nào gần với quỹ đạo?)
Mệnh đề không nói rằng một bước ngẫu nhiên cho trước gần với một chuyển động Brown cho trước. Nó dựng một cặp mới trên một không gian, trong đó bước ngẫu nhiên có phân phối đúng. Với một bước ngẫu nhiên cho trước, ta chỉ suy ra được các khẳng định về phân phối của nó. Trong số đó có xác suất của mọi biến cố được mô tả qua bước ngẫu nhiên, kể cả “giới hạn tồn tại”.
:::

::: check chk:dnsk-skorokhod
1. Hãy tìm phân phối của $(U, V)$ cho một phân phối có hai giá trị $-1$ và $3$ và có trung bình $0$.
2. Cho $\mu$ có các giá trị $-1, 0, 1$ với các xác suất $\frac14, \frac12, \frac14$. Giá trị của $\mathbb{E}[\tau]$ là bao nhiêu, và làm thế nào thấy được điều đó mà không cần định lý?
3. Tại sao bước ngẫu nhiên cần điều kiện $\mathbb{E}[\tau] < \infty$?
:::
