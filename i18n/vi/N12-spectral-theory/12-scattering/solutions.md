---
title: "Lời giải"
source: content/N12-spectral-theory/12-scattering/solutions.md
source_hash: "f844ba60"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scat-opening
1. Với $u = \operatorname{sech}^\lambda x$, $u'' = (\lambda^2 - (\lambda^2 + \lambda) \operatorname{sech}^2 x) u$, nên $-u'' - \operatorname{sech}^2 x \, u = -\lambda^2 u + (\lambda^2 + \lambda - 1) \operatorname{sech}^2 x \, u$, và số hạng cuối triệt tiêu khi $\lambda^2 + \lambda = 1$.
2. Tại $t = 120$, phần chậm nhất của bó sóng, với các số sóng gần $0$, chưa tới giếng hoặc chưa rời khỏi giếng, và phần dọc theo trạng thái liên kết, có khối lượng $3 \cdot 10^{-9}$, ở lại đó. Với một hộp lớn hơn và $t = 200$, giá trị tính được là $0.73758$ (@ex:scat-packet).
:::

::: answer chk:scat-wave-operators
1. Ta có $\langle \psi, \Omega(t) \varphi \rangle = \langle e^{-itH} \psi, e^{-itH_0} \varphi \rangle = e^{itE} \langle \psi, e^{-itH_0} \varphi \rangle$. Vì $H_0 = -\Delta$ có phổ thuần túy liên tục tuyệt đối nên $e^{-itH_0} \varphi \to 0$ yếu, do đó giới hạn $\langle \psi, \Omega_\pm \varphi \rangle$ bằng $0$.
2. Ta có $\Omega_+^* \Omega_+ = I$, vì $\Omega_+$ là một phép đẳng cự. Toán tử $\Omega_+ \Omega_+^*$ là phép chiếu lên $\operatorname{ran} \Omega_+$, và nó chỉ bằng $I$ khi $\Omega_+$ là toàn ánh, nên điều này không đúng khi $H$ có một trị riêng.
:::

::: answer chk:scat-cook
1. Không. Tích phân $\int_1^\infty t^{-1/2} \, dt$ phân kỳ, nên cận này không cho @eq:scat-cook. Các bó sóng có biến đổi Fourier với giá compact không chứa $0$ giảm nhanh hơn trên các tập bị chặn, và đó là cách xử lý trường hợp một chiều.
2. Không: $\int_{|x| > 1} |x|^{-2} \, dx = 4\pi \int_1^\infty dr = \infty$.
:::

::: answer chk:scat-completeness
1. Có. Khi đó $\mathcal{H}_{ac}(H) = \mathcal{H}$, nên cả hai ảnh đều là $\mathcal{H}$, và một phép đẳng cự lên $\mathcal{H}$ là unita.
2. Hiệu $H - H_0 = V$ là một toán tử nhân, vốn chỉ compact khi nó bằng $0$, nên nó không bao giờ thuộc lớp vết.
:::

::: answer chk:scat-scattering-operator
1. Ta có $\lVert S \rVert \le \lVert \Omega_+^* \rVert \lVert \Omega_- \rVert = 1$, và $S^* = \Omega_-^* \Omega_+^{**} = \Omega_-^* \Omega_+$.
2. Ta có $S = \Omega_+^* \Omega_+ = I$.
:::

::: answer chk:scat-one-dimension
1. Ta có $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2} = \frac{4}{8} = \frac12$.
2. Ta có $e^{ikx} (-ik) e^{-ikx} - ik e^{ikx} e^{-ikx} = -2ik$.
:::

::: answer chk:scat-resonances
1. Ta có $k_2^2 = 33.10 - 1.53i$, nên $E_r = 33.10$ và $\Gamma = 3.06$, một đỉnh rộng gấp bảy lần đỉnh thứ nhất.
2. Một trị riêng của toán tử tự liên hợp $H$ là số thực. Tại một cực điểm $k$ với $\operatorname{Im} k < 0$, nghiệm $f_+ = e^{ikx}$ tăng như $e^{|\operatorname{Im} k| x}$ về bên phải, nên nó không thuộc $L^2$.
:::

