---
title: Lời giải
source: content/C24-control-theory/06-linear-quadratic-regulator/solutions.md
source_hash: "6579d665"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lqrg-opening
1. Ở đây $A + BK$ có các hàng $(0, 1)$ và $(-2, -2)$, và $M = Q + K^{\mathsf T} K$ có các hàng $(5, 4)$ và $(4, 4)$. Phương trình $(A + BK)^{\mathsf T} X + X (A + BK) = -M$ cho $x_{12} = 5/4$, $x_{22} = 13/8$ và $x_{11} = 7/4$. Chi phí từ $(1, 0)$ là $x_{11} = 1.75$.
2. $-6X = -6$ cho $X = 1$, và $\int_0^\infty 6 e^{-6t} \, dt = 1$.
3. Nghiệm là $x(t) = e^{(A + BK) t} x(0)$, tuyến tính theo $x(0)$. Vậy hàm dưới dấu tích phân là một dạng toàn phương theo $x(0)$, và tích phân của nó cũng vậy.
:::

::: answer chk:lqrg-finite
1. $\frac{d}{dt} \tanh(T - t) = -(1 - \tanh^2(T - t)) = p^2 - 1$, và $\tanh 0 = 0$.
2. $P^{\mathsf T}$ là nghiệm của cùng phương trình với cùng giá trị $S^{\mathsf T} = S$ tại $T$. Nghiệm là duy nhất, nên $P^{\mathsf T} = P$. Lập luận này không cần dữ liệu hằng.
3. Có. Với $T < \pi/2$, $p(t) = -\tan(T - t)$ tồn tại trên $[0, T]$, và $u^2 - x^2 = (u + px)^2 - \frac{d}{dt}(p x^2)$. Với $p(T) = 0$, chi phí là $p(0) x(0)^2 + \int_0^T (u + px)^2 \, dt \ge 0$ khi $x(0) = 0$.
:::

::: answer chk:lqrg-hamiltonian
1. $H = \begin{bmatrix} a & -b^2/r \\ -q & -a \end{bmatrix}$, với các trị riêng $\pm \sqrt{a^2 + q b^2 / r}$.
2. Có. Ở đây $J H = \begin{bmatrix} 3 & -1 \\ -1 & -2 \end{bmatrix}$ đối xứng. Một ma trận $2 \times 2$ là ma trận Hamilton khi và chỉ khi vết của nó bằng $0$.
3. Hệ này tuyến tính với hệ số liên tục, nên theo @prop:fbck-linear nghiệm của nó với các giá trị đã cho tại $T$ là duy nhất.
:::

::: answer chk:lqrg-infinite
1. $-2p - p^2 + 3 = 0$ cho $p = 1$ hoặc $p = -3$. Vậy $p = 1$, độ lợi là $-1$, và vòng kín là $x' = -2x$.
2. $(x^0)^{\mathsf T} \Pi(T) x^0$ là chi phí nhỏ nhất trên $[0, T]$ trong mọi điều khiển. Luật điều khiển $u = K_0 x$ là một trong số đó, nên mọi $K_0$ làm ổn định đều cho một cận.
3. Điều khiển $u = 0$ có chi phí $0$, nên $P = 0$. Mỗi điều khiển có chi phí $0$ đều có $u = 0$ hầu khắp nơi, nên $u = 0$ là điều khiển tối ưu duy nhất. Vòng kín $x' = Ax$ ổn định.
:::

::: answer chk:lqrg-subspace
1. Trị riêng ổn định là $-\sqrt{a^2 + q b^2 / r}$. Theo @ex:lqrg-scalar-infinite, vòng kín là $a - b^2 p / r = a - (a + \sqrt{a^2 + q b^2 / r})$, cùng một số.
2. Với $C = 0$, điều kiện hạng @eq:lqrg-axis-rank không thỏa mãn tại $\omega = 0$. Phương trình là $-p^2 = 0$, nên $p = 0$ là nghiệm duy nhất, và $A - Gp = 0$ không phải là ma trận Hurwitz.
3. Ở bước đi từ $(Z_2 w)^* N (Z_2 w) = 0$ tới $N Z_2 w = 0$. Với một $N$ không xác định dấu, bước này không còn đúng.
:::

