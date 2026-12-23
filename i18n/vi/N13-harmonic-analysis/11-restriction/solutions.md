---
title: "Lời giải"
source: content/N13-harmonic-analysis/11-restriction/solutions.md
source_hash: "b63f84c7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hrs-opening
1. Hàm $\hat f$ là một hàm trong $L^{p'}$. Nó chỉ được xác định hầu khắp nơi, và $S^{n-1}$ có độ đo $0$.
2. Chỉ với $p = 1$. Với $f(x) = e^{2\pi i x \cdot \xi_0} e^{-\pi|x|^2/N^2}$ ta có $\hat f(\xi_0) = N^n$, nhưng $\lVert f \rVert_p = c N^{n/p}$.
3. Với mọi $1 \le p \le 2$. Bất đẳng thức Hölder trên giá của $\mu$ chặn $\lVert \hat f \rVert_{L^2(\mu)}$ bởi $C \lVert \hat f \rVert_{p'}$, vì $p' \ge 2$.
:::

::: answer chk:hrs-tt-star
1. Ta có $Eg(x) = \sum_j g(\xi_j) e^{2\pi i x \cdot \xi_j}$. Trong @fig:hrs-opening các điểm nằm ở không gian kia: $\hat f(\xi)$ là $e^{-\pi|\xi|^2}$ nhân với một tổng sóng như vậy với các điểm $-x_j$.
2. Ta có $|Eg(x)| \le \int |g| \, d\mu \le \mu(\mathbb{R}^n)^{1/2} \lVert g \rVert_{L^2(\mu)}$. Hằng số tốt nhất là $A = \mu(\mathbb{R}^n)^{1/2}$, vì đẳng thức xảy ra với $g = 1$ và $x = 0$.
3. Trong bước đầu tiên: hàm $\overline{Rf}$, mà ta nhân với $\hat f$ rồi lấy tích phân, chính là $\hat f$, sai khác dấu gạch liên hợp.
:::

::: answer chk:hrs-necessary
1. Không với $n \ge 2$ nào. Phương trình $\frac{n+3}{2(n+1)} = \frac{n+1}{2n}$ cho $n^2 + 3n = n^2 + 2n + 1$, nên $n = 1$.
2. Bề dày là $\delta^4$, nên ống có các cạnh $\delta^{-1}$ và $\delta^{-4}$. Điều kiện $\delta \cdot \delta^{-5/p'} \le C \delta^{1/2}$ cho $p' \ge 10$.
3. Ta thay $g = 1_{S_\delta}$ bằng $e^{-2\pi i x_0 \cdot \xi} 1_{S_\delta}(\xi)$.
:::

::: answer chk:hrs-stein-tomas
1. Với $p = 2$ ta có $a = 0$, và cận cho các lát cắt không giảm theo $|t - s|$. Tích phân theo $s$ sẽ là $\int \varphi(s) \, ds$, mà $\lVert \varphi \rVert_2$ không chặn được tích phân này.
2. Cận thứ hai trong @eq:hrs-slice-bounds. Với một siêu phẳng, $\check\mu$ không giảm theo hướng pháp tuyến. Cận thứ nhất vẫn đúng.
3. Ta có $\lVert f \rVert_{4/3} \ge c > 0$, vì $\lVert \hat f \rVert_{L^2(\sigma)} = (4\pi)^{1/2}$.
:::

::: answer chk:hrs-paraboloid
1. Ta có $a = \frac12$, $q = 4$ và $q' = \frac43$.
2. Nghiệm không tồn tại với $t < 0$, và các toán tử với $t > 0$ không unita. Với $t > 0$ cận vẫn đúng: @eq:hrs-one-time đúng với cùng hằng số, và bình phương trong @eq:hrs-square chứa toán tử ứng với thời gian $t + s \ge |t - s|$.
3. Chỉ với $f = 0$. Nếu không, tích phân theo mọi $t$ là vô hạn.
:::

::: answer chk:hrs-plane
1. Ta có $p' = 5$, nên $q = \frac53$.
2. Với $\theta' = \theta$ và $\theta' = \theta + \pi$. Hai điểm đối nhau có tổng $0$, nên $\Phi$ không là đơn ánh ở gần chúng. Các cung nhỏ không chứa hai điểm đối nhau nào.
3. Với $p' = 4$ ta có $r = 2$, và nhân $|s - t|^{-1}$ trong @eq:hrs-plane-energy không khả tích.
:::

::: answer chk:hrs-bochner-riesz
1. Với $1 < p < \infty$. Hàm chỉ thị của một khoảng là một tổ hợp của hai hàm dấu đã tịnh tiến, nên cận được suy ra từ cận cho biến đổi Hilbert. Cận này sai với $p = 1$ và $p = \infty$.
2. Chuẩn đó là $\sup m_a = 1$, theo định lý Plancherel.
3. Chỉ trong cận cho tích phân bên trong ở @eq:hrs-polar nhờ @thm:hrs-stein-tomas.
:::

::: answer chk:hrs-torus
1. Với $12$ điểm $m = 2k$. Hai đường tròn tiếp xúc nhau tại $k$, nên $k + k$ là tổng duy nhất có giá trị $m$.
2. Số cặp có tổng $m$ là $1, 2, \dots, N, \dots, 2, 1$. Tổng của các bình phương là $\frac{N(2N^2 + 1)}{3}$, lớn hơn $N^2$ rất nhiều. Vậy không có cận nào với một hằng số cố định đúng cho các đường thẳng.
3. Ở chỗ chứng minh nói rằng $k$ nằm trên ảnh của đường tròn qua phép đối xứng. Đây là điều kiện $l = m - k \in \Lambda$.
:::

::: answer chk:hrs-computing
1. Toán tử thác triển của độ đo có khối lượng $\frac{2\pi}{M}$ tại mỗi $\omega_j$.
2. Lớn hơn $2\pi \cdot 50$, tức là ít nhất $315$.
3. Ta có $b_{2k} = 4$, nên kết quả là $16$.
:::

## Bài tập

::: solution exr:hrs-end-points
Với $n = 5$: $p = \frac{12}{8} = \frac32$ và $p' = 3$. Với $n = 7$: $p = \frac{16}{10} = \frac85$ và $p' = \frac83$.
:::

::: solution exr:hrs-cap
Trên mặt cầu $|\xi - e_3|^2 = 2 - 2\xi_3$. Vậy $|\xi - e_3| \le \delta$ là điều kiện $1 - \xi_3 \le \frac{\delta^2}{2}$. Phần của mặt cầu nằm giữa hai mặt phẳng $\xi_3 = s$ và $\xi_3 = t$ có diện tích $2\pi(t - s)$, nên $\sigma(S_\delta) = 2\pi \cdot \frac{\delta^2}{2} = \pi\delta^2$. Thể tích của ống là $\pi \big( \frac{1}{12\delta} \big)^2 \cdot \frac{1}{3\delta^2} = \frac{\pi}{432 \, \delta^4}$.
:::

::: solution exr:hrs-radius
Ta có $\int |\hat f|^q \, d\sigma_r = r^{n-1} \int |\hat f(r\omega)|^q \, d\sigma(\omega)$. Hàm $\hat f(r\omega)$ là biến đổi của $f_r(x) = r^{-n} f(\frac xr)$ tại $\omega$, và $\lVert f_r \rVert_p = r^{-n + n/p} \lVert f \rVert_p = r^{-n/p'} \lVert f \rVert_p$. Ánh xạ $f \mapsto f_r$ là một song ánh của $\mathcal{S}(\mathbb{R}^n)$. Vậy hằng số tốt nhất là $r^{(n-1)/q - n/p'} C$. Với $q = 2$ nó không phụ thuộc vào $r$ nếu $p' = \frac{2n}{n-1}$. Nhưng khi đó $C = \infty$ theo Mục 11.3. Trái lại, hằng số của @eq:hrs-zygmund-dual trên hình xuyến là như nhau với mọi bán kính, với $p' = 4 = \frac{2n}{n-1}$.
:::

::: solution exr:hrs-antipodes
Có sáu cặp: $\pm(5, 0)$, $\pm(0, 5)$, $\pm(3, 4)$, $\pm(3, -4)$, $\pm(4, 3)$ và $\pm(4, -3)$. Ta có $(8, 4) = (5, 0) + (3, 4)$ theo hai thứ tự, nên $b_{(8, 4)} = 2$. Chứng minh của @thm:hrs-zygmund cho thấy rằng không có cặp nào khác. Với $(8, 6) = 2 \cdot (4, 3)$ ta được $b_{(8, 6)} = 1$.
:::

::: solution exr:hrs-hyperplane
Cho $h \in \mathcal{S}(\mathbb{R})$ với $\int h = 1$, và cho $g \in \mathcal{S}(\mathbb{R}^{n-1})$ với $\hat g = 1$ trên giá của $\psi$. Với $f_N(x', x_n) = g(x') \, h(\frac{x_n}{N})$ ta có $\lVert f_N \rVert_p = N^{1/p} \lVert g \rVert_p \lVert h \rVert_p$ và $\hat f_N(\xi', 0) = N \hat g(\xi') \hat h(0) = N$ trên giá của $\psi$. Vậy @eq:hrs-restriction cho $N \, \mu(S)^{1/q} \le C N^{1/p}$ với mọi $N \ge 1$, với một hằng số $C$ không phụ thuộc vào $N$. Vì $\mu(S) > 0$, điều này buộc $\frac1p \ge 1$.
:::

::: solution exr:hrs-tt-star
*1 suy ra 2.* Đây là @eq:hrs-dual-bounds với $q = 2$.

*2 suy ra 1 và 3.* Cho $f \in \mathcal{S}(\mathbb{R}^n)$. Hàm $Rf$ bị chặn, nên nó thuộc $L^2(\mu)$. Ta đặt $g = Rf$ trong @eq:hrs-duality:
$$ \lVert Rf \rVert_{L^2(\mu)}^2 = \int f \, \overline{E(Rf)} \, dx \le \lVert f \rVert_p \, \lVert E(Rf) \rVert_{p'} \le A \, \lVert f \rVert_p \, \lVert Rf \rVert_{L^2(\mu)} . $$
Ta chia hai vế và được 1. Khi đó $\lVert f * \check\mu \rVert_{p'} = \lVert E(Rf) \rVert_{p'} \le A \lVert Rf \rVert_{L^2(\mu)} \le A^2 \lVert f \rVert_p$, và đây là 3.

*3 suy ra 1.* Đây là @eq:hrs-tt-star.
:::

::: solution exr:hrs-constant
Theo tính đối xứng $E1 = \hat\sigma$. Hàm này bị chặn và xuyên tâm. Với $r = |x|$ lớn, @eq:hos-sphere cho $|E1(x)| \le C r^{-(n-1)/2}$. Vậy $\int |E1|^q \, dx$ hữu hạn nếu $\int_1^\infty r^{n-1-q(n-1)/2} \, dr$ hữu hạn, và điều này đúng khi $q > \frac{2n}{n-1}$.

Bây giờ cho $q \le \frac{2n}{n-1}$. Trong mỗi khoảng có độ dài $\frac12$, tập mà trên đó $|{\cos(2\pi r - \frac{\pi(n-1)}{4})}| \ge \frac{\sqrt3}{2}$ có độ đo $\frac16$. Với $r \ge r_0$ số hạng sai số không quá $\frac12 r^{-(n-1)/2}$, nên $|E1| \ge r^{-(n-1)/2}$ trên các tập này. Do đó tích phân ít nhất là $c \sum_{j \ge j_0} j^{n-1-q(n-1)/2}$, và tổng này phân kỳ vì số mũ ít nhất là $-1$.
:::

::: solution exr:hrs-knapp
Cho $\psi(\xi_0) > 0$. Một phép tịnh tiến của $\hat f$ nhân $f$ với một hàm có môđun $1$, và một phép quay không làm thay đổi các chuẩn. Vậy ta có thể lấy $\xi_0 = 0$, và giả sử $S$ ở gần $0$ là đồ thị của $h$ với $h(0) = 0$ và $\nabla h(0) = 0$. Khi đó $|h(y)| \le C_0 |y|^2$ với $|y| \le \delta_0$, và ta có thể lấy $\psi \ge c$ trên phần này. Cho $\chi_1 \in C_c^\infty(\mathbb{R}^{n-1})$ bằng $1$ trên hình cầu đơn vị, cho $\chi_2 \in C_c^\infty(\mathbb{R})$ bằng $1$ trên $[-C_0, C_0]$, và cho
$$ \hat f(\xi) = \chi_1\Big( \frac{\xi'}{\delta} \Big) \, \chi_2\Big( \frac{\xi_n}{\delta^2} \Big) \qquad (0 < \delta \le \delta_0) . $$
Khi đó $\hat f = 1$ tại các điểm $(y, h(y))$ với $|y| \le \delta$, nên $\lVert \hat f \rVert_{L^q(\mu)} \ge c \, \delta^{(n-1)/q}$. Cho $F$ là hàm ứng với $\delta = 1$. Ta có $f(x) = \delta^{n+1} F(\delta x', \delta^2 x_n)$, nên $\lVert f \rVert_p = \delta^{(n+1)(1 - 1/p)} \lVert F \rVert_p = \delta^{(n+1)/p'} \lVert F \rVert_p$. Cận @eq:hrs-restriction cho $\delta^{(n-1)/q} \le C \delta^{(n+1)/p'}$ với mọi $\delta$ nhỏ, và đây là @eq:hrs-knapp-condition.
:::

::: solution exr:hrs-scaling
Lấy $f \ne 0$ và $f_\lambda(x) = f(\lambda x)$ với $\lambda > 0$. Nghiệm ứng với $f_\lambda$ là $u_\lambda(x, t) = u(\lambda x, \lambda^2 t)$. Vậy $\lVert u_\lambda \rVert_q = \lambda^{-(n+2)/q} \lVert u \rVert_q$ và $\lVert f_\lambda \rVert_2 = \lambda^{-n/2} \lVert f \rVert_2$. Cận cho $f_\lambda$ là $\lambda^{n/2 - (n+2)/q} \lVert u \rVert_q \le C \lVert f \rVert_2$, và $\lVert u \rVert_q > 0$. Nếu số mũ của $\lambda$ khác $0$, thì $\lambda \to \infty$ hoặc $\lambda \to 0$ cho một mâu thuẫn. Vậy $\frac{n+2}{q} = \frac n2$.
:::

::: solution exr:hrs-gaussian
Cho $\beta = \operatorname{Re} \alpha > 0$, $\gamma = \operatorname{Im} \alpha$, và $z(t) = 1 + 4i\alpha t = 1 - 4\gamma t + 4i\beta t$. Với $t \ne 0$ phần ảo của $z(t)$ khác $0$, và $z(0) = 1$. Vậy nhánh chính của căn bậc hai trơn dọc theo $z(t)$. Theo @thm:ftr-gaussian và thác triển giải tích theo $\alpha$, ta có $\hat f(\xi) = (\frac\pi\alpha)^{1/2} e^{-\pi^2\xi^2/\alpha}$. Ta nhân với $e^{-4\pi^2 it\xi^2}$ và được $(\frac\pi\alpha)^{1/2} e^{-\pi^2\xi^2 z(t)/\alpha}$. Đây là biến đổi của
$$ u(x, t) = z(t)^{-1/2} \, e^{-\alpha x^2/z(t)} . $$
Ta có $\operatorname{Re} \frac{\alpha}{z} = \frac{1}{|z|^2} \operatorname{Re}(\alpha - 4i|\alpha|^2 t) = \frac{\beta}{|z|^2}$. Vậy với $D(t) = |z(t)|^2 = 16|\alpha|^2 t^2 - 8\gamma t + 1$
$$ \int_{\mathbb{R}} |u|^6 \, dx = D^{-3/2} \int_{\mathbb{R}} e^{-6\beta x^2/D} \, dx = \Big( \frac{\pi}{6\beta} \Big)^{1/2} \frac{1}{D(t)} , \qquad \int_{\mathbb{R}} \frac{dt}{D(t)} = \frac{2\pi}{\sqrt{64|\alpha|^2 - 64\gamma^2}} = \frac{\pi}{4\beta} . $$
Vì $\lVert f \rVert_2^6 = (\frac{\pi}{2\beta})^{3/2}$, lũy thừa bậc sáu của tỉ số là
$$ \Big( \frac{\pi}{6\beta} \Big)^{1/2} \cdot \frac{\pi}{4\beta} \cdot \Big( \frac{2\beta}{\pi} \Big)^{3/2} = \frac{2\sqrt2}{4\sqrt6} = \frac{1}{2\sqrt3} = 12^{-1/2} . $$
:::

::: solution exr:hrs-paraboloid
Cho $\chi \in C_c^\infty(\mathbb{R}^n)$ với $\chi \ge 0$ và $\chi = 1$ khi $|\xi| \le 1$, và cho $\mu$ là độ đo trên $S$ với $\int G \, d\mu = \int G(\xi, -2\pi|\xi|^2) \, \chi(\xi) \, d\xi$. Độ đo này có mật độ trơn đối với $\sigma$. Ma trận Hesse của $-2\pi|\xi|^2$ là $-4\pi$ nhân với ma trận đơn vị, nên $S$ có độ cong Gauss khác không. Trong số chiều $n + 1$ số mũ liên hợp là $q = \frac{2(n+2)}{n}$. Theo @thm:hrs-stein-tomas và @lem:hrs-tt-star ta có $\lVert Eg \rVert_q \le C \lVert g \rVert_{L^2(\mu)}$.

*Các tần số trong hình cầu đơn vị.* Cho $f \in \mathcal{S}(\mathbb{R}^n)$ với $\hat f(\xi) = 0$ khi $|\xi| > 1$. Theo @eq:hrs-schrodinger ta có $u = Eg$ với $g(\xi, -2\pi|\xi|^2) = \hat f(\xi)$. Vậy $\lVert u \rVert_q \le C \lVert \hat f \rVert_2 = C \lVert f \rVert_2$.

*Các tần số trong một hình cầu bán kính $R$.* Cho $\hat f(\xi) = 0$ khi $|\xi| > R$, và $f_R(x) = f(\frac xR)$. Biến đổi $R^n \hat f(R\xi)$ của $f_R$ bằng $0$ khi $|\xi| > 1$, và nghiệm ứng với $f_R$ là $u(\frac xR, \frac{t}{R^2})$. Trường hợp thứ nhất cho
$$ R^{(n+2)/q} \, \lVert u \rVert_q \le C \, R^{n/2} \, \lVert f \rVert_2 . $$
Hai lũy thừa của $R$ triệt tiêu nhau, vì $\frac{n+2}{q} = \frac n2$. Vậy hằng số không phụ thuộc vào $R$.

*Mọi $f$.* Các hàm của trường hợp thứ hai với mọi $R$ trù mật trong $L^2(\mathbb{R}^n)$, và ta kết luận bằng bổ đề Fatou như trong chứng minh thứ nhất.
:::

::: solution exr:hrs-cone
Ta dùng các tọa độ $\xi = (r\cos\theta, r\sin\theta, r)$, trong đó $d\sigma = \sqrt2 \, r \, dr \, d\theta$. Cho $x = (x', x_3)$ với $x' = |x'| (\cos\alpha, \sin\alpha)$. Khi đó
$$ \hat\mu(x) = \int_1^2 e^{-2\pi i r x_3} \Big( \int_0^{2\pi} e^{-2\pi i r|x'| \cos(\theta - \alpha)} \, \psi \, d\theta \Big) \sqrt2 \, r \, dr . $$
Với mỗi $\theta$ một trong hai số $|{\sin(\theta - \alpha)}|$ và $|{\cos(\theta - \alpha)}|$ ít nhất là $\frac{1}{\sqrt2}$. Vậy ta có thể cắt $[0, 2\pi]$ thành nhiều nhất $10$ khoảng. Trên mỗi khoảng đó, đạo hàm cấp hai của pha có môđun ít nhất là $\frac{1}{\sqrt2}$, hoặc đạo hàm cấp một có tính chất này và đơn điệu. Theo @prop:hos-amplitude tích phân bên trong không quá $C|x'|^{-1/2}$ với $|x'| \ge 1$, trong đó $C$ không phụ thuộc vào $r$ và $\alpha$. Điều này chứng minh khẳng định với $|x_3| \le 2|x'|$. Các vectơ pháp tuyến của mặt nón là các bội của $(\cos\theta, \sin\theta, -1)$. Vậy không vectơ đơn vị nào với $|x_3| \ge 2|x'|$ là pháp tuyến của $S$, và ở đó phần 2 của @thm:hos-surface-decay cho một cận bằng mọi lũy thừa của $|x|$.

*Phương pháp.* Mặt nón là một đồ thị trên hai biến đầu. Các lát cắt $x_3 = t$ có chuẩn $C$ trên $L^2(\mathbb{R}^2)$ và chuẩn $C|t|^{-1/2}$ từ $L^1$ đến $L^\infty$. Với $\frac1p = \frac{1 + a}{2}$ chuẩn từ $L^p$ đến $L^{p'}$ là $C|t|^{-a/2}$, và @thm:hip-hls cần $1 - \frac a2 = \frac1p - \frac{1}{p'} = a$. Vậy $a = \frac23$, $p = \frac65$ và $p' = 6$, như với đường tròn trong mặt phẳng. Ta cũng có $p < \frac{1}{a} = \frac32$. Vậy cận đúng với $1 \le p \le \frac65$. Mặt nón phẳng dọc theo các đường sinh của nó. Một hình hộp có các cạnh $1$, $\delta$ và $\delta^2$ quanh một đường sinh cho thấy, như trong @exr:hrs-knapp, rằng không thể có $p$ lớn hơn.
:::

::: solution exr:hrs-equal
Tập $\Lambda$ đối xứng, nên ta đếm được mọi $b_m$. Có $N$ cặp có thứ tự với $k = l$. Mỗi $m = 2k$ có $b_m = 1$, và tất cả chúng cho $N$. Có $N$ cặp có thứ tự với $l = -k$, nên $b_0 = N$, và điều này cho $N^2$. Còn lại $N(N - 2)$ cặp có thứ tự với $k \ne \pm l$. Theo chứng minh của @thm:hrs-zygmund, hai cặp trong số đó có cùng tổng chỉ khác nhau ở thứ tự. Vậy chúng cho $\frac{N(N-2)}{2}$ giá trị $m$ với $b_m = 2$, và các giá trị này đóng góp $2N(N - 2)$. Tổng là $N + N^2 + 2N^2 - 4N = 3N^2 - 3N$.

Bây giờ cho $\Lambda$ là tập các điểm nguyên trên một đường tròn với $2z \notin \mathbb{Z}^2$. Không tổng $k + l$ nào bằng $2z$. Tất cả $N(N-1)$ cặp có thứ tự với $k \ne l$ cho $b_m = 2$, nên $\lVert P \rVert_4^4 = N + 2N(N - 1) = 2N^2 - N$.
:::

::: solution exr:hrs-critical
*Nhân thuộc $L^p$.* Cho $g \in \mathcal{S}(\mathbb{R}^n)$ với $\hat g = 1$ trên hình cầu đơn vị. Khi đó $B_1^a g = K_a$, nên $K_a \in L^p$.

*Một cận cho khối lượng của phần đuôi trong $L^2$.* Cho $e$ là một vectơ đơn vị, $R \ge 1$, $h = \frac eR$, và cho $M > a + \frac12$ là một số nguyên. Hàm $(e^{2\pi i h \cdot x} - 1)^M K_a(x)$ có biến đổi $D(\xi) = \sum_{j=0}^M (-1)^{M-j} \binom Mj m_a(\xi - jh)$. Xét các điểm $\xi$ với $\frac{\xi}{|\xi|} \cdot e \le -\frac12$ và $0 < 1 - |\xi| < \frac{1}{4R}$. Với $j \ge 1$
$$ |\xi - jh| \ge \Big( \xi - jh \Big) \cdot \frac{\xi}{|\xi|} \ge 1 - \frac{1}{4R} + \frac{1}{2R} > 1 , $$
nên $|D(\xi)| = m_a(\xi) \ge (1 - |\xi|)^a$. Ta lấy tích phân trên các điểm $\xi$ này và được $\lVert D \rVert_2^2 \ge c R^{-1-2a}$. Theo định lý Plancherel
$$ c R^{-1-2a} \le \int_{\mathbb{R}^n} |e^{2\pi i h \cdot x} - 1|^{2M} |K_a(x)|^2 \, dx . $$
Ta cắt tích phân tại $|x| = \varepsilon R$. Với $|x|$ nhỏ hơn, thừa số thứ nhất không quá $(\frac{2\pi|x|}{R})^{2M}$. Theo @lem:hrs-kernel phần này không quá
$$ C R^{-2M} \int_0^{\varepsilon R} \rho^{2M} (1 + \rho)^{-n-1-2a} \rho^{n-1} \, d\rho \le C \big( R^{-2M} + \varepsilon^{2M-1-2a} R^{-1-2a} \big) , $$
vì $2M > 1 + 2a$. Với một $\varepsilon$ nhỏ cố định và mọi $R$ lớn, phần này không quá $\frac c2 R^{-1-2a}$. Trong phần kia thừa số thứ nhất không quá $4^M$. Vậy $\int_{|x| > \varepsilon R} |K_a|^2 \, dx \ge c' R^{-1-2a}$.

*Từ $L^2$ đến $L^p$.* Với $|x| > \varepsilon R$ ta có $|K_a|^2 \le |K_a|^p \, (C R^{-(n+1)/2-a})^{2-p}$ theo @lem:hrs-kernel. Do đó
$$ \int_{|x| > \varepsilon R} |K_a|^p \, dx \ge c'' R^{-1-2a} \, R^{(2-p)(\frac{n+1}{2} + a)} = c'' R^{\, n - p(\frac{n+1}{2} + a)} . $$
Vì $K_a \in L^p$, vế trái dần tới $0$ khi $R \to \infty$. Vậy số mũ là số âm, tức là $a > \frac np - \frac{n+1}{2}$.
:::

::: solution exr:hrs-foschi
Nhờ tính trù mật và bổ đề Fatou, chỉ cần lấy $f \in \mathcal{S}(\mathbb{R}^n)$. Các hàm Gauss trong @ex:hrs-gaussian và @exr:hrs-gaussian cho thấy rằng các hằng số không thể nhỏ hơn. Ta chứng minh rằng chúng đủ lớn.

*Trường hợp $n = 2$.* Theo @eq:hrs-schrodinger và @prop:plch-product, biến đổi của $u(\cdot, t)^2$ tại $\eta$ là $\int \hat f(\xi) \hat f(\eta - \xi) e^{-4\pi^2 it(|\xi|^2 + |\eta - \xi|^2)} \, d\xi$. Đặt $\xi = \frac\eta2 + w$. Khi đó $|\xi|^2 + |\eta - \xi|^2 = \frac12|\eta|^2 + 2|w|^2$. Ta viết $w$ trong tọa độ cực với $\lambda = |w|^2$, nên $dw = \frac12 \, d\lambda \, d\theta$. Sai khác một thừa số có môđun $1$, biến đổi này là
$$ \frac12 \int_0^\infty e^{-8\pi^2 it\lambda} \, H(\eta, \lambda) \, d\lambda , \qquad H(\eta, \lambda) = \int_0^{2\pi} \hat f(\tfrac\eta2 + w) \, \hat f(\tfrac\eta2 - w) \, d\theta . $$
Ta dùng định lý Plancherel theo $x$, rồi theo $t$, trong đó $\lambda$ có tần số $4\pi\lambda$. Bất đẳng thức Cauchy-Schwarz cho $|H|^2 \le 2\pi \int_0^{2\pi} |\hat f(\frac\eta2 + w)|^2 |\hat f(\frac\eta2 - w)|^2 \, d\theta$. Vậy
$$ \lVert u \rVert_4^4 = \frac14 \cdot \frac{1}{4\pi} \int_{\mathbb{R}^2} \int_0^\infty |H|^2 \, d\lambda \, d\eta \le \frac{2\pi}{16\pi} \cdot 2 \int_{\mathbb{R}^2} \int_{\mathbb{R}^2} |\hat f(\tfrac\eta2 + w)|^2 \, |\hat f(\tfrac\eta2 - w)|^2 \, dw \, d\eta = \frac14 \, \lVert f \rVert_2^4 . $$

*Trường hợp $n = 1$.* Cho $F(\xi) = \hat f(\xi_1) \hat f(\xi_2) \hat f(\xi_3)$ với $\xi \in \mathbb{R}^3$. Biến đổi của $u(\cdot, t)^3$ tại $\eta$ là tích phân của $F(\xi) \, e^{-4\pi^2 it|\xi|^2}$ trên mặt phẳng $\xi_1 + \xi_2 + \xi_3 = \eta$ đối với $d\xi_1 \, d\xi_2$. Độ đo này là $\frac{1}{\sqrt3}$ nhân với diện tích. Cho $w \in \mathbb{R}^2$ là tọa độ Descartes của mặt phẳng này với gốc tại $\frac\eta3 (1, 1, 1)$. Khi đó $|\xi|^2 = \frac{\eta^2}{3} + |w|^2$. Với $\lambda = |w|^2$ và $H(\eta, \lambda) = \int_0^{2\pi} F \, d\theta$, bằng cùng cách đó, bây giờ với tần số $2\pi\lambda$ theo $t$, ta tìm được
$$ \lVert u \rVert_6^6 = \frac13 \cdot \frac14 \cdot \frac{1}{2\pi} \int_{\mathbb{R}} \int_0^\infty |H|^2 \, d\lambda \, d\eta \le \frac{1}{24\pi} \cdot 2\pi \cdot 2 \int_{\mathbb{R}} \int_{\mathbb{R}^2} |F|^2 \, dw \, d\eta = \frac16 \cdot \sqrt3 \, \lVert f \rVert_2^6 = 12^{-1/2} \, \lVert f \rVert_2^6 . $$
Ở bước cuối ta đã dùng việc hai mặt phẳng có các tổng $\eta$ và $\eta + d\eta$ cách nhau một khoảng $\frac{d\eta}{\sqrt3}$.

Để có đẳng thức, $F$ phải không phụ thuộc vào $\theta$. Trong [@foschi2007] có chứng minh rằng chỉ các hàm $e^{-a|x|^2 + b \cdot x + c}$ có tính chất này.
:::

::: solution exr:hrs-carleson-sjolin
Ta trích dẫn cận trên $L^4(\mathbb{R}^2)$ với mọi $a > 0$, và chứng minh phần còn lại. Chỉ số $a$ phụ thuộc vào $p$, nên ta nội suy trên từng lớp vỏ. Cho $\varphi_k$ là các lớp vỏ của @eq:hrs-shells, với $a$ đã cho. Ta viết $\lVert \varphi_k \rVert_{p \to p}$ cho chuẩn trên $L^p$ của toán tử có nhân tử $\varphi_k$.

*Một lớp vỏ trên $L^4$.* Ta khẳng định rằng $\lVert \varphi_k \rVert_{4 \to 4} \le C_\varepsilon 2^{\varepsilon k}$ với $0 < \varepsilon < 1$. Cho $\Psi(s) = \tilde\varphi(2^k(1 - s))$ và $\Theta(t) = \int_t^\infty (\tau - t)^{-\varepsilon} \, \Psi''(\tau) \, d\tau$. Tích phân $\int_s^\tau (t - s)^\varepsilon (\tau - t)^{-\varepsilon} \, dt$ là $c_\varepsilon (\tau - s)$ với một số $c_\varepsilon > 0$. Vậy
$$ \Psi(s) = \int_s^\infty (\tau - s) \, \Psi''(\tau) \, d\tau = \frac{1}{c_\varepsilon} \int_s^\infty (t - s)^\varepsilon \, \Theta(t) \, dt , \qquad \varphi_k(\xi) = \frac{1}{c_\varepsilon} \int_0^1 (t - |\xi|^2)_+^\varepsilon \, \Theta(t) \, dt . $$
Ở đây $y_+ = \max(y, 0)$, và $\Theta(t) = 0$ khi $t > 1$. Nhân tử $(t - |\xi|^2)_+^\varepsilon$ là $t^\varepsilon$ nhân với nhân tử của trung bình cấp $\varepsilon$ có bán kính $\sqrt t$. Theo cận đã trích dẫn, chuẩn của nó trên $L^4$ không quá $C_\varepsilon$ khi $0 < t \le 1$. Vậy $\lVert \varphi_k \rVert_{4 \to 4} \le C_\varepsilon \int_0^1 |\Theta| \, dt$. Phép đổi biến $v = 2^k(1 - t)$ cho $\Theta(t) = 2^{k(1 + \varepsilon)} \theta(v)$ với $\theta(v) = \int_{-\infty}^v (v - u)^{-\varepsilon} \, \tilde\varphi''(u) \, du$. Hàm này bằng $0$ khi $v < \frac12$. Nó khả tích địa phương, và nó là $O(v^{-2-\varepsilon})$ khi $v$ lớn, vì $\int \tilde\varphi'' \, du = \int u \, \tilde\varphi'' \, du = 0$. Do đó $\int_0^1 |\Theta| \, dt \le 2^{k\varepsilon} \int |\theta| \, dv$.

*Một lớp vỏ trên $L^\infty$.* Chuẩn không quá $\lVert \check\varphi_k \rVert_1$. Với $k \ge 2$ và $n = 2$ ta lấy tích phân của @eq:hrs-shell-kernel với $N = 1$ trên $|x| \ge 1$, và dùng $|\check\varphi_k| \le C2^{-k}$ khi $|x| \le 1$. Điều này cho
$$ \lVert \check\varphi_k \rVert_1 \le C \, 2^{-k} \Big( 1 + \int_{1 \le |x| \le 2^k} |x|^{-1/2} \, dx + 2^{2k} \int_{|x| > 2^k} |x|^{-5/2} \, dx \Big) \le C \, 2^{k/2} . $$

*Nội suy và lấy tổng.* Cho $4 \le p \le \infty$. Định lý Riesz-Thorin cho $\lVert \varphi_k \rVert_{p \to p} \le C_\varepsilon 2^{\varepsilon k} 2^{k(\frac12 - \frac2p)}$, và $\frac12 - \frac2p = a(p)$ với $n = 2$. Với $2 \le p \le 4$ ta nội suy giữa $L^4$ và $L^2$, nơi chuẩn không quá $\max |\tilde\varphi|$, và được $C_\varepsilon 2^{\varepsilon k}$. Vậy với $2 \le p \le \infty$
$$ \lVert B_1^a \rVert_{p \to p} \le C + \sum_{k \ge 2} 2^{-ka} \, \lVert \varphi_k \rVert_{p \to p} \le C + C_\varepsilon \sum_{k \ge 2} 2^{k(\max(a(p), 0) + \varepsilon - a)} . $$
Tổng này hữu hạn nếu $\varepsilon < a - \max(a(p), 0)$. Các cận với $p \le 2$ có được theo tính đối ngẫu.
:::

::: solution exr:hrs-compute
Chương trình `examples/N13/restriction` xếp các điểm $k$ theo $|k|^2$ và áp dụng @alg:hrs-energy. Với mỗi $M$ có $N(M) > 0$ kết quả bằng $3 - \frac{3}{N(M)}$, đúng như @exr:hrs-equal nói. Số điểm lớn nhất là $48$. Số này đạt được với $M = 5525 = 5^2 \cdot 13 \cdot 17$ và với $M = 9425 = 5^2 \cdot 13 \cdot 29$. Giá trị lớn nhất là $3 - \frac{3}{48} = 2.9375$.

Không có các hệ số nào khác cho giá trị lớn hơn trên một đường tròn quanh $0$ có $N$ điểm. Cho $A = \sum_k |c_k|^2$. Với mỗi cặp trong số $\frac N2$ cặp $\{k, -k\}$ cho $s = |c_k|^2 + |c_{-k}|^2$ và $g = |c_k| |c_{-k}|$, nên $g \le \frac s2$. Tổng của $s$ theo các cặp là $A$. Trong chứng minh của @thm:hrs-zygmund các tổng $m \ne 0$ cho nhiều nhất $2A^2 - \sum_k |c_k|^4 - 4 \sum g^2 = 2A^2 - \sum s^2 - 2 \sum g^2$, và $|b_0| \le 2 \sum g$. Vậy
$$ \lVert P \rVert_4^4 \le 2A^2 - \sum s^2 - 2 \sum g^2 + 4 \Big( \sum g \Big)^2 . $$
Vế phải tăng theo mỗi $g$. Ta đặt $g = \frac s2$ và dùng $\sum s^2 \ge \frac2N A^2$. Điều này cho $\lVert P \rVert_4^4 \le 3A^2 - \frac32 \sum s^2 \le (3 - \frac3N) A^2$. Nếu xét mọi đường tròn cùng nhau, số $3$ vẫn là hằng số tốt nhất, vì $3 - \frac3N$ dần tới $3$.
:::

::: solution exr:hrs-lean
Trong Mathlib phần thứ nhất là một định lý của hình học phẳng. Tập `L` gồm $12$ điểm và phép đếm đều hữu hạn, nên `decide` chứng minh phần còn lại.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Geometry.Euclidean.Basic
import Mathlib.Tactic.NormNum

open EuclideanGeometry

/-- Two different circles in the plane have at most two common points. -/
theorem common_point {z w k l p : EuclideanSpace ℝ (Fin 2)} {r : ℝ}
    (hzw : z ≠ w) (hkl : k ≠ l)
    (hk : dist k z = r) (hl : dist l z = r) (hp : dist p z = r)
    (hk' : dist k w = r) (hl' : dist l w = r) (hp' : dist p w = r) :
    p = k ∨ p = l :=
  eq_of_dist_eq_of_dist_eq_of_finrank_eq_two (by simp) hzw hkl
    hk hl hp hk' hl' hp'

/-- The integer points on the circle with radius 5 around 0. -/
def L : Finset (ℤ × ℤ) :=
  (Finset.Icc (-5) 5 ×ˢ Finset.Icc (-5) 5).filter fun k => k.1 ^ 2 + k.2 ^ 2 = 25

example : L.card = 12 := by decide +kernel

theorem count :
    ∑ m ∈ (L ×ˢ L).image (fun p => p.1 + p.2),
      ((L ×ˢ L).filter fun p => p.1 + p.2 = m).card ^ 2 = 396 := by
  decide +kernel
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib. Tùy chọn `+kernel` giao việc tính giá trị cho nhân của Lean.
:::
