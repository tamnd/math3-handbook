---
title: "Các toán tử sóng"
source: content/N12-spectral-theory/12-scattering/02-scat-wave-operators.md
source_hash: "228f7387"
translator: agent
reviewed_by: ""
---

Cho $H$ và $H_0$ là các toán tử tự liên hợp trên $\mathcal{H}$. Trường hợp chính của ta là $H_0 = -\Delta$ trên $H^2(\mathbb{R}^n)$ và $H = H_0 + V$, với một thế thực $V$ sao cho $H$ tự liên hợp trên $D(H_0)$, chẳng hạn theo @thm:krel-kato-rellich. Đặt
$$ \Omega(t) = e^{itH} e^{-itH_0} , $$
đây là một toán tử unita. Theo @eq:scat-asymptotic, ta có $\lVert e^{-itH} \psi - e^{-itH_0} \varphi \rVert = \lVert \psi - \Omega(t) \varphi \rVert$. Do đó $\psi$ đi theo chuyển động tự do của $\varphi$ khi $t \to \infty$ đúng khi $\Omega(t) \varphi \to \psi$.

::: definition def:scat-wave-operator (Toán tử sóng)
Các **toán tử sóng** của cặp $(H, H_0)$ là
$$ \Omega_\pm = \Omega_\pm(H, H_0) = \operatorname*{s-lim}_{t \to \pm \infty} e^{itH} e^{-itH_0} , $$
khi chúng tồn tại, tức là khi $\lim \Omega(t) \varphi$ tồn tại với mọi $\varphi \in \mathcal{H}$.
:::

Như vậy $\Omega_- \varphi$ là trạng thái mà chuyển động của nó trong quá khứ xa là chuyển động tự do của $\varphi$, còn $\Omega_+ \varphi$ là trạng thái chuyển động như $\varphi$ trong tương lai xa. @fig:scat-wave-operator vẽ $\Omega_- \varphi$ cho giếng thế của @sec:scat-opening. Nếu $V = 0$ thì $\Omega_\pm = I$ (@exr:scat-free).

::: figure fig:scat-wave-operator {fig=n12-scat-wave-operator width=0.95}
Giếng thế của @fig:scat-opening và bó sóng tự do $\varphi$ có số sóng trung bình $0.4$, với tâm tại $0$; trạng thái $\psi = \Omega_- \varphi$ được tính bằng $\Omega(-300) \varphi$. (a) Mật độ $|e^{-itH_0} \varphi|^2$ (nét đứt) và $|e^{-itH} \psi|^2$ (nét liền) tại $t = -60$ và tại $t = 0$. (b) Lôgarit cơ số 10 của $\lVert e^{-itH} \psi - e^{-itH_0} \varphi \rVert$ theo $t$: chuyển động thực sự tiến gần tới chuyển động tự do khi $t \to -\infty$, xuống tới khoảng $10^{-4}$, bằng cỡ phần chậm của bó sóng, tức là phần nằm lại gần giếng. Tại $t = -300$, khoảng cách bằng $0$ theo cách dựng, và phần hình này dừng ở $t = -240$.
:::

::: theorem thm:scat-intertwining (Tính bện)
Giả sử $\Omega = \Omega_+$ hoặc $\Omega_-$ tồn tại. Khi đó:

1. toán tử $\Omega$ là một phép đẳng cự, và ảnh của nó đóng;
2. ta có $e^{isH} \Omega = \Omega e^{isH_0}$ với mọi $s \in \mathbb{R}$;
3. ta có $\Omega D(H_0) \subset D(H)$ và $H \Omega = \Omega H_0$ trên $D(H_0)$;
4. nếu $H_0$ có phổ thuần túy liên tục tuyệt đối, chẳng hạn $H_0 = -\Delta$, thì $\operatorname{ran} \Omega \subset \mathcal{H}_{ac}(H)$.
:::

::: proof
1. Ta có $\lVert \Omega \varphi \rVert = \lim \lVert \Omega(t) \varphi \rVert = \lVert \varphi \rVert$, và ảnh của một phép đẳng cự là đầy đủ, nên đóng.

