---
title: Lời giải
source: content/G4-manifolds/06-vector-bundles/solutions.md
source_hash: "8a03438c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vbd-pictures
1. Có: $[-\pi, -2] = [-\pi + 2\pi, 2] = [\pi, 2]$ theo quy tắc $[t + 2\pi, -v] = [t, v]$. Không: $[3\pi, 2] = [\pi, -2]$, điểm này không phải là $[\pi, 2]$.
2. Một hàm $f$ cho một lát cắt khi $[t + 2\pi, f(t + 2\pi)] = [t, f(t)]$, tức là $f(t + 2\pi) = -f(t)$. Điều này đúng với $\sin(t/2)$, hàm này triệt tiêu tại $t = 0$, trên điểm $(1, 0)$. Nó không đúng với $\sin t$, hàm có chu kỳ $2\pi$.
3. Tại $(0, 1)$, trường $\partial_\theta = (-y, x)$ bằng $(-1, 0)$, nên $c = 3$.
:::

::: answer chk:vbd-definition
1. $\Phi_\alpha \circ \Phi_\beta^{-1}(p, v) = (p, v/2)$, nên $g_{\alpha\beta} = 1/2$.
2. Với $\lVert \mathbf{u} \rVert^2 = 4$ và $\mathbf{u}\mathbf{u}^{\mathsf T} = \operatorname{diag}(4, 0)$, ta có $g_{SN} = (4I - \operatorname{diag}(8, 0))/16 = \operatorname{diag}(-\tfrac14, \tfrac14)$. Định thức của nó là $-\tfrac{1}{16} = -1/\lVert \mathbf{u} \rVert^4$.
3. Lại là dải Möbius. Thay $\Phi_1$ bằng $-\Phi_1$. Hàm chuyển mới là $-g_{12}$, bằng $1$ trên $A$ và $-1$ trên $B$, tức là đối chu trình @eq:vbd-mobius-cocycle.
:::

::: answer chk:vbd-sections
1. Tại $p = (\cos\theta, \sin\theta)$, $fs = (2 + \cos\theta)\,\partial_\theta$, nên $c(p) = 2 + \cos\theta$. Hàm này không bao giờ bằng $0$, nên chỉ riêng lát cắt $fs$ đã là một khung toàn cục của phân thớ đường thẳng $TS^1$.
2. Tại $x = 0$, vectơ $x\,\partial/\partial y$ bằng $0$, nên cặp thứ nhất không phải là một cơ sở tại đó. Với cặp thứ hai, ma trận các thành phần là $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$, có định thức $1$ tại mọi điểm.
3. Tại $q = 1$, $X_1 = i$, $X_2 = j$, $X_3 = k$, tức là $(0, 1, 0, 0)$, $(0, 0, 1, 0)$ và $(0, 0, 0, 1)$. Chúng là một cơ sở của $T_1S^3 = \{ x_1 = 0 \}$.
:::

::: answer chk:vbd-constructions
1. Các hạng là $k + l$, $k$, $kl$ và $kl$.
2. Trên $B$, hàm chuyển là $\operatorname{diag}(-1, 1)$: khối $-1$ của $E_1$ và khối $1$ của $E_0$.
3. $v + cp = (1, 2, 2)$ với $v \perp p = (0, 0, 1)$ cho $c = 2$ và $v = (1, 2, 0)$.
:::

::: answer chk:vbd-normal
1. Một đường cong trong $\mathbb{R}^3$ có phân thớ pháp hạng $3 - 1 = 2$, và một mặt trong $\mathbb{R}^4$ có phân thớ pháp hạng $4 - 2 = 2$.
2. Khung là $p \mapsto (p, p)$, tức là gradient của $x^2 + y^2$ chia cho $2$. Ở đây $E(p, tp) = (1 + t)p$ là đơn ánh khi $\lvert t \rvert < 1$, và không còn đơn ánh với mọi $\varepsilon$ lớn hơn, như với $S^2$. Vậy $\varepsilon$ lớn nhất là $1$, tức là bán kính cong.
3. $\cos\tfrac{t + 2\pi}{2} = -\cos\tfrac{t}{2}$ và $\sin\tfrac{t + 2\pi}{2} = -\sin\tfrac{t}{2}$, trong khi $\cos t$ và $\sin t$ không đổi. Vậy mỗi thành phần của $\mathbf{n}$ đổi dấu.
:::

