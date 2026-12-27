---
title: "Các ánh xạ ở gần ánh xạ đồng nhất"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/05-lagr-near-identity.md
source_hash: "dd62c048"
translator: agent
reviewed_by: ""
---

Đồ thị của ánh xạ trong @fig:lagr-four là Lagrange. Bây giờ ta dùng điều này cho mọi vi phôi symplectic. Cho $(M, \omega)$ là một đa tạp symplectic, và cho $\Omega = \operatorname{pr}_1^*\omega - \operatorname{pr}_2^*\omega$ trên $M \times M$. Ta viết $\Omega = \omega \oplus (-\omega)$. Đó là một dạng symplectic.

::: proposition prop:lagr-symplectic-graph (Đồ thị của các ánh xạ) {lean="none: Mathlib has no symplectic manifolds"}
Một vi phôi $\psi$ của $M$ là một vi phôi symplectic khi và chỉ khi đồ thị của nó là một đa tạp con Lagrange của $(M \times M, \Omega)$.
:::

::: proof
Cho $g(x) = (x, \psi(x))$. Đây là một phép nhúng của $M$ lên đồ thị, và số chiều của đồ thị bằng một nửa số chiều của $M \times M$. Ta có $g^*\Omega = \omega - \psi^*\omega$. Vậy $\Omega$ bằng không trên đồ thị khi và chỉ khi $\psi^*\omega = \omega$.
:::