2. Ta có $e^{isH} \Omega(t) = \Omega(t + s) e^{isH_0}$. Áp dụng đẳng thức này cho $\varphi$ và cho $t \to \pm \infty$; vế trái dần tới $e^{isH} \Omega \varphi$ vì $e^{isH}$ bị chặn.

3. Cho $\varphi \in D(H_0)$. Theo phần 2,
$$ \frac{e^{isH} \Omega \varphi - \Omega \varphi}{s} = \Omega \, \frac{e^{isH_0} \varphi - \varphi}{s} \to \Omega (i H_0 \varphi) \qquad (s \to 0) . $$
Theo @def:ston-generator và @thm:ston-stone, $\Omega \varphi \in D(H)$ và $i H \Omega \varphi = i \Omega H_0 \varphi$.

4. Với $z$ không thực, phần 3 cho $(z - H) \Omega \varphi = \Omega (z - H_0) \varphi$ trên $D(H_0)$. Do đó $R_H(z) \Omega = \Omega R_{H_0}(z)$ với các giải thức $R_H(z) = (z - H)^{-1}$ và $R_{H_0}(z)$. Đặt $\psi = \Omega \varphi$. Khi đó $\langle \psi, R_H(z) \psi \rangle = \langle \Omega \varphi, \Omega R_{H_0}(z) \varphi \rangle = \langle \varphi, R_{H_0}(z) \varphi \rangle$, vì $\Omega^* \Omega = I$. Với $z = \lambda + i\varepsilon$ và nhân Poisson $P_\varepsilon(u) = \frac{\varepsilon}{\pi (u^2 + \varepsilon^2)}$, các phần ảo, chia cho $-\pi$, cho
$$ \int P_\varepsilon(\lambda - s) \, d\mu_\psi(s) = \int P_\varepsilon(\lambda - s) \, d\mu^0_\varphi(s) , $$
trong đó $\mu_\psi$ là độ đo phổ của $\psi$ đối với $H$ và $\mu^0_\varphi$ là độ đo phổ của $\varphi$ đối với $H_0$. Nhân với $g \in C_c(\mathbb{R})$ và lấy tích phân theo $\lambda$. Theo @thm:fub-fubini, hai vế trở thành $\int (P_\varepsilon * g) \, d\mu$, và $P_\varepsilon * g \to g$ từng điểm và bị chặn đều khi $\varepsilon \to 0$, nên theo @thm:mct-dominated ta có $\int g \, d\mu_\psi = \int g \, d\mu^0_\varphi$. Một độ đo Borel hữu hạn trên $\mathbb{R}$ được xác định bởi các tích phân này (tính duy nhất trong @thm:rmk-riesz), nên $\mu_\psi = \mu^0_\varphi$, và độ đo này liên tục tuyệt đối. Vậy $\psi \in \mathcal{H}_{ac}(H)$ (@def:spbd-spectral-types).
:::

Theo phần 3, các toán tử sóng chuyển $H_0$ trên $\mathcal{H}$ thành $H$ trên $\operatorname{ran} \Omega_\pm$: thu hẹp của $H$ lên ảnh này tương đương unita với $H_0$. Theo phần 4, các ảnh này nằm trong $\mathcal{H}_{ac}(H)$, nên các vectơ riêng của $H$ trực giao với cả hai ảnh, và $\Omega_\pm$ không unita khi $H$ có một trạng thái liên kết. Các toán tử sóng cũng có dáng điệu tốt khi ta đổi cặp toán tử. Ta có $\Omega_\pm(U H U^*, U H_0 U^*) = U \Omega_\pm U^*$ với $U$ unita (@exr:scat-unitary-change), và $\Omega_\pm(A, C) = \Omega_\pm(A, B) \Omega_\pm(B, C)$ khi vế phải tồn tại (@exr:scat-chain-rule).

::: check chk:scat-wave-operators
1. Cho $H_0 = -\Delta$ và $H\psi = E\psi$. Chứng minh trực tiếp từ định nghĩa rằng $\langle \psi, \Omega_\pm \varphi \rangle = 0$.
2. Có đúng là $\Omega_+^* \Omega_+ = I$ không? Có đúng là $\Omega_+ \Omega_+^* = I$ không?
:::
