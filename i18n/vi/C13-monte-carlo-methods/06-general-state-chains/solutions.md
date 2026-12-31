---
title: "Lời giải"
source: content/C13-monte-carlo-methods/06-general-state-chains/solutions.md
source_hash: "99846066"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gssc-opening

1. Khi biết $X_n$, trạng thái $X_{n+1}$ có phân phối chuẩn với trung bình $\rho X_n$ và phương sai $s^2 > 0$. Một phân phối chuẩn gán xác suất $0$ cho mỗi điểm. Trên $\mathbb{Z}$, phân phối của một bước có các nguyên tử, nên một trạng thái cố định có thể có xác suất dương.
2. Với $\rho = 0$, ta có $s = 1$ và $X_n = \xi_n$ với $n \ge 1$, nên $X_1, X_2, \ldots$ là i.i.d. chuẩn tắc. Theo luật mạnh, các trung bình hội tụ tới $\mathbb{E} \xi_1^2 = 1$ và tới $\mathbb{P}(|\xi_1| \le 1) = 0.6827$.
3. Phương sai vào khoảng $19 \cdot 0.6827 \cdot 0.3173 / 10^4 = 4.12 \cdot 10^{-4}$, nên độ lệch chuẩn vào khoảng $0.0203$. Hiệu $0.7024 - 0.6827 = 0.0197$ vào khoảng một độ lệch chuẩn. Nó không xa.
:::

::: answer chk:gssc-kernels

1. Xích này là @exr:gssc-ar1-variance với $\rho = \frac12$ và $\sigma = 1$. Phân phối $\mathcal{N}(0, 1/(1 - \frac14)) = \mathcal{N}(0, \frac43)$ là bất biến.
2. Trong đẳng thức cuối, $\int_B P(x, E) \, \pi(dx) = \pi(B)$. Với một hạch dưới Markov, ta chỉ được $\pi P(B) \le \pi(B)$.
3. Theo @exr:gssc-ar1-variance, $X_{10} \sim \mathcal{N}(0.9^{10} \cdot 3, 1 - 0.9^{20}) = \mathcal{N}(1.0460, 0.8784)$.
:::

::: answer chk:gssc-irreducible

1. Có, đối với $\mathcal{N}(0, 1)$: phân phối $P(x, \cdot)$ có một mật độ dương, nên $P(x, A) > 0$ với mọi $x$ và mọi tập Borel $A$ có $\mathcal{N}(0, 1)(A) > 0$. Không, đối với $\delta_0$: mỗi $P^n(x, \cdot)$ là phân phối chuẩn, nên $P^n(x, \{0\}) = 0$ với mọi $n$ và $x$.
2. Với $x \in D$ và $B \in \mathcal{E}$, $P^2(x, B) = \int P(x, dz) P(z, B) \ge \int_C P(x, dz) \, \varepsilon \nu(B) = P(x, C) \, \varepsilon \nu(B) \ge \delta \varepsilon \, \nu(B)$.
3. Lấy $B = E$: $1 = P^m(x, E) \ge \varepsilon \nu(E) = \varepsilon$.
:::

::: answer chk:gssc-splitting

1. Vì $\beta(x', 0) + \beta(x', 1) = 1$, hai đồng xu cộng lại thành $\check{P}(\check{x}, B \times \{0, 1\}) = Q(\check{x}, B)$. Vậy giá trị thứ nhất là $R(x, B)$ và giá trị thứ hai là $\nu(B)$.
2. Với $x \notin C$, trạng thái $(x, 1)$ có xác suất $\beta(x, 1) = 0$ dưới $\check{\mu}$ và sau mỗi bước, nên giá trị của $Q$ ở đó không đóng vai trò gì trong phân phối của xích. Vẫn cần một giá trị, vì $\check{P}$ phải là một hạch trên toàn bộ $\check{E}$, và $R(x, \cdot)$ là một lựa chọn đo được.
3. $\check{\mathbb{P}}(Y_0 = 1) = \check{\mu}(E \times \{1\}) = \int \beta(x, 1) \, \mu(dx) = \varepsilon \mu(C)$.
:::

::: answer chk:gssc-regeneration

