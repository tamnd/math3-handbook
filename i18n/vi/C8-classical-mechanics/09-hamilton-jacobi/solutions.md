---
title: "Lời giải"
source: content/C8-classical-mechanics/09-hamilton-jacobi/solutions.md
source_hash: "0f4aef31"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hjac-opening
1. $p = 2P$ và $Q = 2q$, nên ánh xạ là $(q, p) \mapsto (2q, \frac12p)$.
2. $p = Pq$ và $Q = \frac12q^2$. Vậy ánh xạ là $(q, p) \mapsto (\frac12q^2, p/q)$, và $dQ \wedge dP = q\,dq \wedge \bigl( \frac1qdp - \frac p{q^2}dq \bigr) = dq \wedge dp$. Nó là nâng đối tiếp xúc của $h(q) = \frac12q^2$.
3. $Q^i - q^i = \varepsilon\,\partial G/\partial P_i$ và $p_i - P_i = \varepsilon\,\partial G/\partial q^i$. Đến bậc nhất ta có thể lấy $G$ tại $(q, p)$. Vậy $Q - q = \varepsilon\,\partial G/\partial p$ và $P - p = -\varepsilon\,\partial G/\partial q$. Đây là một bước có độ dài $\varepsilon$ dọc theo trường $X_G$, tức là các phương trình Hamilton cho $G$.
:::

