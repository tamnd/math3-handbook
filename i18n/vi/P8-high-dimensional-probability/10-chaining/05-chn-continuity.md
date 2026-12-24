---
title: "Quỹ đạo liên tục"
source: content/P8-high-dimensional-probability/10-chaining/05-chn-continuity.md
source_hash: "4cf5b380"
translator: agent
reviewed_by: ""
---

Một tích phân entropy hữu hạn cũng cho các quỹ đạo liên tục. Phần gần $0$ của tích phân này chặn [[modulus-of-continuity|môđun liên tục]].

::: theorem thm:chn-continuity (Bản sửa đổi liên tục và môđun của nó) {lean="none: Mathlib không có điều kiện entropy cho một bản sửa đổi liên tục"}
Cho $(X_t)_{t \in T}$ là một quá trình quy tâm có gia số dưới Gauss đối với $d$ với hằng số $K$, và giả sử $\int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ hữu hạn.

1. Có một bản sửa đổi mà mọi quỹ đạo là hàm liên tục đều trên $T$.
2. Với bản sửa đổi này và với mọi $\delta > 0$
$$ \mathbb{E} \sup_{d(s, t) < \delta} \lvert X_s - X_t \rvert \le 37 K \int_0^\delta \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$ {#eq:chn-modulus}
Nếu @eq:chn-exponential đúng thì có thể thay $37K$ bằng $26$.
:::

Trong phần 2, mỗi chuỗi dẫn từ một điểm đến một lưới bán kính $\delta$. Nếu hai điểm có khoảng cách nhỏ hơn $\delta$ thì các điểm cuối của hai chuỗi trong lưới này cũng gần nhau.

::: proof
*Một cận cho các tập hữu hạn.* Đặt $\Delta = \Delta(T)$. Nếu $\delta \ge \Delta$ thì @eq:chn-two-point mạnh hơn @eq:chn-modulus. Vậy cho $0 < \delta < \Delta$, và cho $F \subseteq T$ hữu hạn. Đặt $r_k = 2^{-k} \delta$ với $k \ge 0$. Cho $U_k$ là một lưới có $M_k = N(T, d, r_k)$ điểm với các hình cầu bán kính $r_k$, và gán cho mỗi $s \in U_k$, $k \ge 1$, một điểm cha trong $U_{k-1}$ có khoảng cách nhỏ hơn $r_{k-1}$. Với $t \in F$, cho $t_m \in U_m$ thỏa mãn $d(t, t_m) < r_m$, và đi theo các điểm cha đến $t_0 \in U_0$. Khi đó
$$ d(t, t_0) < r_m + \sum_{k=1}^m r_{k-1} = r_m + 2\delta - 2 r_m < 2 \delta . $$

*Các chuỗi.* Số lớn nhất trong $M$ số $\lvert X_s - X_{s'} \rvert$ là số lớn nhất trong $2M$ gia số. Vậy theo @eq:chn-links
$$ \mathbb{E} \max_{t \in F} \lvert X_t - X_{t_0} \rvert \le 2 K r_m \sqrt{\log(2 \lvert F \rvert)} + \sum_{k=1}^m 2 K r_{k-1} \sqrt{\log(2 M_k)} . $$
Với $k \ge 1$, ta có $r_k < \Delta/2$, nên $M_k \ge 2$ và $\log(2 M_k) \le 2 \log M_k$. Như trong chứng minh của @thm:chn-dudley, $\sum_{k \ge 1} r_k \sqrt{\log M_k} \le 2 \int_0^{\delta/2} \sqrt{\log N} \, d\varepsilon$. Với $m$ lớn, vế phải không vượt quá $8 \sqrt2 \, K \int_0^{\delta/2} \sqrt{\log N} \, d\varepsilon$ cộng với một số nhỏ tùy ý.

*Các điểm cuối.* Cho $s, t \in F$ với $d(s, t) < \delta$. Khi đó $d(s_0, t_0) < 5\delta$. Có nhiều nhất $M_0^2$ cặp $(s_0, t_0)$, tính theo cả hai thứ tự, nên kỳ vọng của số $\lvert X_{s_0} - X_{t_0} \rvert$ lớn nhất không vượt quá $2K \cdot 5 \delta \sqrt{\log M_0^2} = 10 \sqrt2 \, K \delta \sqrt{\log N(T, d, \delta)} \le 10 \sqrt2 \, K \int_0^\delta \sqrt{\log N} \, d\varepsilon$. Cộng số này với hai lần cận cho các chuỗi, ta được
$$ \mathbb{E} \max_{s, t \in F, \; d(s, t) < \delta} \lvert X_s - X_t \rvert \le 26 \sqrt2 \, K \int_0^\delta \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon , $$ {#eq:chn-modulus-finite}
trong đó $26 \sqrt 2 = 36.8$. Với giả thiết @eq:chn-exponential, $2K$ trở thành $\sqrt2$, và nhân tử là $26$.

*Bản sửa đổi.* Các số $N(T, d, \varepsilon)$ hữu hạn, nên $T$ có một tập con đếm được và trù mật $D$. Cho $\omega(\delta)$ là cận trên đúng của $\lvert X_s - X_t \rvert$ trên các $s, t \in D$ với $d(s, t) < \delta$. Theo sự hội tụ đơn điệu (@thm:mct-monotone), $\mathbb{E} \omega(\delta)$ không vượt quá vế phải của @eq:chn-modulus-finite. Tích phân hữu hạn, nên $\mathbb{E} \omega(\delta) \to 0$ khi $\delta \to 0$. Nhưng $\omega(\delta)$ không tăng khi $\delta$ giảm, nên giới hạn của $\omega(\delta)$ tồn tại với mọi quỹ đạo. Giới hạn này có kỳ vọng $0$, và $\omega(\delta) \to 0$ hầu chắc chắn. Trên biến cố này, quỹ đạo liên tục đều trên $D$, và theo @thm:cmpl-extension, quỹ đạo có một thác triển liên tục đều $\tilde X$ lên $T$, nếu trước đó ta đồng nhất các điểm có khoảng cách $0$. Ngoài biến cố này, đặt $\tilde X = 0$.

Cho $t \in T$ và $s_k \in D$ với $s_k \to t$. Khi đó $X_{s_k} \to \tilde X_t$ hầu chắc chắn, và $X_{s_k} \to X_t$ theo xác suất. Vậy $\tilde X_t = X_t$ hầu chắc chắn, và $\tilde X$ là một bản sửa đổi. Vì các quỹ đạo của $\tilde X$ liên tục, cận trên đúng trong @eq:chn-modulus bằng $\omega(\delta)$ hầu chắc chắn.
:::

## Chuyển động Brown

::: corollary cor:chn-brownian (Môđun của chuyển động Brown) {lean="none: dựa trên thm:chn-continuity"}
Cho $(B_t)$ là một chuyển động Brown. Có các hằng số tuyệt đối $c, C > 0$ sao cho với $0 < \delta \le 1$
$$ c \, \sqrt{\delta \log(e/\delta)} \le \mathbb{E} \max_{s, t \in [0, 1], \; \lvert s - t \rvert \le \delta} \lvert B_s - B_t \rvert \le C \sqrt{\delta \log(e/\delta)} , $$ {#eq:chn-brownian-modulus}
và $C = 37$ là đủ lớn.
:::

::: proof
*Cận trên.* Cho $d(s, t) = \sqrt{\lvert s - t \rvert}$. Theo @eq:chn-line-cover, $N([0, 1], d, \varepsilon) \le \varepsilon^{-2}$ với $\varepsilon \le 1$: với $\varepsilon^2 > \frac12$, vế trái bằng $1$, còn với $\varepsilon^2 \le \frac12$, vế trái không vượt quá $\frac{1}{2\varepsilon^2} + 1 \le \varepsilon^{-2}$. Đặt $\varepsilon = \sqrt\delta \, v$. Căn bậc hai là một hàm lõm và $\int_0^1 \log(1/v) \, dv = 1$, nên
$$ \int_0^{\sqrt\delta} \sqrt{\log N} \, d\varepsilon \le \sqrt\delta \int_0^1 \sqrt{\log(1/\delta) + 2 \log(1/v)} \, dv \le \sqrt{\delta \, ( \log(1/\delta) + 2 )} \le \sqrt{2 \delta \log(e/\delta)} . $$
Theo @eq:chn-modulus với nhân tử $26$, kỳ vọng của cận trên đúng trên các cặp có $\lvert s - t \rvert < \delta$ không vượt quá $26 \sqrt2 \sqrt{\delta \log(e/\delta)}$. Các quỹ đạo liên tục, nên các cặp có $\lvert s - t \rvert = \delta$ không làm thay đổi gì.

*Cận dưới.* Đặt $m = \lfloor 1/\delta \rfloor \ge 1$. Các gia số trên các đoạn $[(i-1)\delta, i \delta]$, $i \le m$, là $\sqrt\delta \, g_i$ với các biến Gauss chuẩn tắc độc lập $g_i$. Theo @prop:sgv-gaussian-maximum, có một hằng số $c_1 > 0$ với $\mathbb{E} \max_{i \le m} \lvert g_i \rvert \ge c_1 \sqrt{\log(em)}$ với mọi $m \ge 1$. Vì $m \ge 1/(2\delta)$ và $\log(e/\delta) \ge 1$, ta có $\log(em) \ge \log(e/\delta) - \log 2 \ge (1 - \log 2) \log(e/\delta)$.
:::

@fig:chn-modulus cho thấy cỡ này trên một quỹ đạo.

::: figure fig:chn-modulus {fig=p8-chn-modulus width=0.95 panels=2}
(a) Một quỹ đạo của chuyển động Brown trên $[0, 1]$. (b) Số $\lvert B_s - B_t \rvert$ lớn nhất với $\lvert s - t \rvert \le \delta$ của quỹ đạo này (các chấm), theo $\delta$. Đường cong nét liền là $\sqrt{2 \delta \log(1/\delta)}$ và đường nét đứt là $\sqrt\delta$. Cả hai trục có thang lôgarit.
:::

## Một tổng ngẫu nhiên các hàm cosin

::: example ex:chn-cosines (Các hệ số $1/k$)
Cho $g_1, g_2, \ldots$ là các biến Gauss chuẩn tắc độc lập, và với $t \in [0, 2\pi]$, đặt
$$ X_t = \sum_{k=1}^\infty \frac{g_k}{k} \cos kt . $$
Với mỗi $t$, chuỗi này hội tụ trong $L^2$, và $(X_t)$ là một quá trình Gauss quy tâm. Nhưng $\sum \frac1k \lvert g_k \rvert = \infty$ hầu chắc chắn, nên ta cần một lập luận để có các quỹ đạo liên tục. Với $h = \lvert s - t \rvert$, ta có $\lvert \cos ks - \cos kt \rvert \le 2 \lvert \sin(kh/2) \rvert$, do đó
$$ d(s, t)^2 \le \sum_{k=1}^\infty \frac{4 \sin^2(kh/2)}{k^2} = \sum_{k=1}^\infty \frac{2 (1 - \cos kh)}{k^2} = \pi h - \frac{h^2}{2} \le \pi h . $$
Tổng cuối là chuỗi Fourier của một parabol. Vậy $N([0, 2\pi], d, \varepsilon) \le \pi^2/\varepsilon^2 + 1$, tích phân entropy hữu hạn, và quá trình có một bản sửa đổi với các quỹ đạo liên tục. Theo @eq:chn-modulus, các gia số của quá trình trên một khoảng cách $h$ không vượt quá cỡ $\sqrt{h \log(1/h)}$, như với chuyển động Brown. @exr:chn-cosines xét các hệ số khác.
:::

## Mômen thay cho đuôi {#sec:chn-p4-link link=P4}

P4 chứng minh tính liên tục từ các mômen: nếu $\mathbb{E} \lvert X_s - X_t \rvert^p \le C \lvert s - t \rvert^{1+b}$ với $b > 0$ thì có một bản sửa đổi liên tục (@thm:bmc-kolmogorov-chentsov, với $\alpha = p$ và $\beta = b$). Khi $1 + b \le p$, đây cũng là phương pháp xâu chuỗi, với khoảng cách $\lvert s - t \rvert^{(1+b)/p}$ và với $N^{1/p}$ thay cho $\sqrt{\log N}$ (@exr:chn-moments). Với chuyển động Brown, các mômen chỉ cho các bậc Hölder nhỏ hơn $\frac12$. P4 cũng có hằng số chính xác cho @eq:chn-brownian-modulus: theo @thm:bpth-levy-modulus, tỉ số của môđun và $\sqrt{2\delta \log(1/\delta)}$ tiến tới $1$ hầu chắc chắn khi $\delta \to 0$.

::: check chk:chn-continuity
1. Với quá trình $(Y_t)$ của @ex:chn-bad-version, ta có thể lấy hằng số $K$ nhỏ tùy ý. Khi đó @thm:chn-continuity cho bản sửa đổi nào?
2. Một quá trình quy tâm trên $[0, 1]$ thỏa mãn @eq:chn-exponential với $d(s, t) = \lvert s - t \rvert^{1/10}$. Quá trình này có một bản sửa đổi liên tục không?
3. Vì sao giới hạn của $\omega(\delta)$ bằng $0$ hầu chắc chắn, nếu ta chỉ biết rằng kỳ vọng của $\omega(\delta)$ tiến tới $0$?
:::
