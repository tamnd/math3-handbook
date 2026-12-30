---
title: "Biến đổi cosin"
source: content/G26-convex-geometry/11-minkowski-problem/06-mnkp-cosine.md
source_hash: "fc324b66"
translator: agent
reviewed_by: ""
---

## Các độ đo chẵn và biến đổi của chúng

Công thức Cauchy @eq:mnkp-shadow viết diện tích mỗi bóng của $K$ thành một tích phân của $|\langle u, v \rangle|$ theo $S_K$. Mục này hỏi những tích phân như vậy nhìn thấy được bao nhiêu phần của một độ đo.

Cho $\mu$ là một độ đo Borel hữu hạn trên $S^{n-1}$, $n \ge 2$. Khi đó **biến đổi cosin** của $\mu$ là hàm
$$ C\mu(x) = \int_{S^{n-1}} |\langle x, v \rangle| \, d\mu(v) \qquad (x \in \mathbb{R}^n) . $$
Với một hàm liên tục $f$ trên mặt cầu, ta viết $Cf$ cho biến đổi của độ đo $f \sigma$. Độ đo $\mu$ là chẵn nếu $\mu(-A) = \mu(A)$ với mọi tập Borel $A$. Thừa số $|\langle x, v \rangle|$ không đổi khi thay $v$ bằng $-v$, nên $\mu$ và phần chẵn của nó $\mu_e(A) = \frac12 (\mu(A) + \mu(-A))$ có cùng biến đổi. Vậy biến đổi này nhiều nhất chỉ xác định được phần chẵn. Mục tiêu của mục này là chứng minh rằng nó làm được điều đó.

::: example ex:mnkp-plane-cosine (Biến đổi cosin trong mặt phẳng)
Cho $n = 2$ và $f(u(\theta)) = \cos(2k\theta)$, trong đó $u(\theta) = (\cos\theta, \sin\theta)$ và $k \ge 0$ là một số nguyên. Đặt $\psi = \theta - \varphi$, ta được
$$ \begin{aligned} Cf(u(\varphi)) &= \int_0^{2\pi} |\cos\psi| \cos(2k\psi + 2k\varphi) \, d\psi = \lambda_k \cos(2k\varphi), \\ \lambda_k &= \int_0^{2\pi} |\cos\psi| \cos(2k\psi) \, d\psi , \end{aligned} $$
vì phần chứa $\sin(2k\psi)$ là hàm lẻ quanh $\psi = 0$. Phép dời $\psi \mapsto \psi + \pi$ giữ nguyên hàm dưới dấu tích phân, nên $\lambda_k$ bằng hai lần tích phân trên $[-\pi/2, \pi/2]$, nơi $|\cos\psi| = \cos\psi$. Dùng $2 \cos\psi \cos(2k\psi) = \cos((2k+1)\psi) + \cos((2k-1)\psi)$ và $\sin((2k \pm 1)\pi/2) = \pm(-1)^k$, ta được
$$ \lambda_k = \frac{2(-1)^k}{2k+1} - \frac{2(-1)^k}{2k-1} = \frac{4(-1)^{k+1}}{4k^2 - 1} . $$
Vậy $\lambda_0 = 4$, $\lambda_1 = \frac43$ và $\lambda_2 = -\frac{4}{15}$. Biến đổi nhân mỗi tần số chẵn với một số khác $0$, và nó làm các tần số cao nhỏ đi, như @fig:mnkp-caps cho thấy. Cùng phép tính đó với $\sin(2k\theta)$ cho cùng các số này.
:::

::: figure fig:mnkp-caps {fig=g26-mnkp-caps width=0.9}
Các mật độ trên đường tròn, vẽ thành các đường cong $r = f(u(\theta))$, và biến đổi cosin của chúng chia cho $4$. (a) $f = 1 + \frac12 \cos 2\theta$ và $\frac14 Cf = 1 + \frac16 \cos 2\varphi$. (b) $f = 1 + \frac12 \cos 4\theta$ và $\frac14 Cf = 1 - \frac{1}{30} \cos 4\varphi$.
:::

Khi số chiều lớn hơn, các hàm điều hòa cầu thay chỗ cho các tần số, và mỗi bậc có thừa số riêng của nó, phụ thuộc vào $n$. Ta không cần đến chúng. Một hàm Gauss cho trực tiếp mọi đa thức chẵn dưới dạng một biến đổi cosin.

