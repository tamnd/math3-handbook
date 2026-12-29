---
title: "Các đa thức Hermite"
source: content/D9-boolean-functions/09-invariance-principle/03-gsip-hermite.md
source_hash: "2c062a7d"
translator: agent
reviewed_by: ""
---

Trên hình lập phương, các đặc trưng $\chi_S$ tạo thành một cơ sở trực chuẩn, và $T_\rho \chi_S = \rho^{\lvert S \rvert} \chi_S$. Trong không gian Gauss, các đa thức Hermite đóng vai trò đó. Ta định nghĩa chúng bằng một hàm sinh, vì cách này làm cho mọi chứng minh đều ngắn.

::: definition def:gsip-hermite (Các đa thức Hermite) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Các đa thức Hermite $H_0, H_1, H_2, \dots$ là các hệ số trong
$$ e^{t z - t^2/2} = \sum_{j = 0}^\infty H_j(z) \, \frac{t^j}{j!} \qquad (t, z \in \mathbb{R}) . $$ {#eq:gsip-generating}
Các đa thức Hermite chuẩn hóa là $h_j = H_j/\sqrt{j!}$. Với một đa chỉ số $\alpha = (\alpha_1, \dots, \alpha_n)$ gồm các số nguyên $\alpha_i \ge 0$, đặt $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$ và $h_\alpha(z) = h_{\alpha_1}(z_1) \cdots h_{\alpha_n}(z_n)$ trên $\mathbb{R}^n$.
:::

Nhân hai chuỗi $e^{t z} = \sum_a (t z)^a/a!$ và $e^{-t^2/2} = \sum_m (-t^2/2)^m/m!$, rồi gom các số hạng chứa lũy thừa $t^j$, ta được
$$ H_j(z) = \sum_{0 \le m \le j/2} \frac{j!}{m! \, (j - 2m)!} \Big( - \frac{1}{2} \Big)^m z^{j - 2m} . $$ {#eq:gsip-hermite-formula}
Vậy $H_j$ là một đa thức bậc $j$ có hệ số cao nhất bằng $1$, và nó có cùng tính chẵn lẻ với $j$, tức là $H_j(-z) = (-1)^j H_j(z)$. Năm đa thức đầu tiên là
$$ \begin{aligned} h_0 &= 1, \quad h_1 = z, \quad h_2 = \frac{z^2 - 1}{\sqrt{2}}, \\ h_3 &= \frac{z^3 - 3z}{\sqrt{6}}, \quad h_4 = \frac{z^4 - 6z^2 + 3}{2\sqrt{6}} . \end{aligned} $$
@fig:gsip-hermite vẽ các đa thức từ $h_0$ đến $h_4$. Ở xa gốc, nơi mật độ Gauss nhỏ, $h_j$ tăng như $\lvert z \rvert^j/\sqrt{j!}$.

::: figure fig:gsip-hermite {fig=d9-gsip-hermite width=0.75}
Các đa thức Hermite chuẩn hóa $h_0, \dots, h_4$ trên $[-3, 3]$, bị cắt ở các độ cao $\pm 3$. Đa thức $h_j$ có $j$ nghiệm, và với $j \le 4$, mọi nghiệm đều nằm trong $(-3, 3)$.
:::

Từ @eq:gsip-generating, ta còn được một sự kiện nữa. Ta có $e^{t z - t^2/2} \, \Phi'(z) = \Phi'(z - t)$, vì $-\frac{(z - t)^2}{2} = -\frac{z^2}{2} + t z - \frac{t^2}{2}$. Vế trái là một chuỗi lũy thừa theo $t$ hội tụ với mọi $t$, nên nó là chuỗi Taylor của $\Phi'(z - t)$ theo $t$. Các hệ số của chuỗi này cho công thức Rodrigues,
$$ H_j(z) \, \Phi'(z) = (-1)^j \frac{d^j}{dz^j} \Phi'(z) , \qquad \text{nên} \qquad \frac{d}{dz} \big( H_{j-1} \Phi' \big) = - H_j \Phi' \quad (j \ge 1) . $$ {#eq:gsip-rodrigues}

## Một cơ sở trực chuẩn

Trong các chứng minh, ta cần một cận cho chuỗi @eq:gsip-generating. Mỗi số hạng của @eq:gsip-hermite-formula không vượt quá chính số hạng đó khi thay $z$ và $-\frac{1}{2}$ bởi $\lvert z \rvert$ và $+\frac{1}{2}$. Vậy $\lvert H_j(z) \rvert/j!$ không vượt quá hệ số của $t^j$ trong $e^{\lvert z \rvert t + t^2/2}$, và
$$ \sum_{j = 0}^\infty \lvert H_j(z) \rvert \, \frac{\lvert t \rvert^j}{j!} \le e^{\lvert t \rvert \lvert z \rvert + t^2/2} . $$ {#eq:gsip-dominate}
Với một biến chuẩn tắc $Z$ và $c \ge 0$, ta có $\mathbb{E}[e^{c \lvert Z \rvert}] \le \mathbb{E}[e^{c Z}] + \mathbb{E}[e^{-c Z}] = 2 e^{c^2/2}$ theo @prop:mgf-normal. Vậy cận trong @eq:gsip-dominate có trung bình hữu hạn.

::: theorem thm:gsip-hermite-basis (Cơ sở Hermite) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Các hàm $h_\alpha$, trong đó $\alpha$ chạy trên các đa chỉ số thuộc $\{0, 1, 2, \dots\}^n$, tạo thành một cơ sở trực chuẩn của $L^2(\gamma_n)$. Nghĩa là $\langle h_\alpha, h_\beta \rangle$ bằng $1$ khi $\alpha = \beta$ và bằng $0$ trong các trường hợp khác. Với mọi $f, g \in L^2(\gamma_n)$, đặt $\hat{f}(\alpha) = \langle f, h_\alpha \rangle$, ta có
$$ f = \sum_\alpha \hat{f}(\alpha) \, h_\alpha \quad \text{trong } L^2(\gamma_n) , \qquad \langle f, g \rangle = \sum_\alpha \hat{f}(\alpha) \, \hat{g}(\alpha) . $$ {#eq:gsip-expansion}
:::

Chuỗi trong @eq:gsip-expansion là **khai triển Hermite** của $f$, và các số $\hat{f}(\alpha)$ là các hệ số Hermite của nó. Tổng theo $\alpha$ là giới hạn, khi $N \to \infty$, của các tổng hữu hạn $f^{\le N} = \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha) h_\alpha$.

::: proof
*Tính trực chuẩn.* Cho $n = 1$ và cho $Z$ là một biến chuẩn tắc. Với $s$ và $t$ thực, @prop:mgf-normal cho
$$ \mathbb{E}\big[ e^{s Z - s^2/2} \, e^{t Z - t^2/2} \big] = e^{-(s^2 + t^2)/2} \, e^{(s + t)^2/2} = e^{s t} = \sum_{j = 0}^\infty \frac{s^j t^j}{j!} . $$
Khai triển hai thừa số ở vế trái theo @eq:gsip-generating. Theo @eq:gsip-dominate, chuỗi kép bị trội bởi $e^{(\lvert s \rvert + \lvert t \rvert) \lvert Z \rvert + (s^2 + t^2)/2}$, một hàm có trung bình hữu hạn. Vậy ta có thể lấy trung bình từng số hạng, và vế trái bằng $\sum_{i, j} \mathbb{E}[H_i(Z) H_j(Z)] \, s^i t^j/(i! \, j!)$. Cả hai vế là các chuỗi lũy thừa theo $s$ và $t$ hội tụ khắp nơi. So sánh các hệ số của $t^j$ với $s$ cố định, rồi các hệ số của $s^i$, ta được $\mathbb{E}[H_i(Z) H_j(Z)] = j!$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Chia cho $\sqrt{i! \, j!}$, ta được $\mathbb{E}[h_i(Z) h_j(Z)] = 1$ hoặc $0$. Với $n \ge 1$, các tọa độ của $G$ độc lập, nên trung bình của $h_\alpha(G) h_\beta(G)$ là tích theo $i$ của các số $\mathbb{E}[h_{\alpha_i}(G_i) h_{\beta_i}(G_i)]$. Tích này bằng $1$ nếu $\alpha = \beta$ và bằng $0$ trong các trường hợp khác.

*Tính đầy đủ.* Cho $f \in L^2(\gamma_n)$ thỏa mãn $\langle f, h_\alpha \rangle = 0$ với mọi $\alpha$. Ta chỉ ra rằng $f = 0$ hầu khắp nơi. Vì $H_j$ có bậc $j$ và hệ số cao nhất bằng $1$, phép quy nạp theo $j$ chỉ ra rằng $z^j$ là một tổ hợp tuyến tính của $H_0, \dots, H_j$. Vậy mỗi đơn thức $z^\beta = z_1^{\beta_1} \cdots z_n^{\beta_n}$ là một tổ hợp của các hàm $h_\alpha$, và $f$ trực giao với mọi đa thức. Cố định $t \in \mathbb{R}^n$. Các tổng riêng của $e^{i \langle t, z \rangle} = \sum_m (i \langle t, z \rangle)^m/m!$ bị chặn bởi $e^{\lvert t \rvert \lvert z \rvert}$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \mathbb{E}\big[ \lvert f(G) \rvert \, e^{\lvert t \rvert \lvert G \rvert} \big] \le \lVert f \rVert_2 \, \mathbb{E}\big[ e^{2 \lvert t \rvert (\lvert G_1 \rvert + \dots + \lvert G_n \rvert)} \big]^{1/2} < \infty . $$
Vậy định lý hội tụ bị trội cho $\mathbb{E}[f(G) e^{i \langle t, G \rangle}] = \sum_m \frac{i^m}{m!} \mathbb{E}[f(G) \langle t, G \rangle^m] = 0$, vì $\langle t, z \rangle^m$ là một đa thức. Viết $f = f^+ - f^-$, và đặt $\mu_\pm(A) = \mathbb{E}[f^\pm(G) \mathbf{1}_A(G)]$. Đây là các độ đo hữu hạn có cùng khối lượng $c$ (lấy $t = 0$) và cùng hàm đặc trưng. Nếu $c = 0$, thì $f^+ = f^- = 0$ hầu khắp nơi. Nếu $c > 0$, thì $\mu_+/c$ và $\mu_-/c$ là các phân phối có cùng hàm đặc trưng, nên chúng bằng nhau theo @prop:chf-vector-uniqueness. Đặt $A = \{f > 0\}$. Khi đó $\mu_+(A) = \mu_-(A) = 0$, vì $f^- = 0$ trên $A$. Vậy $f^+ = 0$ hầu khắp nơi, và tương tự, $f^- = 0$.

*Khai triển.* Cho $f \in L^2(\gamma_n)$. Theo tính trực chuẩn, $f - f^{\le N}$ trực giao với mỗi $h_\alpha$ có $\lvert \alpha \rvert \le N$, nên $\lVert f \rVert_2^2 = \lVert f - f^{\le N} \rVert_2^2 + \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha)^2$. Do đó $\sum_\alpha \hat{f}(\alpha)^2 \le \lVert f \rVert_2^2$. Với $M > N$, ta có $\lVert f^{\le M} - f^{\le N} \rVert_2^2 = \sum_{N < \lvert \alpha \rvert \le M} \hat{f}(\alpha)^2$, và số này dần tới $0$. Vậy các hàm $f^{\le N}$ tạo thành một dãy Cauchy. Theo @thm:lsp-riesz-fischer, dãy này hội tụ tới một hàm $g \in L^2(\gamma_n)$ nào đó. Với mỗi $\alpha$, ta có $\langle f - g, h_\alpha \rangle = \lim_N \langle f - f^{\le N}, h_\alpha \rangle = 0$. Theo tính đầy đủ, $f = g$. Công thức của $\langle f, g \rangle$ là giới hạn của $\langle f^{\le N}, g^{\le N} \rangle = \sum_{\lvert \alpha \rvert \le N} \hat{f}(\alpha) \hat{g}(\alpha)$.
:::

Nói riêng, $\hat{f}(0) = \mathbb{E}[f(G)]$, $\lVert f \rVert_2^2 = \sum_\alpha \hat{f}(\alpha)^2$ và $\operatorname{Var}(f(G)) = \sum_{\alpha \ne 0} \hat{f}(\alpha)^2$. Trọng lượng của $f$ ở mức $j$ là $\sum_{\lvert \alpha \rvert = j} \hat{f}(\alpha)^2$, như trên hình lập phương.

## Toán tử nhiễu trên cơ sở

::: proposition prop:gsip-eigen (Các đa thức Hermite là các hàm riêng) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Cho $-1 \le \rho \le 1$, với quy ước $0^0 = 1$.

1. Với mỗi đa chỉ số $\alpha$, $U_\rho h_\alpha = \rho^{\lvert \alpha \rvert} h_\alpha$ tại mọi điểm.
2. Với $f \in L^2(\gamma_n)$, $U_\rho f = \sum_\alpha \rho^{\lvert \alpha \rvert} \hat{f}(\alpha) \, h_\alpha$ trong $L^2(\gamma_n)$.
3. Với $f \in L^2(\gamma_n)$ và một cặp $(G, G')$ tương quan với hệ số $\rho$, độ ổn định với nhiễu $\operatorname{Stab}_\rho[f] = \mathbb{E}[f(G) f(G')]$ bằng $\sum_\alpha \rho^{\lvert \alpha \rvert} \hat{f}(\alpha)^2$.
:::

::: proof
Phần 1. Cho $n = 1$, $s = \sqrt{1 - \rho^2}$, và cho $W$ là một biến chuẩn tắc. Với $t$ thực, @prop:mgf-normal cho
$$ \mathbb{E}\big[ e^{t (\rho z + s W) - t^2/2} \big] = e^{t \rho z + s^2 t^2/2 - t^2/2} = e^{(\rho t) z - (\rho t)^2/2} = \sum_{j = 0}^\infty \rho^j H_j(z) \, \frac{t^j}{j!} . $$
Ở vế trái, khai triển theo @eq:gsip-generating. Theo @eq:gsip-dominate, với $\rho z + s W$ thay cho $z$, chuỗi bị trội bởi một hàm có trung bình hữu hạn. Vậy vế trái bằng $\sum_j U_\rho H_j(z) \, t^j/j!$. So sánh các hệ số, ta được $U_\rho H_j = \rho^j H_j$ tại mọi $z$. Với $n \ge 1$, $h_\alpha(\rho z + s W)$ là một tích của các thừa số độc lập $h_{\alpha_i}(\rho z_i + s W_i)$, nên trung bình của nó là $\prod_i \rho^{\alpha_i} h_{\alpha_i}(z_i) = \rho^{\lvert \alpha \rvert} h_\alpha(z)$.

Phần 2. Toán tử $U_\rho$ tuyến tính, và theo phần 1 của @prop:gsip-noise, nó bị chặn trên $L^2(\gamma_n)$ với chuẩn không vượt quá $1$. Áp dụng toán tử này cho các tổng riêng $f^{\le N}$ của @thm:gsip-hermite-basis và dùng phần 1. Các ảnh dần tới $U_\rho f$, vì $\lVert U_\rho f - U_\rho f^{\le N} \rVert_2 \le \lVert f - f^{\le N} \rVert_2$.

Phần 3. Theo phần 2 của @prop:gsip-noise, $\mathbb{E}[f(G) f(G')] = \langle f, U_\rho f \rangle$. Theo phần 2 và @eq:gsip-expansion, số này bằng $\sum_\alpha \hat{f}(\alpha) \rho^{\lvert \alpha \rvert} \hat{f}(\alpha)$.
:::

Vậy khai triển Hermite biến $U_\rho$ thành phép nhân phần ở mức $j$ với $\rho^j$, như @prop:nstb-noise-operator làm trên hình lập phương. Với $f = \operatorname{sgn}$ trên đường thẳng, @exr:gsip-majority-weights tìm các trọng lượng ở các mức lẻ $j$. Chúng là các giới hạn $c_j$ của các trọng lượng của hàm đa số trong @thm:nstb-majority.

## Các đa thức đa tuyến tính

Cho $F(x) = \sum_{S \subseteq [n]} c_S \, x^S$ là một đa thức đa tuyến tính có hệ số thực, trong đó $x^S = \prod_{i \in S} x_i$. Theo @thm:wcub-expansion, một hàm $f$ trên hình lập phương là một đa thức như vậy, với $c_S = \hat{f}(S)$. Ta thay các biến Gauss vào $F$. Vì $h_1(z) = z$, mỗi $G^S$ là hàm cơ sở $h_\alpha$ với $\alpha_i = 1$ khi $i \in S$ và $\alpha_i = 0$ trong các trường hợp khác. Vậy khai triển Hermite của $F(G)$ chỉ có các đa chỉ số với các thành phần $0$ và $1$, và các hệ số của nó là các số $c_S$. Do đó, theo @prop:gsip-eigen và @prop:nstb-noise-operator,
$$ U_\rho \big( F(G) \big) = (T_\rho F)(G) , \qquad \operatorname{Stab}_\rho[F(G)] = \sum_S \rho^{\lvert S \rvert} c_S^2 = \operatorname{Stab}_\rho[F(x)] . $$ {#eq:gsip-multilinear}
Ở đây $T_\rho F = \sum_S \rho^{\lvert S \rvert} c_S x^S$ lại là một đa thức. Một đa thức không đa tuyến tính có dáng điệu khác. Trên hình lập phương, $x_1^2 = 1$, nhưng trong không gian Gauss, $z_1^2 = h_0 + \sqrt{2} \, h_2(z_1)$ có trọng lượng $2$ ở mức $2$. Vậy khi so sánh hình lập phương với không gian Gauss, ta luôn dùng dạng đa tuyến tính của $f$.

::: check chk:gsip-hermite

1. Khai triển $z_1 z_2$ và $z_1^2 z_2$ theo cơ sở $h_\alpha$.
2. Dùng @prop:gsip-eigen để tìm $U_\rho (z^2)$, và so sánh với @chk:gsip-space.
3. Cho $F = x_1 x_2 + x_3$. Các số $\operatorname{Stab}_\rho[F(x)]$ và $\operatorname{Stab}_\rho[F(G)]$ bằng bao nhiêu?
:::
