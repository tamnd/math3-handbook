---
title: "Độ cong song song"
source: content/G8-riemannian-geometry/11-symmetric-spaces/03-rsym-local.md
source_hash: "a644701c"
translator: agent
reviewed_by: ""
---

Phép đối xứng tại $p$ bảo toàn tenxơ độ cong $R$ và đạo hàm $\nabla R$ của nó. Nhưng $\nabla R$ đưa bốn vectơ đến một vectơ, và $-1$ trên cả năm vectơ cho một dấu trừ. Vậy $\nabla R = 0$. Mục này chứng minh rằng $\nabla R = 0$ cũng là điều kiện đủ, gần mỗi điểm, và trên cả $M$ nếu $M$ đầy đủ và đơn liên.

::: definition def:rsym-locally-symmetric (Không gian đối xứng địa phương)
Một đa tạp Riemann $M$ là một **không gian đối xứng địa phương** nếu mỗi $p \in M$ có một hình cầu chuẩn tắc mà trên đó $\exp_p(v) \mapsto \exp_p(-v)$ là một phép đẳng cự.
:::

::: theorem thm:rsym-parallel-curvature (Tính đối xứng và độ cong song song)
Với một đa tạp Riemann $M$, các mệnh đề sau tương đương.

1. Đa tạp $M$ đối xứng địa phương.
2. Ta có $\nabla R = 0$.
3. Nếu $X, Y, Z$ là các trường song song dọc theo một đường trắc địa, thì $R(X, Y)Z$ song song.

Nếu chúng đúng, thì $\exp_p(v) \mapsto \exp_p(-v)$ là một phép đẳng cự của mỗi hình cầu chuẩn tắc quanh $p$.
:::

Bước đi từ $\nabla R = 0$ đến một phép đẳng cự dùng phương pháp của @thm:jac-cartan, cho hai đa tạp. Ta nói rằng một phép đẳng cự tuyến tính $I \colon T_xM \to T_{\bar{x}}\bar{M}$ *bảo toàn độ cong* nếu $I(R(u, v)w) = \bar{R}(Iu, Iv)Iw$ với mọi $u, v, w$.

::: lemma lem:rsym-local-map (Mở rộng ra một hình cầu chuẩn tắc)
Giả sử $M$ và $\bar{M}$ có $\nabla R = 0$ và $\nabla \bar{R} = 0$, và cho $I \colon T_qM \to T_{\bar{q}}\bar{M}$ là một phép đẳng cự tuyến tính bảo toàn độ cong. Cho $B = \exp_q(B_\rho(0))$ là một hình cầu chuẩn tắc, và giả sử $\exp_{\bar{q}}$ xác định trên $B_\rho(0)$. Khi đó
$$ \varphi = \exp_{\bar{q}} \circ I \circ (\exp_q|_{B_\rho(0)})^{-1} \colon B \to \bar{M} $$
là một phép đẳng cự địa phương, và $d\varphi_x$ bảo toàn độ cong với mỗi $x \in B$.
:::

::: proof
Cho $v \in B_\rho(0) \subset T_qM$, và đặt $\gamma(t) = \exp_q(tv)$, $\bar{\gamma}(t) = \exp_{\bar{q}}(tIv)$ với $0 \le t \le 1$. Gọi $P_t$ và $\bar{P}_t$ là các phép vận chuyển song song dọc theo chúng từ thời điểm $0$ đến $t$, và đặt $I_t = \bar{P}_t \, I \, P_t^{-1}$. Vì $\nabla R = 0$ và $\nabla \bar{R} = 0$, các phép vận chuyển song song bảo toàn độ cong. Vậy $I_t$ là một phép đẳng cự tuyến tính bảo toàn độ cong, và $I_t \gamma'(t) = \bar{\gamma}'(t)$.