::: answer chk:vbd-tautological
1. $g_{12} = x^1/x^2 = 1/(-2) = -\tfrac12$.
2. Có: đổi $\mathbf{x}$ thành $\lambda\mathbf{x}$ làm $x^1 \mathbf{x}/\lvert \mathbf{x} \rvert^2$ thay đổi theo thừa số $\lambda^2/\lambda^2 = 1$. Nó triệt tiêu trên tập $\{ x^1 = 0 \}$, một bản sao của $\mathbb{R}P^{n-1}$, như @prop:vbd-tautological-nontrivial dự đoán.
3. Hạng là $2$ và không gian đáy $\mathrm{Gr}(2, \mathbb{R}^4)$ có số chiều $2 \cdot 2 = 4$.
:::

::: answer chk:vbd-clutching
1. Vòng lặp $\operatorname{diag}(e^{s\cos\theta}, 1)\,R_3(\theta)$, với $0 \le s \le 1$, biến dạng $R_3$ thành vòng đã cho qua các ma trận khả nghịch, nên theo @lem:vbd-winding-homotopy số vòng quấn là $w(R_3) = 3$.
2. $\epsilon(L) = (-1)(-1)(1) = 1$, nên $L$ tầm thường, đó là mặt trụ.
3. $R_m(\theta) R_l(\theta) = R_{m + l}(\theta)$, vì góc của các phép quay cộng lại, nên $w(R_m R_l) = m + l$ theo @ex:vbd-winding-examples.
:::

## Bài tập

::: solution exr:vbd-ts1-angle
Ánh xạ này trơn và tuyến tính trên mỗi thớ, và nó là một song ánh trên mỗi thớ, vì $\partial_\theta|_p \ne 0$ sinh ra đường thẳng $T_pS^1$. Theo @lem:vbd-fibrewise-iso, nó là một đẳng cấu. Đó là phép tầm thường hóa của @thm:vbd-frame-trivial cho khung $\partial_\theta$. Ánh xạ ngược của nó là $(p, c) \mapsto (p, c(-y, x))$ với $p = (x, y)$, một ánh xạ trơn vào $S^1 \times \mathbb{R}^2$.
:::

::: solution exr:vbd-mobius-not-cylinder
1. Trong $E_0 = S^1 \times \mathbb{R}$, dấu của $v$ là một hàm liên tục không có không điểm trên phần bù của lát cắt không. Vậy nó là hằng số trên mỗi thành phần liên thông, và cả hai dấu đều xuất hiện. Mỗi tập trong hai tập $S^1 \times (0, \infty)$ và $S^1 \times (-\infty, 0)$ đều liên thông.
2. Đường đi $\tau \mapsto [t + \tau, 1]$, với $0 \le \tau \le 2\pi$, tránh lát cắt không và kết thúc tại $[t + 2\pi, 1] = [t, -1]$. Mỗi điểm $[s, v]$ với $v \ne 0$ được nối với $[s, \pm 1]$ bằng một đoạn thẳng trong thớ của nó, và với $[t, \pm 1]$ dọc theo dải. Vậy phần bù liên thông.
3. Một đẳng cấu biến lát cắt không lên lát cắt không, vì nó tuyến tính trên mỗi thớ. Vậy nó sẽ biến phần bù trong $E_0$ đồng phôi lên phần bù trong $E_1$, điều này không thể xảy ra theo 1 và 2.
:::

::: solution exr:vbd-rank-sum
$TM \oplus T^*M$: hạng $2n$, không gian toàn phần có số chiều $3n$. $\mathrm{Hom}(TM, TM)$: hạng $n^2$, số chiều $n + n^2$. $TM \otimes TM \otimes T^*M$: hạng $n^3$, số chiều $n + n^3$. $\gamma^1_n$: hạng $1$, số chiều $n + 1$. $\gamma^2(\mathbb{R}^5)$: hạng $2$ trên một không gian đáy có số chiều $2 \cdot 3 = 6$, nên số chiều là $8$. Phân thớ pháp của một mặt trong $\mathbb{R}^5$: hạng $3$, số chiều $5$, bằng số chiều của $\mathbb{R}^5$, đúng như @thm:vbd-tubular cần.
:::