::: answer chk:hjac-equation
1. $\frac12\bigl( (\partial_xS)^2 + (\partial_yS)^2 \bigr) - 1/\sqrt{x^2 + y^2} = E$.
2. Không. Nó là nghiệm của phương trình với $K = P_1^2$ cho một khối lượng đơn vị, nhưng nó không phụ thuộc $P_2$. Ma trận các đạo hàm hỗn hợp có một cột gồm các số không.
3. Với $K = P$ ta cần $\frac12(S')^2 = P$, nên $S = \pm\sqrt{2P}\,q$ với $P > 0$. Khi đó $Q = \pm q/\sqrt{2P}$. Tốc độ của nó là $K'(P) = 1$, nên $Q$ là thời gian kể từ khi điểm ở $0$. Với $K = \frac12P^2$ lấy $S = qP$. Khi đó $Q = q$ là vị trí, và tốc độ của nó là vận tốc $P$. Ta có thể cộng một hàm của $P$ vào $S$. Điều này chỉ dời $Q$ một hằng số trên mỗi chuyển động.
:::

::: answer chk:hjac-principal
1. Vận tốc là $(q - q_0)/(t - t_0)$, nên $\mathcal{S} = m\lvert q - q_0 \rvert^2/(2(t - t_0))$. Khi đó $\frac1{2m}\lvert \partial\mathcal{S}/\partial q \rvert^2 = m\lvert q - q_0 \rvert^2/(2(t - t_0)^2) = -\partial\mathcal{S}/\partial t$.
2. $\partial\mathcal{S}/\partial q = \nu(q\cos\nu t - q_0)/\sin\nu t$. Chuyển động là $q(s) = q_0\cos\nu s + \frac{p_0}\nu\sin\nu s$ với $p_0 = \nu(q - q_0\cos\nu t)/\sin\nu t$. Động lượng cuối của nó là $-\nu q_0\sin\nu t + p_0\cos\nu t = \nu\bigl( q\cos\nu t - q_0(\cos^2\nu t + \sin^2\nu t) \bigr)/\sin\nu t$, cùng giá trị đó.
3. Đúng một chuyển động với mỗi $q$, vì $\sin\frac{3\pi}2 = -1$ và do đó $p_0 = -q$. Các chuyển động cắt nhau tại $t = \pi$, nhưng sau đó chúng lại tách ra. Động lượng đầu là một hàm trơn của $(q, t)$ cả với $\pi < t < 2\pi$, và ở đó $\mathcal{S}$ được xác định bằng cùng công thức. Nhưng tác dụng không có cực tiểu tại các chuyển động này.
:::

::: answer chk:hjac-separation
1. Lấy $P_j$ là năng lượng của dao động tử $j$. Khi đó $w_j = \pm\sqrt{2P_j - \nu_j^2(q^j)^2}$ và $K = P_1 + P_2$.
2. $w_x = P_1$ và $w_y = \pm\sqrt{2(E - by) - P_1^2}$. Với $b \ne 0$ và dấu trên, $S = P_1x - \frac1{3b}\bigl( 2(E - by) - P_1^2 \bigr)^{3/2}$, với các tham số $(P_1, E)$ và $K = E$.
3. Định lý hàm ẩn cần điều này để giải ra $w_j$. Tại một điểm quay lại $\partial H/\partial p_r = p_r/m = 0$. Ở đó hai nghiệm $\pm\sqrt{\dots}$ gặp nhau, và không nghiệm nào là một hàm trơn của $r$ và các tham số.
:::

::: answer chk:hjac-kepler
1. Với một quỹ đạo tròn $a = r_0$. Vậy $\Lambda = \sqrt{r_0}$ và $\ell' = r_0^{-3/2}$. Các động lượng $\Lambda = M$ và $M_3$ tồn tại, và $h$ tồn tại nếu $\lvert M_3 \rvert < M$. Các góc $\ell$ và $g$ không tồn tại.
2. $M^2 = mka(1 - e^2) = \Lambda^2(1 - e^2)$, nên $e = \sqrt{1 - M^2/\Lambda^2}$.
3. $M_3 = 0$ có nghĩa là $\mathbf{M}$ trực giao với trục $x_3$, nên mặt phẳng của quỹ đạo chứa trục này. Hình dạng là một đường cônic bất kỳ có tiêu điểm $\mathbf{0}$. Các elip với $0 < e < 1$ thuộc $\mathcal{D}$, vì $0 < M$. Các tọa độ $\vartheta$, $\varphi$ không dùng được ở nơi một quỹ đạo như vậy cắt trục, nhưng các biến Delaunay thì vẫn dùng được.
:::

::: answer chk:hjac-two-centers
1. Khi đứng yên tại $(0, y)$ cả hai số hạng của @eq:hjac-two-centers-f là $0$, nên $F = 0$. Trên trục $x$ ta có $xp_y - yp_x = 0$, nên $F = \frac12c^2p_x^2 + cx\bigl( \frac{k_1}{x + c} - \frac{k_2}{x - c} \bigr)$.
2. $H = (p_\xi^2 + p_\eta^2)/(2c^2(\cosh^2\xi - \cos^2\eta))$ là hạt tự do trong tọa độ eliptic, và $F = \frac12\bigl( (xp_y - yp_x)^2 + c^2p_x^2 \bigr)$. Ở đây mômen động lượng và $p_x$ đều không đổi.
3. Trên đoạn thẳng $\xi = 0$, nên $\cosh\xi = 1$. Nhưng $\cosh\xi \ge 1.926074$ dọc theo chuyển động.
:::

::: answer chk:hjac-fronts
1. Các mặt sóng là các đường tròn quanh $0$. Các tia là nghiệm của $q' = \sqrt{2E}\,q/\lvert q \rvert$, nên chúng là các bán kính, chạy ra ngoài với tốc độ $\sqrt{2E}$.
2. Bán kính thông thường vào khoảng $0.1/\sqrt{2(1 - y)}$. Nó là $0.070711$ tại $y = 0$ và $0.1$ tại $y = \frac12$.
3. $S$ trơn trên mặt cầu bỏ đi hai cực. Với $U = 0$ và $E = \frac12$ mêtric Jacobi là mêtric thông thường. Phần 3 nói rằng một cung kinh tuyến giữa hai điểm ngắn hơn mọi đường cong khác trong $V$ giữa chúng. Với hai điểm trên các kinh tuyến khác nhau, nó chỉ cho cận dưới $S(q_1) - S(q_0)$ của độ dài.
:::

## Lời giải

::: solution exr:hjac-identity
$p_i = \partial S/\partial q^i = P_i$ và $Q^i = \partial S/\partial P_i = q^i$. Với hàm thứ hai $p = P$ và $Q = q + a$, một phép tịnh tiến các vị trí.
:::

::: solution exr:hjac-swap
Từ @prop:hjac-types, $p = \partial S_1/\partial q = Q$ và $P = -\partial S_1/\partial Q = -q$. Với ánh xạ này $\partial Q/\partial p = 1$, $\partial P/\partial p = 0$, $\partial Q/\partial q = 0$ và $\partial P/\partial q = -1$. Vậy nó có các loại $S_1$ và $S_4$. Nó không có hàm $S_2(q, P)$ hay $S_3(p, Q)$ nào, vì $P = -q$ và $Q = p$: các cặp này không phải là tọa độ. Hàm $S_4(p, P) = pP$ cho $q = -P$ và $Q = p$.
:::

::: solution exr:hjac-free
Phương trình là $\frac{\partial S}{\partial t} + \frac1{2m}\bigl\lvert \frac{\partial S}{\partial q} \bigr\rvert^2 = 0$. Ở đây $\frac{\partial S}{\partial t} = -m\lvert q - P \rvert^2/(2t^2)$ và $\frac{\partial S}{\partial q} = m(q - P)/t$, nên nó đúng. Ma trận các đạo hàm hỗn hợp là $-\frac mtI$, và ma trận này khả nghịch. Bây giờ $Q = \partial S/\partial P = -m(q - P)/t$. Vậy $q(t) = P - \frac1mQt$: tham số $P$ là vị trí tại $t = 0$, và $-Q$ là động lượng. Hàm $S$ này là hàm chính với điểm xuất phát $q_0 = P$.
:::

::: solution exr:hjac-generating
1. Cho $A = (\partial^2S/\partial q^i\,\partial P_j)$. Đạo hàm của $\alpha(q, P) = (q, \partial S/\partial q)$ có định thức $\det A$, và đạo hàm của $\beta(q, P) = (\partial S/\partial P, P)$ có định thức $\det A^{\mathsf T}$. Cả hai đều khác $0$. Theo @thm:inverse-function cả hai ánh xạ là các vi phôi từ một lân cận của $(q_0, P_0)$ lên các tập mở. Vậy $\Phi = \beta \circ \alpha^{-1}$ là một vi phôi từ một lân cận của $(q_0, p_0)$ lên một lân cận của $(Q_0, P_0)$, và @eq:hjac-generating nói đúng rằng $\Phi(\alpha(q, P)) = \beta(q, P)$. Phương trình @eq:hjac-ds là định nghĩa của $dS$. Đạo hàm của nó cho $\alpha^*\bigl( \sum dq^i \wedge dp_i \bigr) = \beta^*\bigl( \sum dQ^i \wedge dP_i \bigr)$. Vì $\alpha$ là một vi phôi, $\Phi$ là chính tắc.
2. Bây giờ $\alpha$ là đơn ánh trên $D$. Nó là một vi phôi địa phương, nên $\alpha(D)$ là mở, và $\alpha^{-1}$ trơn trên tập đó. Khi đó $\Phi = \beta \circ \alpha^{-1}$ xác định trên toàn bộ $\alpha(D)$, và nó là chính tắc theo cùng phép tính đó. (Nó chỉ là đơn ánh nếu $\beta$ là đơn ánh.)
3. Đạo hàm của $(q, p) \mapsto (q, P(q, p))$ có định thức $\det(\partial P/\partial p) \ne 0$. Vậy $(q, P)$ là các tọa độ gần điểm này. Trong chúng dạng $\theta = p\,dq + Q\,dP$ có $d\theta = -\sum dq^i \wedge dp_i + \sum dQ^i \wedge dP_i = 0$. Trên một hình cầu quanh $(q_0, P_0)$ có một $S$ với $dS = \theta$ theo @thm:drc-poincare-lemma, và đây là @eq:hjac-generating. Ma trận của nó là $\partial p/\partial P$ tại một $q$ cố định, nghịch đảo của $\partial P/\partial p$, nên nó khả nghịch. Hai hàm như vậy có cùng vi phân, nên trên một hình cầu chúng khác nhau một hằng số.
:::

::: solution exr:hjac-oscillator
Đặt $E = \nu I$. Khi đó với $\lvert q \rvert < \sqrt{2I/\nu}$
$$ S(q, I) = \int_0^q\sqrt{2\nu I - \nu^2s^2}\,ds , \qquad Q = \frac{\partial S}{\partial I} = \int_0^q\frac{\nu\,ds}{\sqrt{2\nu I - \nu^2s^2}} = \arcsin\Bigl( q\sqrt{\frac{\nu}{2I}} \Bigr) , \qquad K(I) = \nu I . $$
Với $\varphi = Q$ ta được $q = \sqrt{2I/\nu}\sin\varphi$ và $p = \sqrt{2\nu I - \nu^2q^2} = \sqrt{2\nu I}\cos\varphi$. Các phương trình mới là $I' = 0$ và $\varphi' = \nu$. Với $\nu = 1$ đây là các công thức của @ex:cano-polar. Hàm sinh chỉ cho phần $\lvert\varphi\rvert < \frac\pi2$, nơi $p > 0$. Các công thức cho $q$ và $p$ là chính tắc với mọi $\varphi$.
:::

::: solution exr:hjac-falling
Phương trình là $\frac12\bigl( (\partial_xS)^2 + (\partial_yS)^2 \bigr) + by = E$. Trên tập $2(E - by) > P_1^2$, với phần đi lên của chuyển động,
$$ S = P_1x - \frac1{3b}\bigl( 2(E - by) - P_1^2 \bigr)^{3/2} . $$
Cho $w = \sqrt{2(E - by) - P_1^2}$. Khi đó $\partial S/\partial y = w$ và ma trận các đạo hàm của $(P_1, w)$ theo $(P_1, E)$ có định thức $1/w \ne 0$. Ở đây $K = E$. Theo @thm:hjac-jacobi
$$ \frac{\partial S}{\partial E} = -\frac wb = t - t_0 , \qquad \frac{\partial S}{\partial P_1} = x + \frac{P_1w}b = Q^1 . $$
Vậy $x = Q^1 + P_1(t - t_0)$. Từ $w^2 = b^2(t - t_0)^2$ ta được $y = \frac1b\bigl( E - \frac12P_1^2 \bigr) - \frac b2(t - t_0)^2$. Với $P_1 \ne 0$ đặt $t - t_0 = (x - Q^1)/P_1$. Quỹ đạo là parabol $y = \frac1b\bigl( E - \frac12P_1^2 \bigr) - \frac b{2P_1^2}(x - Q^1)^2$. Phần rơi xuống, với $-w$, cho nửa kia của nó.
:::

::: solution exr:hjac-central
1. Ở nơi $w_r > 0$, $r$ tăng theo $t$, nên ta có thể dùng $r$ làm biến của chuyển động. Khi đó $\dfrac{d\theta}{dr} = \dfrac{\theta'}{r'} = \dfrac{M}{mr^2}\cdot\dfrac m{w_r} = \dfrac M{r^2w_r}$. Lấy tích phân theo $r$.
2. Ta có $M_3 = M\cos\iota$ và $\sin^2\vartheta = 1 - \sin^2\iota\sin^2\psi$. Vậy $\sin^2\vartheta - \cos^2\iota = \sin^2\iota\cos^2\psi$, và căn là
$$ \sqrt{M^2 - \frac{M_3^2}{\sin^2\vartheta}} = \frac{M\sin\iota\cos\psi}{\sin\vartheta} . $$
Từ $-\sin\vartheta\,d\vartheta = \sin\iota\cos\psi\,d\psi$ ta được $-d\vartheta/\text{căn} = d\psi/M$. Các cận $s = \vartheta$ và $s = \frac\pi2$ ứng với $\psi$ và $0$. Vậy đạo hàm theo $M$ là
$$ \int_\vartheta^{\pi/2}\frac{M\,ds}{\sqrt{M^2 - M_3^2/\sin^2s}} = \int_0^\psi d\psi' = \psi , $$
và đạo hàm theo $M_3$ là $-\int_0^\psi\dfrac{\cos\iota}{\sin^2\vartheta}\,d\psi'$. Dọc theo chuyển động $mr^2\sin^2\vartheta\,\varphi' = M_3$ và $mr^2\psi' = M$. Vậy $d\varphi/d\psi = \cos\iota/\sin^2\vartheta$. Đây là một điều về đường tròn lớn, và nó không phụ thuộc vào cách vật chạy dọc theo đường tròn đó. Tại điểm nút $\varphi = h$ và $\psi = 0$. Vậy tích phân là $-(\varphi - h)$.
:::

::: solution exr:hjac-running
$E = \frac12 \cdot 1.44 - 1 = -0.28$ và $a = 1/0.56 = 25/14 = 1.785714$. Vậy $\Lambda = \sqrt a = 1.336306$ và $\ell' = \Lambda^{-3} = 0.419066$. Vật xuất phát tại điểm gần nhất, vì $\mathbf{x} \cdot \mathbf{p} = 0$ và $1 < a$. Vậy $\ell = \pi/2$ tại $t = T/4 = 3.748330$. Tại thời điểm này $u - 0.44\sin u = \pi/2$, nên $u > \pi/2$. Vật ở gần điểm xa nhất hơn: tọa độ $a(\cos u - e)$ của nó dọc theo trục là âm (@sec:nwtn-kepler-equation), nên $f > \pi/2$. Nó đã đi hơn một phần tư vòng quanh tâm.
:::

::: solution exr:hjac-compute
| $N$ | $2t - T$ | $2\theta - 2\pi$ |
| --- | --- | --- |
| 1 | $0$ | $2.62 \cdot 10^{-3}$ |
| 2 | $0$ | $-7.60 \cdot 10^{-4}$ |
| 4 | $0$ | $-2.35 \cdot 10^{-6}$ |
| 8 | $0$ | $-2 \cdot 10^{-11}$ |

Ở đây $0$ có nghĩa là nhỏ hơn $10^{-12}$. Với $U = -1/r$ biến $s$ là dị thường tâm sai, và $dt/ds = \sqrt a\,r = \sqrt a\,a(1 - e\cos s)$. Các điểm Gauss của tất cả các phần nằm đối xứng quanh $s = \pi/2$, nơi $\cos s$ là lẻ. Vậy côsin cho $0$, và hằng số được tích phân chính xác. Điều này chỉ xảy ra với $s_1 = \pi$. Với góc, $d\theta/ds$ là một hằng số nhân với $1/(1 - e\cos s)$, và sai số giảm nhanh theo $N$, nhưng nó không phải là $0$. Hàm trong gói là `Quadrature` trong `examples/C8/hamjac`.
:::

::: solution exr:hjac-lean
Bổ đề cần ba điều: $f$ khả tích trên khoảng, $f$ đo được gần $x$, và $f$ liên tục tại $x$. Tất cả suy ra từ tính liên tục của $f$.

```lean
example (f : ℝ → ℝ) (hf : Continuous f) (x : ℝ) :
    HasDerivAt (fun u => ∫ s in (0 : ℝ)..u, f s) (f x) x :=
  intervalIntegral.integral_hasDerivAt_right (hf.intervalIntegrable 0 x)
    (hf.stronglyMeasurableAtFilter _ _) hf.continuousAt
```
:::

::: solution exr:hjac-time
Dùng $(q, P, t)$ làm tọa độ của không gian các trạng thái và thời gian. Theo @eq:hjac-mixed, điều này làm được gần mỗi điểm của miền xác định. Khi đó $dS = p\,dq + Q\,dP + \frac{\partial S}{\partial t}dt$. Lấy $d$ của cả hai vế, và dùng $d\frac{\partial S}{\partial t} = dK - dH$. Kết quả là
$$ \sum_i dq^i \wedge dp_i + dH \wedge dt = \sum_i dQ^i \wedge dP_i + dK \wedge dt . $$
Gọi dạng này là $\Omega_H$. Một đường cong $(q(t), p(t), t)$ với vectơ tiếp xúc $V$ là nghiệm của các phương trình Hamilton cho $H$ khi và chỉ khi $i_V\Omega_H = 0$. Thật vậy, $V$ có các thành phần $q'$, $p'$ và $1$, nên
$$ i_V\Omega_H = \sum_i \Bigl( q'^i - \frac{\partial H}{\partial p_i} \Bigr) dp_i - \sum_i \Bigl( p_i' + \frac{\partial H}{\partial q^i} \Bigr) dq^i + c\,dt $$
với một số $c$ nào đó. Nếu $i_V\Omega_H = 0$, thì mọi ngoặc đều là $0$. Nếu các ngoặc là $0$, thì $c = i_V\Omega_H(V) = \Omega_H(V, V) = 0$, và do đó $i_V\Omega_H = 0$. Vế phải của phương trình thứ nhất có cùng dạng theo $(Q, P)$ và $K$. Vậy cùng điều kiện đó trên cùng đường cong đó nói rằng $(Q(t), P(t))$ là nghiệm của các phương trình Hamilton cho $K$.
:::

::: solution exr:hjac-jacobi
Mọi đạo hàm của $S$ được lấy tại $(q(t), P, t)$ và các đạo hàm của $H$ tại $(q(t), p(t), t)$.

1. Lấy đạo hàm của @eq:hjac-jacobi theo $t$, và của @eq:hjac-time theo $P_i$:
$$ \sum_j\frac{\partial^2S}{\partial P_i\,\partial q^j}q'^j + \frac{\partial^2S}{\partial P_i\,\partial t} = 0 , \qquad \frac{\partial^2S}{\partial P_i\,\partial t} + \sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial P_i\,\partial q^j} = 0 . $$
Trừ hai phương trình. Khi đó $\sum_j\frac{\partial^2S}{\partial P_i\,\partial q^j}\bigl( q'^j - \frac{\partial H}{\partial p_j} \bigr) = 0$ với mọi $i$. Ma trận khả nghịch, nên $q'^j = \partial H/\partial p_j$. Tiếp theo lấy đạo hàm của $p_i(t) = \partial S/\partial q^i$ theo $t$, và của @eq:hjac-time theo $q^i$:
$$ p_i' = \sum_j\frac{\partial^2S}{\partial q^i\,\partial q^j}q'^j + \frac{\partial^2S}{\partial q^i\,\partial t} , \qquad \frac{\partial^2S}{\partial q^i\,\partial t} + \frac{\partial H}{\partial q^i} + \sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial q^i\,\partial q^j} = 0 . $$
Với $q'^j = \partial H/\partial p_j$ hai phương trình này cho $p_i' = -\partial H/\partial q^i$.
2. Đặt $Q^i = \frac{\partial S}{\partial P_i}(q_0, P, t_0)$. Theo @eq:hjac-complete và @thm:implicit-function các phương trình @eq:hjac-jacobi có một nghiệm trơn $\tilde{q}(t)$ gần $t_0$ với $\tilde{q}(t_0) = q_0$. Theo phần 1, $\tilde{q}(t)$ và $\tilde{p}(t) = \frac{\partial S}{\partial q}(\tilde{q}(t), P, t)$ là nghiệm của các phương trình Hamilton. Chúng có các giá trị đầu $q_0$ và $p_0$. Một nghiệm được xác định bởi các giá trị đầu của nó, nên đây là chuyển động đã cho.
3. Trong các tọa độ mới $H$ là $K(P)$ theo @eq:hjac-kp. Ánh xạ không phụ thuộc $t$, nên theo @prop:hjac-time các chuyển động là nghiệm của các phương trình Hamilton cho $K$. Đó là $P_i' = -\partial K/\partial Q^i = 0$ và $Q'^i = \partial K/\partial P_i$. Vế phải không đổi, vì $P$ không đổi. Vậy $Q^i(t) = Q^i(0) + \frac{\partial K}{\partial P_i}t$, và $Q^i = \frac{\partial S}{\partial P_i}(q(t), P)$.
:::

::: solution exr:hjac-principal-function
Nghiệm của các phương trình Hamilton phụ thuộc trơn vào $s$ và vào động lượng đầu, và động lượng này là một hàm trơn của $(q, t)$. Vậy $\gamma_{q, t}(s)$ trơn theo $(q, t, s)$, và $\mathcal{S}$ là trơn.

*Đạo hàm theo $q$.* Cố định $t$ và thay đổi $q^i$ một lượng $\varepsilon$. Các đường cong $\gamma_{q + \varepsilon e_i, t}$ là một biến phân của $\gamma = \gamma_{q, t}$ trên $[t_0, t]$. Trường $h = \partial_\varepsilon\gamma$ của nó có $h(t_0) = 0$ và $h(t) = e_i$, vì hai đầu là $q_0$ và $q + \varepsilon e_i$. Theo @thm:varp-first-variation đạo hàm của tác dụng là số hạng $L_v \cdot h$ tại $t$ trừ số hạng đó tại $t_0$, cộng với một tích phân bằng $0$ đối với một chuyển động. Vậy $\partial\mathcal{S}/\partial q^i = p_i$.

*Đạo hàm theo $t$.* Cố định $q$ và cho $h(s) = \partial_t\gamma_{q, t}(s)$. Ta lại có $h(t_0) = 0$. Lấy đạo hàm của $\gamma_{q, t}(t) = q$ theo $t$. Điều này cho $\gamma_{q, t}'(t) + h(t) = 0$, nên $h(t) = -v$, trong đó $v$ là vận tốc cuối. Trong @eq:hjac-principal cả cận trên và đường cong đều phụ thuộc $t$. Vậy
$$ \frac{\partial\mathcal{S}}{\partial t} = L(q, v, t) + p \cdot h(t) = L - p \cdot v = -H(q, p, t) . $$
Gộp lại, đây là @eq:hjac-dprincipal. Thay $p = \partial\mathcal{S}/\partial q$ vào công thức cuối. Kết quả là @eq:hjac-time.
:::

::: solution exr:hjac-turning
Theo @lem:li-differentiate-under, $g(s, P) = (s - \rho)\,h(s, P)$ với hàm trơn $h = \int_0^1\frac{\partial g}{\partial r}(\rho + \tau(s - \rho), P)\,d\tau$. Ta có $h > 0$ tại $s = \rho$, nơi $h = \partial g/\partial r$, và với $\rho < s < R$, nơi $g > 0$. Đặt $s = \rho + y^2$. Khi đó $F = G(\sqrt{r - \rho(P)}, P)$ với
$$ G(x, P) = \int_0^x2y^2\sqrt{h(\rho + y^2, P)}\,dy . $$
$G$ là trơn, nên $F$ là trơn với $r > \rho$. Cho $r_1$ nằm giữa $\rho(P)$ và $r$. Trên $[r_1, r]$ ta có thể lấy đạo hàm dưới dấu tích phân, nên $\partial_{P_j}F(r, P) - \partial_{P_j}F(r_1, P)$ là tích phân của $\frac{\partial g/\partial P_j}{2\sqrt g}$ từ $r_1$ đến $r$. Cho $r_1 \to \rho(P)$, và đặt $x = \sqrt{r_1 - \rho}$. Khi đó
$$ \partial_{P_j}F(r_1, P) = \partial_{P_j}G - \frac{\partial_{P_j}\rho}{2x}\,\partial_xG \to 0 , $$
vì $\partial_{P_j}G = O(x^3)$ và $\partial_xG = O(x^2)$. Tích phân hội tụ tại $\rho$, vì hàm dưới dấu tích phân của nó nhiều nhất là một hằng số nhân với $1/\sqrt{s - \rho}$.
:::

::: solution exr:hjac-two-centers
1. Công thức $\cosh(\xi + i\eta) = \cosh\xi\cos\eta + i\sinh\xi\sin\eta$ cho $x + iy = c\cosh(\xi + i\eta)$. Đạo hàm của nó là $c\sinh(\xi + i\eta)$, với bình phương của giá trị tuyệt đối là $D = c^2(\cosh^2\xi - \cos^2\eta)$. Vậy $dx^2 + dy^2 = D(d\xi^2 + d\eta^2)$, và động năng là $(p_\xi^2 + p_\eta^2)/(2D)$. Theo @eq:hjac-elliptic-distances $D = r_1r_2$. Vậy
$$ -\frac{k_1}{r_1} - \frac{k_2}{r_2} = -\frac{k_1r_2 + k_2r_1}D = \frac{-c(k_1 + k_2)\cosh\xi + c(k_1 - k_2)\cos\eta}D . $$
2. Đây là trường hợp 2 của @prop:hjac-separation với
$$ \begin{gathered} A_1 = \tfrac12p_\xi^2 - c(k_1 + k_2)\cosh\xi , \quad A_2 = \tfrac12p_\eta^2 + c(k_1 - k_2)\cos\eta , \\ B_1 = c^2\cosh^2\xi , \quad B_2 = -c^2\cos^2\eta . \end{gathered} $$
Với $\beta = -F$ các phương trình @eq:hjac-quotient là @eq:hjac-two-centers-momenta.
3. Ngoài đoạn thẳng, cho $F = -(A_1 - HB_1) = A_2 - HB_2$. Các hàm $A_1$ và $B_1$ chỉ phụ thuộc $(\xi, p_\xi)$, còn $A_2$, $B_2$ chỉ phụ thuộc $(\eta, p_\eta)$. Vậy $\{A_1, HD\} = \{A_1, A_1 + A_2\} = 0$ và $\{B_1, HD\} = \{B_1, A_1\}$, trong đó $HD = A_1 + A_2$ và $D = B_1 + B_2$. Theo quy tắc tích
$$ D\{A_1, H\} = -H\{A_1, B_1\} , \qquad D\{B_1, H\} = \{B_1, A_1\} . $$
Vậy $D\{A_1 - HB_1, H\} = -H\{A_1, B_1\} - H\{B_1, A_1\} = 0$, và $F$ không đổi dọc theo mỗi chuyển động.

   Bây giờ tính $F = \frac12p_\eta^2 + c(k_1 - k_2)\cos\eta + Hc^2\cos^2\eta$ theo $x$, $y$. Từ $p_\eta = -c\cosh\xi\sin\eta\,p_x + c\sinh\xi\cos\eta\,p_y$ và @eq:hjac-elliptic, bằng cách nhân ra, ta được
$$ p_\eta^2 + c^2\cos^2\eta\,(p_x^2 + p_y^2) - (xp_y - yp_x)^2 = c^2p_x^2\bigl( \cos^2\eta + \cosh^2\xi\sin^2\eta - \sinh^2\xi\sin^2\eta \bigr) = c^2p_x^2 . $$
Phần còn lại là $c\cos\eta\bigl( k_1(1 - \frac{c\cos\eta}{r_1}) - k_2(1 + \frac{c\cos\eta}{r_2}) \bigr)$. Vì $r_1 - c\cos\eta = r_2 + c\cos\eta = c\cosh\xi$, nó là $c\cos\eta \cdot c\cosh\xi\,(k_1/r_1 - k_2/r_2) = cx(k_1/r_1 - k_2/r_2)$. Đây là @eq:hjac-two-centers-f. Công thức này trơn ngoài hai tâm, và $\{F, H\}$ cũng vậy. Móc này là $0$ tại mọi trạng thái ngoài đoạn thẳng. Các trạng thái này trù mật, nên nó cũng là $0$ trên đoạn thẳng.
:::

::: solution exr:hjac-parabolic
Ở đây $x + iy = \frac12(\sigma + i\tau)^2$, nên $dx^2 + dy^2 = (\sigma^2 + \tau^2)(d\sigma^2 + d\tau^2)$. Với $x = \frac12(\sigma^4 - \tau^4)/(\sigma^2 + \tau^2)$ và $1/r = 2/(\sigma^2 + \tau^2)$,
$$ H = \frac{\frac12p_\sigma^2 + \frac12p_\tau^2 - 2k + \frac b2(\sigma^4 - \tau^4)}{\sigma^2 + \tau^2} . $$
Đây là trường hợp 2 của @prop:hjac-separation. Ta đặt một nửa của $-2k$ vào mỗi phần. Các động lượng là
$$ \tfrac12p_\sigma^2 = E\sigma^2 + k - \tfrac b2\sigma^4 + \beta , \qquad \tfrac12p_\tau^2 = E\tau^2 + k + \tfrac b2\tau^4 - \beta . $$
Như trong @exr:hjac-two-centers, $\beta$ không đổi dọc theo chuyển động. Nhân phương trình thứ nhất với $\tau^2$ và phương trình thứ hai với $\sigma^2$, rồi trừ, để loại $E$:
$$ (\sigma^2 + \tau^2)\beta = \tfrac12(\tau^2p_\sigma^2 - \sigma^2p_\tau^2) + k(\sigma^2 - \tau^2) + \tfrac b2\sigma^2\tau^2(\sigma^2 + \tau^2) . $$
Từ $p_\sigma = \sigma p_x + \tau p_y$ và $p_\tau = -\tau p_x + \sigma p_y$ ta được $\tau p_\sigma + \sigma p_\tau = (\sigma^2 + \tau^2)p_y$ và $\tau p_\sigma - \sigma p_\tau = 2\sigma\tau p_x - (\sigma^2 - \tau^2)p_y = -2M$. Vậy $\beta = -p_yM + kx/r + \frac12by^2$. Do đó $p_yM - kx/r - \frac12by^2 = -\beta$ không đổi. Với $b = 0$ nó là thành phần thứ nhất của vectơ Runge-Lenz cho một khối lượng đơn vị. Các tọa độ không dùng được tại tâm $\sigma = \tau = 0$.
:::

::: solution exr:hjac-optics
1. Trong biến phân thứ nhất điểm xuất phát cũng di chuyển, và cho số hạng ở đầu $-p_0 \cdot h(t_0)$. Vậy hàm chính của cả hai đầu có $d\mathcal{S} = p\,dq - p_0\,dq_0 - E\,dt$. Với $W = \mathcal{S} + Et$ ta được $dW = p\,dq - p_0\,dq_0 + t\,dE$. Năng lượng tại cả hai đầu là $E$, nên
$$ \frac1{2m}\Bigl\lvert \frac{\partial W}{\partial q} \Bigr\rvert^2 + U(q) = E , \qquad \frac1{2m}\Bigl\lvert \frac{\partial W}{\partial q_0} \Bigr\rvert^2 + U(q_0) = E . $$
2. Độ dài trong mêtric Jacobi là $\int\sqrt{2m(E - U)}\,d\lvert q \rvert$. Theo @thm:varp-jacobi-metric các chuyển động có năng lượng $E$, ở nơi $U < E$, là các đường cong dừng của nó, sai khác tham số. Vậy $\mathsf{n} = \sqrt{2m(E - U)}$. Một bội hằng số của $\mathsf{n}$ có cùng các tia.
3. Cho $A = \sqrt{s + b\rho}$, $B = \sqrt{s - b\rho}$, cho $e$ là vectơ đơn vị của trục $y$ và $n = (q - q_0)/\rho$. Khi đó $\partial s/\partial q = -be$ và $\partial\rho/\partial q = n$, nên
$$ \frac{\partial W}{\partial q} = \tfrac12A(n - e) + \tfrac12B(n + e) . $$
Bây giờ $(n - e) \cdot (n + e) = 0$, $\lvert n - e \rvert^2 = 2 - 2n \cdot e$ và $\lvert n + e \rvert^2 = 2 + 2n \cdot e$. Vậy
$$ \Bigl\lvert \frac{\partial W}{\partial q} \Bigr\rvert^2 = \tfrac12(A^2 + B^2) - \tfrac12(A^2 - B^2)\,n \cdot e = s - b\rho\,n \cdot e = s - b(y - y_0) = 2(E - by) . $$
Công thức cho $W$ không thay đổi khi đổi chỗ $q$ và $q_0$. Vậy phương trình thứ hai cũng đúng.
:::

::: solution exr:hjac-ellipsoid
1. Cho $\phi(\mu) = \sum x_i^2/(a_i - \mu) - 1$. Nó tăng trên mỗi khoảng giữa các cực điểm, và nó đi từ $-\infty$ đến $+\infty$ trên $(a_3, a_2)$ và trên $(a_2, a_1)$. Vậy mỗi khoảng này có đúng một nghiệm. Trên $(-\infty, a_3)$ nó tăng từ $-1$ đến $+\infty$, và nghiệm của nó là $0$, vì điểm này nằm trên ellipsoid. Tử số có bậc $3$, nên không có nghiệm nào khác, và
$$ 1 - \sum_i\frac{x_i^2}{a_i - \mu} = \frac{\mu(\mu - \mu_1)(\mu - \mu_2)}{\prod_i(\mu - a_i)} , \qquad x_i^2 = \frac{a_i(a_i - \mu_1)(a_i - \mu_2)}{\prod_{j \ne i}(a_i - a_j)} . $$
Công thức thứ hai có được bằng cách so sánh các thặng dư tại $\mu = a_i$.
2. Lôgarit của công thức cho $x_i^2$ cho $\partial x_i/\partial\mu_k = -\frac12x_i/(a_i - \mu_k)$. Vậy
$$ \begin{gathered} \frac{\partial x}{\partial\mu_1} \cdot \frac{\partial x}{\partial\mu_2} = \frac14\sum_i\frac{x_i^2}{(a_i - \mu_1)(a_i - \mu_2)} = \frac{\phi(\mu_1) - \phi(\mu_2)}{4(\mu_1 - \mu_2)} = 0 , \\ \Bigl\lvert \frac{\partial x}{\partial\mu_k} \Bigr\rvert^2 = \tfrac14\sum_i\frac{x_i^2}{(a_i - \mu_k)^2} = \tfrac14\phi'(\mu_k) . \end{gathered} $$
Lấy đạo hàm của công thức thứ nhất trong phần 1 tại các không điểm của nó: $\phi'(\mu_1) = -\mu_1(\mu_1 - \mu_2)/\prod_i(\mu_1 - a_i) = -\mu_1(\mu_2 - \mu_1)/\prod_i(a_i - \mu_1)$. Vậy $\lvert\partial x/\partial\mu_1\rvert^2 = (\mu_2 - \mu_1)/A(\mu_1)$. Theo cách đó $\lvert\partial x/\partial\mu_2\rvert^2 = -(\mu_2 - \mu_1)/A(\mu_2)$. Cả hai đều dương, vì $A(\mu_1) > 0 > A(\mu_2)$. Các tọa độ là trực giao, nên $H$ là một nửa tổng của các $p_k^2$ chia cho các bình phương này, và đó là công thức đã cho.
3. Đây là trường hợp 2 của @prop:hjac-separation với $B_1 = -\mu_1$ và $B_2 = \mu_2$. Cả hai phần cho cùng phương trình $\frac12A(\mu)p^2 + E\mu = \beta$, cho $(\mu_1, p_1)$ và cho $(\mu_2, p_2)$. Vậy
$$ S = \sum_{k = 1}^2\int\sqrt{\frac{2(\beta - E\mu_k)}{A(\mu_k)}}\,d\mu_k = \sum_{k = 1}^2\int\sqrt{\frac{\mu_k(E\mu_k - \beta)}{2\prod_i(a_i - \mu_k)}}\,d\mu_k , $$
với một dấu cho mỗi căn. Các đường trắc địa là $\partial S/\partial\beta = \text{const}$, và $\partial S/\partial E = t + \text{const}$ cho thời gian. Các tích phân chứa căn bậc hai của một đa thức bậc $5$ theo $\mu$.
:::