1. Trạng thái $X_{\sigma_0}$ được rút từ $Q(\check{X}_{\sigma_0 - 1}, \cdot)$, vốn phụ thuộc vào quá khứ. Chỉ trạng thái kế tiếp mới được rút từ $\nu$, vốn không phụ thuộc vào quá khứ. Vậy việc bắt đầu lại từ đầu xảy ra tại $\sigma_0 + 1$.
2. Nói chung là không: biến cố $\{T_1 = n\}$ phụ thuộc vào các đồng xu $Y_0, \ldots, Y_{n-1}$, vốn không phải là hàm của $X_0, \ldots, X_n$. Nó thuộc $\check{\mathcal{F}}_n$, vì $\{T_1 = n\} = \{\sigma_0 = n - 1\} \in \check{\mathcal{F}}_{n-1}$.
3. $T_1 = \sigma_0 + 1 \ge 1$ vì $\sigma_0 \ge 0$. Ngoài ra $\check{\mathbb{P}}_{\check{\nu}}(T_1 = 1) = \check{\mathbb{P}}_{\check{\nu}}(\check{X}_0 \in \alpha) = \check{\nu}(C \times \{1\}) = \varepsilon \nu(C)$.
:::

::: answer chk:gssc-harris

1. (H3) chỉ được dùng ở Bước 2, cho $\check{\mathbb{E}}[\sigma_0] < \infty$ và $m \le 2M/\varepsilon$. (H2) được dùng ở Bước 1, cho các thời điểm hữu hạn $\rho_j$, và qua Bước 1 ở các Bước 3 và 5.
2. Các trạng thái $X_{T_1}$ và $X_0$ là các biến ngẫu nhiên khác nhau. Chúng có cùng phân phối $\nu$ dưới $\check{\mathbb{P}}_{\check{\nu}}$, nên chỉ các trung bình của chúng bằng nhau, và chỉ các trung bình mới đi vào $\lambda P(f) = \lambda(f)$.
3. (H1) đúng với $\nu = \delta_1$, và (H3) đúng với $\tau_C^+ = 1$ trên $C$. (H2) không thỏa mãn, vì từ $2$ xích không bao giờ thăm $1$. Mọi phân phối $a \delta_1 + (1 - a) \delta_2$ với $a \in [0, 1]$ đều bất biến, nên có vô số phân phối bất biến.
:::

::: answer chk:gssc-ergodic

1. Điểm xuất phát chỉ đi vào Bước 1, qua $\check{\mu}$, và do đó chỉ vào đoạn trễ $T_1$ và $Z_0$. Cả hai đều hữu hạn, nên $Z_0 / n \to 0$, và $T_1$ không làm thay đổi giới hạn của $N(n)/n$. Các chu kỳ sau có phân phối dưới $\check{\mathbb{P}}_{\check{\nu}}$, vốn không phụ thuộc vào $\mu$.
2. Áp dụng định lý cho $f \wedge k \in L^1(\pi)$. Vì $f \ge f \wedge k$, giới hạn dưới của các trung bình của $f$ hầu chắc chắn không nhỏ hơn $\pi(f \wedge k)$. Theo hội tụ đơn điệu, $\pi(f \wedge k) \to \infty$, nên các trung bình dần tới $\infty$ hầu chắc chắn.
3. Với $b = 0.09379$, $\mathbb{E}_5 \tau_C \le V(5)/b = 5/0.09379 = 53.31$.
:::

::: answer chk:gssc-doeblin