::: solution exr:vbd-frames
1. Các thành phần tạo thành ma trận
$$ g(p) = \begin{pmatrix} x/r & -y \\ y/r & x \end{pmatrix} , \qquad \det g(p) = \frac{x^2 + y^2}{r} = r > 0 . $$
Vậy hai trường, vốn trơn trên $M$, là một cơ sở tại mỗi điểm.
2. $\Phi^{-1}(p, \mathbf{c}) = c^1 X_1 + c^2 X_2$, có các thành phần trong khung chuẩn là $g(p)\mathbf{c}$. Vậy $\Psi \circ \Phi^{-1}(p, \mathbf{c}) = (p, g(p)\mathbf{c})$, với ma trận ở trên, và $\det g = r$.
3. Trên đường tròn đơn vị, cột thứ nhất là $(\cos\theta, \sin\theta)$, nên số vòng quấn là $1$. Theo @lem:vbd-winding-homotopy, vòng này không thể biến dạng thành một vòng hằng bên trong $\mathrm{GL}(2, \mathbb{R})$.
:::

::: solution exr:vbd-tt2
1. Các đạo hàm riêng $\mathbf{x}_u$ và $\mathbf{x}_v$ của @eq:smf-torus tuần hoàn với chu kỳ $2\pi$ theo $u$ và theo $v$, nên giá trị của chúng tại một điểm không phụ thuộc vào các góc được chọn. Gần mỗi điểm, $(u, v)$ là một bản đồ có ánh xạ ngược trơn $\mathbf{x}$, và trong bản đồ này các trường là các trường tọa độ $\partial/\partial u$ và $\partial/\partial v$, vốn trơn.
2. $\mathbf{x}_u = (a + b\cos v)(-\sin u, \cos u, 0)$ và $\mathbf{x}_v = b(-\sin v\cos u, -\sin v\sin u, \cos v)$. Chúng trực giao, và độ dài của chúng, $a + b\cos v \ge a - b > 0$ và $b$, đều dương. Vậy chúng là một cơ sở của mỗi mặt phẳng tiếp xúc, và @thm:vbd-frame-trivial áp dụng được.
3. Trên $T^n$, các trường $\partial_{\theta_m}$, tức là trường quay của nhân tử thứ $m$, trơn và là một cơ sở của $T_p T^n = T_{p_1}S^1 \oplus \dots \oplus T_{p_n}S^1$ tại mỗi điểm.
:::

::: solution exr:vbd-tm-cocycle
1. Trên $U_\alpha \cap U_\beta \cap U_\gamma$, $\varphi_\alpha \circ \varphi_\gamma^{-1} = (\varphi_\alpha \circ \varphi_\beta^{-1}) \circ (\varphi_\beta \circ \varphi_\gamma^{-1})$ gần $\varphi_\gamma(p)$. Quy tắc dây chuyền cho thấy ma trận Jacobi tại $\varphi_\gamma(p)$ bằng tích của ma trận Jacobi của thừa số thứ nhất tại $\varphi_\beta(p)$ và ma trận Jacobi của thừa số thứ hai tại $\varphi_\gamma(p)$, tức là $g_{\alpha\gamma} = g_{\alpha\beta} \, g_{\beta\gamma}$. Ngoài ra $g_{\alpha\alpha}$ là ma trận Jacobi của ánh xạ đồng nhất, tức là $I$.
2. $h_{\alpha\beta} h_{\beta\gamma} = (g_{\alpha\beta}^{-1})^{\mathsf T}(g_{\beta\gamma}^{-1})^{\mathsf T} = \big( g_{\beta\gamma}^{-1} g_{\alpha\beta}^{-1} \big)^{\mathsf T} = \big( (g_{\alpha\beta} g_{\beta\gamma})^{-1} \big)^{\mathsf T} = h_{\alpha\gamma}$.
3. $\det$ có tính nhân, nên $\det g_{\alpha\beta} \det g_{\beta\gamma} = \det g_{\alpha\gamma}$. Với các bản đồ chiếu nổi, $\det g_{SN} = -1/\lVert \mathbf{u} \rVert^4$ tại mỗi $\mathbf{u} \ne \mathbf{0}$, không chỉ tại điểm của @chk:vbd-definition. Thật vậy, $g_{SN} = (\lVert \mathbf{u} \rVert^2 I - 2\mathbf{u}\mathbf{u}^{\mathsf T})/\lVert \mathbf{u} \rVert^4$ theo @eq:vbd-ts2-transition. Ma trận ở tử số có trị riêng $-\lVert \mathbf{u} \rVert^2$ trên $\mathbf{u}$ và $\lVert \mathbf{u} \rVert^2$ trên $\mathbf{u}^\perp$, nên định thức của nó là $-\lVert \mathbf{u} \rVert^4$. Chia một ma trận $2 \times 2$ cho $\lVert \mathbf{u} \rVert^4$ thì định thức bị chia cho $\lVert \mathbf{u} \rVert^8$. Vậy định thức âm trên toàn bộ phần giao. Chương 9 đọc dấu này: hai bản đồ có định hướng ngược nhau.
:::