::: answer chk:lqrg-kleinman
1. $2(-2) p_0 = -(1 + 4)$ cho $p_0 = 1.25$. Khi đó $k_1 = -1.25$ và $2(-1.25) p_1 = -(1 + 1.5625)$ cho $p_1 = 1.025$. Giới hạn là nghiệm $p = 1$ của $1 - p^2 = 0$.
2. Luật điều khiển $u = K_i x$ là một điều khiển, và theo @thm:lqrg-infinite, $(x^0)^{\mathsf T} P x^0$ là chi phí nhỏ nhất trong mọi điều khiển.
3. $p_i - 3 = (p_{i-1}^2 - 6 p_{i-1} + 9) / (2 (p_{i-1} - 1)) = (p_{i-1} - 3)^2 / (2 (p_{i-1} - 1))$. Nếu $p_{i-1} > 3$ thì số này dương. Quy nạp cho điều cần chứng minh.
:::

::: answer chk:lqrg-margin
1. $2p - p^2 + 8 = 0$ cho $p = 4$ và $K = -4$. Khi đó $1 - 4\mu < 0$ khi và chỉ khi $\mu > \frac14$, nên độ dự trữ biên độ là $(\frac14, \infty)$.
2. Chỉ ở bước cuối, nơi $A v = \lambda v$, $Q v = 0$ và $\operatorname{Re} \lambda \ge 0$ mâu thuẫn với @thm:obsv-detectable (b).
3. $A + \mu B K$ có đa thức $s^2 + \sqrt2 \mu s + \mu$. Nó là đa thức Hurwitz khi và chỉ khi $\mu > 0$, nên độ dự trữ biên độ là $(0, \infty)$.
:::

::: answer chk:lqrg-discrete
1. $A^{\mathsf T} X A = 0$ và $A^{\mathsf T} X B = 0$, nên $\mathcal{F}(X) = Q$ và $K_X = 0$. Số hạng $x_0^{\mathsf T} Q x_0$ phải trả với mỗi điều khiển, và $u = 0$ làm mọi số hạng sau đó bằng $0$.
2. $Q v = 0$ buộc $v = 0$, nên không có vectơ riêng nào thỏa điều kiện đó.
3. Điểm bất động $3$, vì $p_0 > 0$.
:::

::: answer chk:lqrg-policy
1. $C = 2 (1.25)(1.64) / (1 - 0.16) = 4.1 / 0.84 = 205/42 \approx 4.881$.
2. Cận dưới của mỗi số hạng dùng $\sigma_{\min}(Q) > 0$. Với $K = 0$, chi phí là $\sum_k 0 = 0$, nhưng $A_K = 2$ có trị riêng nằm ngoài hình tròn đơn vị.
3. Trường $-\nabla C$ được định nghĩa trên $\mathcal{S}$, và nghiệm cực đại nằm trong tập compact $\mathcal{L}_{C(K_0)} \subseteq \mathcal{S}$, cách biên của $\mathcal{S}$ một khoảng dương.
:::

## Bài tập

::: solution exr:lqrg-scalar-horizon
Theo $\tau = T - t$, phương trình trở thành $dp/d\tau = 3 + 2p - p^2 = (3 - p)(1 + p)$ với $p = 0$ tại $\tau = 0$. Tách biến: $\frac14 \bigl( \frac{1}{3 - p} + \frac{1}{1 + p} \bigr) dp = d\tau$, nên $\frac14 \ln \frac{1 + p}{3 - p} = \tau - \frac14 \ln 3$. Điều này cho $3(1 + p) = e^{4\tau} (3 - p)$ và công thức cần tìm. Luật điều khiển tối ưu là $u = -p(T - t) \, x$. Khi $T \to \infty$ thì $p \to 3$, luật điều khiển tiến tới $u = -3x$, và vòng kín tiến tới $x' = -2x$.
:::