Cho $J$ là một trường Jacobi dọc theo $\gamma$ với $J(0) = 0$. Đặt $\bar{J}(t) = I_t J(t)$. Ánh xạ $I_t$ đưa trường song song đến trường song song, nên $\bar{J}'' = I_t J'' = -I_t(R(J, \gamma')\gamma') = -\bar{R}(\bar{J}, \bar{\gamma}')\bar{\gamma}'$. Vậy $\bar{J}$ là một trường Jacobi với $\bar{J}(0) = 0$ và $\bar{J}'(0) = I J'(0)$. Theo @prop:jac-dexp, $J(1) = d(\exp_q)_v J'(0)$ và $\bar{J}(1) = d(\exp_{\bar{q}})_{Iv} I J'(0)$. Do đó $d\varphi(J(1)) = \bar{J}(1) = I_1 J(1)$. Các vectơ $J(1)$ lấp đầy không gian tiếp xúc tại $x = \gamma(1)$, vì $\exp_q$ là một vi phôi gần $v$. Vậy $d\varphi_x = I_1$.
:::

::: proof (Chứng minh của @thm:rsym-parallel-curvature)
*Từ 1 suy ra 2.* Gọi $s$ là phép đẳng cự gần $p$ với $ds_p = -1$. Nó bảo toàn $\nabla R$, nên $-(\nabla_u R)(v, w)z = (\nabla_{-u} R)(-v, -w)(-z) = (\nabla_u R)(v, w)z$ tại $p$. Vậy $\nabla R = 0$ tại $p$.

*Mệnh đề 2 và mệnh đề 3 tương đương.* Với $X, Y, Z$ song song dọc theo $\gamma$, đạo hàm của $R(X, Y)Z$ là $(\nabla_{\gamma'} R)(X, Y)Z$. Mọi bộ vectơ tại một điểm đều xuất hiện theo cách này.

*Từ 2 suy ra 1.* Lấy $\bar{M} = M$, $\bar{q} = q = p$ và $I = -1$. Ánh xạ $I$ này bảo toàn độ cong, vì $R(-u, -v)(-w) = -R(u, v)w$. Theo @lem:rsym-local-map, ánh xạ $\exp_p(v) \mapsto \exp_p(-v)$ là một phép đẳng cự địa phương của mỗi hình cầu chuẩn tắc $B$, và nó là một song ánh của $B$.
:::

::: example ex:rsym-constant (Độ cong hằng)
Nếu $K$ là một hằng số $k$, thì $R(X, Y)Z = k(\langle Y, Z \rangle X - \langle X, Z \rangle Y)$ theo @eq:rcur-constant. Với $X, Y, Z$ song song, biểu thức này song song. Vậy mỗi đa tạp có độ cong hằng đều đối xứng địa phương, chẳng hạn một mặt có giống $2$ với $K = -1$. Trên một mặt, $\nabla R = 0$ cho $dK = 0$ theo cùng công thức đó. Vậy một mặt liên thông là đối xứng địa phương khi và chỉ khi $K$ là hằng.
:::

## Từ địa phương đến toàn cục

Trên một đa tạp đầy đủ đơn liên, ánh xạ của bổ đề kéo dài được dọc theo mọi đường cong, và kết quả ở điểm cuối không phụ thuộc vào đường cong.

::: theorem thm:rsym-global (Các phép đẳng cự toàn cục)
Cho $M$ và $\bar{M}$ là các không gian đối xứng địa phương đầy đủ và liên thông, và giả sử $M$ đơn liên. Cho $L \colon T_pM \to T_{\bar{p}}\bar{M}$ là một phép đẳng cự tuyến tính bảo toàn độ cong. Khi đó có đúng một phép đẳng cự địa phương $\Phi \colon M \to \bar{M}$ với $\Phi(p) = \bar{p}$ và $d\Phi_p = L$. Nó là một ánh xạ phủ. Nếu $\bar{M}$ cũng đơn liên, thì $\Phi$ là một phép đẳng cự.

Nói riêng, mỗi không gian đối xứng địa phương đầy đủ và đơn liên là một không gian đối xứng.
:::

*Kế hoạch:* các giá trị có thể có của $d\Phi_x$, với mọi $x$, tạo thành một không gian phủ của $M$. Một không gian đơn liên có một lát cắt qua mỗi điểm của các phủ của nó.

::: proof
Gọi $E$ là tập mọi bộ ba $(x, \bar{x}, I)$ với $x \in M$, $\bar{x} \in \bar{M}$ và một phép đẳng cự tuyến tính $I \colon T_xM \to T_{\bar{x}}\bar{M}$ bảo toàn độ cong. Đặt $\pi(x, \bar{x}, I) = x$.

*Tập $E$ là một không gian phủ của $M$.* Theo @lem:rgeo-uniformly-normal, mỗi điểm của $M$ có một lân cận $W$ và một $\varepsilon > 0$ với tính chất sau. Với mỗi $q \in W$, tập $\exp_q(B_\varepsilon(0))$ là một hình cầu chuẩn tắc chứa $W$. Ta có thể lấy $W$ liên thông. Cho $e = (q, \bar{q}, I) \in E$ với $q \in W$. Theo @lem:rsym-local-map, có một phép đẳng cự địa phương $\varphi_e \colon W \to \bar{M}$ với $\varphi_e(q) = \bar{q}$ và $d(\varphi_e)_q = I$. Nó cho lát cắt $\sigma_e(y) = (y, \varphi_e(y), d(\varphi_e)_y)$ trên $W$. Nếu $\sigma_e$ và $\sigma_{e'}$ trùng nhau tại một điểm của $W$, thì $\varphi_e = \varphi_{e'}$ theo @thm:rgeo-isometry-rigidity. Vậy các tập $\sigma_e(W)$ bằng nhau hoặc rời nhau, và hợp của chúng là $\pi^{-1}(W)$. Trang bị cho $E$ tôpô mà trong đó mọi $\sigma_e$ này là phép đồng phôi lên các tập mở. Theo cùng tính cứng đó, các tôpô cho những $W$ khác nhau phù hợp với nhau. Khi đó $\pi$ là một ánh xạ phủ.

*Lát cắt.* Vì $M$ đơn liên, @cor:covr-simply-connected-lift nâng $\mathrm{id} \colon M \to M$ thành một ánh xạ liên tục $\sigma \colon M \to E$ với $\sigma(p) = (p, \bar{p}, L)$. Gần mỗi điểm, $\sigma$ là một trong các lát cắt $\sigma_e$. Vậy thành phần thứ hai của $\sigma$ là một phép đẳng cự địa phương $\Phi$ với $d\Phi_p = L$. Nó duy nhất theo @thm:rgeo-isometry-rigidity, và nó là một ánh xạ phủ theo @thm:hori-covering. Một ánh xạ phủ từ một không gian liên thông lên một không gian đơn liên là một phép đồng phôi.

Với mệnh đề cuối, lấy $\bar{M} = M$, $\bar{p} = p$ và $L = -1$.
:::

Vậy phủ phổ dụng của một không gian đối xứng địa phương đầy đủ là một không gian đối xứng. Trong một không gian đối xứng đơn liên, các phép đẳng cự cố định $p$ ứng với các phép đẳng cự tuyến tính của $T_pM$ bảo toàn $R_p$.

::: example ex:rsym-lens (Một không gian chỉ đối xứng địa phương)
Cho $p \ge 3$, đặt $\omega = e^{2\pi i/p}$, và cho $L(p, 1)$ là thương của $S^3 \subset \mathbb{C}^2$ theo $x \mapsto \omega x$. Nó có $K = 1$, nên nó đối xứng địa phương. Nhóm $\mathrm{U}(2)$ giao hoán với $\omega$ và tác động bắc cầu trên $S^3$, nên $L(p, 1)$ thuần nhất.

Nó không đối xứng. Giả sử nó có một phép đối xứng tại lớp của $x \in S^3$. Ánh xạ này nâng được thành một phép đẳng cự $S$ của $S^3$ với $S(x) = x$ và đạo hàm $-1$ tại $x$, nên $S(y) = 2\langle x, y \rangle x - y$. Vì $S$ là một nâng, nó đưa mỗi quỹ đạo của $\omega$ đến một quỹ đạo. Ta có $S(\omega x) = 2\cos(\frac{2\pi}{p})x - \omega x = \bar{\omega}x$. Do tính liên tục, có một số $k$ với $S(\omega y) = \omega^k S(y)$ với mọi $y \in S^3$, và $y = x$ cho $\omega^k = \bar{\omega}$. Bây giờ cho $y$ trực giao với $x$ và với $ix$. Khi đó $S(y) = -y$ và $S(\omega y) = -\omega y = \omega S(y)$. Vậy $\omega = \bar{\omega}$, mâu thuẫn.
:::

::: check chk:rsym-local
1. Cùng lập luận với $-1$ có cho thấy $R = 0$ không?
2. Giả thiết nào của @thm:rsym-global không đúng với $M = L(5, 1)$ và $L = -1$?
3. Một mặt compact có giống $2$ với $K = -1$ có phải là một không gian đối xứng không?
:::
