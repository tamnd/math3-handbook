---
title: "Bài tập"
source: content/N12-spectral-theory/09-min-max/exercises.md
source_hash: "88b72c7b"
translator: agent
reviewed_by: ""
---

::: exercise exr:mmax-interval-trial {level=1}
Cho $A$ là toán tử Laplace Dirichlet của $(0, 1)$, với dạng $q(u) = \lVert u' \rVert^2$ trên $H_0^1(0, 1)$ và $\mu_1 = \pi^2$. Tính thương Rayleigh của $u(x) = x(1 - x)$ và của $u(x) = \sin \pi x + b \sin 3\pi x$, và giải thích vì sao cả hai ít nhất là $\pi^2$.
:::

::: exercise exr:mmax-two-dimensional {level=1}
Cho $L \subset Q(A)$ có số chiều $2$. Chứng minh từ @eq:mmax-mu rằng $\mu_2(A)$ không quá giá trị lớn nhất của $q(u)/\lVert u \rVert^2$ trên $L$. Với toán tử Laplace Dirichlet của $(0, 1)$ và không gian sinh bởi $x(1 - x)$ và $x(1 - x)(1 - 2x)$, chứng minh rằng giá trị này là $42$, và so sánh với $4\pi^2$.
:::

::: exercise exr:mmax-intervals {level=1}
Cho $(a, b) \subset (c, d)$. Chứng minh rằng phép mở rộng bằng $0$ đưa $H_0^1(a, b)$ vào $H_0^1(c, d)$ và giữ nguyên dạng, và kiểm tra phần 2 của @cor:mmax-monotone với các trị riêng $\pi^2 k^2 / (b - a)^2$.
:::

::: exercise exr:mmax-square-count {level=1}
Với toán tử Laplace Dirichlet của hình vuông đơn vị, chứng minh rằng $N(\lambda)$ là số các cặp số nguyên $j, k \ge 1$ với $j^2 + k^2 < \lambda / \pi^2$. Tính $N(100)$ và $N(200)$, và so sánh chúng với $\lambda / (4\pi)$.
:::

::: exercise exr:mmax-core {level=2}
@prop:mmax-core cần một lõi của dạng, không chỉ một không gian con trù mật. Cho $A = -\Delta_{(0,1)}^N$ là toán tử Laplace Neumann của $(0, 1)$, với dạng $\lVert u' \rVert^2$ trên $H^1(0, 1)$ và các trị riêng $\pi^2 (k - 1)^2$, và cho $C = C_c^\infty(0, 1)$, tập này trù mật trong $L^2(0, 1)$.

1. Chứng minh rằng vế phải của @prop:mmax-core với $C$ này là $\pi^2 k^2$, nên công thức không đúng.
2. Tìm bước trong chứng minh của @prop:mmax-core không còn đúng với $C$ này, và chứng minh rằng $C$ không phải là một lõi của dạng của $A$.
:::

::: exercise exr:mmax-monotone {level=2}
Chứng minh @cor:mmax-monotone. Với phần 1, dùng @prop:mmax-core cho $A'$, và @eq:mmax-mu cho $A$ trên các không gian con của một lõi của dạng $q'$. Với phần 2, chứng minh rằng phép mở rộng bằng $0$ đưa $Q_U$ vào $Q_V$ và giữ nguyên dạng.
:::

::: exercise exr:mmax-ritz {level=2}
Chứng minh @prop:mmax-ritz. Dùng @eq:mmax-mu cho $A$ trên không gian sinh bởi $k$ vectơ riêng đầu tiên của $h$, và @thm:man-courant-fischer cho các phép nén của $A$ xuống $L$ và xuống $L'$.
:::

::: exercise exr:mmax-hydrogen {level=2}
Cho $H = -\Delta - 1/|x|$ trên $\mathbb{R}^3$.

1. Kiểm tra ba tích phân cho $u_a = e^{-a|x|^2/2}$ trong @ex:mmax-gaussian.
2. Với $u = e^{-b|x|}$, $b > 0$, thuộc $H^1(\mathbb{R}^3) = Q(H)$, chứng minh rằng $q(u)/\lVert u \rVert^2 = b^2 - b$. Tìm $b$ tốt nhất, và chứng minh rằng $e^{-|x|/2}$ là một hàm riêng của $H$ với trị riêng $-\frac14$.
:::

::: exercise exr:mmax-triangle {level=2}
Cho $S = (0, 1)^2$ và cho $T = \{ (x, y) \in S : y < x \}$.

1. Chứng minh rằng $\mu_k(-\Delta_T) \ge \mu_k(-\Delta_S)$ với mọi $k$.
2. Chứng minh rằng $\sin \pi j x \sin \pi k y - \sin \pi k x \sin \pi j y$ với $j > k \ge 1$ bằng $0$ trên $\partial T$ và là một hàm riêng của $-\Delta_T$.
3. Mở rộng $u \in Q_T$ lên $S$ bằng $u(y, x) = -u(x, y)$. Dùng nguyên lý min-max trên các hàm phản đối xứng của $Q_S$ để chứng minh rằng $\mu_1(-\Delta_T) = 5\pi^2$.
:::

