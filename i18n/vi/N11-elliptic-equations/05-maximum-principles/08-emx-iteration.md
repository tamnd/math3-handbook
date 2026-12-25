---
title: "Giữa hai hàm"
source: content/N11-elliptic-equations/05-maximum-principles/08-emx-iteration.md
source_hash: "602c6e77"
translator: agent
reviewed_by: ""
---

## Một phương trình phi tuyến

Một quần thể cá sống trong một cái hồ $U$. Cá bơi ngẫu nhiên khắp nơi, những con tới bờ thì bị mất, và quần thể tăng với tốc độ $\mu (1 - u)$, trong đó $u$ là mật độ. Ở trạng thái dừng
$$ -\Delta u = \mu \, u (1 - u) \ \text{ trong } U , \qquad u = 0 \ \text{ trên } \partial U . $$ {#eq:emx-logistic}
Có một nghiệm dương không? Trong một cái hồ nhỏ, ta dự đoán rằng mọi con cá đều bị mất. Phương trình này không tuyến tính, nhưng ta thường đoán được các hàm nằm dưới và nằm trên một nghiệm.

Cho $f \colon \mathbb{R} \to \mathbb{R}$ là Lipschitz trên các khoảng bị chặn, và cho $U$ bị chặn. Một *nghiệm yếu* của
$$ -\Delta u = f(u) \ \text{ trong } U , \qquad u = 0 \ \text{ trên } \partial U $$ {#eq:emx-semilinear}
là một hàm bị chặn $u \in H_0^1(U)$ sao cho $\int_U \nabla u \cdot \nabla v \, dx = \int_U f(u) \, v \, dx$ với mọi $v \in H_0^1(U)$. Một hàm bị chặn $\underline u \in H^1(U)$ là một *nghiệm dưới yếu* của @eq:emx-semilinear nếu $\underline u \le 0$ trên $\partial U$ và $\int_U \nabla \underline u \cdot \nabla v \, dx \le \int_U f(\underline u) \, v \, dx$ với mọi $v \in H_0^1(U)$ mà $v \ge 0$. Một *nghiệm trên yếu* $\bar u$ thỏa mãn các bất đẳng thức ngược lại.

::: theorem thm:emx-iteration (Một nghiệm giữa một nghiệm dưới và một nghiệm trên)
Cho $U$ bị chặn, cho $f$ là Lipschitz trên các khoảng bị chặn, và cho $\underline u \le \bar u$ là một nghiệm dưới yếu và một nghiệm trên yếu của @eq:emx-semilinear. Khi đó có các nghiệm yếu $u_{\min} \le u_{\max}$ nằm giữa $\underline u$ và $\bar u$, và mỗi nghiệm yếu $u$ với $\underline u \le u \le \bar u$ đều nằm giữa $u_{\min}$ và $u_{\max}$.
:::

::: proof
*Phép lặp.* Cho $J$ là một khoảng bị chặn chứa các giá trị của $\underline u$ và $\bar u$, và cho $K > 0$ là một hằng số Lipschitz của $f$ trên $J$. Hàm $g(s) = f(s) + Ks$ tăng trên $J$, theo nghĩa rộng: $s \le t$ cho $g(s) \le g(t)$. Đặt $u_0 = \underline u$, và cho $u_{k+1} \in H_0^1(U)$ là nghiệm yếu của phương trình tuyến tính
$$ -\Delta u_{k+1} + K u_{k+1} = g(u_k) . $$ {#eq:emx-iterates}
Nghiệm này tồn tại theo @thm:ewk-existence, phần 2, chừng nào $u_k$ còn nhận giá trị trong $J$, vì khi đó $g(u_k)$ bị chặn.

*Các hàm lặp tăng.* Ta chứng tỏ bằng quy nạp rằng $\underline u \le u_k \le u_{k+1} \le \bar u$ hầu khắp nơi. Ta so sánh bằng @cor:emx-solvability, phần 1, với toán tử $-\Delta + K$. Trước hết xét $k = 0$. Theo nghĩa yếu, $-\Delta \underline u + K \underline u \le g(\underline u) = -\Delta u_1 + K u_1$. Trên biên, $\underline u \le u_1$, vì $0 \le (\underline u - u_1)_+ \le \underline u_+ + (u_1)_-$ và vế phải thuộc $H_0^1(U)$ (@prop:esb-zero-rules, các phần 2 và 3). Vậy $u_0 = \underline u \le u_1$. Nếu $u_{k-1} \le u_k$, thì $g(u_{k-1}) \le g(u_k)$, và phép so sánh cho $u_k \le u_{k+1}$. Nếu $u_k \le \bar u$, thì $g(u_k) \le g(\bar u)$. Nghiệm trên thỏa mãn $-\Delta \bar u + K \bar u \ge g(\bar u)$, và $u_{k+1} \le \bar u$ trên $\partial U$ như trước. Vậy $u_{k+1} \le \bar u$.

*Giới hạn.* Dãy $u_k(x)$ tăng và bị chặn với hầu hết mọi $x$, nên nó có một giới hạn $u(x)$. Theo định lý hội tụ bị trội, $u_k \to u$ và $g(u_k) \to g(u)$ trong $L^2(U)$. Với các gradient, ta trừ hai phương trình trong @eq:emx-iterates cho nhau và lấy $u_{k+1} - u_{j+1}$ làm hàm thử:
$$ \lVert \nabla (u_{k+1} - u_{j+1}) \rVert^2 \le \lVert g(u_k) - g(u_j) \rVert \, \lVert u_{k+1} - u_{j+1} \rVert \longrightarrow 0 \qquad (j, k \to \infty) . $$
Vậy $(u_k)$ là một dãy Cauchy trong $H_0^1(U)$, và $u_k \to u$ ở đó. Trong dạng yếu của @eq:emx-iterates, mỗi số hạng đều hội tụ. Kết quả là $-\Delta u + K u = g(u)$, tức là $-\Delta u = f(u)$.

*Nghiệm nhỏ nhất.* Cho $v$ là một nghiệm yếu với $\underline u \le v \le \bar u$. Nếu $u_k \le v$, thì $g(u_k) \le g(v)$, và phép so sánh cho $u_{k+1} \le v$. Vậy $u \le v$, và $u = u_{\min}$. Cũng như vậy, phép lặp từ $u_0 = \bar u$ giảm tới $u_{\max}$.
:::

Đây là **phép lặp đơn điệu**. Số $K$, được cộng vào cả hai vế, không làm thay đổi nghiệm nào, nhưng nó làm cho $g$ tăng. Các hàm $u_{\min}$ và $u_{\max}$ có thể khác nhau.

Các công cụ của N9 cho thấy nghiệm có đạo hàm tới cấp hai.

::: proposition prop:emx-classical (Nghiệm yếu bị chặn là nghiệm cổ điển)
Cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}$, và cho $u \in H^1(U)$ bị chặn với $-\Delta u = f(u)$ trong $U$ theo nghĩa yếu. Khi đó $u$ thuộc lớp $C^2$ trên $U$, sau khi sửa trên một tập có độ đo không, và phương trình đúng tại mỗi điểm.
:::

::: proof
Với $n = 1$, đạo hàm yếu của $u'$ là $-f(u)$, và hai lần lấy tích phân cho kết quả. Cho $n \ge 2$, và cho $\Phi$ là nghiệm cơ bản của @def:pgn-phi.

*Một đạo hàm.* Cho $B$ là một hình cầu với $\bar B \subset U$, đặt $g = f(u)$ trong $B$ và $g = 0$ ở bên ngoài. Khi đó $g$ bị chặn. Đặt $p(x) = \int \Phi(z) g(x - z) \, dz$. Cho $p_j$ là các thế vị của các hàm được làm trơn $g_j \to g$. Ở gần $0$, các hàm $\Phi$ và $\partial_i \Phi$ thuộc $L^s$ với $1 \le s < \frac{n}{n-1}$, và $g_j \to g$ trong $L^q$ với mọi $q < \infty$. Vậy theo @eq:pgn-derivatives và bất đẳng thức Hölder, $p_j$ và $\partial_i p_j$ hội tụ đều trên các tập compact, và $p$ thuộc lớp $C^1$. Theo @thm:pgn-newtonian, $-\Delta p_j = g_j$. Ta nhân với một hàm thử và lấy giới hạn: $-\int p \, \Delta \psi \, dx = \int g \psi \, dx$ với $\psi \in C_c^\infty(B)$. Điều tương tự đúng với $u$. Theo @thm:plp-weyl, hàm $u - p$ điều hòa trong $B$. Vậy $u$ thuộc lớp $C^1$ trong $B$.

*Hai đạo hàm.* Bây giờ $f(u)$ thuộc lớp $C^1$ trong $B$. Cho $\eta \in C_c^\infty(B)$ với $\eta = 1$ trong một hình cầu nhỏ hơn $B'$. Thế vị của $\eta f(u)$ thuộc lớp $C^2$ theo @thm:pgn-newtonian. Như trước, hiệu của nó với $u$ điều hòa trong $B'$. Vậy $u$ thuộc lớp $C^2$ trong $B'$, và $-\Delta u = f(u)$ ở đó.
:::

## Kích thước của hồ

Một bội $\varepsilon \varphi_1$ của hàm riêng thứ nhất là một nghiệm dưới tốt, nếu nó bị chặn.

::: lemma lem:emx-bounded (Hàm riêng thứ nhất bị chặn)
Cho $U$ bị chặn và liên thông, và cho $\varphi_1 > 0$ là hàm riêng thứ nhất. Khi đó $\varphi_1$ bị chặn.
:::

::: proof
Thác triển $\varphi_1$ bằng $0$ thành một hàm trong $H^1(\mathbb{R}^n)$. Cho $\psi \in C_c^\infty(\mathbb{R}^n)$ với $\psi \ge 0$, và đặt $\eta = \min (\varphi_1 / \varepsilon, 1)$ với $\varepsilon > 0$. Khi đó $\psi \eta \in H_0^1(U)$, và $\nabla \varphi_1 \cdot \nabla \eta \ge 0$. Vậy việc lấy $\psi \eta$ làm hàm thử cho $\int \eta \, \nabla \varphi_1 \cdot \nabla \psi \, dx \le \lambda_1 \int \varphi_1 \psi \eta \, dx$. Cho $\varepsilon \to 0$, ta được $\int \nabla \varphi_1 \cdot \nabla \psi \, dx \le \lambda_1 \int \varphi_1 \psi \, dx$.

Do đó mỗi hàm được làm trơn $\phi = \varphi_1 * \rho_j$ thỏa mãn $-\Delta \phi \le \lambda_1 \phi$ trên $\mathbb{R}^n$. Hàm $\phi(x) \, e^{\sqrt{\lambda_1} s}$ của $(x, s) \in \mathbb{R}^{n+1}$ có Laplacian $(\Delta \phi + \lambda_1 \phi) e^{\sqrt{\lambda_1} s} \ge 0$, nên nó điều hòa dưới. Giá trị của nó tại $(x, 0)$ không vượt quá giá trị trung bình của nó trên hình cầu đơn vị. Theo bất đẳng thức Cauchy-Schwarz, $\phi(x) \le C \lVert \phi \rVert_{L^2(\mathbb{R}^n)} \le C \lVert \varphi_1 \rVert$, trong đó $C$ chỉ phụ thuộc vào $n$ và $\lambda_1$. Cho $j \to \infty$, cùng cận đó đúng với $\varphi_1$ hầu khắp nơi.
:::

::: proposition prop:emx-logistic (Phương trình logistic)
Cho $U$ bị chặn và liên thông, và cho $\mu > 0$. Bài toán @eq:emx-logistic có một nghiệm yếu $u \ge 0$, $u \ne 0$, khi và chỉ khi $\mu > \lambda_1$. Một nghiệm như vậy thuộc lớp $C^2$ trên $U$, và $0 < u < 1$.
:::

::: proof
*$\mu$ nhỏ.* Theo @prop:psv-first, hàm riêng thứ nhất không có không điểm trong $U$, và ta chọn $\varphi_1 > 0$. Cho $u \ge 0$ là một nghiệm yếu. Ta lấy $\varphi_1$ làm hàm thử trong phương trình của $u$, và lấy $u$ làm hàm thử trong phương trình của $\varphi_1$. Điều này cho
$$ \lambda_1 \int_U u \varphi_1 \, dx = \int_U \nabla u \cdot \nabla \varphi_1 \, dx = \mu \int_U u \varphi_1 \, dx - \mu \int_U u^2 \varphi_1 \, dx . $$ {#eq:emx-logistic-test}
Nếu $u \ne 0$, thì tích phân cuối dương, và $(\mu - \lambda_1) \int_U u \varphi_1 \, dx > 0$. Vậy $\mu > \lambda_1$.

*$\mu$ lớn.* Cho $\mu > \lambda_1$. Hằng số $\bar u = 1$ là một nghiệm trên, vì $f(1) = 0$ và $1 \ge 0$ trên $\partial U$. Đặt $\underline u = \varepsilon \varphi_1$. Với $\varepsilon > 0$ nhỏ, theo @lem:emx-bounded ta có $\varepsilon \varphi_1 \le 1 - \frac{\lambda_1}{\mu}$, và khi đó $\lambda_1 \varepsilon \varphi_1 \le \mu \, \varepsilon \varphi_1 (1 - \varepsilon \varphi_1)$. Vậy $\varepsilon \varphi_1 \in H_0^1(U)$ là một nghiệm dưới. Theo @thm:emx-iteration có một nghiệm $u$ với $\varepsilon \varphi_1 \le u \le 1$.

*Các cận.* Cho $u \ge 0$, $u \ne 0$ là một nghiệm yếu. Hàm thử $(u - 1)_+ \in H_0^1(U)$ cho $\lVert \nabla (u - 1)_+ \rVert^2 = \mu \int_U u (1 - u) (u - 1)_+ \, dx \le 0$. Vậy $u \le 1$. Theo @prop:emx-classical, $u$ thuộc lớp $C^2$. Ta có $-\Delta u \ge 0$ và $u \ge 0$, nên $u > 0$ theo @cor:emx-positive. Hàm $w = 1 - u \ge 0$ thỏa mãn $-\Delta w + \mu u \, w = 0$. Vậy $w > 0$, hoặc $w = 0$ trong $U$. Trường hợp thứ hai không thể xảy ra, vì hằng số $1$ không thuộc $H_0^1(U)$.
:::

Trong một đĩa bán kính $r$ ta có $\lambda_1 = 5.783 / r^2$. Vậy đàn cá sống sót khi và chỉ khi $r > 2.405 / \sqrt\mu$. Nghiệm dương cũng là duy nhất (@exr:emx-logistic-unique).

::: example ex:emx-logistic (Cá trong một con kênh)
Trên $U = (0, 1)$ cho $\mu = 20 > \pi^2$. Một nghiệm dưới là $\varepsilon \sin \pi x$ với $\varepsilon \le 1 - \frac{\pi^2}{20} = 0.5065$, và một nghiệm trên là $1$. Trên $[0, 1]$ hàm $f(s) = 20 s (1 - s)$ có đạo hàm $20 - 40 s$, nên $K = 20$ là một hằng số Lipschitz. Giới hạn của các hàm lặp trong @fig:emx-iteration có giá trị $0.5887$ ở chính giữa.
:::

::: figure fig:emx-iteration {fig=n11-emx-iteration width=0.95}
Các hàm lặp của @eq:emx-iterates cho $-u'' = 20 u (1 - u)$ trên $(0, 1)$ với $K = 20$. (a) Từ $u_0 = 0.1 \sin \pi x$ chúng tăng. Các đường cong ứng với $k = 0, 2, 4, 6, 8$, và giới hạn là đường nét đứt. (b) Từ $u_0 = 1$ chúng giảm. Các đường cong ứng với $k = 0, 1, 2, 4, 8$.
:::

::: pitfall pit:emx-order (Thứ tự là cần thiết)
Trên $U = (0, 1)$ cho $f(s) = 9\pi^2 s + 1$. Không có nghiệm: hàm thử $\sin 3\pi x$ sẽ cho $0 = \int_0^1 \sin 3\pi x \, dx = \frac{2}{3\pi}$. Nhưng $0$ là một nghiệm dưới, và $\bar u = -\frac{9}{8\pi^2} \big( \cos \frac{4\pi}3 (x - \tfrac12) + \tfrac12 \big)$ là một nghiệm trên. Nó bằng $0$ tại cả hai đầu, và $-\bar u'' - 9\pi^2 \bar u \ge 1$, vì cosin ít nhất là $-\frac12$. Ở đây $\bar u < 0$ trong $U$, tức là thứ tự sai.
:::

::: check chk:emx-iteration
1. Vì sao trong chứng minh không được lấy $K = 0$ với $f(s) = 20 s (1 - s)$?
2. Hãy tìm một nghiệm dưới là hằng số và một nghiệm trên là hằng số của $-\Delta u = 1 - u^3$ trong $U$ với $u = 0$ trên $\partial U$. Điều gì suy ra từ đó?
3. Với $\mu < 0$, chứng minh phần thứ nhất của @prop:emx-logistic không còn đúng. Nó sai ở đâu? Khi đó $f$ có dấu nào với $u > 1$?
4. Cho $u$ là nghiệm của @eq:emx-logistic với $\mu = 20$ trên $(0, 1)$. Hãy chứng tỏ rằng $u$ là một nghiệm dưới với mỗi $\mu$ lớn hơn. Điều này nói gì về các nghiệm?
:::