::: solution exr:lqrg-price-of-law
Ở đây $A + BK$ có các hàng $(0, 1)$ và $(-1, -2)$, và $Q + K^{\mathsf T} K$ có các hàng $(2, 2)$ và $(2, 4)$. Phương trình Lyapunov cho $x_{12} = 1$, $x_{22} = 3/2$ và $x_{11} = 3/2$, nên chi phí từ $x^0$ là $(x^0)^{\mathsf T} X x^0$ với $X = \begin{bmatrix} 3/2 & 1 \\ 1 & 3/2 \end{bmatrix}$. Từ $(1, 0)$, chi phí là $1.5$, lớn hơn $\sqrt2 \approx 1.4142$.
:::

::: solution exr:lqrg-integrator
@eq:lqrg-are trở thành $4 - p^2 = 0$, nên $p = 2$, độ lợi là $-2$, và vòng kín là $x' = -2x$. Vì $q > 0$, @thm:lqrg-detectable chỉ ra rằng $p = 2$ là nghiệm $p \ge 0$ duy nhất.
:::

::: solution exr:lqrg-fibonacci
$\mathcal{F}(p) = 1 + p - p^2/(1 + p) = (1 + 2p)/(1 + p)$. Các phần tử lặp từ $0$ là $1$, $3/2$, $8/5$ và $21/13$, là thương của các số Fibonacci. Vì $Q = 1 > 0$ và $K_0 = -1$ cho vòng kín $0$, @thm:lqrg-discrete áp dụng được. Điểm bất động là nghiệm của $p^2 - p - 1 = 0$, nên $p = \varphi = (1 + \sqrt5)/2$. Độ lợi là $-\varphi/(1 + \varphi) = -1/\varphi$, vì $1 + \varphi = \varphi^2$. Vòng kín là $x_{k+1} = (1 - 1/\varphi) x_k = \varphi^{-2} x_k \approx 0.382 \, x_k$.
:::

::: solution exr:lqrg-monotone
Vế phải của @eq:lqrg-riccati là một đa thức theo $P$, nên $P$ khả vi vô hạn lần. Lấy đạo hàm của $-P' = A^{\mathsf T} P + P A - P G P + Q$, ta được $-W' = A^{\mathsf T} W + W A - W G P - P G W = F^{\mathsf T} W + W F$. Vì $P(T) = 0$ nên phương trình tại $t = T$ cho $W(T) = -Q$.

Bây giờ đặt $V = -\Psi^{\mathsf T} Q \Psi$. Khi đó

$$ V' = -(\Psi')^{\mathsf T} Q \Psi - \Psi^{\mathsf T} Q \Psi' = F^{\mathsf T} \Psi^{\mathsf T} Q \Psi + \Psi^{\mathsf T} Q \Psi F = -F^{\mathsf T} V - V F , $$

và $V(T) = -Q$. Vậy $V$ và $W$ là nghiệm của cùng một phương trình tuyến tính với cùng giá trị tại $T$, và $V = W$ vì một phương trình tuyến tính chỉ có một nghiệm với một giá trị đã cho. Do đó $P'(t) = -\Psi(t)^{\mathsf T} Q \Psi(t) \preceq 0$. Với mỗi $v$, hàm $t \mapsto v^{\mathsf T} P(t) v$ có đạo hàm $-(\Psi(t) v)^{\mathsf T} Q \, \Psi(t) v \le 0$, nên nó không tăng. Vậy $P(t) \succeq P(t')$ với $t \le t'$.

Nếu $x' = F x$ thì $(\Psi x)' = -\Psi F x + \Psi F x = 0$, nên $\Psi(t) x(t) = \Psi(T) x(T) = x(T)$. Chuyển động tối ưu là nghiệm của $x' = F x$, nên dọc theo nó $x(t)^{\mathsf T} P'(t) x(t) = -x(T)^{\mathsf T} Q x(T)$. Điều này cho nhiều hơn tính đơn điệu trong chứng minh của @thm:lqrg-infinite: nó cho chính $P'$. Một chương trình xác nhận công thức này tới $10^{-13}$ cho bộ tích phân kép và cho một đối tượng điều khiển ngẫu nhiên có ba biến trạng thái. Với các thừa số theo thứ tự ngược lại, $-\Psi Q \Psi^{\mathsf T}$, công thức không còn đúng.
:::