::: solution exr:vbd-tautological-rp1
1. $U_1 = \{ [x^1 : x^2] : x^1 \ne 0 \}$ và $U_2 = \{ x^2 \ne 0 \}$. Phần giao của chúng là tập các đường thẳng không phải trục $x^1$ cũng không phải trục $x^2$. Hàm $x^1/x^2$ liên tục trên đó và không có không điểm. Nó nhận cả hai dấu, tại $[1 : 1]$ và $[1 : -1]$, nên phần giao không liên thông. Nó có hai thành phần liên thông $\{ x^1/x^2 > 0 \}$ và $\{ x^1/x^2 < 0 \}$, mỗi thành phần là một bản sao của một khoảng mở các góc.
2. Đây là mô tả các thành phần liên thông trong 1.
3. Qua $h$, điểm $(\cos t, \sin t)$ đi tới $[\cos\tfrac{t}{2} : \sin\tfrac{t}{2}]$, và $x^1/x^2 = \cot\tfrac{t}{2}$. Giá trị này dương khi $0 < t < \pi$, tức là trên cung trên $A$, và âm khi $\pi < t < 2\pi$, tức là trên cung dưới $B$. Ngoài ra $h^{-1}(U_1) = \{ t \ne \pi \}$ và $h^{-1}(U_2) = \{ t \ne 0 \}$, tức là các tập $U_2$ và $U_1$ của @prop:vbd-mobius theo thứ tự ngược lại. Với các dấu $+$ trên $A$ và $-$ trên $B$, đối chu trình kéo lùi là @eq:vbd-mobius-cocycle sai khác các thừa số dương, như @prop:vbd-tautological-mobius dự đoán.
:::

::: solution exr:vbd-pullback-double
1. Thớ của $f^*E_1$ tại $q$ là thớ của $E_1$ tại $f(q) = (\cos 2s, \sin 2s)$, thớ này chứa $[2s, 1]$. Góc $s$ được xác định sai khác $2\pi$, và $s + 2\pi$ cho $[2s + 4\pi, 1] = [2s + 2\pi, -1] = [2s, 1]$. Vậy $\sigma$ được xác định tốt. Nó trơn, vì về mặt địa phương $s$ là một hàm trơn của $q$.
2. $\sigma$ không có không điểm, nên $f^*E_1$ tầm thường theo @thm:vbd-frame-trivial.
3. Không. Với $f(z) = z^3$, một lát cắt có dạng $q \mapsto (q, [3s, \lambda(s)])$, và $[3s + 6\pi, \lambda] = [3s, -\lambda]$. Vậy $\lambda(s + 2\pi) = -\lambda(s)$, và $\lambda$ có một không điểm theo định lý giá trị trung gian, như trong @ex:vbd-mobius-section. Tổng quát, $f^*E_1$ với $f(z) = z^m$ tầm thường khi và chỉ khi $m$ chẵn.
:::