::: answer chk:scat-computing
1. Ta có $\cos^2 \kappa h + \kappa \sin \kappa h \cdot \frac{\sin \kappa h}{\kappa} = \cos^2 \kappa h + \sin^2 \kappa h = 1$, một đồng nhất thức của các hàm nguyên theo $\kappa$, nên nó cũng đúng với $\kappa$ thuần ảo.
2. Theo @eq:scat-breit-wigner, $1/|t|^2$ gần với một đa thức bậc hai theo $E$, nên phép khớp là một bài toán bình phương tối thiểu tuyến tính. Còn chính $|t|^2$ là một hàm hữu tỉ.
:::

## Bài tập

::: solution exr:scat-free
Ta có $e^{itH_0} e^{-itH_0} = I$ với mọi $t$, nên cả hai giới hạn đều là $I$, và $S = I^* I = I$.
:::

::: solution exr:scat-delta-unitarity
Ta có $|2ik - \alpha|^2 = 4k^2 + \alpha^2$, nên $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2}$ và $|r|^2 = \frac{\alpha^2}{4k^2 + \alpha^2}$, với tổng bằng $1$.
:::

::: solution exr:scat-square-barrier
Phép ghép khớp của @ex:scat-square-well chỉ dùng $q^2 = k^2 - V$ ở bên trong, và $V_0$ đi vào kết quả qua $q^2 - k^2$, dưới dạng bình phương. Do đó với $q = \sqrt{k^2 - V_0}$, $|t|^{-2} = 1 + \frac{V_0^2 \sin^2 (2qa)}{4k^2 q^2}$. Rào thế trong suốt khi $2qa = n\pi$, tại $E = V_0 + \frac{n^2\pi^2}{4a^2}$ với $n \ge 1$. Ở phía dưới đỉnh rào, $q = i\kappa$ và $\sin^2$ trở thành $\sinh^2$, nên ở đó $|t|^2 < 1$.
:::

::: solution exr:scat-gaussian
Đặt $a = 1 + 2it$ và $u = a^{-1/2} e^{-x^2/(2a)}$. Khi đó $u_t = i a^{-3/2} (x^2/a - 1) e^{-x^2/(2a)}$ và $u_{xx} = a^{-3/2} (x^2/a - 1) e^{-x^2/(2a)}$, nên $iu_t + u_{xx} = 0$, và $u(0) = \varphi$. Theo tính duy nhất của nghiệm phương trình Schrödinger (@thm:ston-stone), $u(t) = e^{-itH_0} \varphi$. Vì $\operatorname{Re}(1/a) = 1/(1 + 4t^2)$ nên $|u|^2 = (1 + 4t^2)^{-1/2} e^{-x^2/(1 + 4t^2)}$ và $\lVert u(t) \rVert_\infty = (1 + 4t^2)^{-1/4}$. Bó sóng loang ra với độ rộng $\sqrt{1 + 4t^2}$, và chuẩn sup luôn dưới $(2|t|)^{-1/2}$ và tiến gần tới giá trị đó. Đây là cận phân tán $(4\pi |t|)^{-1/2} \lVert \varphi \rVert_1$ trong một chiều, nên cận đó là tối ưu.
:::

::: solution exr:scat-unitary-change
Ta có $e^{itUHU^*} = U e^{itH} U^*$ theo phép tính hàm, nên $e^{itUHU^*} e^{-itUH_0U^*} = U \Omega(t) U^*$. Vì $U$ và $U^*$ là các phép đẳng cự, $U \Omega(t) U^* \psi$ hội tụ khi và chỉ khi $\Omega(t) U^* \psi$ hội tụ, và $U^*$ là toàn ánh.
:::