1. Bước 1 không đúng. Nó cần $\varepsilon > 0$ và $\nu$ với $P^m(x, \cdot) \ge \varepsilon \nu$ với mọi $x$, và @exr:gssc-ar1-two-step chỉ ra rằng không có cặp nào như vậy. Không có điều đó thì không có hạch phần dư trên toàn bộ $E$ và không có hạch $K$.
2. Ở đây @eq:gssc-doeblin đúng với $m = 1$ và $\varepsilon = 1$. Ta được $\mu P = \nu$ với mọi $\mu$, nên $\pi = \nu$ và $d_{TV}(\mu P^n, \pi) = 0$ với $n \ge 1$. Cận $(1 - 1)^n = 0$ khớp với điều này.
3. Trên $\{X_n = X'_n, D_n = 0\}$, hạch $K$ di chuyển hai bản sao bằng các lần rút độc lập từ $R$, nên chúng có thể tách xa nhau lại. Cờ đánh dấu một lần gặp nhau mà sau đó chúng ở cùng nhau, và phân phối của nó đơn giản: $\mathbb{P}(D_n = 0) = (1 - \varepsilon)^n$. Một quy tắc kiểm tra $x = x'$ còn cần đường chéo của $E \times E$ là đo được.
:::

::: answer chk:gssc-next

1. Với $x \in [0, 1]$ và $n \ge 1$, một trong hai phân phối $P^n(x, \cdot)$ và $P^{n+1}(x, \cdot)$ là phân phối đều trên $[0, 1]$ và phân phối kia là phân phối đều trên $[2, 3]$. Trung bình của chúng là $\pi$ với mọi $n \ge 1$, nên nó hội tụ. Điều tương tự đúng với $x \in [2, 3]$.
2. Cho $E_1, \ldots, E_d$ như trong @def:gssc-aperiodic với $d \ge 2$, và lấy $x \in E_1$. Khi đó $P(x, E_2^c) = 0$. Vì $P(x, \cdot)$ có một mật độ dương, $E_2^c$ có độ đo Lebesgue bằng $0$. Vậy $E_1 \subseteq E_2^c$ có độ đo Lebesgue bằng $0$, và $\pi(E_1) = 0$ với $\pi = \mathcal{N}(0, 1)$. Đây là một mâu thuẫn.
:::

## Bài tập

::: solution exr:gssc-ar1-variance
Cho $v = \sigma^2/(1 - \rho^2)$. Nếu $X_0 \sim \mathcal{N}(0, v)$ độc lập với $\xi_1$, thì $X_1 = \rho X_0 + \sigma \xi_1$ có phân phối chuẩn với trung bình $0$ và phương sai $\rho^2 v + \sigma^2 = v$. Vậy $\mathcal{N}(0, v)$ là bất biến. Từ $X_0 = x$, quy nạp theo $n$ cho $X_n = \rho^n x + \sigma \sum_{k=1}^n \rho^{n-k} \xi_k$. Đây là một biến chuẩn với trung bình $\rho^n x$ và phương sai $\sigma^2 \sum_{j=0}^{n-1} \rho^{2j} = \sigma^2 (1 - \rho^{2n})/(1 - \rho^2)$.
:::

::: solution exr:gssc-ar1-two-step
Theo @exr:gssc-ar1-variance với $\sigma = s$, phương sai là $s^2 (1 - \rho^{2m})/(1 - \rho^2) = 1 - \rho^{2m}$. Cho $t = (1 - \rho^{2m})^{1/2}$ và cho $Z$ là biến chuẩn tắc. Với $|\rho|^m |x| > a$,
$$ P^m(x, [-a, a]) = \mathbb{P}(|\rho^m x + t Z| \le a) \le \mathbb{P}\bigl(|Z| \ge (|\rho|^m |x| - a)/t\bigr) , $$
và đại lượng này dần tới $0$ khi $|x| \to \infty$. Giả sử $P^m(x, \cdot) \ge \varepsilon \nu$ với mọi $x$. Vì $\nu([-a, a]) \to 1$ khi $a \to \infty$, tồn tại một $a$ với $\nu([-a, a]) > 0$. Khi đó $0 < \varepsilon \nu([-a, a]) \le P^m(x, [-a, a])$ với mọi $x$, điều này sai khi $|x|$ lớn. Với $\rho = 0$, ta có $P(x, \cdot) = \mathcal{N}(0, 1)$ với mọi $x$. Điều kiện Doeblin đúng với $m = 1$, $\varepsilon = 1$ và $\nu = \mathcal{N}(0, 1)$, và $\mu P^n = \pi$ với $n \ge 1$.
:::

::: solution exr:gssc-ar1-reversible
Cặp $(X, Y)$ là một ảnh tuyến tính của vectơ chuẩn tắc $(X, \xi)$, nên nó là một vectơ chuẩn. Các trung bình của nó bằng $0$. Ngoài ra $\operatorname{Var} X = 1$, $\operatorname{Var} Y = \rho^2 + (1 - \rho^2) = 1$ và $\operatorname{Cov}(X, Y) = \rho$. Cặp $(Y, X)$ cũng là một vectơ chuẩn với cùng các trung bình và hiệp phương sai, nên hai cặp có cùng phân phối. Với $\pi = \mathcal{N}(0, 1)$, với các tập Borel $A$ và $B$,
$$ \int_A P(x, B) \, \pi(dx) = \mathbb{P}(X \in A, Y \in B) = \mathbb{P}(Y \in A, X \in B) = \int_B P(x, A) \, \pi(dx) . $$
:::

::: solution exr:gssc-doeblin-half
Với $x \in [0, 1]$ và một tập Borel $B \subseteq [0, 1]$, $P(x, B) = \int_B p(x, y) \, dy \ge \frac12 |B|$. Vậy @eq:gssc-doeblin đúng với $m = 1$, $\varepsilon = \frac12$ và phân phối đều $\nu$ trên $[0, 1]$. Theo @thm:gssc-doeblin, tồn tại một phân phối bất biến duy nhất $\pi$, và $d_{TV}(\mu P^n, \pi) \le 2^{-n}$.
:::

::: solution exr:gssc-split-marginal
Vì $\beta(\cdot, 0) + \beta(\cdot, 1) = 1$, ta có $\check{P}(\check{x}, B \times \{0, 1\}) = Q(\check{x}, B)$. Theo định nghĩa của $\check{P}$,
$$ \check{\mathbb{P}}_{\check{\mu}}(X_1 \in A, X_2 \in B) = \sum_{y} \int \mu(dx) \, \beta(x, y) \int Q((x, y), dx') \, \mathbf{1}_A(x') \sum_{y'} \beta(x', y') \, Q((x', y'), B) . $$
Theo @eq:gssc-mixture, tổng bên trong theo $y'$ là $P(x', B)$. Cho $h = \mathbf{1}_A \, P(\cdot, B)$. Đẳng thức @eq:gssc-mixture đúng với các hàm đo được bị chặn thay cho các tập, nhờ tính tuyến tính và hội tụ đơn điệu. Vậy tổng theo $y$ của $\beta(x, y) \int Q((x, y), dx') h(x')$ là $Ph(x)$, và toàn bộ biểu thức là $\int \mu(dx) \int_A P(x, dx') P(x', B) = \mathbb{P}_\mu(X_1 \in A, X_2 \in B)$.

Trên $\{X_n \in C, Y_n = 1\}$, tính Markov của xích tách cho phân phối có điều kiện $Q(\check{X}_n, \cdot) = \nu$ của $X_{n+1}$ khi biết $\check{\mathcal{F}}_n$. Để xích $(X_n)$ là một $P$-xích đối với $(\check{\mathcal{F}}_n)$, phân phối này phải là $P(X_n, \cdot)$. Với xích AR(1), $C = [-1, 1]$ và $\mu = \delta_0$, biến cố $\{X_0 \in C, Y_0 = 1\}$ có xác suất $\varepsilon > 0$, và $P(0, \cdot) \ne \nu$. Thật vậy, với $\varphi_s$ là mật độ của $\mathcal{N}(0, s^2)$, phân phối $\nu$ có mật độ $\varphi_s(|y| + \rho)/\varepsilon$, và tỉ số của nó với $\varphi_s(y)$ là $e^{-(2\rho|y| + \rho^2)/(2s^2)}/\varepsilon$, không phải là hằng số. Vậy $(X_n)$ là một $P$-xích đối với lọc của chính nó (Phần 1 của @thm:gssc-nummelin-split), nhưng không phải đối với lọc lớn hơn chứa các đồng xu.
:::

::: solution exr:gssc-residual-kernel
Với $x \notin C$, $R(x, \cdot) = P(x, \cdot)$ là một xác suất. Với $x \in C$, @eq:gssc-one-step cho $R(x, B) \ge 0$. Hàm tập $R(x, \cdot)$ là hiệu của hai độ đo hữu hạn chia cho $1 - \varepsilon$, nên nó σ-cộng tính, và $R(x, E) = (1 - \varepsilon)/(1 - \varepsilon) = 1$. Ánh xạ $x \mapsto R(x, B) = \mathbf{1}_C(x) (P(x, B) - \varepsilon \nu(B))/(1 - \varepsilon) + \mathbf{1}_{C^c}(x) P(x, B)$ đo được. Vậy $R$ là một hạch Markov.

Bây giờ cho $P(x, B) \ge \varepsilon \nu(B)$ đúng với $x \in C$ với một $\varepsilon > 0$ nào đó. Với $B = E$, ta được $1 \ge \varepsilon$. Nếu $\varepsilon = 1$, thì $P(x, B) \ge \nu(B)$ và $P(x, B^c) \ge \nu(B^c)$. Hai vế cộng lại đều bằng $1$, nên cả hai đều là đẳng thức, và $P(x, \cdot) = \nu$ với $x \in C$.
:::

::: solution exr:gssc-cycle-length
Với một $h \ge 0$ đo được trên $\check{E}$, cho $\check{\lambda}(h) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{n=0}^{\sigma_0} h(\check{X}_n)\bigr]$. Lấy $h = \mathbf{1}_\alpha$. Trong các thời điểm $0, \ldots, \sigma_0$, xích tách ở trong $\alpha$ chỉ tại thời điểm $\sigma_0$, vốn hữu hạn theo Bước 3 của chứng minh @thm:gssc-invariant-from-cycles. Vậy $\check{\lambda}(\mathbf{1}_\alpha) = 1$.

