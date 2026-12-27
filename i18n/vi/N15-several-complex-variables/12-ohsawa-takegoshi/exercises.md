---
title: "Bài tập"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/exercises.md
source_hash: "8126f843"
translator: agent
reviewed_by: ""
---

::: exercise exr:otex-disc-two {level=1}
Cho $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, 2)$ là một tập mở giả lồi. Theo @thm:otex-extension, ta được hằng số nào? Dùng một tập $\Omega$ và một hàm $f$ để chỉ ra rằng không có số nhỏ hơn nào dùng được.
:::

::: exercise exr:otex-capacity-disc {level=1}
Chỉ ra rằng $c_D(a) = \frac{R}{R^2 - \lvert a - b \rvert^2}$ với $D = D(b, R)$ và $a \in D$. Tính $\pi / c_D(0)^2$ với $b = \frac12$ và $R = 1$, và so sánh số này với $\lambda(D)$.
:::

::: exercise exr:otex-lelong-three {level=1}
Tìm các số Lelong tại 0 của $\log \lvert z^2 w \rvert$, $\log(\lvert z \rvert^2 + \lvert w \rvert^4)$ và $\lvert z \rvert^2$ trên $\mathbb{C}^2$. Đối với hàm thứ nhất, tìm các tập $E_1$, $E_2$ và $E_3$ của @thm:otex-siu.
:::

::: exercise exr:otex-three-log {level=1}
Tìm $\mathcal{I}(3 \log \lvert z \rvert)_x$ với mỗi $x \in \mathbb{C}$.
:::

