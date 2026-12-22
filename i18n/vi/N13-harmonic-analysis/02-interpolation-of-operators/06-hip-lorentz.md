---
title: "Các không gian Lorentz"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/06-hip-lorentz.md
source_hash: "9c64d1ef"
translator: agent
reviewed_by: ""
---

Chuẩn mạnh và chuẩn yếu $L^p$ của $f$ chỉ phụ thuộc vào $d_f$. Vậy ta có thể thay $f$ bằng một hàm giảm trên nửa đường thẳng, có các tập mức cùng độ lớn.

::: definition def:hip-rearrangement (Bản sắp xếp lại giảm) {lean="none: Mathlib has no rearrangement of functions"}
Cho $\mu$ là $\sigma$-hữu hạn và $f$ là một hàm đo được trên $X$. **Bản sắp xếp lại giảm** của $f$ là hàm
$$ f^*(t) = \inf \{ \alpha \ge 0 : d_f(\alpha) \le t \} \qquad (t > 0) , $$
với $\inf \emptyset = \infty$.
:::

Trong @fig:hip-rearrangement hàm $f$ có một đỉnh cao $2$ trên $[0, 2]$ và một đỉnh cao $1$ trên $[\frac52, \frac92]$. Vậy $d_f(\alpha) = (2 - \alpha) + (2 - 2\alpha)$ với $\alpha \le 1$ và $d_f(\alpha) = 2 - \alpha$ với $1 \le \alpha \le 2$. Hàm ngược là $f^*(t) = 2 - t$ với $t \le 1$ và $f^*(t) = \frac{4 - t}{3}$ với $1 \le t \le 4$.

::: figure fig:hip-rearrangement {fig=n13-hip-rearrangement width=0.95}
Một hàm $f$ có hai đỉnh và bản sắp xếp lại $f^*$ của nó. Ở mỗi độ cao, hai tập mức có cùng độ dài. Ở độ cao $\frac12$ độ dài này là $\frac32 + 1 = \frac52$.
:::

::: proposition prop:hip-rearrangement (Các quy tắc cho bản sắp xếp lại) {lean="none: Mathlib has no rearrangement of functions"}
Cho $f, g$ đo được, $\alpha \ge 0$ và $s, t > 0$.

1. Ta có $f^*(t) > \alpha$ khi và chỉ khi $d_f(\alpha) > t$. Vậy $f$ và $f^*$ có cùng hàm phân phối, và $\lVert f \rVert_p = \lVert f^* \rVert_{L^p(0, \infty)}$ với $1 \le p \le \infty$.
2. Ta có $\sup_{t > 0} t^{1/p} f^*(t) = \lVert f \rVert_{p,\infty}$ với $1 \le p < \infty$.
3. Ta có $(f + g)^*(s + t) \le f^*(s) + g^*(t)$.
4. Ta có $\int_X |f g| \, d\mu \le \int_0^\infty f^*(t) \, g^*(t) \, dt$.
:::

::: proof
1. Nếu $\alpha_k$ giảm tới $\alpha$, thì các tập $\{ |f| > \alpha_k \}$ tăng tới $\{ |f| > \alpha \}$. Vậy $d_f$ liên tục phải, và nó giảm. Do đó $\{ \alpha \ge 0 : d_f(\alpha) \le t \}$ rỗng hoặc là nửa đường thẳng đóng $[f^*(t), \infty)$. Đây là khẳng định thứ nhất. Vậy $\{ t : f^*(t) > \alpha \}$ là khoảng $(0, d_f(\alpha))$, và các chuẩn bằng nhau theo công thức bánh nhiều tầng.

2. Nếu $t < d_f(\alpha)$, thì $t^{1/p} f^*(t) \ge \alpha t^{1/p}$, và $t \to d_f(\alpha)$ cho “$\ge$”. Nếu $\alpha < f^*(t)$, thì $d_f(\alpha) > t$ và $\alpha \, d_f(\alpha)^{1/p} \ge \alpha t^{1/p}$, và $\alpha \to f^*(t)$ cho “$\le$”.

3. Cho $a = f^*(s)$ và $b = g^*(t)$ hữu hạn. Tập $\{ |f + g| > a + b \}$ nằm trong $\{ |f| > a \} \cup \{ |g| > b \}$, nên độ đo của nó không quá $s + t$.

4. Theo định lý Tonelli $\int |fg| \, d\mu = \int_0^\infty \! \int_0^\infty \mu\big( \{ |f| > \alpha \} \cap \{ |g| > \beta \} \big) \, d\alpha \, d\beta$. Hàm dưới dấu tích phân không quá $\min(d_f(\alpha), d_g(\beta))$. Đây là độ dài của $\{ f^* > \alpha \} \cap \{ g^* > \beta \}$, vì cả hai khoảng đều bắt đầu tại $0$. Cùng công thức đó, áp dụng cho $f^*$ và $g^*$, kết thúc chứng minh.
:::