::: solution exr:scat-commutes
Đặt $\hat g(\lambda) = \int g(s) e^{is\lambda} \, ds$. Theo phép tính hàm và định lý Fubini, $\hat g(H) x = \int g(s) e^{isH} x \, ds$ dưới dạng một tích phân Bochner, và điều tương tự đúng cho $H_0$. Với phần 2 của @thm:scat-intertwining, $\hat g(H) \Omega = \int g(s) \Omega e^{isH_0} \, ds = \Omega \hat g(H_0)$. Tập các hàm $\hat g$ chứa không gian Schwartz, vốn trù mật trong $C_0(\mathbb{R})$ theo chuẩn đều. Gọi $\mathcal{M}$ là tập các hàm Borel bị chặn $f$ với $f(H) \Omega = \Omega f(H_0)$. Đó là một không gian vectơ. Nó đóng đối với các giới hạn từng điểm bị chặn đều: nếu $f_n \to f$ từng điểm và $\sup_n \sup_\lambda |f_n(\lambda)| < \infty$ thì $f_n(H) \to f(H)$ và $f_n(H_0) \to f(H_0)$ mạnh theo phần 3 của @prop:ston-calculus-rules, và $\Omega$ bị chặn. Một giới hạn đều là một giới hạn từng điểm bị chặn đều, nên $C_0(\mathbb{R}) \subseteq \mathcal{M}$, và $1 = \lim_n e^{-\lambda^2/n}$ thuộc $\mathcal{M}$. Với $a < b$, các hàm $\min(1, n \operatorname{dist}(\lambda, \mathbb{R} \setminus (a, b)))$ thuộc $C_c(\mathbb{R})$ và tăng tới $\chi_{(a, b)}$, nên $\chi_{(a, b)} \in \mathcal{M}$. Các tập $B$ với $\chi_B \in \mathcal{M}$ lập thành một hệ Dynkin: $\chi_{\mathbb{R}} = 1$, $\chi_{B^c} = 1 - \chi_B$, và với các $B_k$ rời nhau, các tổng riêng của $\sum_k \chi_{B_k}$ bị chặn bởi $1$. Các khoảng mở và $\emptyset$ lập thành một π-hệ sinh ra các tập Borel, nên theo @thm:salg-pi-lambda, $\chi_B \in \mathcal{M}$ với mọi tập Borel $B$. Theo tính tuyến tính, $\mathcal{M}$ chứa các hàm đơn giản, và mọi hàm Borel bị chặn là một giới hạn đều của các hàm đơn giản, nên $\mathcal{M}$ chứa tất cả các hàm đó. Với $f = \chi_B$, $E_H(B) \Omega_\pm = \Omega_\pm E_{H_0}(B)$, và lấy liên hợp thì được $\Omega_+^* E_H(B) = E_{H_0}(B) \Omega_+^*$. Do đó $S E_{H_0}(B) = \Omega_+^* E_H(B) \Omega_- = E_{H_0}(B) S$. Khi đó $\mu_{Sx}(B) = \lVert S E_{H_0}(B) x \rVert^2 \le \mu_x(B)$, nên $\int \lambda^2 \, d\mu_{Sx} < \infty$ khi $x \in D(H_0)$.
:::

::: solution exr:scat-pole-bound
Với $x < 0$, $f_+ = a e^{ikx} + b e^{-ikx}$ với $a + b = 1$ và $ik(a - b) = ik - \alpha$, nên $a = \frac{2ik - \alpha}{2ik}$ và $b = \frac{\alpha}{2ik}$, với mọi $k \ne 0$. Tại $k = i|\alpha|/2$ ta có $2ik = -|\alpha| = \alpha$, nên $a = 0$, $b = 1$, và $f_+ = e^{-ikx} = e^{|\alpha| x/2}$ khi $x < 0$ và $e^{ikx} = e^{-|\alpha| x/2}$ khi $x > 0$. Đây là $e^{-|\alpha| |x|/2}$, thuộc $L^2$ và thuộc miền xác định của $H_\alpha$, với $H_\alpha f_+ = k^2 f_+ = -\frac{\alpha^2}{4} f_+$. Với $\alpha > 0$, cực điểm nằm tại $k = -i\alpha/2$, nơi $f_+ = e^{\alpha x/2}$ tăng khi $x > 0$.
:::

::: solution exr:scat-constant
Ta có $e^{it(H_0 + c)} e^{-itH_0} = e^{itc} I$, vì $H_0$ và $H_0 + c$ giao hoán. Với $\varphi \ne 0$, $e^{itc} \varphi$ không có giới hạn khi $t \to \pm\infty$. Trong @thm:scat-cook, $\lVert V e^{-itH_0} \varphi \rVert = |c| \lVert \varphi \rVert$ không khả tích. Một thế phải dần tới $0$ ở vô cực để chuyển động tự do và chuyển động thực sự gặp nhau.
:::

