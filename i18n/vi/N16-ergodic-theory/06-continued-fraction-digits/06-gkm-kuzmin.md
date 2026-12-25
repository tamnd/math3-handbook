---
title: "Bài toán Gauss"
source: content/N16-ergodic-theory/06-continued-fraction-digits/06-gkm-kuzmin.md
source_hash: "2fbd33cf"
translator: agent
reviewed_by: ""
---

Gauss đặt một câu hỏi khác: nếu $x$ là ngẫu nhiên với phân phối đều, thì phân phối của $G^n x$ tại một thời điểm cố định $n$ là gì? Với $n$ lớn nó phải gần $\mu$. Hiệu lớn nhất theo $t$ giữa $m\{ x : G^n x < t \}$ và $\log_2(1 + t)$ là:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- | --- |
| sai số lớn nhất | 0.0861 | 0.0305 | 0.0087 | 0.0027 | 0.0008 | 0.0002 |

Mỗi sai số bằng khoảng $0.3$ lần sai số đứng trước.

## Toán tử ứng với hàm hằng

Theo @prop:mps-transfer phân phối của $G^n x$ có mật độ $\mathcal{L}^n g$, nếu phân phối của $x$ có mật độ $g$. Gọi $\rho$ là mật độ của $\mu$. Ta làm việc với $f = \frac{g}{\rho}$, mật độ đối với $\mu$, và giới hạn của nó phải là hằng số $1$. Vậy ta dùng toán tử chuẩn hóa $Pf = \frac{1}{\rho} \mathcal{L}(\rho f)$. Các nghịch ảnh của $x$ là $\frac{1}{k + x}$, và điều này cho
$$ Pf(x) = \sum_{k=1}^\infty \pi_k(x) \, f\Big( \frac{1}{k + x} \Big) , \qquad \pi_k(x) = \frac{1 + x}{(k + x)(k + 1 + x)} . $$ {#eq:gkm-operator}
Các trọng số đều dương, và
$$ \pi_1 + \dots + \pi_k = \frac{k}{k + 1 + x} . $$ {#eq:gkm-weights}
Điều này suy ra bằng quy nạp. Vậy tổng của mọi trọng số là $1$, và $Pf(x)$ là một trung bình của các giá trị của $f$. Vậy có thể chờ đợi rằng $P$ làm cho $f$ phẳng hơn, và ta đo điều này bằng đạo hàm. Gọi $C^1$ là không gian các hàm trên $[0, 1]$ có đạo hàm liên tục, và $\lVert f \rVert_\infty$ là giá trị lớn nhất của $\lvert f \rvert$.

::: lemma lem:gkm-contraction (Toán tử làm cho các hàm phẳng hơn)
Nếu $f \in C^1$, thì $Pf \in C^1$ và
$$ \lVert (Pf)' \rVert_\infty \le \theta \, \lVert f' \rVert_\infty , \qquad \theta = 2 \zeta(3) - \zeta(2) = 0.7592 , $$ {#eq:gkm-contraction}
trong đó $\zeta(s) = \sum_{k \ge 1} k^{-s}$.
:::

::: proof
*Đạo hàm.* Viết $f_k = f(\frac{1}{k + x})$. Đạo hàm của số hạng thứ $k$ trong @eq:gkm-operator là $\pi_k' f_k - \pi_k \frac{f'(1/(k + x))}{(k + x)^2}$. Ta có $0 < \pi_k \le \frac{2}{k^2}$ và $\lvert \pi_k' \rvert \le \frac{5}{k^2}$. Vậy các đạo hàm này bị chặn bởi một hằng số nhân với $k^{-2}$. Theo @cor:fs-termwise ta có thể lấy đạo hàm dưới dấu tổng, và kết quả là liên tục.

*Phần thứ nhất.* Đặt $s_k = \pi_1 + \dots + \pi_k$. Theo @eq:gkm-weights ta có $s_k' = - \frac{k}{(k + 1 + x)^2}$, và số này dần tới $0$. Phép lấy tổng từng phần cho $\sum_k \pi_k' f_k = \sum_k s_k' (f_k - f_{k+1})$. Các điểm $\frac{1}{k + x}$ và $\frac{1}{k + 1 + x}$ có khoảng cách $\frac{1}{(k + x)(k + 1 + x)}$. Vậy
$$ \Big\lvert \sum_k \pi_k' f_k \Big\rvert \le \lVert f' \rVert_\infty \sum_k \frac{k}{(k + x)(k + 1 + x)^3} . $$
*Phần thứ hai* nhiều nhất là $\lVert f' \rVert_\infty \sum_k \pi_k (k + x)^{-2}$. Ta lại lấy tổng từng phần, với $(k + x)^{-2} - (k + 1 + x)^{-2} = \frac{2k + 1 + 2x}{(k + x)^2 (k + 1 + x)^2}$:
$$ \sum_k \frac{\pi_k}{(k + x)^2} = \sum_k \frac{k \, (2k + 1 + 2x)}{(k + x)^2 (k + 1 + x)^3} . $$
*Giá trị lớn nhất.* Mỗi số hạng của tổng thứ nhất giảm theo $x$. Mỗi số hạng của tổng thứ hai cũng vậy, vì $\frac{2k + 1 + 2x}{k + x} = 2 + \frac{1}{k + x}$ giảm. Vậy cả hai tổng đều lớn nhất tại $x = 0$, ở đó $\pi_k = \frac{1}{k(k + 1)}$. Chúng là
$$ \sum_k \frac{1}{(k + 1)^3} = \zeta(3) - 1 \qquad \text{và} \qquad \sum_k \frac{1}{k^3 (k + 1)} = \sum_k \Big( \frac{1}{k^3} - \frac{1}{k^2} + \frac{1}{k(k + 1)} \Big) = \zeta(3) - \zeta(2) + 1 . $$
Cộng lại chúng cho $\theta$.
:::

::: theorem thm:gkm-kuzmin (Định lý Gauss-Kuzmin)
Cho $\nu$ là một độ đo xác suất trên $[0, 1)$ có mật độ $f_0 \in C^1$ đối với $\mu$. Khi đó với mọi $n \ge 0$ và mọi tập Borel $E$ ta có
$$ \lvert \nu(G^{-n}E) - \mu(E) \rvert \le \theta^n \, \lVert f_0' \rVert_\infty \, \mu(E) . $$ {#eq:gkm-kuzmin}
Với độ đo Lebesgue điều này là
$$ \lvert m(G^{-n}E) - \mu(E) \rvert \le \theta^n \log 2 \cdot \mu(E) . $$ {#eq:gkm-kuzmin-m}
:::

::: proof
Ảnh của $\nu$ qua $G^n$ có mật độ $f_n = P^n f_0$ đối với $\mu$. Vậy $\int f_n \, d\mu = 1$. Hàm $f_n$ liên tục, nên $f_n(z) = 1$ với một $z$ nào đó. Theo @lem:gkm-contraction và định lý giá trị trung bình $\lvert f_n(x) - 1 \rvert \le \lVert f_n' \rVert_\infty \le \theta^n \lVert f_0' \rVert_\infty$ với mỗi $x$. Lấy tích phân của bất đẳng thức này trên $E$ đối với $\mu$. Với $\nu = m$ ta có $f_0(x) = (1 + x) \log 2$ và $f_0' = \log 2$.
:::

**Định lý Gauss-Kuzmin** cho phân phối giới hạn của các chữ số. Với $E = I(k)$, xác suất để $a_{n+1} = k$ lệch so với $c_k$ nhiều nhất $\theta^n c_k \log 2$. Kết luận này sai với khối lượng điểm tại $[0; 1, 1, 1, \dots]$, một độ đo mà $G$ bảo toàn.

Hệ số thực sự nhỏ hơn $\theta$. Năm 1974, Wirsing chứng minh rằng sai số có dáng điệu như $(-\lambda)^n$ nhân với một hàm cố định, với $\lambda = 0.3036630028\dots$ [@wirsing1974]. Ta không chứng minh điều này (@fig:gkm-kuzmin).

::: figure fig:gkm-kuzmin {fig=n16-gkm-kuzmin width=0.75}
Sai số lớn nhất của $m\{ G^n x < t \}$ so với $\log_2(1 + t)$ với $n \le 8$, trên thang lôgarit. Đường liền nét có hệ số góc ứng với hằng số Wirsing, và đường nét đứt là cận $\theta^n \log 2$ của @eq:gkm-kuzmin-m.
:::

## Phép biến đổi này là trộn

::: corollary cor:gkm-mixing (Tính trộn)
Hệ $([0, 1), \mu, G)$ là hệ trộn.
:::

::: proof
Cho $I = I(w)$ là một khoảng hạng $r$, và đặt $\nu(E) = \frac{\mu(I \cap E)}{\mu(I)}$. Ảnh $\nu'$ của $\nu$ qua $G^r$ có mật độ $\frac{\rho(\psi_w(t)) \, \lvert \psi_w'(t) \rvert}{\mu(I) \, \rho(t)}$ đối với $\mu$. Hàm này thuộc $C^1$. Vậy @thm:gkm-kuzmin cho $\nu'(G^{-n}B) \to \mu(B)$ với mỗi tập Borel $B$, tức là $\mu(I \cap G^{-(r + n)}B) \to \mu(I) \, \mu(B)$ khi $n \to \infty$. Các khoảng của mọi hạng, cùng với $\emptyset$ và sai khác các tập có độ đo không, tạo thành một π-hệ sinh ra các tập Borel (@eq:gkm-open). Theo @lem:wmx-pi-dense các hàm $1_I$ có bao tuyến tính trù mật trong $L^2(\mu)$, và @prop:wmx-dense-family cho ta rằng $G$ là trộn.
:::

::: check chk:gkm-kuzmin
1. Tính $Pf$ với $f(x) = \frac{1}{1 + x}$ tại $x = 0$, và viết nó qua $\zeta(2)$.
2. Sau bao nhiêu bước thì @eq:gkm-kuzmin-m bảo đảm một sai số dưới $10^{-3}$? So sánh với bảng.
:::