::: exercise exr:otex-conformal {level=2}
Cho $\Phi \colon D \to D'$ là một ánh xạ song chỉnh hình giữa hai miền bị chặn trong $\mathbb{C}$. Chỉ ra rằng $c_D(a) = \lvert \Phi'(a) \rvert \, c_{D'}(\Phi(a))$. Suy ra rằng $c_D^2 = \pi K_D$ trên đường chéo nếu $D$ đơn liên.
:::

::: exercise exr:otex-ellipsoid {level=2}
Cho $m \ge 1$ là một số nguyên và $\Omega = \{ \lvert z \rvert^2 + \lvert w \rvert^{2m} < 1 \}$. Tìm bình phương chuẩn nhỏ nhất của một thác triển của $f = 1$ từ mặt cắt $w = 0$, và so sánh số này với cận của @thm:otex-extension. Điều gì xảy ra khi $m \to \infty$?
:::

::: exercise exr:otex-ball-center {level=2}
Cho $\Omega = B_n$, $\varphi = 0$ và $a = 0$. Tìm thương của cận trong @cor:otex-point và số nhỏ nhất có thể.
:::

::: exercise exr:otex-codimension {level=2}
Cho $1 \le k \le n$, cho $D_1, \ldots, D_k \subset \mathbb{C}$ là các miền bị chặn chứa 0, và cho $\Omega \subseteq \mathbb{C}^{n-k} \times D_1 \times \cdots \times D_k$ là một tập mở giả lồi. Phát biểu và chứng minh một định lý thác triển từ tập mà trên đó $k$ tọa độ cuối bằng 0. Hằng số của định lý có phải là hằng số tốt nhất hay không, nếu mọi $D_j$ là các đĩa quanh 0?
:::

::: exercise exr:otex-monomial {level=2}
Cho $a, b > 0$ và $\varphi = \log(\lvert z \rvert^{2a} + \lvert w \rvert^{2b})$ trên $\mathbb{C}^2$. Chỉ ra rằng $\mathcal{I}(\varphi)_0$ được sinh ra bởi các đơn thức $z^i w^j$ thỏa mãn $\frac{i+1}{a} + \frac{j+1}{b} > 1$.
:::

::: exercise exr:otex-max-ideal {level=2}
Cho $\varphi = \max(\varphi_1, \varphi_2)$ với $\varphi_1, \varphi_2 \in \operatorname{PSH}(\Omega)$. Chỉ ra rằng $\mathcal{I}(\varphi_1) + \mathcal{I}(\varphi_2) \subseteq \mathcal{I}(\varphi)$. Đây có phải là một đẳng thức đối với $2 \log \lvert z \rvert$ và $2 \log \lvert w \rvert$ trên $\mathbb{C}^2$ hay không?
:::

::: exercise exr:otex-product-integral {level=2}
Cho $z_1, \ldots, z_N \in \mathbb{C}$ và $a_1, \ldots, a_N > 0$ với $A = \sum a_j < 2$. Chỉ ra rằng
$$ \int_\Delta \prod_{j=1}^N \lvert z - z_j \rvert^{-a_j} \, d\lambda \le \frac{2\pi}{2 - A} . $$
:::

::: exercise exr:otex-line-restriction {level=2}
Cho $L$ là một đường thẳng phức đi qua $x$, và cho $\varphi$ là một hàm đa điều hòa dưới ở gần $x$, không đồng nhất bằng $-\infty$ trên $L$ ở gần $x$. Chỉ ra rằng $\nu(\varphi|_L, x) \ge \nu(\varphi, x)$. Đối với hàm $\log \lvert z^2 - w^3 \rvert$, bất đẳng thức này là ngặt đối với những đường thẳng nào đi qua 0?
:::

::: exercise exr:otex-constants {level=2}
Cho $s \in C^2(0, \infty)$ thỏa mãn $s > 0$, $s' > 0$ và $(s')^2 > s s''$. Đặt $h = -\log s$ và $g = \log(s'/s)$.

1. Chỉ ra rằng @eq:otex-ode đúng khi và chỉ khi $s = e^{-t} + A t + B$ với các hằng số $A$ và $B$. Vậy $s'' + s' = A$.
2. Chỉ ra rằng theo chứng minh của @lem:otex-tail, cận của tích phân trong @eq:otex-tail trở thành $A$ khi $T \to \infty$.
3. Chỉ ra rằng $A \ge 1$, và $A = 1$ chỉ có thể xảy ra khi $B = -1$.
:::

::: exercise exr:otex-annulus-numbers {level=2 compute=true}
Tính $c_A(a)^2$ và $\pi K_A(a, a)$ đối với hình vành khăn có $r = 0.2$ và $\lvert a \rvert = \sqrt{r}$. Sau đó chỉ ra rằng thương của hai số này dần đến 0 với $\lvert a \rvert = \sqrt r$ và $r \to 0$. Vậy không có số $C$ nào thỏa mãn $\pi K_D \le C c_D^2$ với mọi $D$.
:::

::: exercise exr:otex-lean {level=2 lean=true}
Định nghĩa các hàm $s$, $h$ và $g$ của @eq:otex-hg trong Lean trên toàn bộ $\mathbb{R}$. Chứng minh @eq:otex-ode với $t > 0$, trong đó các đạo hàm là các giá trị của `deriv`.
:::

::: exercise exr:otex-prekopa {level=3}
Cho $I \subseteq \mathbb{R}$ là một khoảng mở, $\varphi \colon \mathbb{R}^n \times I \to \mathbb{R}$ là một hàm lồi và $J(t) = \int_{\mathbb{R}^n} e^{-\varphi(x, t)} \, dx$. Chứng minh định lý Prékopa [@prekopa1973, Định lý 6]: hoặc $J = \infty$ trên $I$, hoặc $-\log J$ là một hàm lồi trên $I$. *Gợi ý:* trên tập tất cả các $(z, \tau)$ có $z_1 \cdots z_n \ne 0$ và $\operatorname{Re} \tau \in I$, dùng trọng $\varphi(\log \lvert z_1 \rvert, \ldots, \log \lvert z_n \rvert, \operatorname{Re} \tau) + 2 \sum \log \lvert z_j \rvert$. Thác triển hàm 1 từ một mặt cắt, và lấy trung bình theo các phép quay.
:::

::: exercise exr:otex-openness {level=3}
Cho $\varphi$ là một hàm điều hòa dưới ở gần $0 \in \mathbb{C}$ và không đồng nhất bằng $-\infty$ ở gần 0, và đặt $\nu = \nu(\varphi, 0)$.

1. Tìm một hàm điều hòa dưới $\psi$ ở gần 0 thỏa mãn $\nu(\psi, 0) = 0$ và $\varphi = \nu \log \lvert z \rvert + \psi$ với $z \ne 0$.
2. Chỉ ra rằng $\mathcal{I}(\varphi)_0$ được sinh ra bởi $z^k$ với $k = \lfloor \nu / 2 \rfloor$.
3. Suy ra rằng $\mathcal{I}(\varphi)_0 = \mathcal{I}((1 + \varepsilon) \varphi)_0$ với một $\varepsilon > 0$ nào đó.
:::

::: exercise exr:otex-sublevel {level=4 source=berndtssonlempert2016}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở giả lồi bị chặn và $a \in \Omega$. Cho $G \in \operatorname{PSH}(\Omega)$ thỏa mãn $G < 0$, và $G(z) \le \log \lvert z - a \rvert + C$ ở gần $a$. Với $\sigma \ge 0$, đặt $\Omega_\sigma = \{ G < -\sigma \}$ và $\kappa(\sigma) = \log K_{\Omega_\sigma}(a, a)$.

1. Chỉ ra rằng $\kappa$ lồi trên $[0, \infty)$. *Gợi ý:* $G(z) + \operatorname{Re} \tau < 0$.
2. Chỉ ra rằng $\kappa(\sigma) - 2 n \sigma$ bị chặn trên và không tăng.
3. Suy ra rằng $K_\Omega(a, a) \ge \frac{1}{e^{2 n \sigma} \lambda(\Omega_\sigma)}$ với mọi $\sigma \ge 0$.
4. Cho $n = 1$ và $G = G_\Omega(\cdot, a)$. Bất đẳng thức nào suy ra được khi $\sigma \to \infty$?
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Dùng một đĩa, một đĩa thủng và một hình vành khăn để giải thích số $c_D(a)$ đo điều gì.
- **Thảo luận.** Định lý cho phép mọi trọng đa điều hòa dưới, với một hằng số chung. Những kết quả nào của chương này cần sự tự do đó?
- **Dự án.** Tính thương $c_D^2 / (\pi K_D)$ dọc theo một bán kính của một hình vành khăn, và tìm nơi thương này nhỏ nhất.