::: solution exr:scat-transport
Thế $V$ bị chặn, nên $H$ tự liên hợp trên $H^1(\mathbb{R})$. Dọc theo các đường mà trên đó $x - t$ không đổi, $u(t, x) = e^{-i \int_{x - t}^x V} \varphi(x - t)$ thỏa mãn $u_t + u_x = -iVu$, tức là $iu_t = H u$, với $\varphi \in H^1$; và ánh xạ này unita, nên nó là $e^{-itH}$. Khi đó $(e^{itH} e^{-itH_0} \varphi)(x) = e^{i \int_x^{x + t} V} \varphi(x)$. Pha dần tới $e^{i \int_x^{\pm\infty} V}$ với mỗi $x$, và hội tụ bị trội cho các giới hạn mạnh. Các giới hạn này unita, nên đầy đủ, và $S = \Omega_+^* \Omega_- = e^{-i \int_x^\infty V - i \int_{-\infty}^x V} = e^{-i \int_{\mathbb{R}} V}$. Chuyển động chỉ dịch pha, với cùng một lượng cho mọi trạng thái.
:::

::: solution exr:scat-factorization
1. Ta có $A^* = -\frac{d}{dx} + \tanh x$. Khi đó $A^* A u = -u'' - (\tanh x)' u + \tanh^2 x \, u = -u'' + (1 - 2 \operatorname{sech}^2 x) u$ và $A A^* u = -u'' + (\tanh x)' u + \tanh^2 x \, u = -u'' + u$.
2. Ta có $H A^* = A^* A A^* - A^* = A^* (H_0 + 1) - A^* = A^* H_0$ trên các hàm trơn. Do đó $A^* e^{\pm ikx} = (\tanh x \mp ik) e^{\pm ikx}$ là nghiệm của phương trình có $V$. Chuẩn hóa tại $\pm\infty$ cho $f_+ = \frac{\tanh x - ik}{1 - ik} e^{ikx}$ và $f_- = \frac{\tanh x + ik}{ik - 1} e^{-ikx}$.
3. Ta có $\overline{f_-} = \frac{\tanh x - ik}{-ik - 1} e^{ikx}$, nên $f_+ = \frac{-1 - ik}{1 - ik} \overline{f_-}$ một cách chính xác. Vì vậy $b = 0$, $r = 0$, và $t = \frac{1 - ik}{-1 - ik} = \frac{k + i}{k - i}$. Đẳng thức $Au = 0$ có nghĩa là $u' = -\tanh x \, u$, nên $u = c \operatorname{sech} x$, và $Hu = A^* A u - u = -u$.
:::

::: solution exr:scat-chain-rule
Ta có $e^{itA} e^{-itC} = \Omega_{AB}(t) \Omega_{BC}(t)$ với các ký hiệu hiển nhiên, và
$$ \lVert \Omega_{AB}(t) \Omega_{BC}(t) \varphi - \Omega_{AB} \Omega_{BC} \varphi \rVert \le \lVert \Omega_{BC}(t) \varphi - \Omega_{BC} \varphi \rVert + \lVert (\Omega_{AB}(t) - \Omega_{AB}) \Omega_{BC} \varphi \rVert \to 0 , $$
vì $\lVert \Omega_{AB}(t) \rVert = 1$. Với phần thứ hai, đặt $\Omega' = \operatorname*{s-lim} e^{itB} e^{-itA} P_{ac}(A)$. Cùng ước lượng đó cho $\Omega_+(A, B) \Omega' = \operatorname*{s-lim} e^{itA} e^{-itA} P_{ac}(A) = P_{ac}(A)$, nên mọi $\psi \in \mathcal{H}_{ac}(A)$ bằng $\Omega_+(A, B) \Omega' \psi$ và nằm trong ảnh. Bao hàm thức còn lại là phần 4 của @thm:scat-intertwining.
:::