::: exercise exr:mmax-temple {level=3}
Dạng hai phía sau đây của @thm:mmax-temple là của Kato. Cho $A$ tự liên hợp, cho $u \in D(A)$ với $\lVert u \rVert = 1$, $e = \langle u, A u \rangle$ và $\delta^2 = \lVert A u \rVert^2 - e^2$, và cho $\alpha < e < \beta$ với $\sigma(A) \cap (\alpha, \beta) = \{ \mu \}$.

1. Lấy tích phân của $(t - \alpha)(t - \beta)$ theo $\mu_u$, và chứng minh rằng $\mu_u((\alpha, \beta)) > 0$ nếu $\delta^2 < (e - \alpha)(\beta - e)$.
2. Lấy tích phân của $(t - \mu)(t - \beta)$ và $(t - \mu)(t - \alpha)$, và chứng minh rằng $e - \frac{\delta^2}{\beta - e} \le \mu \le e + \frac{\delta^2}{e - \alpha}$.
3. Chứng minh rằng @thm:mmax-temple là trường hợp $\alpha < \inf \sigma(A)$ của bất đẳng thức bên trái.
:::

::: exercise exr:mmax-square-well {level=3}
Cho $H_\lambda = -\frac{d^2}{dx^2} - \lambda \mathbf{1}_{(-1, 1)}$ với $\lambda > 0$.

1. Với $j \ge 1$, đặt $\varphi_j(x) = \sin(j\pi(x + 1)/2)$ trên $(-1, 1)$ và bằng $0$ ở bên ngoài. Dùng @lem:mmax-glazman để chứng minh rằng $N(0, H_\lambda)$ ít nhất là số các $j \ge 1$ với $j\pi/2 < \sqrt\lambda$.
2. Chứng minh rằng một trị riêng âm $-\kappa^2$ có một hàm riêng chẵn với $k \tan k = \kappa$ hoặc một hàm riêng lẻ với $-k \cot k = \kappa$, trong đó $k^2 + \kappa^2 = \lambda$ và $0 < k < \sqrt\lambda$.
3. Từ đó suy ra rằng số trị riêng âm của $H_\lambda$ bằng đúng số các số nguyên $j \ge 0$ với $j\pi/2 < \sqrt\lambda$, và so sánh với phần 1.
:::

::: exercise exr:mmax-weak-existence {level=3}
Cho $V$ thực và bị chặn với $\int |V| \, dx < \infty$ và $c = -\int V \, dx > 0$, không giả thiết gì về $\int |x| |V| \, dx$. Dùng hàm thử $e^{-\varepsilon |x|}$ và định lý hội tụ bị trội để chứng minh rằng $H_\lambda = -\frac{d^2}{dx^2} + \lambda V$ có một trị riêng âm với mọi $\lambda > 0$, và rằng $\mu_1(H_\lambda) \le -\frac{\lambda^2 c^2}{4} + o(\lambda^2)$ khi $\lambda \to 0$.
:::

::: exercise exr:mmax-two-dimensions {level=3 source=simon1976}
Trong hai chiều, một giếng yếu cũng có trạng thái liên kết, nhưng năng lượng nhỏ theo hàm mũ [@simon1976]. Cho $V$ thực và bị chặn, có giá trong hình tròn đơn vị, và $c = -\int V \, dx > 0$, và cho $H = -\Delta + \lambda V$ trên $H^2(\mathbb{R}^2)$ với $\lambda > 0$.

1. Chứng minh rằng $\sigma_{ess}(H) = [0, \infty)$.
2. Với $R > 1$, đặt $\varphi = 1$ trên $|x| \le 1$, $\varphi = 1 - \log |x| / \log R$ trên $1 \le |x| \le R$ và $\varphi = 0$ ở bên ngoài. Chứng minh rằng $\varphi \in H^1(\mathbb{R}^2)$ với $\lVert \nabla \varphi \rVert^2 = 2\pi / \log R$, và rằng $\lVert \varphi \rVert^2 \le \pi R^2$.
3. Chọn $R$ để chứng minh rằng $H$ có một trị riêng âm $E \le -\frac{\lambda c}{2\pi} e^{-8\pi/(\lambda c)}$.
4. Vì sao hàm thử $e^{-\varepsilon |x|}$ của @prop:mmax-weak-coupling không dùng được ở đây?
:::

::: exercise exr:mmax-weyl-box {level=3}
Cho $R = (0, a) \times (0, b)$.

1. Chứng minh rằng cả $N(\lambda, -\Delta_R)$ và $N(\lambda, -\Delta_R^N)$ đều bằng $\frac{ab}{4\pi} \lambda + O(\sqrt\lambda)$, bằng cách đếm các điểm của một lưới trong một phần tư hình elip.
2. Cho $U$ là phần trong của một hợp hữu hạn các hình vuông đóng cạnh $2^{-j}$ của lưới $2^{-j} \mathbb{Z}^2$. Dùng @thm:mmax-bracketing để chứng minh rằng $N(\lambda, -\Delta_U) / \lambda \to |U| / (4\pi)$ khi $\lambda \to \infty$.
3. Cho $U$ mở và bị chặn, và giả sử tổng diện tích của các hình vuông của lưới $2^{-j} \mathbb{Z}^2$ cắt $\partial U$ dần tới $0$. Chứng minh rằng $N(\lambda, -\Delta_U) / \lambda \to |U| / (4\pi)$. Đây là định luật Weyl, chưa có số hạng tiếp theo của @eq:eei-weyl-two.
:::