## Các đa thức chẵn là các biến đổi cosin

Với một đa chỉ số $\alpha = (\alpha_1, \dots, \alpha_n)$, đặt $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$, $|\alpha| = \alpha_1 + \dots + \alpha_n$ và $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$. Đa thức $p$ là chẵn nếu $p(-x) = p(x)$; khi đó trong $p$ chỉ có các đơn thức $x^\alpha$ với $|\alpha|$ chẵn.

::: proposition prop:mnkp-even-polynomials (Các đa thức chẵn là các biến đổi cosin) {lean="none: Mathlib không có biến đổi cosin"}
Cho $n \ge 2$. Với mỗi đa thức chẵn $p$ trên $\mathbb{R}^n$, có một hàm chẵn liên tục $f_p$ trên $S^{n-1}$ sao cho
$$ p(u) = \int_{S^{n-1}} f_p(v) \, |\langle u, v \rangle| \, d\sigma(v) \qquad \text{với mọi } u \in S^{n-1} . $$
:::

::: proof
Chỉ cần xét $p(x) = x^\alpha$ với $|\alpha| = 2k$. Đặt $g(y) = e^{-|y|^2}$. Khi đó $\partial^\alpha g = q_\alpha g$ với một đa thức $q_\alpha$, nên tích $|y| \, \partial^\alpha g(y)$ khả tích (@thm:cvar-polar), và $\partial^\alpha g(-y) = \partial^\alpha g(y)$ vì $|\alpha|$ chẵn. Đặt
$$ I(u) = \int_{\mathbb{R}^n} |\langle u, y \rangle| \, \partial^\alpha g(y) \, dy \qquad (u \in S^{n-1}) . $$