::: solution exr:scat-cook-power
1. Trong một chiều, $e^{-itH_0}(e^{ibx} g)(x) = e^{ibx - ib^2 t} (e^{-itH_0} g)(x - 2bt)$, vì cả hai vế là nghiệm của phương trình với cùng giá trị ban đầu. Dùng @exr:scat-gaussian cho từng tọa độ, ta được môđun $s^{-3/2} e^{-|x - a - 2bt|^2/(2s^2)}$.
2. Đặt $\gamma = \min(\beta, \frac54)$, nên $1 < \gamma$ và $2\gamma < 3$. Khi đó
$$ \lVert V e^{-itH_0} \varphi_{a, b} \rVert^2 \le C^2 s^{-3} \int (1 + |x|)^{-2\gamma} e^{-|x - c|^2/s^2} \, dx \le C^2 s^{-3} \int |x|^{-2\gamma} e^{-|x|^2/s^2} \, dx , $$
với $c = a + 2bt$. Bước thứ hai dùng $(1 + |x|)^{-2\gamma} \le |x|^{-2\gamma} = w(x)$ và dời tâm của hàm Gauss về gốc tọa độ. Viết $e^{-|x - c|^2/s^2} = \int_0^1 \chi_{\{e^{-|x - c|^2/s^2} > \lambda\}}(x) \, d\lambda$. Với $0 < \lambda < 1$, mỗi tập này là hình cầu $B(c, \rho)$ với $\rho = s \sqrt{\ln(1/\lambda)}$, và cùng công thức đó với $c = 0$ cho các hình cầu $B(0, \rho)$ có cùng bán kính. Ta có $\int_{B(c, \rho)} w \le \int_{B(0, \rho)} w$: các tập $B(c, \rho) \setminus B(0, \rho)$ và $B(0, \rho) \setminus B(c, \rho)$ có độ đo bằng nhau, $w \le \rho^{-2\gamma}$ trên tập thứ nhất và $w \ge \rho^{-2\gamma}$ trên tập thứ hai. Định lý Tonelli (@thm:fub-tonelli) theo $x$ và $\lambda$ cho bước thứ hai. Phép đổi biến $x = sy$ cho $s^{3 - 2\gamma} \int |y|^{-2\gamma} e^{-|y|^2} \, dy$, hữu hạn vì $2\gamma < 3$. Vậy chuẩn không quá $C' s^{-\gamma} \le C' |2t|^{-\gamma}$.
3. Nếu $f \perp \varphi_{a, b}$ với mọi $b$ thì biến đổi Fourier của $f(x) e^{-|x - a|^2/2}$ triệt tiêu, nên $f = 0$: không gian $\mathcal{D}$ sinh bởi các $\varphi_{a, b}$ trù mật, và nó nằm trong $H^2$. Thế $V$ bị chặn, nên $H$ tự liên hợp trên $D(H_0)$. Theo phần 2 và bất đẳng thức tam giác, @eq:scat-cook đúng trên $\mathcal{D}$, và @thm:scat-cook áp dụng được.
:::