Tiếp theo, $\beta \mathbf{1}_\alpha = \varepsilon \mathbf{1}_C$. Biến cố $\{\sigma_0 \ge n\}$ được quyết định bởi $\check{X}_0, \ldots, \check{X}_{n-1}$, nên Phần 2 của @thm:gssc-nummelin-split cho
$$ \check{\mathbb{E}}_{\check{\nu}}[\mathbf{1}_\alpha(\check{X}_n) ; \sigma_0 \ge n] = \varepsilon \, \check{\mathbb{E}}_{\check{\nu}}[\mathbf{1}_C(X_n) ; \sigma_0 \ge n] . $$
Lấy tổng theo $n \ge 0$: $1 = \check{\lambda}(\mathbf{1}_\alpha) = \varepsilon \lambda(C) = \varepsilon m \pi(C)$, trong đó $\lambda = m \pi$ là độ đo của Bước 4. Vậy $m = 1/(\varepsilon \pi(C))$.
:::

::: solution exr:gssc-ar1-cycle-formula
Chương trình `numbers` trong `examples/C13/chains` làm điều này bằng `Cycles` và `RatioEstimate`, với hạt giống $(2026, 72)$. Ước lượng của nó là $0.1608$ với sai số chuẩn $0.0020$, so với $1 - \Phi(1) = 0.158655$: hiệu vào khoảng một sai số chuẩn. Độ dài chu kỳ trung bình là $38.32$ với sai số chuẩn $0.40$, so với $1/(\varepsilon \pi(C)) = 37.61$, một hiệu bằng $1.8$ sai số chuẩn.
:::