*Dạng thứ nhất của $I$.* Chọn một phép quay $R$ sao cho $R u = e_n$ và đổi biến $y = R^{-1} w$ (@thm:cvar-linear). Khi đó $|\langle u, y \rangle| = |w_n|$, và $g(R^{-1} w) = g(w)$. Quy tắc hàm hợp biến $\partial_j$ thành đạo hàm theo hướng $R e_j = u_j e_n + t_j$, trong đó $u_j = \langle R e_j, e_n \rangle$ là tọa độ thứ $j$ của $u$ và $t_j$ nằm trong $\mathbb{R}^{n-1} \times \{0\}$. Các đạo hàm này giao hoán với nhau, nên $(\partial^\alpha g)(R^{-1} w)$ bằng $u^\alpha \partial_n^{2k} g(w)$ cộng với các số hạng mà phép lấy đạo hàm cuối cùng là theo hướng của một $t_j$ nào đó. Mỗi số hạng như vậy có tích phân theo $w' = (w_1, \dots, w_{n-1})$ bằng $0$, với mỗi $w_n$ cố định. Thật vậy, theo @thm:fub-fubini, ta lấy tích phân trước hết dọc theo đường thẳng của $t_j$, và dọc theo một đường thẳng, tích phân của đạo hàm của một đa thức nhân với $e^{-|w|^2}$ bằng $0$. Vì $g(w) = e^{-|w'|^2} e^{-w_n^2}$, @prop:cvar-gaussian cho
$$ I(u) = u^\alpha \int_{\mathbb{R}^{n-1}} e^{-|w'|^2} \, dw' \int_{\mathbb{R}} |s| \, \phi^{(2k)}(s) \, ds = J_k \, u^\alpha, \qquad J_k = \pi^{(n-1)/2} \int_{\mathbb{R}} |s| \, \phi^{(2k)}(s) \, ds , $$
với $\phi(s) = e^{-s^2}$. Khi $k = 0$, $J_0 = \pi^{(n-1)/2}$. Khi $k \ge 1$, hai lần tích phân từng phần trên $[0, \infty)$ cho $\int_{\mathbb{R}} |s| \phi^{(2k)}(s) \, ds = 2 \phi^{(2k-2)}(0)$, và chuỗi $\phi(s) = \sum_j (-1)^j s^{2j} / j!$ cho $\phi^{(2k-2)}(0) = (-1)^{k-1} (2k-2)! / (k-1)!$. Vậy $J_k \ne 0$.

*Dạng thứ hai của $I$.* Áp dụng @thm:cvar-polar cho hàm khả tích $|\langle u, y \rangle| \partial^\alpha g(y)$, ta được
$$ I(u) = \int_0^\infty \int_{S^{n-1}} r |\langle u, v \rangle| \, \partial^\alpha g(r v) \, d\sigma(v) \, r^{n-1} \, dr = \int_{S^{n-1}} |\langle u, v \rangle| \, F(v) \, d\sigma(v) , $$
với $F(v) = \int_0^\infty r^n \partial^\alpha g(r v) \, dr$, sau khi đổi thứ tự lấy tích phân bằng @thm:fub-fubini. Hàm dưới dấu tích phân của $F$ bị chặn bởi $C r^n (1 + r)^{2k} e^{-r^2}$, nên $F$ liên tục theo định lý hội tụ bị trội (@thm:mct-dominated), và $F$ chẵn. Vậy $f_p = F / J_k$ là hàm cần tìm cho $p = x^\alpha$, và tổng của các hàm như vậy là hàm cần tìm cho mọi đa thức chẵn.
:::

## Định lý duy nhất

::: theorem thm:mnkp-cosine (Biến đổi cosin là đơn ánh trên các độ đo chẵn) {lean="none: Mathlib không có biến đổi cosin"}
Cho $n \ge 2$, và cho $\mu$ và $\nu$ là các độ đo Borel hữu hạn, chẵn trên $S^{n-1}$ thỏa mãn $C\mu(u) = C\nu(u)$ với mọi $u \in S^{n-1}$. Khi đó $\mu = \nu$.
:::

Chứng minh gồm bốn bước.

1. Lấy tích phân của $C\mu$ nhân với các hàm $f_p$ của @prop:mnkp-even-polynomials.
2. Thu được $\int p \, d\mu = \int p \, d\nu$ với các đa thức chẵn $p$.
3. Chuyển sang mọi hàm liên tục chẵn bằng định lý Stone-Weierstrass, và sang mọi hàm liên tục nhờ tính chẵn của các độ đo.
4. Áp dụng tính duy nhất trong định lý Riesz.

::: proof
Cho $p$ là một đa thức chẵn. Mọi hàm ở đây đều bị chặn và các độ đo đều hữu hạn, nên @thm:fub-fubini cho
$$ \int p \, d\mu = \int \Big( \int f_p(v) |\langle u, v \rangle| \, d\sigma(v) \Big) d\mu(u) = \int f_p(v) \, C\mu(v) \, d\sigma(v) , $$
và điều tương tự đúng cho $\nu$. Vậy $\int p \, d\mu = \int p \, d\nu$. Cho $f$ là một hàm liên tục chẵn trên mặt cầu và $\varepsilon > 0$. Các đa thức lập thành một đại số con của $C(S^{n-1})$ chứa các hằng và tách các điểm, nên theo @thm:sw-stone-weierstrass, có một đa thức $q$ thỏa mãn $|f - q| < \varepsilon$ trên mặt cầu. Đa thức chẵn $p(x) = \frac12 (q(x) + q(-x))$ thỏa mãn $|f(u) - p(u)| \le \frac12 |f(u) - q(u)| + \frac12 |f(-u) - q(-u)| < \varepsilon$. Vậy $\int f \, d\mu = \int f \, d\nu$. Với một hàm liên tục lẻ $f$, tính chẵn của $\mu$ cho $\int f \, d\mu = \int f(-u) \, d\mu(u) = -\int f \, d\mu$, nên $\int f \, d\mu = 0 = \int f \, d\nu$. Mỗi hàm liên tục là tổng của một hàm chẵn và một hàm lẻ. Theo @thm:rmk-regular và tính duy nhất trong @thm:rmk-riesz, $\mu = \nu$.
:::

## Các zonoid

Để lấy giới hạn của các độ đo, ta cần một định lý về tính compact, và bổ đề sau cho định lý đó.

::: lemma lem:mnkp-weak-compact (Tính compact yếu) {lean="none: Mathlib có isCompact_setOfPred_finiteMeasure_le_of_compactSpace, trong ngôn ngữ của tôpô trên các độ đo hữu hạn"}
Cho $n \ge 2$ và cho $(\mu_k)$ là một dãy độ đo Borel hữu hạn trên $S^{n-1}$ thỏa mãn $\mu_k(S^{n-1}) \le M$ với mọi $k$. Khi đó có một dãy con hội tụ yếu tới một độ đo Borel hữu hạn.
:::

::: proof
Các đa thức có hệ số hữu tỉ lập thành một tập đếm được $\{\varphi_1, \varphi_2, \dots\}$, và chúng trù mật trong $C(S^{n-1})$ theo @thm:sw-stone-weierstrass và phép xấp xỉ các hệ số bằng số hữu tỉ. Vì $|\int \varphi_j \, d\mu_k| \le M \|\varphi_j\|$, một lập luận đường chéo cho một dãy con $(\mu_{k_l})$ mà dọc theo nó $\int \varphi_j \, d\mu_{k_l}$ hội tụ với mỗi $j$. Với $f \in C(S^{n-1})$ và $\|f - \varphi_j\| < \varepsilon$,
$$ \Big| \int f \, d\mu_{k_l} - \int f \, d\mu_{k_{l'}} \Big| \le 2 M \varepsilon + \Big| \int \varphi_j \, d\mu_{k_l} - \int \varphi_j \, d\mu_{k_{l'}} \Big| , $$
nên $\Lambda(f) = \lim_l \int f \, d\mu_{k_l}$ tồn tại. Đây là một phiếm hàm tuyến tính dương trên $C(S^{n-1})$, nên @thm:rmk-riesz cho một độ đo Borel hữu hạn $\mu$ thỏa mãn $\Lambda(f) = \int f \, d\mu$.
:::

Trong @sec:plbd-cases, zonoid là giới hạn của các zonotope theo mêtric Hausdorff. Zonotope $c + [-a_1, a_1] + \dots + [-a_k, a_k]$ có hàm tựa $\langle c, x \rangle + \sum_i |\langle a_i, x \rangle|$ (@prop:pltp-zonotope). Hàm này là $\langle c, x \rangle + C\rho(x)$ với độ đo chẵn $\rho = \sum_i \frac{|a_i|}{2} (\delta_{a_i/|a_i|} + \delta_{-a_i/|a_i|})$, tổng lấy trên các $a_i \ne 0$.

::: theorem thm:mnkp-zonoid (Zonoid và các độ đo chẵn) {lean="none: Mathlib không có zonoid"}
Cho $n \ge 2$. Một vật thể lồi $Z$ trong $\mathbb{R}^n$ là zonoid khi và chỉ khi có một điểm $c$ và một độ đo Borel hữu hạn, chẵn $\rho$ trên $S^{n-1}$ sao cho
$$ h_Z(x) = \langle c, x \rangle + C\rho(x) \qquad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:mnkp-zonoid}
Khi đó $c$ là tâm của $Z$, và $\rho$ là duy nhất.
:::