Theo phần 1 và phần 2, chuẩn mạnh và chuẩn yếu là hai chuẩn của $t^{1/p} f^*(t)$ đối với độ đo $\frac{dt}{t}$. Giữa chúng có cả một thang.

::: definition def:hip-lorentz (Không gian Lorentz) {lean="none: Mathlib has no Lorentz spaces"}
Cho $1 \le p < \infty$ và $1 \le q \le \infty$. **Không gian Lorentz** $L^{p,q}(\mu)$ là tập các hàm đo được $f$ mà với chúng
$$ \lVert f \rVert_{p,q} = \Big( \int_0^\infty \big( t^{1/p} f^*(t) \big)^q \, \frac{dt}{t} \Big)^{1/q} \quad (q < \infty) , \qquad \lVert f \rVert_{p,\infty} = \sup_{t > 0} t^{1/p} f^*(t) $$
hữu hạn.
:::

Vậy $L^{p,p} = L^p$ với cùng chuẩn, và $L^{p,\infty}$ là $L^p$ yếu.

::: proposition prop:hip-lorentz (Số mũ thứ hai) {lean="none: Mathlib has no Lorentz spaces"}
Cho $1 \le p < \infty$.

1. Ta có $\lVert 1_E \rVert_{p,q} = (\frac pq)^{1/q} \mu(E)^{1/p}$ với $q < \infty$, và $\lVert 1_E \rVert_{p,\infty} = \mu(E)^{1/p}$.
2. Nếu $1 \le q_1 < q_2 \le \infty$, thì $\lVert f \rVert_{p,q_2} \le (\frac{q_1}{p})^{\frac{1}{q_1} - \frac{1}{q_2}} \lVert f \rVert_{p,q_1}$. Vậy $L^{p,q_1} \subseteq L^{p,q_2}$.
3. Ta có $\lVert f + g \rVert_{p,q} \le 2^{1/p} \big( \lVert f \rVert_{p,q} + \lVert g \rVert_{p,q} \big)$.
:::

::: proof
1. Ở đây $f^* = 1_{(0, \mu(E))}$, và $\int_0^{\mu(E)} t^{q/p - 1} \, dt = \frac pq \mu(E)^{q/p}$.

2. Vì $f^*$ giảm, với mỗi $t > 0$
$$ \big( t^{1/p} f^*(t) \big)^{q_1} = \frac{q_1}{p} \int_0^t \big( s^{1/p} f^*(t) \big)^{q_1} \frac{ds}{s} \le \frac{q_1}{p} \lVert f \rVert_{p,q_1}^{q_1} . $$
Đây là trường hợp $q_2 = \infty$. Với $q_2 < \infty$ ta viết $(t^{1/p} f^*)^{q_2} = (t^{1/p} f^*)^{q_2 - q_1} (t^{1/p} f^*)^{q_1}$ và chặn thừa số thứ nhất bởi $\lVert f \rVert_{p,\infty}^{q_2 - q_1}$.

3. Theo phần 3 của @prop:hip-rearrangement, $(f + g)^*(t) \le f^*(\frac t2) + g^*(\frac t2)$. Ta dùng bất đẳng thức Minkowski trong $L^q(\frac{dt}{t})$ và thế $t = 2s$, và phép thế này cho thừa số $2^{1/p}$.
:::

Phần 3 có thêm một thừa số. Với $1 \le q \le p$ bất đẳng thức tam giác đúng mà không cần nó, nhưng với $q > p$ bất đẳng thức tam giác có thể sai. Vậy nói chung $\lVert \cdot \rVert_{p,q}$ chỉ là một tựa chuẩn. Chứng minh sau đây tránh các tổng vô hạn trong $L^{p,q}$.

::: example ex:hip-lorentz (Một lũy thừa chỉ thuộc $L^p$ yếu)
Trên $\mathbb{R}^n$ cho $f(x) = |x|^{-n/p}$. Khi đó $\{ |f| > \alpha \}$ là hình cầu bán kính $\alpha^{-p/n}$, nên $d_f(\alpha) = \omega_n \alpha^{-p}$ và $f^*(t) = (\omega_n / t)^{1/p}$. Vậy $t^{1/p} f^*(t) = \omega_n^{1/p}$, và $f$ thuộc $L^p$ yếu. Nhưng nó không thuộc $L^{p,q}$ nào với $q < \infty$, vì $\int_0^\infty \frac{dt}{t} = \infty$.
:::

## Các toán tử mà ta chỉ biết trên hàm chỉ thị

Với một số toán tử, ta chỉ chặn được $T 1_E$. Như vậy đã đủ chưa?

