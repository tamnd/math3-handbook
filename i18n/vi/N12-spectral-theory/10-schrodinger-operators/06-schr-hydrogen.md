---
title: "Nguyên tử hiđrô"
source: content/N12-spectral-theory/10-schrodinger-operators/06-schr-hydrogen.md
source_hash: "6b6b202b"
translator: agent
reviewed_by: ""
---

Một electron có khối lượng $m$ và điện tích $-e$ trong trường của một proton cố định có toán tử năng lượng $-\frac{\hbar^2}{2m} \Delta - \frac{e^2}{|x|}$. Ta chọn các đơn vị sao cho $\frac{\hbar^2}{2m} = 1$ và $e^2 = 1$, và nghiên cứu
$$ H = -\Delta - \frac{1}{|x|} \qquad \text{trên } H^2(\mathbb{R}^3) . $$ {#eq:schr-hydrogen}
Theo @ex:krel-hydrogen và @thm:krel-kato, $H$ tự liên hợp và $C_c^\infty(\mathbb{R}^3)$ là một lõi. Một vectơ riêng của một toán tử Schrödinger ứng với một trị riêng ở dưới phổ cốt yếu của nó là một **trạng thái liên kết**. Nếu đáy của phổ là một trị riêng thì các vectơ riêng của nó là **trạng thái cơ bản** và trị riêng ấy là năng lượng trạng thái cơ bản.

Cho $\chi \in C^\infty(\mathbb{R})$ bằng $0$ trên $(-\infty, 1]$ và bằng $1$ trên $[2, \infty)$, và cho $\chi_\varepsilon(x) = \chi(|x|/\varepsilon)$ trên $\mathbb{R}^3$. Khi đó $|\nabla \chi_\varepsilon| \le C/\varepsilon$ và $|\Delta \chi_\varepsilon| \le C/\varepsilon^2$, cả hai có giá trong lớp vỏ $\varepsilon \le |x| \le 2\varepsilon$ có thể tích $28\pi\varepsilon^3/3$.

::: proposition prop:schr-ground-state (Trạng thái cơ bản của hiđrô)
Hàm $\psi_0(x) = e^{-|x|/2}$ thuộc $H^2(\mathbb{R}^3)$ và $H \psi_0 = -\frac14 \psi_0$. Với mọi $f \in H^2(\mathbb{R}^3)$, $\langle f, H f \rangle \ge -\frac14 \lVert f \rVert^2$. Vậy $-\frac14$ là đáy của phổ của $H$.
:::

::: proof
*Vectơ riêng.* Ta chứng minh một điều mạnh hơn, để dùng cho @thm:schr-hydrogen. Cho $f \in C^2(\mathbb{R}^3 \setminus \{0\})$, với $f$ và $\nabla f$ bị chặn trên $0 < |x| < 1$, và sao cho $f$ và $g = -\Delta f - f/|x|$, tính trên $\mathbb{R}^3 \setminus \{0\}$, thuộc $L^2(\mathbb{R}^3)$. Ta chứng minh $f \in H^2(\mathbb{R}^3)$ và $H f = g$. Cho $\varphi \in C_c^\infty(\mathbb{R}^3)$. Hàm $\chi_\varepsilon f$ thuộc lớp $C^2$ trên $\mathbb{R}^3$, nên hai lần tích phân từng phần cho
$$ \int \chi_\varepsilon f \, \Delta \bar\varphi \, dx = \int \big( \chi_\varepsilon \Delta f + 2 \nabla \chi_\varepsilon \cdot \nabla f + f \Delta \chi_\varepsilon \big) \bar\varphi \, dx . $$
Hai số hạng cuối là $O(\varepsilon^{-1} \varepsilon^3)$ và $O(\varepsilon^{-2} \varepsilon^3)$. Vì $\Delta f = -g - f/|x|$ và $1/|x|$ khả tích ở gần $0$, định lý hội tụ bị trội (@thm:mct-dominated) cho, khi $\varepsilon \to 0$, $\langle H \varphi, f \rangle = \langle \varphi, g \rangle$. Vì $C_c^\infty(\mathbb{R}^3)$ là một lõi nên hạn chế của $H$ trên không gian này có toán tử liên hợp là $H^* = H$, do đó $f \in H^2(\mathbb{R}^3)$ và $H f = g$. Với $\psi_0$, @chk:schr-radial cho $g = -\frac14 \psi_0$, và $|\nabla \psi_0| = \frac12 \psi_0$.

*Cận dưới.* Cả hai vế của bất đẳng thức liên tục theo chuẩn đồ thị của $H$, nên chỉ cần lấy $f \in C_c^\infty(\mathbb{R}^3)$. Viết $f = \psi_0 g$ với $g = e^{|x|/2} f$, một hàm Lipschitz có giá compact. Từ $\nabla \psi_0 = -\frac12 \psi_0 \, x/|x|$,
$$ |\nabla f|^2 = e^{-r} \Big( |\nabla g|^2 - \frac{x}{2r} \cdot \nabla |g|^2 + \frac{|g|^2}{4} \Big) . $$
Cho $F = e^{-r} x/r$, với $\operatorname{div} F = e^{-r} (2/r - 1)$ khi $x \ne 0$. Tích phân từng phần $\chi_\varepsilon F \cdot \nabla |g|^2$, với một sai số $O(\varepsilon^2)$ từ $\nabla \chi_\varepsilon$, cho $-\frac12 \int F \cdot \nabla |g|^2 \, dx = \frac12 \int e^{-r} (2/r - 1) |g|^2 \, dx$. Vậy
$$ \langle f, H f \rangle = \int |\nabla f|^2 \, dx - \int \frac{|f|^2}{r} \, dx = \int e^{-r} |\nabla g|^2 \, dx - \frac14 \lVert f \rVert^2 \ge -\frac14 \lVert f \rVert^2 . $$
:::

Cho $Y_{\ell m}$ là các cơ sở trực chuẩn của các $\mathcal{H}_\ell$, như trong @prop:schr-radial-reduction.

::: theorem thm:schr-hydrogen (Phổ của hiđrô)
Toán tử $H = -\Delta - 1/|x|$ trên $H^2(\mathbb{R}^3)$ có phổ cốt yếu $[0, \infty)$, và
$$ \sigma(H) = \Big\{ -\frac{1}{4n^2} : n = 1, 2, 3, \ldots \Big\} \cup [0, \infty) . $$ {#eq:schr-hydrogen-spectrum}
Mỗi $-1/(4n^2)$ là một trị riêng có bội $n^2$, với các vectơ riêng $\psi_{n\ell m} = r^{-1} u_{n\ell}(r) Y_{\ell m}(\omega)$ với $0 \le \ell \le n - 1$ và $-\ell \le m \le \ell$. Ở đây $u_{n\ell}(r) = r^{\ell + 1} e^{-r/(2n)} v_{n\ell}(r)$, và $v_{n\ell} = \sum_k c_k r^k$ là đa thức bậc $n - \ell - 1$ với $c_0 = 1$ và
$$ c_{k+1} = \frac{2\kappa (k + \ell + 1) - 1}{(k + 1)(k + 2\ell + 2)} \, c_k , \qquad \kappa = \frac{1}{2n} . $$ {#eq:schr-series}
:::

Tập @eq:schr-hydrogen-spectrum là **phổ của nguyên tử hiđrô**.

::: proof
*Kế hoạch.* Các hệ số xuyên tâm @eq:schr-radial-coefficient của một vectơ riêng là nghiệm của $\tau_\ell u = \lambda u$ và triệt tiêu tại $0$. Ta giải phương trình này bằng một chuỗi lũy thừa, và chuỗi phải dừng nếu nghiệm thuộc $L^2$; nó dừng khi và chỉ khi $\lambda = -1/(4n^2)$.

*Bước 0.* Theo @ex:essp-hydrogen, là một áp dụng của @thm:essp-schrodinger, $\sigma_{ess}(H) = [0, \infty)$, và $\sigma(H) \cap (-\infty, 0)$ gồm các trị riêng có bội hữu hạn.

*Bước 1.* Cho $H\psi = \lambda \psi$ với $\psi \ne 0$ và $\lambda = -\kappa^2 < 0$. Theo @lem:krel-sobolev-infinity, $\psi$ bị chặn và liên tục. Với $Y \in \mathcal{H}_\ell$, cho $u(r) = r \int_{S^2} \overline{Y(\omega)} \psi(r\omega) \, d\sigma(\omega)$. Khi đó $u$ liên tục, $|u(r)| \le C r$, và $u \in L^2(0, \infty)$ theo @prop:schr-radial-reduction. Với $w \in C_c^\infty(0, \infty)$ thực, $\varphi = r^{-1} w(r) Y(\omega)$ thuộc $C_c^\infty(\mathbb{R}^3)$, và $H\varphi = r^{-1} (\tau_\ell w) Y$ theo @eq:schr-radial với $v(r) = -1/r$. Tọa độ cực biến $\langle H\varphi, \psi \rangle = \lambda \langle \varphi, \psi \rangle$ thành
$$ \int_0^\infty (\tau_\ell w) \, u \, dr = \lambda \int_0^\infty w u \, dr . $$
Vậy $u'' = q u$ theo nghĩa phân bố trên $(0, \infty)$, với $q(r) = \ell(\ell + 1)/r^2 - 1/r + \kappa^2$. Hàm $F(r) = \int_1^r (r - s) q(s) u(s) \, ds$ thuộc lớp $C^2$ với $F'' = q u$, nên $(u - F)'' = 0$, và $u - F$ là một đa thức bậc không quá một (dùng phép làm trơn). Vậy $u$ là một nghiệm lớp $C^2$ của $u'' = q u$.

*Bước 2.* Đặt $u = r^{\ell + 1} e^{-\kappa r} v$. Khi đó $u'' = q u$ trở thành
$$ r v'' + 2(\ell + 1 - \kappa r) v' + \big( 1 - 2\kappa(\ell + 1) \big) v = 0 . $$
Một chuỗi lũy thừa $v = \sum c_k r^k$ là nghiệm khi và chỉ khi các hệ số thỏa mãn @eq:schr-series. Vì $c_{k+1}/c_k \to 0$ nên với $c_0 = 1$, chuỗi hội tụ với mọi $r$ và cho một nghiệm $u_0 = r^{\ell + 1} e^{-\kappa r} v_0$ với $u_0(r)/r^{\ell + 1} \to 1$ khi $r \to 0$. Định thức Wronski $W = u_0 u' - u_0' u$ là hằng số. Trên một khoảng $(0, r_1]$ mà ở đó $u_0 > 0$, $(u/u_0)' = W/u_0^2$, nên
$$ u(r) = u_0(r) \Big( \frac{u(r_1)}{u_0(r_1)} - W \int_r^{r_1} \frac{ds}{u_0(s)^2} \Big) . $$
Khi $r \to 0$, tích phân này xấp xỉ $r^{-2\ell - 1}/(2\ell + 1)$, và số hạng chứa $W$ xấp xỉ $-W r^{-\ell}/(2\ell + 1)$. Số hạng này không phải là $O(r)$ trừ khi $W = 0$. Vậy $u = C u_0$ trên $(0, r_1]$, và trên $(0, \infty)$ theo tính duy nhất trong @thm:cmap-picard-lindelof.

*Bước 3.* Giả sử chuỗi không dừng, tức là không có $c_k$ nào bằng $0$. Với $k \ge K$, trong đó $K$ lớn, hệ số nhân trong @eq:schr-series ít nhất là $\frac{3\kappa/2}{k + 1}$, nên các $c_k$ với $k \ge K$ cùng dấu và $|c_k| \ge c' (3\kappa/2)^k / k!$ với $c' > 0$. Khi đó $|v_0(r)| \ge c' e^{3\kappa r/2} - p(r)$ với một đa thức $p$, và $|u_0(r)| \ge e^{\kappa r/2}$ với $r$ lớn. Vậy $u_0 \notin L^2$ và $C = 0$. Chuỗi dừng khi $c_{k+1} = 0 \ne c_k$ với một $k$ nào đó, tức là $2\kappa(k + \ell + 1) = 1$, hay $\lambda = -1/(4n^2)$ với $n = k + \ell + 1 \ge \ell + 1$. Khi đó $v_0 = v_{n\ell}$ và $u_0 = u_{n\ell}$.

*Bước 4.* Nếu $\lambda \ne -1/(4n^2)$ với mọi $n$ thì mọi hệ số của $\psi$ đều bằng không, nên $\psi = 0$. Nếu $\lambda = -1/(4n^2)$ thì hệ số của $\psi$ theo $Y_{\ell m}$ bằng $0$ với $\ell \ge n$ và là một bội $C_{\ell m} u_{n\ell}$ với $\ell < n$. Vậy $\psi \mapsto (C_{\ell m})$ là đơn ánh vào $\mathbb{C}^N$, $N = \sum_{\ell < n} (2\ell + 1) = n^2$. Đảo lại, viết $Y_{\ell m} = p|_{S^2}$ với $p \in h_\ell$. Khi đó $\psi_{n\ell m} = e^{-r/(2n)} v_{n\ell}(r) p(x)$ trơn ở ngoài $0$, bị chặn ở gần $0$ cùng với gradient của nó, và giảm theo hàm mũ cùng với các đạo hàm của nó. Nó là nghiệm của $-\Delta f - f/|x| = \lambda f$ ở ngoài $0$ theo @eq:schr-radial. Theo phép chứng minh @prop:schr-ground-state, $H \psi_{n\ell m} = \lambda \psi_{n\ell m}$. Cả $n^2$ hàm $\psi_{n\ell m}$ đôi một trực giao theo @prop:schr-radial-reduction, nên bội là $n^2$.
:::

Năng lượng $-1/(4n^2)$ không phụ thuộc vào $\ell < n$. Tính bất biến dưới các phép quay giải thích thừa số $2\ell + 1$, nhưng không giải thích điều này; @exr:schr-pauli1926 tìm ra đối xứng lớn hơn ở phía sau nó. Các trị riêng tụ lại tại $0$ với tổng các bội là vô hạn, như @thm:mmax-coulomb-infinite dự đoán. Không có trị riêng nào trong $[0, \infty)$ (@cor:schr-no-positive).

::: example ex:schr-hydrogen-states (Các trạng thái đầu tiên của hiđrô)
Với $n = 1$, giá trị duy nhất của $\ell$ là $0$, và $v_{10} = 1$. Vì $\int_0^\infty r^2 e^{-r} \, dr = 2$ nên hàm xuyên tâm đã chuẩn hóa là $u_{10} = r e^{-r/2}/\sqrt 2$, và với $Y_{00} = (4\pi)^{-1/2}$, trạng thái cơ bản là $\psi_{100} = (8\pi)^{-1/2} e^{-r/2}$. Mật độ xác suất của $r$ là $\frac12 r^2 e^{-r}$, lớn nhất tại $r = 2$, tức là bán kính Bohr trong các đơn vị này. Bán kính trung bình là
$$ \langle r \rangle = \frac12 \int_0^\infty r^3 e^{-r} \, dr = 3 , \qquad \Big\langle \frac1r \Big\rangle = \frac12 \int_0^\infty r e^{-r} \, dr = \frac12 . $$
Với $n = 2$ và $\ell = 1$, @eq:schr-series cho $v_{21} = 1$ và $u_{21} = r^2 e^{-r/4}$, với $\int_0^\infty r^4 e^{-r/2} \, dr = 768$. Với $p = x_3$, vectơ riêng là $x_3 e^{-|x|/4}$. Với $n = 2$ và $\ell = 0$, $c_1 = -\frac14$ và $v_{20} = 1 - r/4$, có một nút tại $r = 4$ (@fig:schr-hydrogen).
:::

::: figure fig:schr-hydrogen {fig=n12-schr-hydrogen width=0.95}
Các hàm xuyên tâm đã chuẩn hóa $u_{n\ell}$ của hiđrô theo $r$. (a) $n = 1, \ell = 0$ và $n = 2, \ell = 0, 1$. (b) $n = 3$, $\ell = 0, 1, 2$. Mỗi $u_{n\ell}$ có $n - \ell - 1$ không điểm trong $(0, \infty)$, và các hàm trải rộng ra theo cỡ $n^2$.
:::

Với một hạt nhân có điện tích $Z > 0$, lấy $e^\theta = Z$ trong @prop:ston-dilation. Vì $U(\theta)$ nhân $-\Delta$ với $Z^{-2}$ và nhân $|x|^{-1}$ với $Z^{-1}$ nên
$$ -\Delta - \frac{Z}{|x|} = Z^2 \, U(\theta) H U(\theta)^{-1} . $$
Các trị riêng của nó là $-Z^2/(4n^2)$, có bội $n^2$, với các vectơ riêng $\psi_{n\ell m}(Zx)$; trạng thái cơ bản là $e^{-Z|x|/2}$.

::: check chk:schr-hydrogen
1. Vì sao $H$ không có vectơ riêng $r^{-1} u(r) Y(\omega)$ nào với $Y \in \mathcal{H}_2$ và trị riêng $-\frac1{16}$?
2. Năng lượng trạng thái cơ bản của $-\Delta - 3/|x|$ là bao nhiêu, và bán kính trung bình của trạng thái cơ bản của nó là bao nhiêu?
:::