::: proof
*Tính duy nhất.* Đẳng thức $h_Z(u) - h_Z(-u) = 2\langle c, u \rangle$ xác định $c$, và khi đó @thm:mnkp-cosine xác định $\rho$. Hàm $C\rho$ chẵn, nên $Z - c$ đối xứng qua gốc tọa độ.

*Điều kiện cần.* Cho $Z_k \to Z$, trong đó các $Z_k$ là zonotope và $h_{Z_k} = \langle c_k, \cdot \rangle + C\rho_k$. Theo @eq:cbod-metric, $h_{Z_k} \to h_Z$ đều trên mặt cầu. Vì $\int \langle c_k, u \rangle \, d\sigma(u) = 0$, phần 2 của @thm:mixv-cauchy và @thm:fub-tonelli cho
$$ \int_{S^{n-1}} h_{Z_k} \, d\sigma = \int \int |\langle u, v \rangle| \, d\sigma(u) \, d\rho_k(v) = 2\kappa_{n-1} \rho_k(S^{n-1}) , $$
nên các khối lượng $\rho_k(S^{n-1})$ bị chặn. Ngoài ra $2\langle c_k, u \rangle = h_{Z_k}(u) - h_{Z_k}(-u) \to h_Z(u) - h_Z(-u)$, nên $c_k \to c$ với $2\langle c, u \rangle = h_Z(u) - h_Z(-u)$. Theo @lem:mnkp-weak-compact, một dãy con của $(\rho_k)$ hội tụ yếu tới một độ đo $\rho$, và $\rho$ chẵn vì mỗi $\rho_k$ đều chẵn. Với $x$ cố định, hàm $v \mapsto |\langle x, v \rangle|$ liên tục, nên $C\rho_k(x) \to C\rho(x)$, và @eq:mnkp-zonoid được chứng minh.