::: exercise exr:mmax-fischer1905 {level=4 source=fischer1905}
Fischer [@fischer1905] và Courant [@courant1920] cũng dùng một dạng max-min của nguyên lý. Cho $A$ là một toán tử tự liên hợp bị chặn dưới, với dạng $q$.

1. Chứng minh rằng với mọi $k \ge 1$
$$ \mu_k(A) = \sup_{y_1, \ldots, y_{k-1} \in \mathcal{H}} \ \inf \Big\{ \frac{q(u)}{\lVert u \rVert^2} : u \in Q(A) , \ u \ne 0 , \ u \perp y_1, \ldots, y_{k-1} \Big\} . $$
Với "$\ge$", lấy giao của một không gian con $k$ chiều với phần bù trực giao của các $y_j$. Với "$\le$", lấy các vectơ riêng làm các $y_j$, hoặc dùng $E((-\infty, \mu_k - \varepsilon))$ nếu không có đủ vectơ riêng.
2. Cho $\mu_k(A; z_1, \ldots, z_m)$ là giá trị min-max của @eq:mmax-mu trên các không gian con của $Q(A) \cap \{ z_1, \ldots, z_m \}^\perp$. Chứng minh rằng $\mu_k(A) \le \mu_k(A; z_1, \ldots, z_m) \le \mu_{k+m}(A)$.
:::

::: exercise exr:mmax-temple1928 {level=4 source=temple1928}
Temple [@temple1928] nhận thấy rằng không thể cải thiện cận của ông với cùng dữ liệu ấy. Giữ các ký hiệu của @thm:mmax-temple.

1. Cho $\nu$ là một trị riêng. Chứng minh rằng bất đẳng thức bên trái trong @eq:mmax-temple trở thành đẳng thức khi $u$ nằm trong không gian sinh bởi một vectơ riêng ứng với $\mu_1$ và một vectơ riêng ứng với $\nu$.
2. Cho trước các số $e < \nu$ và $s > e^2$. Chứng minh rằng có một độ đo xác suất trên $\{ \mu_1 \} \cup [\nu, \infty)$ với mômen bậc nhất $e$ và mômen bậc hai $s$ khi và chỉ khi $e - (s - e^2)/(\nu - e) \le \mu_1 < e$.
3. Từ đó suy ra rằng không có cận dưới nào của $\mu_1$ chỉ phụ thuộc vào $e$, $\lVert A u \rVert^2$ và $\nu$ mà tốt hơn cận Temple.
:::

::: exercise exr:mmax-compute-quartic {level=2 compute=true}
Dùng `Quartic` của `examples/N12/minmax`, tính các cận Rayleigh-Ritz và Temple cho $-\frac{d^2}{dx^2} + x^4$ với $n = 2, 4, \ldots, 30$ hàm Hermite. Tìm $n$ nhỏ nhất có cận dưới dương và $n$ nhỏ nhất mà hai cận khớp nhau với sai số $10^{-5}$. Sau đó dùng `Temple` với giá trị đúng $\mu_2 = 3.7996730298$ thay cho `Nu`, và đo xem cận dưới tốt lên bao nhiêu.
:::

::: exercise exr:mmax-lean-top {level=2 lean=true}
Cho `E` là một không gian có tích trong thực, hữu hạn chiều và không tầm thường, và `T : E →ₗ[ℝ] E` với `T.IsSymmetric`. Đây là trị riêng lớn nhất của @thm:man-courant-fischer. Chứng minh bằng Lean với Mathlib rằng cận trên đúng của `⟪T x, x⟫ / ‖x‖ ^ 2` trên các `x ≠ 0` là một trị riêng của `T`, dùng `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional`.
:::

## Cùng trao đổi

- Giải thích vì sao mọi hàm thử đều cho một cận trên, trong khi một cận dưới cần biết điều gì đó về toàn bộ phổ.
- Hàm Gauss lệch $15$ phần trăm so với năng lượng trạng thái cơ bản của hiđrô và $2$ phần trăm so với năng lượng trạng thái cơ bản của dao động tử bậc bốn. Điều gì trong hình dạng của hàm riêng đúng quyết định việc này?
- Vì sao một giếng yếu có trạng thái liên kết trong một chiều và hai chiều nhưng không có trong ba chiều? Liên hệ câu trả lời với bất đẳng thức Hardy.
- Dự án: dùng @thm:mmax-bracketing với $3 \cdot 4^j$ hình vuông để tính các cận trên và cận dưới của $N(\lambda, -\Delta_U)$ cho hình chữ L, và xem $N(\lambda)/\lambda$ tiến tới $\frac{3}{4\pi}$ nhanh đến mức nào.