::: solution exr:vbd-normal-level-set
1. Đây là chứng minh của @prop:vbd-normal-subbundle với ánh xạ toàn cục $F$ thay cho ánh xạ địa phương. Vì $c$ là một giá trị chính quy, các hàng của $DF(p)$ độc lập tuyến tính tại mỗi $p \in M$, và chúng sinh ra $(\ker dF_p)^\perp = N_pM$.
2. Với $S^{n-1} = F^{-1}(1)$ và $F = \lvert \mathbf{x} \rvert^2$ trên $\mathbb{R}^n$, khung là $\nabla F = 2p$. Với mặt xuyến, đặt $\rho = \sqrt{x^2 + y^2}$ và $F = (\rho - 2)^2 + z^2$, khung là $\nabla F = 2\big( (\rho - 2)x/\rho, \ (\rho - 2)y/\rho, \ z \big)$, vectơ này khác không trên mặt xuyến.
3. Tại $s = 0$,
$$ \mathbf{x}_t \times \mathbf{x}_s = 2\big( \cos t \sin\tfrac{t}{2}, \ \sin t \sin\tfrac{t}{2}, \ -\cos\tfrac{t}{2} \big) , $$
một vectơ có độ dài $2$. Phép đổi $t \mapsto t + 2\pi$ đổi dấu của $\sin\tfrac{t}{2}$ và $\cos\tfrac{t}{2}$, nên $\mathbf{N}(t + 2\pi) = -\mathbf{N}(t)$. Nếu mặt này là $F^{-1}(c)$ với một giá trị chính quy $c$, thì $\nabla F / \lvert \nabla F \rvert$ sẽ là một pháp tuyến đơn vị liên tục trên nó. Hàm $t \mapsto \mathbf{N}(t) \cdot \nabla F / \lvert \nabla F \rvert$ tại $\mathbf{x}(t, 0)$ nhận các giá trị $\pm 1$ và liên tục, nên nó là hằng số. Nhưng các giá trị của nó tại $t$ và $t + 2\pi$, tại cùng một điểm, lại đối nhau.
:::

::: solution exr:vbd-tsn-sum
Chứng minh của @prop:vbd-ts2-sum vẫn đúng nguyên văn: nếu $v + cp = 0$ với $v \perp p$ và $\lvert p \rvert = 1$ thì $c = 0$ và $v = 0$, và cả hai thớ đều có số chiều $n + 1$. Vì $NS^n$ là phân thớ đường thẳng tầm thường với khung $p \mapsto (p, p)$, nên $TS^n \oplus NS^n \cong TS^n \oplus \varepsilon^1$ tầm thường. Vậy $TS^n$ tầm thường ổn định. Nó tầm thường khi $n = 1$ và $n = 3$ theo @sec:vbd-sections, khi $n = 7$ nhờ các octonion, và không tầm thường với mọi $n \ge 1$ khác, theo định lý của Bott, Milnor và Kervaire được nhắc đến ở đó. Chương này chứng minh rằng $TS^2$ không tầm thường.
:::

::: solution exr:vbd-ts3-quaternion
1. $qi = (x_1 + x_2 i + x_3 j + x_4 k)i = -x_2 + x_1 i + x_4 j - x_3 k$, vì $ji = -k$ và $ki = j$. Tương tự, $qj = -x_3 - x_4 i + x_1 j + x_2 k$ và $qk = -x_4 + x_3 i - x_2 j + x_1 k$. Vậy
$$ Y_1 = (-x_2, x_1, x_4, -x_3) , \quad Y_2 = (-x_3, -x_4, x_1, x_2) , \quad Y_3 = (-x_4, x_3, -x_2, x_1) . $$
Như trong @prop:vbd-ts3-trivial, $\langle qa, qb \rangle = \operatorname{Re}(qa\bar{b}\bar{q}) = \operatorname{Re}(a\bar{b})$ với $\lvert q \rvert = 1$, nên $q, qi, qj, qk$ trực chuẩn, và $Y_1, Y_2, Y_3$ là một khung toàn cục.
2. $q e_m = (q e_m \bar{q}) q$ với $e_m \in \{ i, j, k \}$, và $q e_m \bar{q}$ là một quaternion thuần ảo, $\sum_l A_{lm} e_l$. Vậy $Y_m = \sum_l A_{lm} e_l q = \sum_l A_{lm} X_l$.
3. Với $q = \cos\alpha + i\sin\alpha$: $qi\bar{q} = i$, $qj\bar{q} = \cos 2\alpha \, j + \sin 2\alpha \, k$ và $qk\bar{q} = -\sin 2\alpha \, j + \cos 2\alpha \, k$. Vậy
$$ A(q) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos 2\alpha & -\sin 2\alpha \\ 0 & \sin 2\alpha & \cos 2\alpha \end{pmatrix} , $$
tức là phép quay quanh trục $i$ một góc $2\alpha$. Hai khung trùng nhau tại $q = \pm 1$ và quay tương đối với nhau nhanh gấp đôi sự chuyển động của $q$.
:::