::: definition def:hip-restricted (Kiểu yếu hạn chế) {lean="none: Mathlib has no notion of weak type on indicator functions"}
Cho $T$ là một ánh xạ tuyến tính từ $S(\mu)$ vào các hàm đo được trên $Y$. Với $1 \le p, q \le \infty$, toán tử $T$ có **kiểu yếu hạn chế** $(p, q)$ với hằng số $M$ nếu $\lVert T 1_E \rVert_{q,\infty} \le M \mu(E)^{1/p}$ với mỗi tập $E$ có độ đo hữu hạn.
:::

Kiểu yếu $(p, q)$ kéo theo kiểu yếu hạn chế $(p, q)$ với cùng hằng số.

::: theorem thm:hip-restricted (Nội suy các kiểu yếu hạn chế) {lean="none: new; Mathlib has no interpolation theorem for operators"}
Cho $\mu$ và $\nu$ là $\sigma$-hữu hạn. Cho $T$ tuyến tính trên $S(\mu)$, có kiểu yếu hạn chế $(p_0, q_0)$ với hằng số $M_0$ và $(p_1, q_1)$ với hằng số $M_1$, ở đó $1 \le p_0, p_1 \le \infty$, $1 < q_0, q_1 \le \infty$, $p_0 \ne p_1$ và $q_0 \ne q_1$. Với $0 < \theta < 1$ cho $p$ và $q$ như trong @eq:hip-theta, và giả sử $p \le q$. Khi đó có một hằng số $C$ chỉ phụ thuộc vào $p_0, q_0, p_1, q_1$ và $\theta$ với
$$ \lVert Tf \rVert_q \le C M_0^{1-\theta} M_1^{\theta} \lVert f \rVert_p \qquad (f \in S(\mu)) . $$
Vậy $T$ có đúng một mở rộng thành một toán tử bị chặn từ $L^p(\mu)$ đến $L^q(\nu)$.
:::

Chứng minh cắt $f$ và một hàm thử thành các mảnh gần với những bội của các hàm chỉ thị. Mỗi cặp mảnh có hai cận. Tiêu chuẩn Schur cộng các cận tốt hơn.

::: proof
Vì $p_0 \ne p_1$ và $q_0 \ne q_1$, ta có $1 < p < \infty$ và $1 < q < \infty$. Nếu một $M_j$ bằng $0$, thì giả thiết đúng với mỗi hằng số $\varepsilon > 0$ thay cho nó, và cho $\varepsilon \to 0$ trong cận thu được, ta có $Tf = 0$. Vậy ta có thể giả sử $M_0, M_1 > 0$.

