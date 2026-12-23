---
title: Môđun liên tục Lévy
source: content/P4-stochastic-processes/11-brownian-paths/03-bpth-modulus.md
source_hash: "e994e633"
translator: agent
reviewed_by: ""
---

Đặt
$$ g(h) = \sqrt{2 h \log(1/h)} , \qquad 0 < h < 1 . $$ {#eq:bpth-g}
Trên $(0, 1/e)$ hàm $g$ tăng, vì đạo hàm của $h \log(1/h)$ là $\log(1/h) - 1$. Ta cần đuôi Gauss từ cả hai phía.

::: lemma lem:bpth-tails (Đuôi Gauss từ hai phía)
Cho $Z \sim N(0, 1)$ với mật độ $\varphi$. Với $x > 0$,
$$ \frac{x}{1 + x^2} \, \varphi(x) \le \mathbb{P}(Z \ge x) \le \frac{\varphi(x)}{x} . $$
Đặc biệt, với $x \ge 1$ ta có $\mathbb{P}(Z \ge x) \ge \varphi(x) / (2x)$ và $2 \, \mathbb{P}(Z \ge x) \le e^{-x^2/2}$.
:::

::: proof
Cận trên chính là @prop:brown-gaussian-tail. Đạo hàm của $\varphi(u)/u$ là $-\varphi(u) (1 + u^{-2})$, nên
$$ \frac{\varphi(x)}{x} = \int_x^\infty \varphi(u) \Big(1 + \frac{1}{u^2}\Big) \, du \le \Big(1 + \frac{1}{x^2}\Big) \, \mathbb{P}(Z \ge x) , $$
và đó là cận dưới. Với $x \ge 1$ ta dùng $1 + x^2 \le 2x^2$ và $2 / \sqrt{2\pi} < 1$.
:::

::: lean lem:bpth-tails
:::

Câu trả lời cho câu hỏi thứ nhất của @sec:bpth-opening là **định lý môđun liên tục Lévy**.

::: theorem thm:bpth-levy-modulus (Môđun liên tục Lévy) {lean="none: môđun liên tục Lévy cần một lập luận nhị phân dài dựa trên các cận đuôi Gauss, mà Lean chưa có"}
Cho $B$ là một chuyển động Brown. Hầu chắc chắn
$$ \lim_{h \downarrow 0} \; \sup_{0 \le t \le 1 - h} \frac{\lvert B_{t+h} - B_t \rvert}{g(h)} = 1 \qquad \text{và} \qquad \lim_{h \downarrow 0} \; \sup_{\substack{0 \le s < t \le 1 \\ t - s \le h}} \frac{\lvert B_t - B_s \rvert}{g(h)} = 1 . $$
:::

::: proof
Gọi $\omega(h)$ là giá trị lớn nhất của $\lvert B_t - B_s \rvert$ trên các $s, t \in [0, 1]$ với $\lvert t - s \rvert \le h$, và $M(h)$ là giá trị lớn nhất khi $\lvert t - s \rvert = h$. Vậy $M(h) \le \omega(h)$. Cho $0 < \varepsilon < 1$. Ta chứng minh rằng hầu chắc chắn $\omega(h) \le (1 + 2\varepsilon) g(h)$ và $M(h) \ge (1 - 2\varepsilon) g(h)$ với mọi $h$ đủ nhỏ. Hai giới hạn suy ra từ điều này khi lấy $\varepsilon = \frac1k$, $k = 2, 3, \ldots$, ngoài một biến cố không đáng kể.

*Bước 1: các thời điểm lưới.* Chọn $\delta \in (0, \frac12)$ sao cho $(1 - \delta)(1 + \varepsilon)^2 > 1 + \delta$. Với $n \ge 2$, gọi $K_n$ là tập các cặp $0 \le i < j \le 2^n$ với $k = j - i \le 2^{n\delta}$. Có nhiều nhất $2^n \cdot 2^{n\delta}$ cặp. Với một cặp, @lem:bpth-tails cho
$$ \begin{aligned} \mathbb{P}\Big( \lvert B_{j 2^{-n}} - B_{i 2^{-n}} \rvert > (1 + \varepsilon) \, g(k 2^{-n}) \Big) &= 2 \, \mathbb{P}\Big( Z > (1 + \varepsilon) \sqrt{2 \log(2^n / k)} \Big) \\ &\le \Big(\frac{k}{2^n}\Big)^{(1 + \varepsilon)^2} \le 2^{-n (1 - \delta)(1 + \varepsilon)^2} . \end{aligned} $$
Bổ đề áp dụng được, vì $2 \log(2^n/k) \ge 2 n (1 - \delta) \log 2 \ge n \log 2 \ge 1$. Tổng các cận này trên $K_n$ không vượt quá $2^{n (1 + \delta) - n (1 - \delta)(1 + \varepsilon)^2}$, và tổng theo $n$ của chúng hữu hạn. Theo @thm:borel-cantelli-first, hầu chắc chắn tồn tại một $N$ sao cho
$$ \lvert B_{j 2^{-n}} - B_{i 2^{-n}} \rvert \le (1 + \varepsilon) \, g\big((j - i) 2^{-n}\big) \qquad \text{với mọi } n \ge N \text{ và } (i, j) \in K_n . $$ {#eq:bpth-grid-pairs}
Trường hợp $j = i + 1$ chặn mỗi bước ở mức $l \ge N$ bởi $2 g(2^{-l})$.

*Bước 2: mọi thời điểm.* Cố định một quỹ đạo thỏa @eq:bpth-grid-pairs. Cho $0 \le s < t \le 1$, cho $h = t - s$ nhỏ, và chọn $n$ sao cho
$$ 2^{-(n+1)(1 - \delta)} \le h < 2^{-n (1 - \delta)} . $$
Gọi $i 2^{-n}$ là thời điểm lưới nhỏ nhất không trước $s$, và $j 2^{-n}$ là thời điểm lưới lớn nhất không sau $t$. Nếu $h$ nhỏ thì $n \ge N$ và $h 2^n \ge 2^{n\delta - 1} \ge 2$, nên $i < j$ và $j - i \le h 2^n < 2^{n\delta}$. Vậy $(i, j) \in K_n$. Vì $g$ tăng gần $0$, số gia giữa hai thời điểm lưới này không vượt quá $(1 + \varepsilon) g(h)$.

Với $l \ge n$, gọi $s_l$ là bội nhỏ nhất của $2^{-l}$ thỏa $s_l \ge s$. Khi đó $s_n = i 2^{-n}$, $s_l \downarrow s$, và $s_l - s_{l+1}$ bằng $0$ hoặc $2^{-(l+1)}$. Do quỹ đạo liên tục,
$$ \lvert B_{s_n} - B_s \rvert \le \sum_{l > n} 2 g(2^{-l}) \le 14 \, g(2^{-n}) . $$
Với bước cuối, để ý rằng $g(2^{-l-1}) / g(2^{-l}) = \sqrt{(l+1)/(2l)} \le \sqrt{3/4}$ khi $l \ge 2$, nên tổng các $g(2^{-l})$ trên $l > n$ không vượt quá $7 g(2^{-n})$. Cận tương tự đúng ở đầu mút $t$. Vậy
$$ \lvert B_t - B_s \rvert \le (1 + \varepsilon) \, g(h) + 28 \, g(2^{-n}) . $$
Bây giờ $g(2^{-n})^2 = 2 n 2^{-n} \log 2$, và $g(h)^2 = 2h \log(1/h) \ge 2^{-n(1 - \delta)} \, n (1 - \delta) \log 2$, vì $h \ge \frac12 2^{-n(1 - \delta)}$. Do đó $g(2^{-n})^2 / g(h)^2 \le 2 \cdot 2^{-n\delta} / (1 - \delta)$, đại lượng này dần về $0$ khi $h \downarrow 0$. Từ đó $\lvert B_t - B_s \rvert \le (1 + 2\varepsilon) g(t - s)$ với mọi $s < t$ trong $[0, 1]$ thỏa $t - s \le h_0$, trong đó $h_0$ phụ thuộc vào quỹ đạo. Vì $g$ tăng gần $0$, ta có $\omega(h) \le (1 + 2\varepsilon) g(h)$ với mọi $h$ đủ nhỏ.

*Bước 3: cận dưới với $h = \frac1m$.* Có $m$ số gia $B_{(k+1)/m} - B_{k/m}$, $0 \le k < m$, độc lập và có phân phối $N(0, \frac1m)$. Đặt $x_m = (1 - \varepsilon) \sqrt{2 \log m}$ và $p_m = \mathbb{P}(Z > x_m)$. Nếu $m$ lớn thì $x_m \ge 1$, và @lem:bpth-tails cho
$$ m \, p_m \ge \frac{m}{2 \sqrt{2\pi} \, x_m} \, m^{-(1 - \varepsilon)^2} \ge m^{\varepsilon/2} , $$
vì $1 - (1 - \varepsilon)^2 \ge \varepsilon$. Vậy
$$ \mathbb{P}\Big( M\big(\tfrac1m\big) \le (1 - \varepsilon) \, g\big(\tfrac1m\big) \Big) \le (1 - p_m)^m \le e^{-m p_m} \le e^{-m^{\varepsilon/2}} . $$
Các số này có tổng hữu hạn. Theo bổ đề Borel-Cantelli thứ nhất, hầu chắc chắn với mọi $m$ đủ lớn có một bước từ $\frac{k}{m}$ đến $\frac{k+1}{m}$ lớn hơn $(1 - \varepsilon) g(\frac1m)$.

*Bước 4: cận dưới với mọi $h$.* Cho $\frac{1}{m+1} < h \le \frac1m$, và lấy bước của Bước 3 ứng với $m$ này. Với $t = \frac{k}{m}$ ta có $t + h \le 1$, và $t + h$ cách $\frac{k+1}{m}$ không quá $\frac1m - \frac{1}{m+1} \le \frac{1}{m^2}$. Theo Bước 2, với mọi $m$ đủ lớn,
$$ M(h) \ge \lvert B_{t+h} - B_t \rvert \ge (1 - \varepsilon) \, g\big(\tfrac1m\big) - \omega\big(\tfrac{1}{m^2}\big) \ge (1 - \varepsilon) \, g(h) - 3 \, g\big(\tfrac{1}{m^2}\big) . $$
Ở đây $g(m^{-2}) = 2 \sqrt{\log m} / m$, và $g(h) \ge g(\frac{1}{m+1}) = \sqrt{2 \log(m+1) / (m+1)}$. Vậy số hạng cuối nhỏ hơn $\varepsilon g(h)$ với mọi $m$ đủ lớn.
:::

Cận trên là đều: một $h_0$ ngẫu nhiên dùng được cho mọi cặp $s, t$. Một cận tại từng cặp cố định chỉ cần cỡ $\sqrt h$. Thừa số $\sqrt{\log(1/h)}$ là cái giá phải trả để chọn chỗ tệ nhất trong khoảng $1/h$ vị trí.

@fig:bpth-modulus so sánh định lý với năm quỹ đạo mô phỏng. Thương không dần về $1$ nhanh.

::: figure fig:bpth-modulus {fig=p4-bpth-modulus width=1.0 panels=2}
Số gia lớn nhất $M(h)$ trên các thời điểm lưới của năm quỹ đạo mô phỏng với $2^{20}$ bước, từ các hạt giống numpy $1$ đến $5$, tại $h = 2^{-j}$ với $j = 2, \ldots, 20$. (a) $M(h) / \sqrt h$ theo $j$, cùng dự đoán $\sqrt{2 \log(1/h)}$ là đường nét đứt. (b) Thương $M(h) / g(h)$. Với $10 \le j \le 18$, mọi giá trị nằm giữa $0.93$ và $1.23$.
:::

::: example ex:bpth-disjoint (Giới hạn chậm đến mức nào?)
Chỉ lấy $n = 1/h$ bước rời nhau. Giá trị lớn nhất của $\lvert \text{bước} \rvert / \sqrt h$ không vượt quá $x$ với xác suất $(1 - 2 \, \mathbb{P}(Z > x))^n$. Xác suất này bằng $\frac12$ tại $x = 4.972$ khi $n = 2^{20}$, so với dự đoán $\sqrt{2 \log n} = 5.266$. Thương là $0.944$, gần với $0.933$ ở hàng cuối của bảng trong @sec:bpth-opening. Với $n = 2^{100}$ thương vẫn là $0.983$. Sai số chỉ giảm như $\log \log n / \log n$ (@exr:bpth-median). Với $h = 2^{-16}$ và các cửa sổ chồng nhau, phép thử Go tìm được các thương giữa $0.952$ và $1.147$ trên $100$ quỹ đạo với $2^{20}$ bước.
:::

Có những thời điểm ngẫu nhiên tại đó quỹ đạo di chuyển nhanh như $g$ dọc theo một dãy $h \downarrow 0$ (@exr:bpth-levy1948). Tại một thời điểm cố định nó chậm hơn, và mục sau cho biết nó nhanh đến đâu ở đó.

::: check chk:bpth-modulus
1. Tính $g(10^{-6})$ và so sánh với cỡ điển hình $10^{-3}$ của số gia.
2. Vì sao định lý kéo theo rằng không quỹ đạo nào của $B$, ngoài một biến cố không đáng kể, liên tục Hölder bậc $\frac12$ trên $[0, 1]$?
3. Bước nào của chứng minh dùng tính độc lập của các số gia, và bước nào dùng tính liên tục của quỹ đạo?
:::
