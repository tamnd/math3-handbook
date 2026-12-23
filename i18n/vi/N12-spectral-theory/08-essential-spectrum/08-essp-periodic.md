---
title: "Các toán tử tuần hoàn"
source: content/N12-spectral-theory/08-essential-spectrum/08-essp-periodic.md
source_hash: "ea6a0e94"
translator: agent
reviewed_by: ""
---

Một thế tuần hoàn không giảm dần, và phổ của nó không phải là $[0, \infty)$. Cho $v$ là một dãy thực có chu kỳ $p \ge 1$, và cho
$$ (H u)(n) = u(n + 1) + u(n - 1) + v(n) u(n) \qquad (u \in \ell^2(\mathbb{Z})) . $$ {#eq:essp-jacobi}
$H$ bị chặn và tự liên hợp. Trên $L^2_p = L^2([0, 2\pi], \frac{d\theta}{2\pi}; \mathbb{C}^p)$ cho
$$ (U u)(\theta)_j = \sum_{m \in \mathbb{Z}} u(j + mp) e^{-im\theta} \qquad (j = 0, \ldots, p - 1) , $$
và cho $H(\theta)$ là ma trận Hermite $p \times p$ có $v(0), \ldots, v(p - 1)$ trên đường chéo, các phần tử $1$ ở cạnh đường chéo, với $e^{-i\theta}$ được cộng vào góc $(0, p - 1)$ và $e^{i\theta}$ được cộng vào góc $(p - 1, 0)$. Với $p = 2$, các phần tử ngoài đường chéo là $1 + e^{-i\theta}$ và $1 + e^{i\theta}$, và với $p = 1$, $H(\theta) = v(0) + 2 \cos \theta$. Cho $E_1(\theta) \le \cdots \le E_p(\theta)$ là các trị riêng của $H(\theta)$.

::: theorem thm:essp-floquet-bloch (Phân tích Floquet-Bloch)
1. $U$ là unita từ $\ell^2(\mathbb{Z})$ lên $L^2_p$, và $U H U^{-1}$ là phép nhân với $H(\theta)$.
2. Mỗi $E_k$ liên tục, và $\sigma(H) = \sigma_{ess}(H) = \bigcup_{k=1}^p B_k$ với các đoạn $B_k = E_k([0, 2\pi])$.
:::

Ánh xạ $U$ là **phân tích Floquet-Bloch**, và các đoạn $B_k$ là các **dải phổ** của $H$. Hai dải có thể chạm nhau nhưng không chồng lên nhau, nên phổ là hợp của nhiều nhất $p$ đoạn; các khoảng mở nằm giữa chúng là các khe.

::: proof
*Phần 1.* $\ell^2(\mathbb{Z})$ là tổng trực giao của các không gian gồm các dãy có giá trên các lớp $j + p\mathbb{Z}$. Trên mỗi lớp, $m \mapsto u(j + mp)$ được biến thành chuỗi Fourier $\sum_m u(j + mp) e^{-im\theta}$ của nó, và ánh xạ này là unita từ $\ell^2(\mathbb{Z})$ lên $L^2([0, 2\pi], \frac{d\theta}{2\pi})$ theo @thm:ltwo-riesz-fischer. Vậy $U$ là unita. Với $u$ có giá hữu hạn và $0 \le j < p - 1$, số hạng $u(j + 1 + mp)$ của $(Hu)(j + mp)$ cho $(U u)_{j+1}$. Với $j = p - 1$, nó là $u(0 + (m + 1)p)$, và $\sum_m u((m + 1)p) e^{-im\theta} = e^{i\theta} (U u)_0$. Tương tự, $u(j - 1 + mp)$ cho $(U u)_{j-1}$ với $j > 0$ và $e^{-i\theta} (U u)_{p-1}$ với $j = 0$. Vậy $U H u = H(\theta) U u$ trên một tập trù mật, và do đó ở mọi nơi, vì cả hai vế đều bị chặn.

*Phần 2.* Theo @cor:man-weyl, $|E_k(\theta) - E_k(\theta')| \le \lVert H(\theta) - H(\theta') \rVert \le 2 |e^{i\theta} - e^{i\theta'}|$, nên $E_k$ liên tục và $B_k$ là một đoạn. Cho $\lambda \notin \bigcup_k B_k$. Khoảng cách $d(\theta)$ từ $\lambda$ tới các trị riêng của $H(\theta)$ liên tục và dương trên $[0, 2\pi]$, nên nó có giá trị nhỏ nhất $\delta > 0$. Khi đó $\lVert (H(\theta) - \lambda)^{-1} \rVert = 1/d(\theta) \le 1/\delta$, và phép nhân với $(H(\theta) - \lambda)^{-1}$ là một nghịch đảo bị chặn của $U (H - \lambda) U^{-1}$. Vậy $\lambda \in \rho(H)$.

Bây giờ cho $\lambda = E_k(\theta_0)$ với một vectơ riêng đơn vị $w$ của $H(\theta_0)$. Cho $I_n$ là tập các $\theta \in [0, 2\pi]$ với $|\theta - \theta_0 - 2\pi m| < \frac1n$ với một số nguyên $m$ nào đó, một cung có độ dài $\frac2n$ của đường tròn, và cho $f_n = \sqrt{\pi n} \, \chi_{I_n} w$, nên $\lVert f_n \rVert = 1$. Vì $H(\theta)$ liên tục và có chu kỳ $2\pi$, supremum dưới đây dần tới $0$. Với $g \in L^2_p$, $|\langle g, f_n \rangle| \le \lVert \chi_{I_n} g \rVert \to 0$, nên $f_n \rightharpoonup 0$, và
$$ \lVert (H(\theta) - \lambda) f_n \rVert = \lVert \chi_{I_n} \sqrt{\pi n} \, (H(\theta) - H(\theta_0)) w \rVert \le \sup_{\theta \in I_n} \lVert H(\theta) - H(\theta_0) \rVert \to 0 . $$
Vậy $U^{-1} f_n$ là một dãy Weyl kỳ dị cho $H$ và $\lambda$, và $\lambda \in \sigma_{ess}(H)$ theo @thm:essp-weyl-criterion.
:::

Ta cũng có thể tìm các dải từ các nghiệm của $H u = E u$ trên $\mathbb{Z}$, không có điều kiện nào tại vô cực. Một $u$ như thế thỏa mãn $(u(n + 1), u(n)) = M_n (u(n), u(n - 1))$ với ma trận chuyển $M_n = \begin{pmatrix} E - v(n) & -1 \\ 1 & 0 \end{pmatrix}$, có định thức $1$. Biệt thức là $\Delta(E) = \operatorname{tr} (M_{p-1} \cdots M_0)$, một đa thức thực bậc $p$. Trong mục này $\Delta(E)$ luôn là biệt thức, không phải là toán tử Laplace. Ma trận đơn đạo $M_{p-1} \cdots M_0$ có định thức $1$, nên các trị riêng của nó là $\rho$ và $1/\rho$ với $\rho + 1/\rho = \Delta(E)$. Một vectơ riêng $w$ của $H(\theta)$ cho nghiệm $u(j + mp) = e^{im\theta} w_j$, với $u(n + p) = e^{i\theta} u(n)$, theo tính toán ở phần 1, và ngược lại. Vậy $E \in \sigma(H(\theta))$ khi và chỉ khi $e^{i\theta}$ là một trị riêng của ma trận đơn đạo, tức là $\Delta(E) = 2 \cos \theta$, và
$$ \sigma(H) = \{ E \in \mathbb{R} : |\Delta(E)| \le 2 \} . $$ {#eq:essp-discriminant}

::: example ex:essp-period-two (Chu kỳ hai)
Cho $p = 2$ và $v = (a, -a)$ với $a \in \mathbb{R}$. Các trị riêng của $H(\theta)$ là $\pm (a^2 + |1 + e^{i\theta}|^2)^{1/2} = \pm (a^2 + 2 + 2\cos\theta)^{1/2}$. Khi $\theta$ chạy qua $[0, 2\pi]$, $2 + 2\cos\theta$ nhận mọi giá trị trong $[0, 4]$, nên
$$ \sigma(H) = \big[ -\sqrt{a^2 + 4}, -|a| \big] \cup \big[ |a|, \sqrt{a^2 + 4} \big] , $$
với khe $(-|a|, |a|)$ (@fig:essp-bands). Biệt thức cho cùng kết quả: $M_1 M_0$ có vết $\Delta(E) = (E + a)(E - a) - 2 = E^2 - a^2 - 2$, và $|\Delta(E)| \le 2$ có nghĩa là $a^2 \le E^2 \le a^2 + 4$. Với $a = 0$, hai dải gặp nhau tại $0$ và cho dải tự do $[-2, 2]$ (@exr:essp-free-band).
:::

::: figure fig:essp-bands {fig=n12-essp-bands width=0.95}
(a) Các trị riêng $\pm (a^2 + 2 + 2\cos\theta)^{1/2}$ của $H(\theta)$ với $a = 1$, theo $\theta \in [0, 2\pi]$, và hai dải mà chúng quét ra trên trục đứng. (b) Các dải của @ex:essp-period-two theo $a \in [0, 3]$, được tô màu. Khe $(-|a|, |a|)$ mở ra tuyến tính theo $a$.
:::

Với $-\frac{d^2}{dx^2} + V$ trên $L^2(\mathbb{R})$, trong đó $V$ có chu kỳ $1$ và khả tích trên $[0, 1]$, điều tương tự đúng với ma trận đơn đạo của phương trình vi phân qua một chu kỳ, như trong lý thuyết của Floquet [@floquet1883]. Cho $u_1$ và $u_2$ là các nghiệm của $-u'' + V u = E u$ với $u_1(0) = u_2'(0) = 1$ và $u_1'(0) = u_2(0) = 0$, và cho $\Delta(E) = u_1(1) + u_2'(1)$. Khi đó $\sigma = \{ E : |\Delta(E)| \le 2 \}$, một hợp của vô hạn dải có thể được tách nhau bởi các khe, và phổ là hoàn toàn liên tục tuyệt đối [@reedsimon1978, Section XIII.16]. Ta phát biểu điều này mà không chứng minh.

**Mô hình Kronig-Penney** là trường hợp của các tương tác điểm $\alpha \sum_{n \in \mathbb{Z}} \delta(x - n)$. Toán tử $H_\alpha$ của nó ứng với dạng $\lVert u' \rVert^2 + \alpha \sum_{n \in \mathbb{Z}} |u(n)|^2$ trên $H^1(\mathbb{R})$. Vì $|u(n)|^2 \le \varepsilon \int_n^{n+1} |u'|^2 + (1 + \frac1\varepsilon) \int_n^{n+1} |u|^2$ với mọi $\varepsilon > 0$, dạng này đóng và bị chặn dưới với mọi $\alpha$ thực, và @thm:qfrm-representation áp dụng được. Như trong @prop:krel-delta, $u$ liên tục và $u'(n+) - u'(n-) = \alpha u(n)$ tại mọi số nguyên $n$. Với $E = k^2 > 0$, $u_1 = \cos kx$ và $u_2 = \frac{\sin kx}{k}$ trên $(0, 1)$, và bước nhảy tại $1$ cộng thêm $\alpha u_2(1)$ vào $u_2'(1)$. Vậy $\Delta(E) = 2 \cos k + \frac{\alpha}{k} \sin k$, và điều kiện dải $\Delta(E) = 2 \cos\theta$ trở thành
$$ \cos\theta = \cos k + \frac{\alpha}{2k} \sin k . $$ {#eq:essp-kronig-penney}
Các dải là các tập $k$ mà vế phải nằm trong $[-1, 1]$ (@fig:essp-kronig-penney). Ở gần $k = m\pi$, vế phải gần $\pm 1$, nên với $\alpha > 0$ có một khe ở ngay trên mỗi $k = m\pi$, và nó hẹp dần khi $k$ tăng, vì $\frac{\alpha}{2k} \to 0$.

::: figure fig:essp-kronig-penney {fig=n12-essp-kronig-penney width=0.95}
Hàm $\cos k + \frac{\alpha}{2k} \sin k$ với $\alpha = 5$ và $0 < k \le 4\pi$, với dải $[-1, 1]$ được tô màu. Các dải phổ là các đoạn $k$ trên trục mà ở đó đồ thị nằm trong dải tô màu; mỗi đoạn kết thúc ở bên phải tại $k = m\pi$. Các khe ở trên $\pi$, $2\pi$ và $3\pi$ hẹp dần khi $k$ tăng.
:::

Toán tử hầu Mathieu, với $v(n) = 2\lambda \cos(2\pi \omega n + \phi)$ và $\omega$ vô tỉ, không tuần hoàn, và phổ của nó có thể là một tập Cantor. Quyển N47 trình bày toán tử này.

::: check chk:essp-periodic
1. Với $p = 1$ và $v(0) = c$, tìm $\sigma(H)$ từ $H(\theta)$ và từ $\Delta$.
2. Trong @ex:essp-period-two, tìm các $\theta$ mà tại đó đạt được các mép dải $\pm |a|$ và $\pm \sqrt{a^2 + 4}$.
:::
