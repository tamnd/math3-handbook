---
title: "Phương pháp bám đường cho quy hoạch tuyến tính"
source: content/C4-optimization/09-interior-point/05-ipm-path-following.md
source_hash: "829ca097"
translator: agent
reviewed_by: ""
---

Với một quy hoạch tuyến tính, phương pháp hàm chắn có một dạng sắc nét hơn. Lấy dạng chuẩn @eq:lpsx-standard và bài toán đối ngẫu @eq:lpsx-dual của nó, với biến bù đối ngẫu $s = c - A^{\mathsf T} y$. Giả sử $A$ có hạng $m$. Hàm chắn của $x \ge 0$ là $-\sum_j \log x_j$, và ta viết tham số là $\mu = 1/t$, để bài toán định tâm là "cực tiểu hóa $\langle c, x \rangle - \mu \sum_j \log x_j$ với ràng buộc $Ax = b$". Các điều kiện tối ưu của nó đối xử với $x$, $y$ và $s$ như nhau.

::: proposition prop:ipm-relaxed-kkt (Đường trung tâm của một quy hoạch tuyến tính) {lean="none: chứng minh cần nhân tử Lagrange cho ràng buộc tuyến tính với một lập luận dài về ảnh của ma trận chuyển vị"}
Cho $\mu > 0$ và $x > 0$ với $Ax = b$. Khi đó $x$ cực tiểu hóa $\langle c, x \rangle - \mu \sum_j \log x_j$ trên $\{ Ax = b \}$ khi và chỉ khi có $y$ và $s$ sao cho
$$ A^{\mathsf T} y + s = c , \qquad x_j s_j = \mu \quad (j = 1, \dots, n) . $$ {#eq:ipm-relaxed-kkt}
Khi đó $s > 0$, và khe @eq:lpsx-gap của cặp này là $\langle c, x \rangle - \langle b, y \rangle = \langle x, s \rangle = n \mu$.
:::

::: proof
Hàm $F(x) = \langle c, x \rangle - \mu \sum_j \log x_j$ lồi, và gradient của nó là $c - \mu X^{-1} e$, với $X = \operatorname{diag}(x)$ và $e = (1, \dots, 1)$. Điểm $x$ cực tiểu hóa $F$ trên tập afin đúng khi gradient này trực giao với không gian không của $A$, tức là khi nó nằm trong ảnh của $A^{\mathsf T}$. Vậy $c - \mu X^{-1} e = A^{\mathsf T} y$ với một $y$ nào đó. Đặt $s = \mu X^{-1} e$: khi đó $A^{\mathsf T} y + s = c$ và $x_j s_j = \mu$, và ngược lại. Khe là $\langle c, x \rangle - \langle Ax, y \rangle = \langle x, c - A^{\mathsf T} y \rangle = \langle x, s \rangle$.
:::

Vậy đường trung tâm là một đường cong gồm các bộ ba $(x(\mu), y(\mu), s(\mu))$, và các điều kiện @eq:ipm-relaxed-kkt là các điều kiện KKT của quy hoạch tuyến tính, trong đó điều kiện bù $x_j s_j = 0$ được nới thành $x_j s_j = \mu$. Với mọi điểm có $x, s > 0$, số
$$ \mu = \frac{\langle x, s \rangle}{n} $$
là độ đo đối ngẫu. Trên đường trung tâm, nó là tham số, và tại một điểm chấp nhận được, nó là khe chia cho $n$. Một **phương pháp bám đường** giữ các điểm lặp của nó gần đường này và đưa $\mu$ về $0$. Nó đo "gần" như sau.

::: definition def:ipm-neighbourhood (Lân cận của đường trung tâm)
Với $\theta \in (0, 1)$, lân cận $\mathcal{N}_2(\theta)$ là tập các bộ ba $(x, y, s)$ với $Ax = b$, $A^{\mathsf T} y + s = c$, $x > 0$, $s > 0$ và
$$ \lVert XSe - \mu e \rVert \le \theta \mu , $$
trong đó $\mu = \langle x, s \rangle / n$ và $S = \operatorname{diag}(s)$.
:::

::: lean def:ipm-neighbourhood
:::

Trong $\mathcal{N}_2(\theta)$, mỗi tích $x_j s_j$ nằm giữa $(1 - \theta) \mu$ và $(1 + \theta) \mu$. Lân cận rộng chỉ đòi hỏi $x_j s_j \ge \gamma \mu$ với một $\gamma$ nhỏ, và nó cho phép các bước dài hơn nhiều [@wright1997, Chapter 5].

## Bước Newton

Các phương trình của @eq:ipm-relaxed-kkt với mục tiêu $\sigma \mu$ thay cho $\mu$, với một tham số định tâm $\sigma \in [0, 1]$, là $n + m + n$ phương trình theo $(x, y, s)$. Tất cả đều tuyến tính, trừ $XSe = \sigma \mu e$. Một bước Newton từ $(x, y, s)$ giải
$$ \begin{bmatrix} A & 0 & 0 \\ 0 & A^{\mathsf T} & I \\ S & 0 & X \end{bmatrix} \begin{bmatrix} \Delta x \\ \Delta y \\ \Delta s \end{bmatrix} = \begin{bmatrix} r_p \\ r_d \\ r_c \end{bmatrix} , $$ {#eq:ipm-newton-system}
với các phần dư $r_p = b - Ax$, $r_d = c - A^{\mathsf T} y - s$ và $r_c = \sigma \mu e - XSe$. Tại một điểm chấp nhận được, $r_p = 0$ và $r_d = 0$. Lựa chọn $\sigma = 1$ nhắm tới điểm của đường trung tâm có cùng $\mu$, và $\sigma = 0$ nhắm tới nghiệm. Phương pháp bước ngắn lấy một $\sigma$ gần $1$ và đi trọn bước.

::: algorithm alg:ipm-short-step (Phương pháp bám đường bước ngắn) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: một điểm $(x, y, s) \in \mathcal{N}_2(0.4)$ và một dung sai $\varepsilon > 0$.
1. đặt $\sigma = 1 - 0.4/\sqrt n$
2. trong khi $\mu = \langle x, s \rangle / n \ge \varepsilon$:
3. | giải @eq:ipm-newton-system với $r_p = 0$, $r_d = 0$ và $r_c = \sigma \mu e - XSe$
4. | đặt $(x, y, s) = (x + \Delta x, y + \Delta y, s + \Delta s)$
:::

Trong `ShortStep` của `examples/C4/interior/`, thân vòng lặp là

```go file=examples/C4/interior/primaldual.go region=short-step
rc := make([]float64, len(x)) // σμe − XSe
for j := range rc {
    rc[j] = sigma*mu - x[j]*s[j]
}
dx, dy, ds := Newton(lp.A, Factor(lp.A, x, s), x, s, zp, zd, rc) // rp = 0, rd = 0
x, y, s = step(x, 1, dx), step(y, 1, dy), step(s, 1, ds)
```

Hàm `Newton` giải @eq:ipm-newton-system bằng hệ phương trình chuẩn của mục Liên hệ ở cuối chương này.

## Phân tích

Bước này thay đổi các tích $x_j s_j$ bởi một phần tuyến tính, do hệ ấn định, và bởi phần bậc hai $\Delta x_j \Delta s_j$. Phép phân tích chặn phần bậc hai.

::: proposition prop:ipm-newton-stays-near (Số hạng bậc hai) {lean="none: các cận chuẩn của bước Newton cần một chuỗi ước lượng dài mà Mathlib không có"}
Cho $(x, y, s) \in \mathcal{N}_2(\theta)$, và cho $(\Delta x, \Delta y, \Delta s)$ là nghiệm của @eq:ipm-newton-system với $r_p = 0$, $r_d = 0$ và $r_c = \sigma \mu e - XSe$. Khi đó $\langle \Delta x, \Delta s \rangle = 0$ và
$$ \lVert \Delta X \Delta S e \rVert \le \frac{\theta^2 + n (1 - \sigma)^2}{2^{3/2} (1 - \theta)} \, \mu . $$
:::

Kế hoạch chứng minh gồm ba bước, và @exr:ipm-newton-stays-near-proof yêu cầu các chi tiết.

1. $A \Delta x = 0$ và $\Delta s = -A^{\mathsf T} \Delta y$ cho $\langle \Delta x, \Delta s \rangle = 0$.
2. Với các vectơ $u$ và $v$ có $\langle u, v \rangle \ge 0$, cận $u_j v_j \le \frac14 (u_j + v_j)^2$ cho $\lVert UVe \rVert \le 2^{-3/2} \lVert u + v \rVert^2$, với $U = \operatorname{diag}(u)$ và $V = \operatorname{diag}(v)$. Với $D = XS^{-1}$, áp dụng nó cho $u = D^{-1/2} \Delta x$ và $v = D^{1/2} \Delta s$, mà theo hàng thứ ba thì $u + v = (XS)^{-1/2} r_c$.
3. Vì $\sum_j x_j s_j = n \mu$, các vectơ $XSe - \mu e$ và $e$ trực giao, và $\lVert r_c \rVert^2 = \lVert XSe - \mu e \rVert^2 + n (1 - \sigma)^2 \mu^2 \le (\theta^2 + n(1 - \sigma)^2) \mu^2$. Chia cho $\min_j x_j s_j \ge (1 - \theta) \mu$.

::: theorem thm:ipm-short-step (Phương pháp bước ngắn) {lean="none: Mathlib không có kết quả hội tụ cho các phương pháp điểm trong"}
Cho @alg:ipm-short-step bắt đầu tại $(x_0, y_0, s_0) \in \mathcal{N}_2(0.4)$ với độ đo đối ngẫu $\mu_0$. Khi đó mọi điểm lặp nằm trong $\mathcal{N}_2(0.4)$, độ đo đối ngẫu của điểm lặp thứ $k$ là $\mu_k = \sigma^k \mu_0$, và $\mu_k < \varepsilon$ với mọi
$$ k \ge 2.5 \sqrt n \, \log \frac{\mu_0}{\varepsilon} . $$
:::

Kế hoạch chứng minh gồm ba bước, và @exr:ipm-short-step-proof yêu cầu các chi tiết.

1. Hàng thứ ba của @eq:ipm-newton-system cho $(x_j + \Delta x_j)(s_j + \Delta s_j) = \sigma \mu + \Delta x_j \Delta s_j$. Lấy tổng theo $j$ với $\langle \Delta x, \Delta s \rangle = 0$ cho $\mu_+ = \sigma \mu$, và do đó $X_+ S_+ e - \mu_+ e = \Delta X \Delta S e$.
2. Với $\theta = 0.4$ và $n(1 - \sigma)^2 = 0.16$, @prop:ipm-newton-stays-near chặn $\lVert \Delta X \Delta S e \rVert$ bởi $0.1886 \mu$, và lượng này không quá $\theta \sigma \mu = \theta \mu_+$, vì $\sigma \ge 0.6$. Cùng cận đó dọc theo đoạn thẳng từ $(x, s)$ tới $(x_+, s_+)$ giữ mọi tích dương, nên $x_+ > 0$ và $s_+ > 0$.
3. $\sigma^k \le e^{-0.4 k / \sqrt n}$, và lượng này không quá $\varepsilon / \mu_0$ với $k$ như đã nêu.

Cận này tăng như $\sqrt n$, và mỗi bước tốn một hệ tuyến tính. @fig:ipm-short-step cho thấy một lần chạy trên một bài toán với $n = 2$, trong mặt phẳng của các tích $x_j s_j$.

::: figure fig:ipm-short-step {fig=c4-ipm-short-step width=0.75}
Phương pháp bước ngắn trên bài toán "cực tiểu hóa $x_1 + 2 x_2$ với ràng buộc $x_1 + x_2 = 1$, $x \ge 0$", từ $x = (\frac12, \frac12)$, $y = -1$, $s = (2, 3)$. Mỗi điểm là cặp tích $(x_1 s_1, x_2 s_2)$, trên các trục lôgarit. Đường chéo nét đứt là đường trung tâm, và dải tô màu là $\mathcal{N}_2(0.4)$. Phương pháp đi $22$ bước để tới $\mu < 10^{-3}$, và sau bước đầu tiên các điểm nằm gần đường chéo.
:::

Trong thực hành, sự bảo đảm này chậm. Với $\sigma = 1 - 0.4/\sqrt n$, mỗi bước giảm $\mu$ bởi một hệ số nhỏ. Lấy bài toán khẩu phần của Chương 5 ở dạng chuẩn, với $n = 5$. Phương pháp bắt đầu tại điểm của đường trung tâm với $\mu = 1$ và đi $94$ bước để tới $\mu < 10^{-8}$, so với cận $103$ của định lý (`TestShortStep`). @fig:ipm-gap so sánh lần chạy này với phương pháp của mục sau, phương pháp này đi $6$ bước.

::: figure fig:ipm-gap {fig=c4-ipm-gap width=0.8}
Độ đo đối ngẫu $\mu_k$ theo bước $k$ trên bài toán khẩu phần, trên thang lôgarit. Đường thứ nhất là phương pháp bước ngắn từ điểm trung tâm với $\mu = 1$, một đường thẳng có độ dốc $\log \sigma$ với $\sigma = 0.821$. Các điểm được đánh dấu là phương pháp Mehrotra của @sec:ipm-primal-dual từ $x = s = e$, $y = 0$, phương pháp này đạt $\mu \approx 4.9 \cdot 10^{-11}$ trong $6$ bước.
:::

::: check chk:ipm-path-following
Với bài toán của @fig:ipm-short-step, kiểm tra rằng điểm xuất phát nằm trong $\mathcal{N}_2(0.4)$, và tính $\sigma$ và độ đo đối ngẫu sau $10$ bước. Sau đó viết các phương trình @eq:ipm-relaxed-kkt cho bài toán này với các ẩn $x_1$, $x_2$ và $y$.
:::