::: solution exr:lqrg-jordan
Theo @prop:lqrg-pairs, $H$ đồng dạng với $-H^{\mathsf T}$. Mỗi khối Jordan đồng dạng với chuyển vị của nó qua phép hoán vị đảo ngược thứ tự của cơ sở. Vậy mỗi ma trận đồng dạng với chuyển vị của nó, và $-H^{\mathsf T}$ đồng dạng với $-H$. Viết một khối Jordan dưới dạng $\lambda I + U$, trong đó $U$ có các số một ngay trên đường chéo và các số không ở mọi chỗ khác. Ma trận $-(\lambda I + U)$ đồng dạng với $-\lambda I + U$ qua ma trận đường chéo có các phần tử $1, -1, 1, \dots$. Vậy với $-\lambda$, dạng Jordan của $-H$ có đúng các khối mà $H$ có với $\lambda$. Vì $H$ đồng dạng với $-H$ nên ta có điều cần chứng minh.
:::

::: solution exr:lqrg-cross-term
Với $u = v - R^{-1} N^{\mathsf T} x$, khai triển: $x^{\mathsf T} Q x + 2 x^{\mathsf T} N u + u^{\mathsf T} R u = x^{\mathsf T} (Q - N R^{-1} N^{\mathsf T}) x + v^{\mathsf T} R v$, và $x' = (A - B R^{-1} N^{\mathsf T}) x + B v$. Ma trận $\hat Q = Q - N R^{-1} N^{\mathsf T}$ là nửa xác định dương: nó là giá trị của dạng khối tại $(x, -R^{-1} N^{\mathsf T} x)$. Cặp $(\hat A, B)$ với $\hat A = A - B R^{-1} N^{\mathsf T}$ ổn định hóa được khi $(A, B)$ ổn định hóa được, vì $A + BK = \hat A + B (K + R^{-1} N^{\mathsf T})$. Ánh xạ $u \mapsto v$ là một song ánh giữa các điều khiển. Vậy phương trình Riccati là $\hat A^{\mathsf T} P + P \hat A - P G P + \hat Q = 0$, điều khiển $v$ tối ưu là $-R^{-1} B^{\mathsf T} P x$, và luật điều khiển tối ưu là $u = -R^{-1} (B^{\mathsf T} P + N^{\mathsf T}) x$.
:::

::: solution exr:lqrg-tracking
$0 = 2 + u_r$ cho $u_r = -2$. Cho $x(t) \to 2$, và chọn $t_0$ với $x(t) \in [1.5, 2.5]$ khi $t \ge t_0$. Với mỗi $s \ge t_0$, $x(s + 1) - x(s) = \int_s^{s + 1} (x + u) \, dt \ge 1.5 + \int_s^{s + 1} u \, dt$. Vậy $\int_s^{s + 1} u \, dt \le -0.5$, và theo bất đẳng thức Cauchy-Schwarz $\int_s^{s + 1} u^2 \, dt \ge 0.25$. Chi phí là vô hạn. Với $e = x - 2$ và $w = u + 2$ ta có $e' = e + w$ và chi phí $\int (e^2 + w^2) \, dt$. Khi đó $p = 1 + \sqrt2$, và luật điều khiển là $u = -2 - (1 + \sqrt2)(x - 2)$, với $e' = -\sqrt2 \, e$.
:::