::: solution exr:gssc-rotation
Cho $\lambda$ là độ đo Lebesgue trên $[0, 1)$ và $t(x) = x + \theta \bmod 1$. Khi đó $\lambda P(B) = \lambda(t^{-1}(B))$. Tập $t^{-1}(B)$ là $B - \theta$ được đưa trở lại $[0, 1)$ thành hai mảnh, nên nó có độ đo $\lambda(B)$. Do đó $\lambda$ là bất biến.

Cho $C$ là một tập $(m, \varepsilon, \nu)$-nhỏ khác rỗng. Với $x \in C$, $P^m(x, \cdot) = \delta_{t^m(x)}$, nên $\varepsilon \nu(\{t^m(x)\}^c) \le 0$ và $\nu = \delta_{t^m(x)}$. Vậy $t^m(x)$ là cùng một điểm với mọi $x \in C$. Ánh xạ $t^m$ là đơn ánh, nên $C$ có một điểm.

Cho $x = 0$, và cho $A$ là phần bù của tập đếm được $\{t^n(0) : n \ge 1\}$. Khi đó $\lambda(A) = 1$, nhưng $P^n(0, A) = 0$ với mọi $n \ge 1$. Vậy $P$ không φ-tối giản với $\varphi = \lambda$.
:::

::: solution exr:gssc-uniqueness-direct
(a) Dưới $\mathbb{P}_{\pi'}$, mỗi $X_k$ có phân phối $\pi'$, vì $\pi'$ là bất biến. Vậy $\mathbb{E}_{\pi'}\bigl[\frac1n \sum_{k<n} \mathbf{1}_A(X_k)\bigr] = \pi'(A)$. Theo @thm:gssc-ergodic-theorem với $\mu = \pi'$, các trung bình này dần tới $\pi(A)$ hầu chắc chắn. Chúng nằm trong $[0, 1]$, nên hội tụ bị chặn cho $\pi'(A) = \pi(A)$.

