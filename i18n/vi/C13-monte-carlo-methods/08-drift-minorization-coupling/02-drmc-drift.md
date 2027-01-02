---
title: "Độ trôi và các chuẩn có trọng"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/02-drmc-drift.md
source_hash: "0d61b60b"
translator: agent
reviewed_by: ""
---

Trong chương này $(E, \mathcal{E})$ là một không gian đo được và $P$ là một hạch Markov trên nó, như trong @sec:gssc-kernels. Với một độ đo $\mu$ và một hàm đo được $\varphi$, $\mu P$ là độ đo $\int \mu(dx) P(x, \cdot)$, và $P\varphi(x) = \int \varphi(y) P(x, dy)$ ở mọi nơi tích phân tồn tại. Ta viết $\mu(\varphi) = \int \varphi \, d\mu$.

## Điều kiện trôi

::: definition def:drmc-geometric-drift (Điều kiện trôi hình học) {lean="none: not in Mathlib; the planned Math3/C13/Ch08Drift.lean states it for a kernel as Math3.C13.Ch08.GeometricDrift"}
Cho $V : E \to [0, \infty)$ đo được, và cho $0 < \gamma < 1$ và $K \ge 0$. Hạch $P$ thỏa mãn **điều kiện trôi hình học** với $V$, $\gamma$ và $K$ nếu
$$ PV(x) \le \gamma V(x) + K \qquad \text{với mọi } x \in E . $$ {#eq:drmc-drift}
:::

Hàm $V$ là một *hàm độ trôi* hay *hàm Lyapunov*. Ở nơi $V \ge 2K/(1 - \gamma)$, @eq:drmc-drift cho $PV \le \frac{1 + \gamma}{2} V$, nên $V(X_n)$ giảm theo một thừa số cố định tính theo trung bình. Đây là [[geometric-drift-condition|điều kiện trôi hình học]] của Hairer và Mattingly [@hairermattingly2011, Assumption 1]. P4 viết một độ trôi về một tập hữu hạn $F$ dưới dạng $PV \le \lambda V + b \mathbf{1}_F$ với $V \ge 1$ (@prop:drift-geometric). Vì $\mathbf{1}_F \le 1$, điều này cho @eq:drmc-drift với $\gamma = \lambda$ và $K = b$.

Với xích AR(1) $X_{n+1} = \rho X_n + s Z_{n+1}$ của Chương 6, trong đó $0 < |\rho| < 1$, $s = \sqrt{1 - \rho^2}$ và các $Z_n$ chuẩn tắc i.i.d., lấy $V(x) = 1 + x^2$. Khi đó
$$ PV(x) = 1 + \rho^2 x^2 + s^2 = \rho^2 V(x) + 2 (1 - \rho^2) , $$
nên @eq:drmc-drift đúng với $\gamma = \rho^2$ và $K = 2(1 - \rho^2)$, với dấu bằng. Mức $2K/(1 - \gamma) = 4$ không phụ thuộc vào $\rho$. Chương trình kiểm tra bằng cầu phương rằng $PV(2) = 2.75$ với $\rho = 0.5$ và $PV(2) = 4.43$ với $\rho = 0.9$.

::: proposition prop:drmc-sqrt-drift (Lũy thừa của một hàm độ trôi) {lean="none: not in Mathlib; the planned Math3/C13/Ch08Drift.lean proves it for a kernel as Math3.C13.Ch08.GeometricDrift.rpow"}
Cho $P$ thỏa mãn điều kiện trôi hình học với $V$, $\gamma$ và $K$, và cho $0 < \theta \le 1$. Khi đó
$$ P V^\theta \le \gamma^\theta V^\theta + K^\theta . $$
Nói riêng, $V^{1/2}$ thỏa mãn điều kiện này với $\gamma^{1/2}$ và $K^{1/2}$, và $V^{1/4}$ với $\gamma^{1/4}$ và $K^{1/4}$.
:::

::: proof
Cố định $x$. Hàm $t \mapsto t^\theta$ lõm trên $[0, \infty)$, và $P(x, \cdot)$ là một độ đo xác suất với $PV(x) < \infty$. Bất đẳng thức Jensen (@thm:cexp-conditional-jensen với $\sigma$-đại số tầm thường) cho $PV^\theta(x) \le (PV(x))^\theta \le (\gamma V(x) + K)^\theta$. Với $a, b \ge 0$ và $a + b > 0$,
$$ \frac{a^\theta + b^\theta}{(a + b)^\theta} = \Bigl( \frac{a}{a + b} \Bigr)^\theta + \Bigl( \frac{b}{a + b} \Bigr)^\theta \ge \frac{a}{a + b} + \frac{b}{a + b} = 1 , $$
vì $u^\theta \ge u$ khi $0 \le u \le 1$. Vậy $(a + b)^\theta \le a^\theta + b^\theta$, và với $a = \gamma V(x)$ và $b = K$ ta được khẳng định.
:::

## Chuẩn có trọng và khoảng cách có trọng

Cố định một hàm độ trôi $V \ge 0$ và một số $\beta \ge 0$. Cho $\mathcal{P}_V$ là tập các độ đo xác suất $\mu$ trên $E$ với $\mu(V) < \infty$.

::: definition def:drmc-weighted-norm (Chuẩn sup có trọng) {lean="none: Mathlib has no weighted supremum norm of this form"}
Với một hàm đo được $\varphi : E \to \mathbb{R}$, **chuẩn sup có trọng** là
$$ \|\varphi\|_\beta = \sup_{x \in E} \frac{|\varphi(x)|}{1 + \beta V(x)} . $$
:::

::: definition def:drmc-weighted-distance (Khoảng cách biến phân toàn phần có trọng) {lean="none: Mathlib has the total variation distance MeasureTheory.tvDist, but no weighted form"}
Với $\mu_1, \mu_2 \in \mathcal{P}_V$, **khoảng cách biến phân toàn phần có trọng** là
$$ \rho_\beta(\mu_1, \mu_2) = \sup \bigl\{ |\mu_1(\varphi) - \mu_2(\varphi)| : \varphi \text{ đo được}, \ \|\varphi\|_\beta \le 1 \bigr\} . $$
:::

Với $\|\varphi\|_\beta \le 1$ ta có $|\varphi| \le 1 + \beta V$, nên $\mu_i(\varphi)$ tồn tại và $\rho_\beta(\mu_1, \mu_2) \le 2 + \beta \mu_1(V) + \beta \mu_2(V)$. Với $\mu_1 = \delta_x$, điều này có dạng
$$ \rho_\beta(\delta_x, \mu) \le 2 + \beta V(x) + \beta \mu(V) . $$ {#eq:drmc-rho-point}
Nếu $\mu_1$ và $\mu_2$ có các mật độ $h_1$ và $h_2$ đối với một độ đo $\sigma$-hữu hạn $\lambda$, thì
$$ \rho_\beta(\mu_1, \mu_2) = \int (1 + \beta V) \, |h_1 - h_2| \, d\lambda . $$
Thật vậy, $|\mu_1(\varphi) - \mu_2(\varphi)| \le \int |\varphi| \, |h_1 - h_2| \, d\lambda$ với mọi $\varphi$ chấp nhận được, với dấu bằng khi $\varphi = (1 + \beta V)(\mathbf{1}_{\{h_1 > h_2\}} - \mathbf{1}_{\{h_1 \le h_2\}})$. Đây là dạng của [[weighted-total-variation-distance|khoảng cách biến phân toàn phần có trọng]] trong [@hairermattingly2011, Section 1], và $\rho_\beta$ là khoảng cách đối ngẫu với [[weighted-supremum-norm|chuẩn sup có trọng]].

Với $\beta = 0$ ta có $\rho_0 = 2 d_{TV}$, trong đó $d_{TV}(\mu_1, \mu_2) = \sup_{B \in \mathcal{E}} |\mu_1(B) - \mu_2(B)|$ như trong Chương 6. Với $\varphi = \mathbf{1}_B - \mathbf{1}_{B^c}$, hiệu $\mu_1(\varphi) - \mu_2(\varphi)$ bằng $2(\mu_1(B) - \mu_2(B))$, nên $\rho_0 \ge 2 d_{TV}$. Ngược lại, cho $|\varphi| \le 1$ và $\psi = (1 + \varphi)/2$, để $0 \le \psi \le 1$ và $\mu_1(\varphi) - \mu_2(\varphi) = 2(\mu_1(\psi) - \mu_2(\psi))$. Theo định lý Tonelli, $\mu_i(\psi) = \int_0^1 \mu_i(\{\psi > t\}) \, dt$, nên mọi hàm đo được $\psi$ với $0 \le \psi \le 1$ đều thỏa mãn
$$ |\mu_1(\psi) - \mu_2(\psi)| \le \int_0^1 |\mu_1(\{\psi > t\}) - \mu_2(\{\psi > t\})| \, dt \le d_{TV}(\mu_1, \mu_2) . $$ {#eq:drmc-tv-functions}
Do đó $\rho_0 \le 2 d_{TV}$. Hairer và Mattingly gọi hằng số chặn dưới là $\alpha$ và viết $\rho_0$ cho $2 d_{TV}$ [@hairermattingly2011, Section 1]. Chương này viết $\varepsilon$ cho hằng số chặn dưới, như trong @def:gssc-minorization, vì $\alpha$ là xác suất chấp nhận của Chương 7. Mỗi phát biểu dưới đây đều ghi rõ khoảng cách của nó, $d_{TV}$ hay $\rho_\beta$.

## Một mêtric và các hàm Lipschitz của nó

Khoảng cách $\rho_\beta$ có một mô tả thứ hai, mô tả này biến định lý Harris thành một phát biểu về các hàm Lipschitz. Cho
$$ d_\beta(x, y) = \bigl( 2 + \beta V(x) + \beta V(y) \bigr) \mathbf{1}_{\{x \ne y\}} , \qquad [\varphi]_\beta = \sup_{x \ne y} \frac{|\varphi(x) - \varphi(y)|}{d_\beta(x, y)} . $$

::: lemma lem:drmc-lipschitz-norm (Nửa chuẩn Lipschitz và khoảng cách đối ngẫu của nó) {lean="none: Mathlib has Lipschitz maps but not this metric or the duality"}
Cho $\beta \ge 0$.

1. $d_\beta$ là một mêtric trên $E$.
2. Với mọi hàm đo được $\varphi$, $[\varphi]_\beta = \min_{c \in \mathbb{R}} \|\varphi + c\|_\beta$. Nếu $[\varphi]_\beta = L < \infty$, thì cực tiểu đạt được tại $c = -c_*$ với $c_* = \inf_{y \in E} \bigl( \varphi(y) + L(1 + \beta V(y)) \bigr)$.
3. Với $\mu_1, \mu_2 \in \mathcal{P}_V$, $\rho_\beta(\mu_1, \mu_2) = \sup \{ |\mu_1(\varphi) - \mu_2(\varphi)| : \varphi \text{ đo được}, \ [\varphi]_\beta \le 1 \}$.
:::

::: proof
*Phần 1.* Tính đối xứng là rõ ràng, và $d_\beta(x, y) \ge 2$ khi $x \ne y$. Với bất đẳng thức tam giác, cho $x$, $y$, $z$. Nếu $x = z$ thì không có gì phải chứng minh, và nếu $y = x$ hoặc $y = z$ thì hai vế bằng nhau. Nếu ba điểm đôi một khác nhau, thì $d_\beta(x, z) = 2 + \beta V(x) + \beta V(z) \le d_\beta(x, y) + d_\beta(y, z)$, vì vế phải bằng vế trái cộng thêm $2 + 2\beta V(y)$.

*Phần 2.* Với mọi $c$ và mọi $x \ne y$,
$$ |\varphi(x) - \varphi(y)| \le |\varphi(x) + c| + |\varphi(y) + c| \le \|\varphi + c\|_\beta \, \bigl( 2 + \beta V(x) + \beta V(y) \bigr) , $$
nên $[\varphi]_\beta \le \|\varphi + c\|_\beta$. Nếu $[\varphi]_\beta = \infty$ thì cả hai vế đều vô hạn. Cho $L = [\varphi]_\beta < \infty$. Với mọi $x$ và $y$, kể cả khi $x = y$,
$$ \varphi(x) - L(1 + \beta V(x)) \le \varphi(y) + L(1 + \beta V(y)) . $$
Lấy cận dưới đúng theo $y$: $\varphi(x) - L(1 + \beta V(x)) \le c_* \le \varphi(x) + L(1 + \beta V(x))$, và $c_*$ hữu hạn. Vậy $|\varphi(x) - c_*| \le L(1 + \beta V(x))$ với mọi $x$, tức là $\|\varphi - c_*\|_\beta \le L$.

*Phần 3.* Nếu $\|\varphi\|_\beta \le 1$, thì $[\varphi]_\beta \le 1$ theo Phần 2 với $c = 0$, nên cận trên đúng trong Phần 3 ít nhất bằng $\rho_\beta(\mu_1, \mu_2)$. Nếu $[\varphi]_\beta \le 1$, Phần 2 cho một $c$ với $\|\varphi + c\|_\beta \le 1$. Khi đó $\varphi + c$ khả tích đối với $\mu_1$ và $\mu_2$, và vì cả hai đều là độ đo xác suất, $\mu_1(\varphi) - \mu_2(\varphi) = \mu_1(\varphi + c) - \mu_2(\varphi + c)$. Giá trị tuyệt đối của số này không vượt quá $\rho_\beta(\mu_1, \mu_2)$.
:::

Đây là Lemma 2.1 của Hairer và Mattingly [@hairermattingly2011]. Hằng số tốt nhất không phải là $-\mu(\varphi)$ với một phân phối $\mu$ cho trước, và Mục 8.3 trả giá cho điều này bằng một thừa số hằng.

## Tốc độ hội tụ

::: definition def:drmc-geometric-ergodicity (Tính ergodic hình học) {lean="none: Mathlib has no rates of convergence for kernels"}
Cho $\pi$ là một xác suất bất biến của $P$ (@def:gssc-invariant-measure). Hạch $P$ là **ergodic hình học** nếu có $r \in (0, 1)$ và một hàm $M : E \to [0, \infty)$ với
$$ d_{TV}\bigl( P^n(x, \cdot), \pi \bigr) \le M(x) \, r^n \qquad \text{với mọi } n \ge 0 \text{ và } \pi\text{-hầu hết mọi } x . $$
:::

::: definition def:drmc-uniform-ergodicity (Tính ergodic đều) {lean="none: Mathlib has no rates of convergence for kernels"}
Hạch $P$ với xác suất bất biến $\pi$ là **ergodic đều** nếu có các hằng số $M < \infty$ và $r \in (0, 1)$ với $d_{TV}(P^n(x, \cdot), \pi) \le M r^n$ với mọi $n \ge 0$ và mọi $x \in E$.
:::

Đây là các định nghĩa của [[geometric-ergodicity|tính ergodic hình học]] và [[uniform-ergodicity|tính ergodic đều]] trong [@robertsrosenthal2004, Section 3.3]. Theo @thm:gssc-doeblin, một xích thỏa mãn điều kiện Doeblin là ergodic đều. Roberts và Rosenthal chứng minh dạng đảo: tính ergodic đều đúng khi và chỉ khi $\sup_x d_{TV}(P^n(x, \cdot), \pi) < 1/2$ với một $n$ nào đó [@robertsrosenthal2004, Proposition 7]. Xích AR(1) không ergodic đều: từ một $x$ ở xa, $P^n(x, \cdot) = \mathcal{N}(\rho^n x, 1 - \rho^{2n})$ theo @prop:gssc-ar1-invariant, và với mỗi $n$ cố định, khoảng cách của nó đến $\mathcal{N}(0, 1)$ tiến về $1$ khi $|x| \to \infty$. Mục 8.3 chỉ ra rằng xích này ergodic hình học với $M(x)$ cỡ $1 + x^2$.

::: check chk:drmc-drift

1. Với xích AR(1) và $V(x) = 1 + x^2$, hãy kiểm tra rằng $\pi(V) = 2 = K/(1 - \gamma)$ với $\pi = \mathcal{N}(0, 1)$.
2. Cho $E = \{1, 2\}$, $V(1) = 0$, $V(2) = 3$ và $\beta = 1$. Hãy tính $d_\beta(1, 2)$ và $[\varphi]_\beta$ với $\varphi(1) = 0$, $\varphi(2) = 1$.
3. Vì sao trong Phần 3 của @lem:drmc-lipschitz-norm, $\mu_1$ và $\mu_2$ phải là các độ đo xác suất?
:::