::: solution exr:lqrg-free-mode
Cho $P$ có các phần tử $p_{11}$, $p_{12}$, $p_{22}$. Phần tử $(1, 2)$ của @eq:lqrg-are là $-p_{12} (p_{11} + p_{22}) = 0$, vì tổng các phần tử trên đường chéo của $A$ bằng $0$. Nếu $p_{12} \ne 0$ thì $p_{22} = -p_{11}$, và các phần tử trên đường chéo cho $2 p_{11} - p_{11}^2 = p_{12}^2$ và $2 p_{11} - p_{11}^2 + 1 = p_{12}^2$, mâu thuẫn. Vậy $p_{12} = 0$, $2 p_{11} - p_{11}^2 = 0$ và $1 - 2 p_{22} - p_{22}^2 = 0$. Bốn nghiệm là $\operatorname{diag}(p_{11}, p_{22})$ với $p_{11} \in \{0, 2\}$ và $p_{22} \in \{-1 - \sqrt2, -1 + \sqrt2\}$. Hai nghiệm là nửa xác định dương, và nghiệm nhỏ nhất trong hai nghiệm đó, $\operatorname{diag}(0, \sqrt2 - 1)$, là ma trận của @thm:lqrg-infinite. Vòng kín của nó $A - P = \operatorname{diag}(1, -\sqrt2)$ không phải là ma trận Hurwitz. Nghiệm ổn định hóa là $\operatorname{diag}(2, \sqrt2 - 1)$, với vòng kín $\operatorname{diag}(-1, -\sqrt2)$. Tính phát hiện được không thỏa mãn: $A e_1 = e_1$ và $Q e_1 = 0$.
:::

::: solution exr:lqrg-half
Đặt $F = A + \frac12 B K$. @eq:lqrg-margin với $M = \frac12 I$ cho $F^{\mathsf T} P + P F = -Q$. Nếu $F v = \lambda v$ với $v \ne 0$ và $\operatorname{Re} \lambda \ge 0$ thì $2 \operatorname{Re} \lambda \, v^* P v = -v^* Q v < 0$, nhưng vế trái lớn hơn hoặc bằng $0$. Vậy $F$ là ma trận Hurwitz. Trong @ex:lqrg-margin-sharp, $p = 1 + \sqrt{1 + q} > 2$ với $q > 0$, và độ dự trữ biên độ là $(1/p, \infty)$, chứa $\frac12$.
:::

::: solution exr:lqrg-compute
1. Trên máy thử của chúng tôi, các sai số với $i = 0, \dots, 5$ là $22.50$, $3.362$, $0.1165$, $1.398 \cdot 10^{-4}$, khoảng $2 \cdot 10^{-10}$, và sau đó là một mức nằm giữa $10^{-12}$ và $10^{-10}$. Hai số cuối phụ thuộc vào chương trình giải phương trình Lyapunov và vào cách ta tính $P$. Trên máy thử của chúng tôi, hai chương trình giải cho $1.9 \cdot 10^{-10}$ và $1.7 \cdot 10^{-10}$ với $i = 4$. Số chữ số đúng tăng gấp đôi cho tới khi sai số làm tròn của chương trình giải lấn át.
2. Với các độ dài bước $0.001, \dots, 0.065$, dãy hội tụ. Với độ dài bước $0.066$, dãy rời khỏi $\mathcal{S}$ ở lần lặp thứ ba, $k_3 \approx -0.4395$. Với $\eta = 0.065$, chi phí tăng ở bước thứ hai, từ $1.956$ lên $3.382$ trên $C^*$, trước khi hội tụ. Ở đây $C''(k^*) = 12.261$, và với $\eta = 0.05$ ta có $1/(1 - \eta C''(k^*))^2 = 6.679$. Các tỉ số $(C(k_j) - C^*) / (C(k_{j+1}) - C^*)$ trong @ex:lqrg-descent-scalar với $j = 8, 9, 10$ là $6.681$, $6.680$ và $6.679$.
:::