(b) Các phân phối đều trên $[0, 1]$ và trên $[2, 3]$ đều bất biến: mỗi đoạn là đóng, và trên đó xích rút các điểm đều i.i.d. Với $C = [0, 1]$, (H1) đúng với $\nu$ đều trên $[0, 1]$ và mọi $\varepsilon \in (0, 1)$, và (H3) đúng với $\tau_C^+ = 1$ trên $C$. (H2) không thỏa mãn, vì từ $x \in [2, 3]$ xích không bao giờ thăm $C$. Không có $\varphi \ne 0$ σ-hữu hạn nào dùng được. Nếu $\varphi([0, 1]) > 0$, thì $P^n(x, [0, 1]) = 0$ với $x \in [2, 3]$ và mọi $n$. Nếu $\varphi([2, 3]) > 0$, điều tương tự cũng đúng nếu ta đổi chỗ hai đoạn.
:::

::: solution exr:gssc-independence-doeblin
Trước hết $W \ge 1$, vì $1 = \int q w \le W$, và $\pi = q w$. Xích chuyển tới một điểm của $B$ ít nhất là khi nó chấp nhận một đề xuất trong $B$, nên
$$ P(x, B) \ge \int_B q(y) \min\Bigl(1, \frac{w(y)}{w(x)}\Bigr) dy \ge \int_B q(y) \frac{w(y)}{W} \, dy = \frac{\pi(B)}{W} . $$
Bước ở giữa dùng $w(x) \le W$ và $w(y)/W \le 1$. (Nếu $w(x) = 0$, giá trị nhỏ nhất là $1$.) Vậy @eq:gssc-doeblin đúng với $m = 1$, $\varepsilon = 1/W$ và $\nu = \pi$.

Phân phối $\pi$ là bất biến. Với $x \ne y$, các bước chuyển thỏa mãn $\pi(x) q(y) \min(1, w(y)/w(x)) = q(x) q(y) \min(w(x), w(y))$, biểu thức này đối xứng theo $x$ và $y$. Khối lượng ở lại $x$ thêm cùng một số hạng $\int_{A \cap B} \pi(x) r(x) \, dx$ vào cả hai vế của @def:gssc-reversible-kernel, trong đó $r(x)$ là xác suất bác bỏ. Vậy $P$ khả nghịch đối với $\pi$, và @prop:gssc-reversible-invariant áp dụng được. Theo @thm:gssc-doeblin, $\pi$ là phân phối bất biến duy nhất, và $d_{TV}(\mu P^n, \pi) \le (1 - 1/W)^n$.
:::

::: solution exr:gssc-cycle-variance
Chương trình `numbers` làm điều này với hạt giống $(2026, 71)$. Nó cho ước lượng $0.0005$ của $\pi(f) = 0$ với sai số chuẩn $0.0023$, và $\mathbb{E} Z_1^2 / \mathbb{E} L_1 \approx 19.26$.

Dưới $\pi = \mathcal{N}(0, 1)$, $X_k = \rho^k X_0 + (\text{một biến chuẩn độc lập với } X_0)$, theo @exr:gssc-ar1-variance. Vậy $\operatorname{Cov}(X_0, X_k) = \rho^k$, và
$$ 1 + 2 \sum_{k \ge 1} \rho^k = 1 + \frac{2\rho}{1 - \rho} = \frac{1 + \rho}{1 - \rho} = 19 . $$
Cả hai số đều mô tả phương sai của trung bình $\frac1n \sum_{k<n} X_k$, vào khoảng $19/n$. Bình phương sai số chuẩn của $\hat{\theta}$ trong @sec:gssc-harris là $\sum_k Z_k^2 / (\sum_k L_k)^2$ khi $\hat{\theta} \approx 0$. Với $n = \sum_k L_k$ bước, đại lượng này vào khoảng $(\mathbb{E} Z_1^2 / \mathbb{E} L_1)/n$. Giá trị $19.26$ khớp với $19$.
:::