Đồ thị của ánh xạ đồng nhất là đường chéo $\Delta$. Cho $M$ là một đa tạp đóng. Theo @thm:lagr-weinstein, một lân cận của $\Delta$ là một lân cận của lát cắt không trong $T^*M$. Ta cố định một ánh xạ như vậy và dùng nghịch đảo của nó
$$ \Theta \colon U \to V , \quad \Delta \subset U \subseteq M \times M , \quad V \subseteq T^*M , \qquad \Theta^*(-d\lambda) = \Omega , \quad \Theta(x, x) = (x, 0) . $$ {#eq:lagr-theta}
Nếu $\psi$ ở gần ánh xạ đồng nhất, đồ thị của nó ở gần $\Delta$, và $\Theta$ biến đồ thị này thành một đa tạp con Lagrange ở gần lát cắt không. Ta chờ đợi đồ thị của một $1$-dạng đóng.

::: example ex:lagr-shear (Một phép trượt)
Trong mặt phẳng lấy $\psi(q, p) = (q + \varepsilon p, p)$. Với một điểm $(q, p, Q, P)$ của $\mathbb{R}^2 \times \mathbb{R}^2$ cho
$$ X = \tfrac12(q + Q) , \quad Y = \tfrac12(p + P) , \quad \xi = p - P , \quad \eta = Q - q . $$ {#eq:lagr-midpoint}
Nhân ra ta được $dX \wedge d\xi + dY \wedge d\eta = dq \wedge dp - dQ \wedge dP$. Vậy $\Theta(q, p, Q, P) = (X, Y; \xi, \eta)$ là một vi phôi symplectic từ $\mathbb{R}^2 \times \mathbb{R}^2$ đến $T^*\mathbb{R}^2$. Nó đưa $(x, x)$ đến $(x, 0)$. Trên đồ thị của $\psi$ ta có $P = p = Y$ và $Q - q = \varepsilon Y$. Vậy đồ thị trở thành đồ thị của dạng
$$ \alpha = \varepsilon Y\,dY = d\bigl( \tfrac{\varepsilon}{2}Y^2 \bigr) . $$
Các không điểm của $\alpha$ là các điểm có $Y = 0$. Đây là các điểm bất động của $\psi$.
:::

## "Ở gần" có nghĩa gì

::: definition def:lagr-c1-close (Gần nhau cùng với các đạo hàm bậc nhất) {lean="none: Mathlib has no convergence with first derivatives for smooth maps between manifolds"}
Cho $M$ là một đa tạp compact và $P$ là một đa tạp. Một dãy các ánh xạ trơn $f_k \colon M \to P$ *hội tụ đến $f$ theo nghĩa $C^1$* nếu $df_k(u_k) \to df(u)$ trong $TP$ với mỗi dãy hội tụ $u_k \to u$ trong $TM$. Một tập $\mathcal{N}$ các ánh xạ trơn là một *lân cận $C^1$* của $f$ nếu mỗi dãy hội tụ đến $f$ theo nghĩa $C^1$ đều nằm trong $\mathcal{N}$ kể từ một chỉ số nào đó. Với các $1$-dạng trên $M$ ta dùng các ánh xạ $s_\alpha \colon M \to T^*M$.
:::

Trong các bản đồ, điều này nói rằng các giá trị và các đạo hàm bậc nhất hội tụ đều. Định nghĩa không cần đến mêtric. Nếu $f_k \to f$ và $g_k \to g$ theo nghĩa này, thì $g_k \circ f_k \to g \circ f$.

::: lemma lem:lagr-near-diffeo (Các ánh xạ ở gần ánh xạ đồng nhất thì khả nghịch) {lean="none: Mathlib has no such convergence for maps of manifolds"}
Cho $M$ compact, và cho $h_k \colon M \to M$ là các ánh xạ trơn hội tụ đến $\mathrm{id}$ theo nghĩa $C^1$. Khi đó $h_k$ là một vi phôi với mọi $k$ đủ lớn, và $h_k^{-1} \to \mathrm{id}$ theo nghĩa $C^1$.
:::

::: proof
Cố định một mêtric Riemann trên $M$. *Các đạo hàm khả nghịch với $k$ lớn.* Nếu không, có các vectơ đơn vị $u_k$ với $dh_k(u_k) = 0$ với vô hạn $k$. Một dãy con hội tụ đến một vectơ đơn vị $u$. Khi đó $dh_k(u_k) \to u \ne 0$, mâu thuẫn.

*Các ánh xạ là đơn ánh với $k$ lớn.* Nếu không, có các điểm $x_k \ne y_k$ với $h_k(x_k) = h_k(y_k)$ với vô hạn $k$. Với một dãy con, $x_k \to x$ và $y_k \to y$. Các ảnh chung tiến đến $x$ và đến $y$, nên $x = y$. Trong một bản đồ quanh $x$ cho $e_k$ là vectơ đơn vị theo hướng từ $x_k$ đến $y_k$. Các đạo hàm của $h_k$ theo hướng $e_k$ tại các điểm của đoạn thẳng khác $e_k$ những vectơ tiến đều đến $0$. Với $k$ lớn, tích vô hướng của chúng với $e_k$ ít nhất là $\frac12$. Vậy $|h_k(y_k) - h_k(x_k)| \ge \frac12|y_k - x_k| > 0$, mâu thuẫn.

*Chúng là toàn ánh.* Ảnh của một thành phần $C$ của $M$ dưới một vi phôi địa phương là mở, và nó compact. Vậy nó là một thành phần. Nó là $C$ nếu $h_k$ ở đủ gần ánh xạ đồng nhất.

*Các nghịch đảo.* Cho $v_k \to v$ trong $TM$ và $u_k = dh_k^{-1}(v_k)$. Nếu $|u_k|$ không bị chặn, thì một dãy con của $u_k/|u_k|$ sẽ hội tụ đến một vectơ đơn vị $e$, và $dh_k(u_k/|u_k|) = v_k/|u_k| \to 0$ sẽ cho $e = 0$. Vậy mỗi dãy con của $u_k$ có một dãy con hội tụ. Nếu $u$ là giới hạn của nó, thì $v_k = dh_k(u_k) \to u$, và $u = v$. Do đó $u_k \to v$.
:::

## Sự tương ứng

::: theorem thm:lagr-near-identity (Các vi phôi symplectic ở gần ánh xạ đồng nhất) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic đóng, và cho $\Theta$ như trong @eq:lagr-theta. Có một lân cận $C^1$ $\mathcal{N}$ của $\mathrm{id}$ trong nhóm $\operatorname{Symp}(M, \omega)$ và một lân cận $C^1$ $\mathcal{A}$ của $0$ trong không gian các $1$-dạng đóng trên $M$ sao cho phương trình
$$ \Theta(\text{đồ thị của } \psi) = \Gamma_\alpha $$ {#eq:lagr-correspondence}
xác định một song ánh $\psi \leftrightarrow \alpha_\psi$ giữa $\mathcal{N}$ và $\mathcal{A}$. Một điểm $x$ bất động dưới $\psi$ khi và chỉ khi $\alpha_\psi$ bằng không tại $x$.
:::

::: proof
Cho $\mathcal{N}$ là tập mọi vi phôi symplectic $\psi$ có đồ thị nằm trong $U$ và có ảnh $\Theta(\text{đồ thị})$ là đồ thị của một $1$-dạng. Dạng này đóng theo @prop:lagr-symplectic-graph và @prop:lagr-graph, vì $\Theta$ là một vi phôi symplectic. Cho $\mathcal{A}$ là tập mọi dạng đóng $\alpha$ mà $\Gamma_\alpha$ nằm trong $V$ và $\Theta^{-1}(\Gamma_\alpha)$ là đồ thị của một vi phôi của $M$. Vi phôi này là symplectic theo cùng hai mệnh đề đó. Vậy @eq:lagr-correspondence là một song ánh giữa $\mathcal{N}$ và $\mathcal{A}$. Ta phải chỉ ra rằng cả hai tập đều là lân cận $C^1$.

*Các ánh xạ.* Cho $\psi_k \to \mathrm{id}$ là các vi phôi symplectic. Các ánh xạ $g_k(x) = (x, \psi_k(x))$ hội tụ đến $x \mapsto (x, x)$. Vì $M$ compact, ảnh của $g_k$ nằm trong $U$ với $k$ lớn. Khi đó $F_k = \Theta \circ g_k$ hội tụ đến lát cắt không $s_0$, và $h_k = \pi \circ F_k$ hội tụ đến $\mathrm{id}$. Theo @lem:lagr-near-diffeo, $h_k$ là một vi phôi với $k$ lớn. Ảnh của $F_k$ là ảnh của $F_k \circ h_k^{-1}$. Ánh xạ này có tính chất $\pi \circ (F_k \circ h_k^{-1}) = \mathrm{id}$, nên nó là $s_\alpha$ với một $1$-dạng $\alpha$. Do đó $\psi_k \in \mathcal{N}$, và các dạng hội tụ đến $0$.

*Các dạng.* Cho $\alpha_k \to 0$ là các dạng đóng. Với $k$ lớn ánh xạ $G_k = \Theta^{-1} \circ s_{\alpha_k}$ được xác định, và nó hội tụ đến $x \mapsto (x, x)$. Vậy $a_k = \operatorname{pr}_1 \circ G_k$ và $b_k = \operatorname{pr}_2 \circ G_k$ hội tụ đến $\mathrm{id}$, và cả hai là vi phôi với $k$ lớn. Ảnh của $G_k$ là đồ thị của $b_k \circ a_k^{-1}$. Do đó $\alpha_k \in \mathcal{A}$.

*Các điểm bất động.* Ta có $\psi(x) = x$ khi và chỉ khi $(x, x)$ nằm trên đồ thị của $\psi$, tức là khi và chỉ khi $\Theta(x, x) = (x, 0)$ nằm trên $\Gamma_\alpha$. Điều này có nghĩa là $\alpha$ bằng không tại $x$.
:::

Vậy ở gần ánh xạ đồng nhất, nhóm các vi phôi symplectic trông giống như một không gian vectơ, đó là không gian các $1$-dạng đóng. Nếu $\alpha$ nhỏ, các dạng $t\alpha$ với $0 \le t \le 1$ cũng nhỏ. Vậy mỗi vi phôi symplectic gần ánh xạ đồng nhất theo nghĩa $C^1$ là điểm cuối của một phép đẳng luân qua các vi phôi symplectic. @fig:lagr-graph cho thấy sự tương ứng này.

::: figure fig:lagr-graph {fig=g16-lagr-graph width=0.95}
Một vi phôi symplectic dưới dạng một dạng đóng. Đa tạp $M$ được vẽ thành một đường thẳng. (a) Hình vuông là $M \times M$. Đồ thị của $\psi$ chạy ở gần đường chéo $\Delta$ và gặp nó tại các điểm bất động. (b) Ánh xạ $\Theta$ làm cho đường chéo nằm thẳng. Đồ thị trở thành đồ thị của một $1$-dạng đóng $\alpha$ trên $M$, và các điểm bất động trở thành các không điểm của $\alpha$. Các độ cao lớn gấp năm lần so với trong (a).
:::

## Các ánh xạ Hamilton

::: theorem thm:lagr-small-fixed-points (Các điểm bất động của các ánh xạ Hamilton nhỏ) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic đóng có số chiều dương, và cho $\varphi_H^t$ là một dòng Hamilton mà $\varphi_H^t \in \mathcal{N}$ với mọi $0 \le t \le 1$. Khi đó dạng $\alpha$ của $\varphi_H$ là khớp. Nếu $\alpha = df$, thì các điểm bất động của $\varphi_H$ là các điểm tới hạn của $f$. Trong mỗi thành phần của $M$ có ít nhất hai điểm như vậy.
:::

::: proof
Viết $\varphi_t = \varphi_H^t$ và $F(t, x) = F_t(x) = \Theta(x, \varphi_t(x))$. Đây là một ánh xạ trơn $[0, 1] \times M \to V$. Tách phép kéo lùi của $\lambda$ thành $F^*\lambda = \lambda_t + a_t\,dt$ với $\lambda_t = F_t^*\lambda$ và các hàm $a_t$ trên $M$. Cho $d$ là đạo hàm trên $M$. Trên $[0, 1] \times M$ đạo hàm của $F^*\lambda$ là
$$ d\lambda_t + dt \wedge \Bigl( \frac{\partial}{\partial t}\lambda_t - da_t \Bigr) . $$ {#eq:lagr-split}
Mặt khác, $-d(F^*\lambda) = F^*(-d\lambda)$ là phép kéo lùi của $\Omega$ qua $(t, x) \mapsto (x, \varphi_t(x))$. Đó là $\omega$ trừ đi phép kéo lùi của $\omega$ qua $(t, x) \mapsto \varphi_t(x)$. Vì $\varphi_t^*\omega = \omega$ và $i_{X_{H_t}}\omega = dH_t$, dạng sau cùng là $\omega + dt \wedge d(H_t \circ \varphi_t)$. Do đó $-d(F^*\lambda) = -dt \wedge d(H_t \circ \varphi_t)$. Ta so sánh điều này với @eq:lagr-split và được
$$ \frac{\partial}{\partial t}\lambda_t = d\bigl( H_t \circ \varphi_t + a_t \bigr) . $$ {#eq:lagr-exact-path}
Tại thời điểm $0$ ánh xạ $F_0$ là lát cắt không, nên $\lambda_0 = 0$. Tích phân của @eq:lagr-exact-path từ $0$ đến $1$ nói rằng $\lambda_1 = dk$ với một hàm $k$ trên $M$. Theo chứng minh của @thm:lagr-near-identity, $s_\alpha = F_1 \circ h^{-1}$ với vi phôi $h = \pi \circ F_1$. Vậy @prop:lagr-tautological cho
$$ \alpha = s_\alpha^*\lambda = (h^{-1})^*\lambda_1 = d(k \circ h^{-1}) . $$

Cho $\alpha = df$. Các không điểm của $\alpha$ là các điểm tới hạn của $f$, và theo @thm:lagr-near-identity chúng là các điểm bất động của $\varphi_H$. Trên một thành phần $M'$ của $M$, vốn compact, $f$ có một giá trị lớn nhất và một giá trị nhỏ nhất. Nếu hai giá trị này khác nhau, chúng đạt được tại hai điểm tới hạn khác nhau. Nếu chúng bằng nhau, thì $f$ không đổi trên $M'$ và mỗi điểm của $M'$ là điểm tới hạn.
:::

Với mỗi $H$ định lý áp dụng được cho $\varepsilon H$ nếu $\varepsilon > 0$ nhỏ. Với một phép đẳng luân tổng quát qua các vi phôi symplectic, cùng phép tính đó có một dạng đóng ở chỗ của $dH_t$, và lớp của $\alpha$ là thông lượng của phép đẳng luân. Phép tịnh tiến $(x, y) \mapsto (x + c, y)$ của $T^2$ có dạng $\alpha = c\,dy$ trong các tọa độ của @eq:lagr-midpoint. Với $c \ne 0$ nhỏ nó không có không điểm nào.

Trên $T^2$ ta cũng có thể bắt đầu từ hàm. Cho $f$ là một hàm nhỏ có chu kỳ $1$ theo $X$ và theo $Y$. Theo @eq:lagr-midpoint ánh xạ $(q, p) \mapsto (Q, P)$ với
$$ Q = q + \frac{\partial f}{\partial Y}(X, Y) , \quad P = p - \frac{\partial f}{\partial X}(X, Y) , \qquad (X, Y) = \text{trung điểm} , $$ {#eq:lagr-midpoint-map}
là một vi phôi symplectic của $T^2$, và các điểm bất động của nó là các điểm tới hạn của $f$. @fig:lagr-fixed-points cho thấy một ví dụ có sáu điểm như vậy.

::: figure fig:lagr-fixed-points {fig=g16-lagr-fixed-points width=0.95}
Một ánh xạ Hamilton nhỏ của $T^2$, vẽ trên hình vuông có các cạnh đối diện dán vào nhau. (a) Các đường mức của $f = \varepsilon\bigl(\cos 2\pi X + \cos 2\pi Y + \cos 2\pi(X + Y)\bigr)$. Các điểm tới hạn là một điểm cực đại (chấm đặc), hai điểm cực tiểu (vòng tròn) và ba điểm yên ngựa (hình vuông). (b) Ánh xạ của @eq:lagr-midpoint-map với $\varepsilon = 0.008$. Mỗi mũi tên đi từ một điểm đến ảnh của nó. Cũng sáu điểm đó là các điểm bất động.
:::

Một hàm trên $T^2$ luôn có một điểm tới hạn thứ ba, như Chương 12 chỉ ra. Nếu $\varphi_H$ không ở gần ánh xạ đồng nhất, thì chứng minh của ta không còn dùng được. Đồ thị rời khỏi lân cận $U$, hoặc nó không còn là một đồ thị trên đường chéo. *Giả thuyết Arnold* nói rằng $\varphi_H$ vẫn có số điểm bất động không ít hơn số điểm tới hạn mà một hàm trên $M$ phải có. Chương 12 xét giả thuyết này, và chứng minh cho xuyến $T^{2n}$ rằng có ít nhất $2n + 1$ điểm bất động.

::: check chk:lagr-near-identity
1. Sự tương ứng dùng tính compact của $M$ ở đâu?
2. Tính $\alpha$ cho phép quay mặt phẳng một góc nhỏ $\delta$ trong các tọa độ của @eq:lagr-midpoint.
3. Cho $\psi \in \mathcal{N}$ không có điểm bất động nào. Bạn có thể nói gì về $H^1(M)$?
4. Cho $\psi$ ở đủ gần ánh xạ đồng nhất, và cho $\alpha_\psi$ là khớp. $\psi$ có là điểm cuối của một dòng Hamilton không?
:::