::: solution exr:lqrg-one-step
Đạo hàm của $x_0^2 + u_0^2 + s (2 x_0 + u_0)^2$ theo $u_0$ bằng $0$ tại $u_0 = -2 s x_0 / (1 + s)$, và chi phí nhỏ nhất là $x_0^2 (1 + 4s/(1 + s))$. Theo @eq:lqrg-riccati-map, $\mathcal{F}(s) = 1 + 4s - 4s^2/(1 + s) = 1 + 4s/(1 + s)$ và $K_s = -2s/(1 + s)$, cùng kết quả. Khi $s \to \infty$ thì $u_0 \to -2 x_0$, nên $x_1 \to 0$, và chi phí tiến tới $5 x_0^2$.
:::

::: solution exr:lqrg-largest
Trừ hai phương trình cho nhau: $A^{\mathsf T} D + D A - P G P + X G X = 0$. Với $X = P - D$, $X G X = P G P - P G D - D G P + D G D$, nên $A^{\mathsf T} D + D A - P G D - D G P + D G D = 0$, tức là $A_P^{\mathsf T} D + D A_P = -D G D$. Vì $A_P$ là ma trận Hurwitz và $D G D \succeq 0$ nên @lem:lqrg-lyapunov cho $D \succeq 0$. Trong @exr:lqrg-free-mode, $\operatorname{diag}(2, \sqrt2 - 1)$ lớn hơn hoặc bằng cả bốn nghiệm.
:::

::: solution exr:lqrg-discount
$z' = -\frac{\delta}{2} z + e^{-\delta t/2} (A x + B u) = (A - \frac{\delta}{2} I) z + B v$, và chi phí là $\int_0^\infty (z^{\mathsf T} Q z + v^{\mathsf T} R v) \, dt$. Ánh xạ $u \mapsto v$ là một song ánh giữa các điều khiển trong $L^2_{\mathrm{loc}}$. Nếu $A + B K_0$ là ma trận Hurwitz thì $A - \frac{\delta}{2} I + B K_0$ cũng vậy, vì các trị riêng của nó là các trị riêng của $A + B K_0$ dời sang trái một khoảng $\delta/2$. Vậy $(A - \frac{\delta}{2} I, B)$ ổn định hóa được, và @thm:lqrg-infinite áp dụng được. Nếu $P_\delta$ là ma trận của @thm:lqrg-infinite với $A - \frac{\delta}{2} I$ thì điều khiển tối ưu $v = -R^{-1} B^{\mathsf T} P_\delta z$ cho $u = -R^{-1} B^{\mathsf T} P_\delta x$, một luật điều khiển không phụ thuộc vào thời gian. Với $x' = x + u$ và $q = r = 1$, đặt $a = 1 - \delta/2$: khi đó $p = a + \sqrt{a^2 + 1}$ và $u = -p x$. Điều khiển $u = 0$ có chi phí $\int_0^\infty e^{(2 - \delta) t} (x^0)^2 \, dt$, hữu hạn khi và chỉ khi $\delta > 2$.
:::

::: solution exr:lqrg-sdp
1. Với $E = \begin{bmatrix} I & -N R^{-1} \\ 0 & I \end{bmatrix}$, tích $E \begin{bmatrix} M & N \\ N^{\mathsf T} & R \end{bmatrix} E^{\mathsf T}$ là ma trận khối đường chéo với các khối $M - N R^{-1} N^{\mathsf T}$ và $R$. Vì $E$ khả nghịch nên một trong hai ma trận là nửa xác định dương khi và chỉ khi ma trận kia là nửa xác định dương.
2. Dọc theo mỗi điều khiển, $\frac{d}{dt} x^{\mathsf T} X x = x^{\mathsf T} (A^{\mathsf T} X + X A) x + 2 x^{\mathsf T} X B u$. Ma trận khối tại $(x, u)$ cho $\frac{d}{dt} x^{\mathsf T} X x \ge -(x^{\mathsf T} Q x + u^{\mathsf T} R u)$. Vậy chi phí trên $[0, T]$ lớn hơn hoặc bằng $(x^0)^{\mathsf T} X x^0 - x(T)^{\mathsf T} X x(T)$. Với luật điều khiển tối ưu, $x(T) \to 0$ theo @thm:lqrg-detectable, nên $(x^0)^{\mathsf T} P x^0 \ge (x^0)^{\mathsf T} X x^0$ với mỗi $x^0$.
3. Theo phần 1 với $M = A^{\mathsf T} P + P A + Q$ và $N = P B$, ma trận khối của $P$ là nửa xác định dương, vì $M - N R^{-1} N^{\mathsf T} = 0$. Vậy $P$ chấp nhận được, và theo phần 2, $\operatorname{tr} X \le \operatorname{tr} P$ với mỗi $X$ chấp nhận được. Nếu $\operatorname{tr} X = \operatorname{tr} P$ thì $P - X \succeq 0$ có vết bằng $0$, nên $X = P$.
:::