*Điều kiện đủ.* Cho @eq:mnkp-zonoid đúng. Gọi $S^+$ là tập các vectơ đơn vị có tọa độ khác $0$ đầu tiên là số dương, nên mặt cầu là hợp rời của $S^+$ và $-S^+$. Với $k \ge 1$, chia $S^+$ thành hữu hạn tập Borel $A_j$ có đường kính nhỏ hơn $1/k$, như trong chứng minh của @lem:mnkp-discrete, và chọn $a_j \in A_j$. Đặt $Z_k = c + \sum_j [-2\rho(A_j) a_j, 2\rho(A_j) a_j]$. Với $|x| \le 1$ và $v \in \pm A_j$, ta có $\big| |\langle x, v \rangle| - |\langle x, a_j \rangle| \big| \le |v \mp a_j| < 1/k$, nên
$$ | h_Z(x) - h_{Z_k}(x) | = \Big| \sum_j \int_{A_j \cup (-A_j)} \big( |\langle x, v \rangle| - |\langle x, a_j \rangle| \big) \, d\rho(v) \Big| \le \frac{\rho(S^{n-1})}{k} . $$
Vậy $Z_k \to Z$ theo @eq:cbod-metric, và $Z$ là một zonoid.
:::

Không phải mọi vật thể đối xứng đều là zonoid. Mỗi zonoid thỏa mãn một bất đẳng thức của Hlawka, và khối bát diện đều vi phạm bất đẳng thức này.

::: example ex:mnkp-octahedron (Khối bát diện đều không phải là zonoid)
Với các số thực $a, b, d$,
$$ |a| + |b| + |d| + |a + b + d| \ge |a + b| + |b + d| + |d + a| . $$
Hai vế đối xứng theo ba số này, và giữ nguyên giá trị khi cả ba số đổi dấu. Trong ba số có hai số cùng dấu, nên ta có thể lấy $a, b \ge 0$. Khi đó bất đẳng thức trở thành $|d| + |a + b + d| \ge |b + d| + |a + d|$. Khi $d \ge 0$ và khi $d \le -(a + b)$, hai vế bằng nhau. Khi $-(a + b) < d < 0$, nó trở thành $|b + d| + |a + d| \le a + b$, và điều này đúng với mỗi cách chọn dấu của $b + d$ và $a + d$. Đặt $a = \langle x, v \rangle$, $b = \langle y, v \rangle$, $d = \langle z, v \rangle$ và lấy tích phân theo $\rho$. Các phần tuyến tính $\langle c, \cdot \rangle$ triệt tiêu, nên mỗi zonoid thỏa mãn
$$ h_Z(x) + h_Z(y) + h_Z(z) + h_Z(x + y + z) \ge h_Z(x + y) + h_Z(y + z) + h_Z(z + x) . $$
Khối bát diện đều $O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ có hàm tựa $h_O(x) = \max_i |x_i|$. Với $x = (1, 1, 0)$, $y = (1, 0, 1)$ và $z = (0, 1, 1)$, vế trái là $1 + 1 + 1 + 2 = 5$ và vế phải là $2 + 2 + 2 = 6$. Vậy $O$ không phải là zonoid.
:::

::: check chk:mnkp-cosine

1. Tìm biến đổi cosin của $\delta_{e_1} + \delta_{-e_1}$ trên $S^{n-1}$. Vật thể nào nhận nó làm hàm tựa?
2. Trong mặt phẳng, tìm một mật độ $f$ thỏa mãn $Cf(u(\varphi)) = 3 + \cos 2\varphi$.
3. Kiểm tra bất đẳng thức của Hlawka cho hình lập phương $[-1, 1]^3$, với $h(x) = |x_1| + |x_2| + |x_3|$, tại các điểm của @ex:mnkp-octahedron.
:::