*Bước 1: hai hàm chỉ thị.* Cho $E$ và $F$ có độ đo hữu hạn. Theo phần 4 và phần 2 của @prop:hip-rearrangement, với $1_F^* = 1_{(0, \nu(F))}$,
$$ \int_F |T 1_E| \, d\nu \le \int_0^{\nu(F)} (T 1_E)^*(t) \, dt \le M_j \mu(E)^{1/p_j} \int_0^{\nu(F)} t^{-1/q_j} \, dt = K_j \, \mu(E)^{1/p_j} \nu(F)^{1/q_j'} , $$
ở đó $K_j = q_j' M_j$. Tích phân cuối hữu hạn vì $q_j > 1$. Vậy $Tf$ khả tích trên mỗi tập có độ đo hữu hạn, với mỗi $f \in S(\mu)$.

*Bước 2: các hàm giữa $0$ và $1$.* Cho $\varphi$ là một hàm đơn giản với $0 \le \varphi \le 1$ và $\varphi = 0$ ngoài $E$, và cho $\psi$ là một hàm như vậy với $F$. Nếu $0 = c_0 < c_1 < \dots < c_m \le 1$ là số $0$ và các giá trị của $\varphi$, thì $\varphi = \sum_i (c_i - c_{i-1}) 1_{\{\varphi \ge c_i\}}$. Tổng các hệ số không quá $1$. Điều tương tự đúng với $\psi$. Theo tính tuyến tính và Bước 1, $\big| \int_Y (T\varphi) \psi \, d\nu \big| \le K_j \, \mu(E)^{1/p_j} \nu(F)^{1/q_j'}$ với $j = 0, 1$.

*Bước 3: các mảnh.* Cho $f \in S(\mu)$ với $f \ge 0$. Với $k \in \mathbb{Z}$ đặt $E_k = \{ f^*(2^{k+1}) < f \le f^*(2^k) \}$. Theo định nghĩa của $f^*$, $\mu(E_k) \le d_f(f^*(2^{k+1})) \le 2^{k+1}$. Hàm $f^*$ bằng $\lVert f \rVert_\infty$ ở gần $t = 0$, và nó bằng $0$ với $t \ge \mu\{ f \ne 0 \}$. Vậy chỉ có hữu hạn $E_k$ khác rỗng, và hầu khắp nơi $f = \sum_k f^*(2^k) \, \varphi_k$ với các hàm đơn giản $0 \le \varphi_k \le 1_{E_k}$. Đặt $a_k = 2^{k/p} f^*(2^k)$. Vì $f^*$ giảm, $2^{k-1} f^*(2^k)^p \le \int_{2^{k-1}}^{2^k} (f^*)^p \, dt$, và tổng theo $k$ cho $\lVert a \rVert_{\ell^p} \le 2^{1/p} \lVert f \rVert_p$. Tương tự, ta viết $h \in S(\nu)$, $h \ge 0$, thành $h = \sum_l h^*(2^l) \psi_l$, và $b_l = 2^{l/q'} h^*(2^l)$ có $\lVert b \rVert_{\ell^{q'}} \le 2^{1/q'} \lVert h \rVert_{q'}$.

*Bước 4: ước lượng nhân.* Theo Bước 2, với $L_j = 2^{1/p_j + 1/q_j'} K_j$,
$$ \Big| \int_Y (Tf) \, h \, d\nu \Big| \le \sum_{k, l} a_k b_l N(k, l) , \qquad N(k, l) = \min_{j = 0, 1} L_j \, 2^{k (\frac{1}{p_j} - \frac1p) + l (\frac{1}{q_j'} - \frac{1}{q'})} . $$
Đặt $a = \frac{1}{p_0} - \frac{1}{p_1}$, $b = \frac{1}{q_1} - \frac{1}{q_0}$ và $w = ak + bl$. Theo @eq:hip-theta số mũ là $\theta w$ với $j = 0$ và $-(1 - \theta) w$ với $j = 1$. Chọn số thực $w_0$ với $2^{w_0} = L_1 / L_0$. Tại $w = w_0$ cả hai số mà ta lấy giá trị nhỏ nhất đều là $L = L_0^{1-\theta} L_1^\theta$. Vậy $N(k, l) \le L \, 2^{-\eta |ak + bl - w_0|}$ với $\eta = \min(\theta, 1 - \theta)$. Ở đây $a$ và $b$ khác $0$. Với $l$ cố định, các số $ak + bl - w_0$ với $k \in \mathbb{Z}$ cách nhau $|a|$, nên $\sum_k N(k, l) \le L D_a$ với $D_a = 2 / (1 - 2^{-\eta |a|})$. Với $k$ cố định, tổng theo $l$ không quá $L D_b$.

*Bước 5: tổng.* Theo @prop:hip-schur với các độ đo đếm và $u = v = 1$, ma trận $N$ có chuẩn không quá $LD$ trên $\ell^p$, với $D = \max(D_a, D_b)$. Vậy tổng kép không quá $L D \lVert a \rVert_{\ell^p} \lVert b \rVert_{\ell^{p'}}$. Vì $p \le q$, ta có $q' \le p'$ và $\lVert b \rVert_{\ell^{p'}} \le \lVert b \rVert_{\ell^{q'}}$. Kết hợp lại,
$$ \Big| \int_Y (Tf) \, h \, d\nu \Big| \le 2^{1/p + 1/q'} L D \, \lVert f \rVert_p \lVert h \rVert_{q'} \qquad (f, h \ge 0) . $$
Một $f \in S(\mu)$ phức là một tổ hợp của bốn hàm loại này với các hệ số $1, -1, i, -i$, và không hàm nào trong đó có chuẩn lớn hơn. Điều tương tự đúng với $h$. Vì thế ta mất một thừa số không quá $16$. Bây giờ @lem:hip-converse cho cận đó với $C = 16 \cdot 4^{1/p + 1/q'} D \, (q_0')^{1-\theta} (q_1')^{\theta}$. Vì $S(\mu)$ trù mật trong $L^p(\mu)$, ta suy ra khẳng định về mở rộng.
:::

Nếu $T$ cũng là một toán tử bị chặn trên một $L^r(\mu)$ nào đó với $r < \infty$, thì mở rộng trùng với nó trên $L^p \cap L^r$ (@rem:hip-extension). Với $q_j = 1$ hàm $T 1_E$ có thể không khả tích, và Bước 1 không còn đúng. Theo @ex:hip-limits, các điều kiện $q_0 \ne q_1$ và $p \le q$ là cần thiết.

::: check chk:hip-lorentz
1. Cho $f = 3 \cdot 1_{[0, 1]} + 1_{[5, 7]}$ trên đường thẳng. Tìm $f^*$, $\lVert f \rVert_{1,\infty}$ và $\lVert f \rVert_1$.
2. Với những $q$ nào thì hàm $x^{-1/2} 1_{(0,1)}(x)$ thuộc $L^{2,q}(0, \infty)$?
3. Một toán tử tuyến tính có kiểu yếu hạn chế $(2, 2)$ và $(4, 4)$. Với những $p$ nào nó bị chặn trên $L^p$?
:::