::: solution exr:vbd-tube-curve
1. $(U \cdot T)' = U' \cdot T + U \cdot T' = -(U \cdot T') + U \cdot T' = 0$, vì $T \cdot T = 1$. Vậy $U \cdot T = 0$. Khi đó $(U \cdot U)' = 2U \cdot U' = -2(U \cdot T')(U \cdot T) = 0$. Với $W$: $W' = T' \times U + T \times U' = T' \times U$, vì $U'$ song song với $T$. Viết $T' = (T' \cdot U)U + (T' \cdot W)W$, đẳng thức này đúng vì $T' \perp T$. Khi đó $T' \times U = (T' \cdot W)\,W \times U = -(T' \cdot W)\,T$.
2. $U(L)$ là một vectơ đơn vị trực giao với $T(L) = T(0)$, và $U(0), W(0)$ là một cơ sở trực chuẩn của mặt phẳng đó.
3. Theo tính duy nhất, nghiệm $U$ kéo dài quá $L$ thỏa mãn $U(t + L) = \cos\alpha \, U(t) + \sin\alpha \, W(t)$, và $W(t + L) = -\sin\alpha \, U(t) + \cos\alpha \, W(t)$, vì hai vế cùng là nghiệm của một phương trình tuyến tính với cùng giá trị tại $t = 0$. Khi đó
$$ V(t + L) = \cos(\tfrac{\alpha t}{L} + \alpha)\big( \cos\alpha \, U + \sin\alpha \, W \big) - \sin(\tfrac{\alpha t}{L} + \alpha)\big( -\sin\alpha \, U + \cos\alpha \, W \big) = V(t) , $$
theo các công thức cộng. Vậy $V$ là một trường pháp tuyến đơn vị trơn trên $C$, và $V, T \times V$ là một khung trực chuẩn của $NC$.
4. Khung cho phép tầm thường hóa $NC \cong C \times \mathbb{R}^2$, $(p, aV + bZ) \mapsto (p, (a, b))$ với $Z = T \times V$. Nó biến $NC_\varepsilon$ lên $C \times \{ a^2 + b^2 < \varepsilon^2 \}$, một bản sao của $S^1 \times D^2$. Theo @thm:vbd-tubular, $E$ biến $NC_\varepsilon$ một cách vi phôi lên ống $U_\varepsilon$ khi $\varepsilon$ nhỏ.
:::

::: solution exr:vbd-line-bundles
1. Gọi $(\Phi_\alpha)$ là các phép tầm thường hóa, trên $U_\alpha$, và $\sigma_\alpha = \Phi_\alpha^{-1}(\cdot, 1)$. Gọi $(\psi_\alpha)$ là một phân hoạch đơn vị trơn với $\operatorname{supp}\psi_\alpha \subseteq U_\alpha$, có theo @thm:pou-partition-exists, và đặt $s = \sum_\alpha \psi_\alpha \sigma_\alpha$, một tổng hữu hạn địa phương. Tại $p \in U_\beta$, $\Phi_\beta(s(p)) = (p, \sum_\alpha \psi_\alpha(p) g_{\beta\alpha}(p))$, một tổng các số hạng không âm, với ít nhất một số hạng dương. Vậy $s$ không có không điểm.
2. Nếu $L$ có các hàm chuyển $g_{\alpha\beta}$ thì $L \otimes L$ có các hàm chuyển $g_{\alpha\beta}^2 > 0$, nên áp dụng được 1.
3. Tại $t + 2\pi$, vectơ $(\cos\tfrac{t + 2\pi}{2}, \sin\tfrac{t + 2\pi}{2})$ bằng $-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$, nên $s_1[t + 2\pi] = [t + 2\pi, -(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})] = s_1[t]$. Điều tương tự đúng với $s_2$. Hai vectơ này trực chuẩn, nên $s_1, s_2$ là một khung toàn cục, và $E_1 \oplus E_1$ tầm thường theo @thm:vbd-frame-trivial. Khung quay nửa vòng khi $t$ đi hết một vòng, đúng bằng độ xoắn mà mỗi bản sao của $E_1$ cần.
:::