::: solution exr:gssc-null-recurrent
(a) (H1) đúng với $\nu = P(0, \cdot) = \frac12 (\delta_{-1} + \delta_1)$ và mọi $\varepsilon \in (0, 1)$. Với (H2), cố định $N \ge 1$, và cho $u(x)$ là xác suất, xuất phát từ $x \in \{0, \ldots, N\}$, để bước ngẫu nhiên thăm $0$ trước $N$. Từ mỗi điểm, $N$ bước $+1$ liên tiếp đưa bước ngẫu nhiên ra khỏi $(0, N)$, nên bước ngẫu nhiên rời $(0, N)$ hầu chắc chắn. Khi đó $u(0) = 1$, $u(N) = 0$ và $u(x) = \frac12 (u(x - 1) + u(x + 1))$ với $0 < x < N$. Vậy $u$ có các hiệu không đổi, và $u(x) = 1 - x/N$. Do đó $\mathbb{P}_x(\tau_C < \infty) \ge 1 - x/N$ với mọi $N$, nên nó bằng $1$. Với $x < 0$, dùng tính đối xứng $x \mapsto -x$. Một xác suất bất biến $\pi$ thỏa mãn $\pi(x) = \frac12 (\pi(x - 1) + \pi(x + 1))$, nên $\pi(x) = \pi(0) + c x$ với một hằng số $c$. Vì $\pi \ge 0$ trên toàn bộ $\mathbb{Z}$, $c = 0$, và không tồn tại $\pi$ hằng nào có khối lượng toàn phần bằng $1$.

(b) Bước ngẫu nhiên là tối giản. Nó hồi quy, vì $\mathbb{P}_0(\tau_C^+ < \infty) = \frac12 \mathbb{P}_1(\tau_C < \infty) + \frac12 \mathbb{P}_{-1}(\tau_C < \infty) = 1$. Theo @thm:cmc-invariant-measure, $\mu_0$ là một độ đo bất biến, và khối lượng toàn phần của nó là độ dài chuyến đi trung bình $\mathbb{E}_0 \tau_C^+$. Nếu đại lượng này hữu hạn, thì $\mu_0 / \mathbb{E}_0 \tau_C^+$ sẽ là một xác suất bất biến, trái với (a).

(c) Từ mọi điểm xuất phát, bước ngẫu nhiên thăm $0$ tại một thời điểm hữu hạn. Sau thời điểm đó, các thời điểm quay lại $0$ cắt quỹ đạo thành các chuyến đi, i.i.d. theo @prop:cmc-excursions-iid, với các độ dài có trung bình $\mathbb{E}_0 \tau_C^+ = \infty$. Các thời điểm quay lại tạo thành một quá trình đổi mới với khoảng cách trung bình $\mu = \infty$. Theo @eq:renw-rate, số lần đếm của nó cho đến thời điểm $t$, chia cho $t$, dần tới $1/\infty = 0$. Số các $k < n$ có $X_k = 0$ nhiều nhất là lớn hơn số lần đếm này tại $t = n$ một đơn vị, nên tỉ lệ dần tới $0$ hầu chắc chắn.
:::

::: solution exr:gssc-quadratic-drift
Với $s^2 = 1 - \rho^2$, $PV(x) = 1 + \mathbb{E}(\rho x + s \xi)^2 = 1 + \rho^2 x^2 + 1 - \rho^2$. Vậy
$$ PV(x) - V(x) = -(1 - \rho^2)(x^2 - 1) \le -3 (1 - \rho^2) \quad \text{với } |x| > 2 . $$
Cho $b = 3(1 - \rho^2)$ và $K = \sup_{|x| \le 2} PV(x) = 2 + 3\rho^2$. Theo @lem:gssc-return-time, $\mathbb{E}_x \tau_C \le (1 + x^2)/(3(1 - \rho^2))$ với $|x| > 2$, và
$$ \mathbb{E}_x \tau_C^+ \le 1 + \frac{2 + 3\rho^2}{3(1 - \rho^2)} \quad \text{với } x \in C . $$
Với $\rho = 0.9$, giá trị này là $1 + 4.43/0.57 = 8.772$.
:::