::: solution exr:lqrg-convex-gains
Theo @thm:stbz-ackermann, mỗi đa thức monic thực $p$ bậc $n$ là $\det(sI - A - bK)$ với đúng một $K$, cụ thể là $K = -e_n^{\mathsf T} \mathcal{C}(A, b)^{-1} p(A)$. Độ lợi $K$ này là một hàm afin của $n$ hệ số của $p$. Mỗi $K$ đến từ đa thức riêng của nó, nên ánh xạ afin này từ $\mathbb{R}^n$ vào $\mathbb{R}^{1 \times n}$ là một song ánh. Ánh xạ ngược của nó cũng afin. Vậy các hệ số của $\det(sI - A - bK)$ là các hàm afin của $K$, và mỗi đa thức monic thực đạt được với đúng một $K$.

1. Một đa thức bậc hai monic $s^2 + c_1 s + c_0$ là đa thức Hurwitz khi và chỉ khi $c_1 > 0$ và $c_0 > 0$: các nghiệm có tổng $-c_1$ và tích $c_0$. Tập này lồi, và nghịch ảnh của nó qua một ánh xạ afin cũng lồi.
2. Bước Routh @thm:fbck-routh cho $s^3 + c_2 s^2 + c_1 s + c_0$ với $c_2 > 0$ đa thức bậc hai $c_2 s^2 + (c_1 - c_0/c_2) s + c_0$. Vậy đa thức bậc ba là đa thức Hurwitz khi và chỉ khi $c_2 > 0$, $c_0 > 0$ và $c_2 c_1 > c_0$. Hai đa thức bậc ba đã cho thỏa điều kiện này, vì $1 > 0.99$ và $9 > 8.9$. Trung bình của chúng $s^3 + 2 s^2 + 2 s + 4.945$ không thỏa, vì $4 < 4.945$. Trung bình của hai độ lợi cho đa thức trung bình, nên nó không làm ổn định.
:::

::: solution exr:lqrg-lean-square
Khai triển vế phải: $r (u + bpx/r)^2 = r u^2 + 2 b p x u + b^2 p^2 x^2 / r$. Hiệu của hai vế là $x^2 (2ap - p^2 b^2 / r + q) = 0$. Phép chứng minh trước hết chứng minh khai triển này bằng `field_simp` và `ring`, rồi đóng mục tiêu bằng $x^2$ nhân với giả thiết. Lean với Mathlib chấp nhận chứng minh này.

```lean
import Mathlib

/-- The completion of the square for a scalar system. If `p` solves the
algebraic Riccati equation `2 a p - p² b² / r + q = 0`, then
`q x² + r u² + 2 p x (a x + b u) = r (u + b p x / r)²`. -/
theorem lqrg_square (a b q r p x u : ℝ) (hr : r ≠ 0)
    (h : 2 * a * p - p ^ 2 * b ^ 2 / r + q = 0) :
    q * x ^ 2 + r * u ^ 2 + 2 * p * x * (a * x + b * u) = r * (u + b * p * x / r) ^ 2 := by
  have e : r * (u + b * p * x / r) ^ 2 = r * u ^ 2 + 2 * b * p * x * u + b ^ 2 * p ^ 2 * x ^ 2 / r := by
    field_simp
    ring
  rw [e]
  linear_combination x ^ 2 * h
```
:::