::: solution exr:scat-step-barrier
1. Tính liên tục của $u$ và $u'$ tại $x_0$ cho, với $\rho = \kappa_2/\kappa_1$ và $E_j^\pm = e^{\pm i\kappa_j x_0}$,
$$ \begin{pmatrix} A_1 \\ B_1 \end{pmatrix} = \frac12 \begin{pmatrix} (1 + \rho) E_2^+ / E_1^+ & (1 - \rho) E_2^- / E_1^+ \\ (1 - \rho) E_2^+ / E_1^- & (1 + \rho) E_2^- / E_1^- \end{pmatrix} \begin{pmatrix} A_2 \\ B_2 \end{pmatrix} . $$
2. Với $(A_1, B_1) = (1, r)$, $(A_2, B_2) = (t, 0)$, $x_0 = 0$ và $\rho = \kappa/k$: $1 = \frac12 (1 + \rho) t$ và $r = \frac12 (1 - \rho) t$, nên $t = \frac{2k}{k + \kappa}$ và $r = \frac{k - \kappa}{k + \kappa}$. Dòng $\operatorname{Im}(\bar u u')$ của $A e^{i\kappa x}$ là $\kappa |A|^2$, nên phần truyền qua là $\frac{\kappa}{k} |t|^2 = \frac{4k\kappa}{(k + \kappa)^2} = 1 - |r|^2$.
3. Tích của hai bậc tại $-a$ và tại $a$ có phần tử $M_{11} = e^{2ika} (\cos 2qa - \frac{i}{2} (\frac{q}{k} + \frac{k}{q}) \sin 2qa)$, với $q = \sqrt{k^2 - V_0}$. Do đó $|t|^{-2} = |M_{11}|^2 = 1 + \frac14 (\frac{q}{k} - \frac{k}{q})^2 \sin^2 2qa = 1 + \frac{V_0^2 \sin^2 2qa}{4k^2 q^2}$.
:::

::: solution exr:scat-resonance-strength
Lấy căn bậc hai: $1 - \frac{2ik}{\alpha} = \pm e^{ikd}$. Đặt $z = kd$, $w = \frac{2}{\alpha d}$ và tìm $z$ gần $n\pi$, với dấu $(-1)^n$. Khi đó $z = n\pi + \frac1i \log(1 - izw)$ với lôgarit chính, và khi $w$ nhỏ, vế phải là một ánh xạ co ở gần $n\pi$, nên nó có duy nhất một điểm bất động. Khai triển thì được $\frac1i \log(1 - izw) = -zw - \frac{i}{2} z^2 w^2 + O(w^3)$, nên $z (1 + w) = n\pi - \frac{i}{2} n^2 \pi^2 w^2 + O(w^3)$, chính là công thức cần chứng minh. Với $\alpha = 20$ và $d = 1$, nó cho $k_1 = 2.856 - 0.049i$, $k_2 = 5.712 - 0.197i$ và $k_3 = 8.568 - 0.444i$, so với $2.862 - 0.036i$, $5.755 - 0.133i$ và $8.696 - 0.266i$. Số hạng tiếp theo có cỡ $(n\pi w)^3$, nên khai triển cần $n\pi \ll \alpha d$.
:::

::: solution exr:scat-cook1957
1. Ta có $\int e^{-2|x|} |x|^{-2} \, dx = 4\pi \int_0^\infty e^{-2r} \, dr = 2\pi$. Giả sử $1/|x| = g + h$ với $g \in L^2$, $h \in L^r$ và $2 \le r \le 3$. Trên $\{|x| > 1\}$, nơi $1/|x| < 1$, chia theo $|g| \ge \frac{1}{2|x|}$ hoặc $|h| \ge \frac{1}{2|x|}$: khi đó $\int_{|x| > 1} |x|^{-r} \le 4 \int |g|^2 + 2^r \int |h|^r < \infty$, vì ở đó $|x|^{-r} \le |x|^{-2}$. Nhưng $\int_{|x| > 1} |x|^{-r} = \infty$ với $r \le 3$.
2. Vì $p > 2$ nên $\int |u|^p \le \lVert u \rVert_\infty^{p - 2} \int |u|^2$, do đó $\lVert u \rVert_p \le \lVert u \rVert_\infty^{1 - 2/p} \lVert u \rVert_2^{2/p}$, và $1 - \frac2p = \frac2r$. Với $u = e^{-itH_0} \varphi$, @eq:scat-dispersive và tính unita cho $\lVert u \rVert_p \le (4\pi |t|)^{-3/r} \lVert \varphi \rVert_1^{2/r} \lVert \varphi \rVert_2^{1 - 2/r}$. Theo bất đẳng thức Hölder, $\lVert V u \rVert_2 \le \lVert V \rVert_r \lVert u \rVert_p$, vì $\frac12 = \frac1r + \frac1p$. Do đó với $\varphi$ thuộc không gian Schwartz, $\lVert V e^{-itH_0} \varphi \rVert$ không quá một hằng số nhân với $|t|^{-3/r}$, khả tích trên $|t| \ge 1$ vì $3/r > 1$. Ta có $V \in L^2 + L^\infty$, nên theo @thm:krel-kato, $H$ tự liên hợp trên $H^2$, và @thm:scat-cook áp dụng được.
:::

::: solution exr:scat-enss1978
1. Thay $\psi$ bằng $E_H([a, b]) \psi$ với $0 < a < b$; các vectơ như vậy trù mật trong $\mathcal{H}_c(H)$, vì $0$ không phải là một trị riêng. Toán tử $\chi_{[-R, R]} E_H([a, b])$ compact, nên @thm:ston-rage cho $\frac1T \int_0^T \lVert \chi_{[-R, R]} e^{-itH} \psi \rVert^2 \, dt \to 0$ với mỗi $R$, và một phép chọn đường chéo cho $t_n$ với $\lVert \chi_{[-n, n]} e^{-it_n H} \psi \rVert < \frac1n$.
2. Đặt $\psi_n = e^{-it_n H} \psi$, và dùng một hàm cắt $\eta$ để hạn chế biến đổi Fourier về $a' \le |\xi| \le b'$, với $0 < a'$, sai khác một sai số nhỏ. Tách phần ở xa của $\psi_n$ thành phần mà $x$ và động lượng cùng dấu (đi ra) và phần mà chúng trái dấu (đi vào). Một bó sóng tự do có các động lượng với độ lớn ít nhất $2\pi a'$, xuất phát tại $x > R$ và chuyển động sang phải, luôn cách $[-1, 1]$ ít nhất khoảng $R + c|s|$ tại thời điểm $s > 0$. Các phần đuôi của nó ở đó có cỡ $(R + |s|)^{-2}$, nhờ tích phân từng phần với thừa số pha. Do đó $\int_0^\infty \lVert V e^{-isH_0} \varphi^{out} \rVert \, ds \to 0$ khi $R \to \infty$, và như trong chứng minh của @thm:scat-cook, $\lVert \Omega_+ \varphi^{out} - \varphi^{out} \rVert \to 0$. Điều tương tự đúng cho $\varphi^{in}$ và $s < 0$.
3. Ta có $\lVert \varphi^{in}_n \rVert^2 = \langle \varphi^{in}_n, \psi_n \rangle + o(1) = \langle e^{it_n H} \varphi^{in}_n, \psi \rangle + o(1)$. Theo phần 2, $e^{it_n H} \varphi^{in}_n$ gần với $e^{it_n H_0} \varphi^{in}_n$, một bó sóng cách gốc tọa độ ít nhất $c t_n$, nên nó dần tới $0$ yếu. Do đó $\varphi^{in}_n \to 0$, và $\psi_n$ cách $\varphi^{out}_n$ không quá $o(1)$, còn vectơ sau cách $\operatorname{ran} \Omega_+$ không quá $o(1)$. Theo @thm:scat-intertwining, ảnh này đóng và bất biến dưới $e^{-itH}$, nên khoảng cách từ $\psi$ đến nó bằng khoảng cách từ $\psi_n$ đến nó, và khoảng cách này dần tới $0$. Vì vậy $\mathcal{H}_c(H) \subset \operatorname{ran} \Omega_+$: các toán tử sóng đầy đủ, và $H$ không có phổ kỳ dị liên tục.
:::

::: solution exr:scat-compute
Với $10^5$ giá trị của $k$ trong $[1.5, 3.5]$, phép khớp cho $E_r = 7.074$, $8.199$ và $8.959$, $\Gamma = 1.165$, $0.414$ và $0.1264$, và $P = 0.995$, $0.9995$ và $0.99996$, ứng với $\alpha = 10$, $20$ và $40$. Các cực điểm $k_1 = 2.6459 - 0.1067i$, $2.8619 - 0.0360i$ và $2.9930 - 0.0106i$ cho $E_r = \operatorname{Re} k_1^2 = 6.989$, $8.189$ và $8.958$, và $\Gamma = -2 \operatorname{Im} k_1^2 = 1.129$, $0.412$ và $0.126$. Sai số của $E_r$ giảm từ $0.085$ xuống $0.001$ khi cực điểm tiến gần tới trục thực, như @eq:scat-breit-wigner dự đoán.
:::

::: solution exr:scat-lean
```lean
import Mathlib

theorem delta_unitarity (α k : ℝ) (hk : 0 < k) :
    α ^ 2 / (4 * k ^ 2 + α ^ 2) + 4 * k ^ 2 / (4 * k ^ 2 + α ^ 2) = 1 := by
  have h : 4 * k ^ 2 + α ^ 2 ≠ 0 := by positivity
  field_simp
  ring
```

Chiến thuật `positivity` chứng minh từ `hk` rằng mẫu số dương, và `field_simp` dùng `h` để khử mẫu. Phần còn lại là một đồng nhất thức đa thức, và `ring` hoàn tất nó.

Mã này đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