::: solution exr:vbd-clutching-ts2
1. Phép chuyển từ $\varphi_N$ sang $\bar\varphi_S$ là $\rho \circ (\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2)$, có ma trận Jacobi là $\rho \, g_{SN}$, vì $\rho$ tuyến tính. Trên xích đạo,
$$ \rho \, c_{TS^2}(\theta) = \begin{pmatrix} -\cos 2\theta & -\sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} , $$
đây là phép quay một góc $\alpha$ với $\cos\alpha = -\cos 2\theta$ và $\sin\alpha = \sin 2\theta$, tức là $\alpha = \pi - 2\theta$.
2. Cột thứ nhất $(\cos(\pi - 2\theta), \sin(\pi - 2\theta))$ của nó quay hai vòng theo chiều kim đồng hồ, nên số vòng quấn là $-2$, và định thức của một phép quay bằng $1$.
3. Cột thứ nhất của $BA$ là $B$ tác động lên cột thứ nhất của $A$. Một phép phản xạ đảo chiều quay, nên $w(BA) = -w(A)$. Cột thứ nhất của $AB$ là $A(B\mathbf{e}_1)$. Số vòng quấn của vòng $A(\theta)\mathbf{v}$ không phụ thuộc vào vectơ cố định $\mathbf{v} \ne \mathbf{0}$: dời $\mathbf{e}_1$ tới $\mathbf{v}$ dọc theo một đường đi $\mathbf{v}_s$ tránh $\mathbf{0}$. Các vòng $A(\theta)\mathbf{v}_s$ tránh $\mathbf{0}$, và chứng minh của @lem:vbd-winding-homotopy áp dụng được cho chúng. Vậy $w(AB) = w(A)$. Dấu của số vòng quấn phụ thuộc vào định hướng của bản đồ dùng để đọc nó.
4. Đạo hàm của $1/u$ là $-1/u^2$, và trên $u = e^{i\theta}$ giá trị này là $-e^{-2i\theta} = e^{i(\pi - 2\theta)}$. Phép nhân với $e^{i\alpha}$ là phép quay một góc $\alpha$, khớp với 1.
:::

::: solution exr:vbd-steenrod
Trong Phần I, Steenrod định nghĩa một phân thớ tọa độ bởi một không gian phân thớ $B$, một không gian đáy $X$, một phép chiếu $p$, một thớ $Y$ và một nhóm $G$ các đồng phôi của $Y$. Phân thớ tọa độ còn có một phủ của $X$ bởi các tập mở $V_j$ và các hàm tọa độ $\phi_j \colon V_j \times Y \to p^{-1}(V_j)$. Trên $x \in V_i \cap V_j$, ánh xạ $g_{ji}(x) = \phi_{j, x}^{-1} \phi_{i, x}$ là một phần tử của $G$, và nó phụ thuộc liên tục vào $x$. Các phép biến đổi tọa độ này thỏa mãn $g_{kj}(x) g_{ji}(x) = g_{ki}(x)$ trên các phần giao của ba tập, đó là @eq:vbd-cocycle với nhóm $G$ thay cho $\mathrm{GL}(k, \mathbb{R})$ và các chỉ số theo thứ tự ngược lại. Trong định lý tồn tại, ông dựng không gian phân thớ từ hợp rời của các tập $V_j \times Y$, bằng cách dán các điểm nằm trên cùng một $x$ qua các phép biến đổi tọa độ, tức là cách dựng của @thm:vbd-cocycle. Trong Phần II, ông phủ một mặt cầu $S^n$ bằng hai tập có phần giao chứa xích đạo $S^{n-1}$. Phân thớ được xác định bởi một phép biến đổi tọa độ trên xích đạo $S^{n-1}$, và Steenrod gọi một ánh xạ $T \colon S^{n-1} \to G$ loại này là ánh xạ đặc trưng của phân thớ. Với $n = 2$ và $G = \mathrm{GL}(k, \mathbb{R})$, đây là hàm dán của @def:vbd-clutching, và Steenrod phân loại các phân thớ trên $S^n$ bằng các lớp đồng luân của các ánh xạ đặc trưng, sai khác tác động của các thành phần liên thông của $G$.
:::