::: solution exr:gssc-small-sets-exist
(a) Khi $\eta \downarrow 0$ qua các giá trị $1/k$, các tập $G$ tăng tới tập các $(x, y, z) \in A^3$ có $p(x, y) > 0$ và $p(y, z) > 0$. Tập này có độ đo dương, nên theo tính liên tục từ dưới, một $\eta = 1/k$ nào đó dùng được.

(b) Khi đó $G = \{(x, y, z) : (x, y) \in H, \, (y, z) \in H\}$. Cho $D$ là tập các $u \in H$ sao cho hình vuông nhị phân $S_n(u)$ cạnh $2^{-n}$ chứa $u$ có $|H \cap S_n(u)| / |S_n(u)| \to 1$. Theo định lý mật độ, $|H \setminus D| = 0$. Các tập $\{(x, y, z) : (x, y) \in H \setminus D\} = (H \setminus D) \times \mathbb{R}$ và $\{(x, y, z) : (y, z) \in H \setminus D\}$ có độ đo bằng 0 trong $\mathbb{R}^3$. Vậy tồn tại một điểm $(x, y, z) \in G$ với $(x, y) \in D$ và $(y, z) \in D$. Lấy $n$ đủ lớn để cả hai hình vuông cạnh $2^{-n}$ có mật độ ít nhất $\frac34$. Các hình vuông này là $I \times J$ và $J \times K$, với cùng một khoảng nhị phân $J \ni y$.

(c) Với $x \in I$, cho $H_x = \{y : (x, y) \in H\}$ và $d(x) = |J \setminus H_x|$. Theo định lý Fubini, $\int_I d(x) \, dx = |(I \times J) \setminus H| \le \frac14 |I| |J|$. Theo bất đẳng thức Markov, tập các $x \in I$ có $d(x) \ge \frac13 |J|$ có độ đo không lớn hơn $\frac34 |I|$. Cho $I'$ là phần còn lại của $I$, nên $|I'| \ge \frac14 |I|$. Với $x \notin A$, tập $H_x$ rỗng, vì $H \subseteq A^2$, nên $d(x) = |J|$. Do đó $I' \subseteq A$. Theo cùng cách đó, với $H^z = \{y : (y, z) \in H\}$ và $e(z) = |J \setminus H^z|$, tập $K'$ các $z \in K$ có $e(z) < \frac13 |J|$ thỏa mãn $|K'| \ge \frac14 |K|$. Với $x \in I'$ và $z \in K'$, $|J \cap H_x \cap H^z| \ge |J| - d(x) - e(z) > \frac13 |J|$, và trên tập này $p(x, y) \ge \eta$ và $p(y, z) \ge \eta$. Từ $P(x, dy) \ge p(x, y) \, dy$, các hàm đơn giản cho $\int P(x, dy) g(y) \ge \int p(x, y) g(y) \, dy$ với $g \ge 0$ đo được. Vậy với $x \in I'$ và $B$ Borel,
$$ P^2(x, B) \ge \int p(x, y) \int_B p(y, z) \, dz \, dy \ge \int_{B \cap K'} \int_{J \cap H_x \cap H^z} \eta^2 \, dy \, dz \ge \frac13 \eta^2 |J| \, |B \cap K'| . $$
Vậy $I'$ là $(2, \varepsilon, \nu)$-nhỏ với $\varepsilon = \frac13 \eta^2 |J| |K'|$ và $\nu$ là phân phối đều trên $K'$.
:::

::: solution exr:gssc-lean-reversible
Với $A = E$, $\pi P(B) = \int_E P(x, B) \, \pi(dx) = \int_B P(x, E) \, \pi(dx) = \pi(B)$. Đây là @prop:gssc-reversible-invariant. Trong Mathlib, `Kernel.IsReversible κ π` là đẳng thức này giữa các tích phân dưới với mọi $A$ và $B$ đo được, và `Kernel.Invariant κ π` nói rằng `π.bind κ = π`. Định lý `IsReversible.invariant` chứng minh bước này.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] {κ : Kernel α α} [IsMarkovKernel κ]
    {π : Measure α} (h : Kernel.IsReversible κ π) : Kernel.Invariant κ π :=
  h.invariant
```
:::