::: solution exr:vbd-milnorstasheff
Mục 2 định nghĩa một phân thớ vectơ thực bởi một không gian toàn phần, một không gian đáy, một phép chiếu và một cấu trúc không gian vectơ trên mỗi thớ, với tính tầm thường địa phương. Các ví dụ đầu tiên là phân thớ tầm thường, phân thớ tiếp xúc và phân thớ pháp của một đa tạp trơn trong một không gian Euclid, và phân thớ đường thẳng chính tắc $\gamma^1_n$ trên $\mathbb{R}P^n$, tức là phân thớ của @def:vbd-tautological. Chứng minh rằng $\gamma^1_n$ không tầm thường với $n \ge 1$ là chứng minh của @prop:vbd-tautological-nontrivial: một lát cắt cho một hàm liên tục trên $S^n$ với $t(-x) = -t(x)$, hàm này có một không điểm vì $S^n$ liên thông. Hai tác giả cũng chứng minh rằng một phân thớ hạng $n$ tầm thường khi và chỉ khi nó có $n$ lát cắt độc lập tuyến tính tại mỗi điểm, tức là @thm:vbd-frame-trivial. Mục 3 dựng các phân thớ mới: thu hẹp lên một tập con, phân thớ cảm sinh $f^*\xi$, tích Descartes $\xi_1 \times \xi_2$ trên $B_1 \times B_2$, và tổng Whitney. Tổng Whitney của hai phân thớ trên $B$ là kéo lùi của $\xi_1 \times \xi_2$ theo ánh xạ đường chéo $d(b) = (b, b)$. Thớ của nó trên $b$ là thớ của tích trên $(b, b)$, tức là $F_b(\xi_1) \times F_b(\xi_2)$, tổng của @def:vbd-whitney-sum. Trong các tầm thường hóa địa phương, các hàm chuyển là các ma trận khối @eq:vbd-sum-transition, nên hai định nghĩa cho các phân thớ đẳng cấu.
:::

::: solution exr:vbd-compute
1. Bước thực sự từ một mẫu tới mẫu tiếp theo là $4\pi/n$, và mã đọc nó trong $(-\pi, \pi]$. Với $n = 5$, $8$ và $100$, bước thực sự nhỏ hơn $\pi$, mã đọc đúng, và tổng của $n$ bước là $4\pi$, nên đầu ra là $2$. Với $n = 3$, bước thực sự $4\pi/3$ bị đọc thành $4\pi/3 - 2\pi = -2\pi/3$, và ba bước như vậy cho $-2\pi$, nên đầu ra là $-1$. Với $n = 4$, bước thực sự đúng bằng $\pi$, tức là mút của khoảng. Ở đây tích có hướng của hai mẫu bằng $0$ trong số học chính xác, và dấu của nó sau khi làm tròn quyết định bước được đọc là $\pi$ hay $-\pi$. Trong lần chạy thử, đầu ra là $2.000000$, nhưng đây là may mắn, không phải một câu trả lời đáng tin cậy. Với một vòng xoay với tốc độ không đổi, như vòng này, quy tắc là $n$ phải lớn hơn hai lần số vòng quấn. Với các vòng khác, $n$ phải lớn hơn nhiều.
2. Vòng lặp `func(t float64) Mat2 { return Mul(Mat2{{1, 0}, {0, -1}}, TS2Clutching(1)(t)) }` cho `-2.000000000000` với dấu định thức $1$ khi $n = 100$, như trong @exr:vbd-clutching-ts2. Phép thử `TestWinding` kiểm tra giá trị này.
3. Vòng lặp $R_1 \operatorname{diag}(1, -1) R_1^{-1}$ là phép phản xạ qua đường thẳng tạo góc $\theta$, tức là ma trận $\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$. Cột thứ nhất $(\cos 2\theta, \sin 2\theta)$ của nó quay hai vòng, nên `Winding` trả về $2$ với dấu $-1$. Nó là $-c_{TS^2}$, tức là hàm dán @eq:vbd-ts2-clutching nhân với ma trận hằng $-I$, phép quay một góc $\pi$. Một phép quay hằng quay mọi cột thứ nhất cùng một góc, nên nó không làm thay đổi số vòng quấn.
:::

::: solution exr:vbd-lean
Thể hiện `Bundle.Trivial.vectorBundle` của Mathlib chứng minh mệnh đề này, và `inferInstance` tìm ra nó.

```lean
example (B F : Type*) [TopologicalSpace B] [NormedAddCommGroup F] [NormedSpace ℝ F] :
    VectorBundle ℝ F (Bundle.Trivial B F) :=
  Bundle.Trivial.vectorBundle ℝ B F
```

Phân thớ tích có một phép tầm thường hóa, `Bundle.Trivial.trivialization B F`, trên toàn bộ $B$. Phép đổi tọa độ của nó với chính nó là ánh xạ đồng nhất của $F$, tức là đối chu trình hằng $I$ của @ex:vbd-product. Phiên bản trơn, cho một đa tạp $B$, là thể hiện `Bundle.Trivial.contMDiffVectorBundle`.
:::
