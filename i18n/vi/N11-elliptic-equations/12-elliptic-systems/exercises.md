---
title: "Bài tập"
source: content/N11-elliptic-equations/12-elliptic-systems/exercises.md
source_hash: "27c181df"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, nếu không nói gì khác, $U \subset \mathbb{R}^n$ là một tập mở, $n \ge 2$, và các hệ số là những hàm thực, bị chặn và đo được. Các chữ $\omega = \frac{x}{|x|}$ và $r = |x|$ có nghĩa như trong @sec:esy-counterexample.

::: exercise exr:esy-count {level=1}
Lấy $n = N = 3$, và cho $A$ là một ánh xạ tuyến tính trên các ma trận $3 \times 3$.

1. Có bao nhiêu hệ số $A_{ij}^{\alpha\beta}$?
2. Ta có thể chọn tự do bao nhiêu hệ số, nếu $A \xi : \eta = \xi : A \eta$ với mọi $\xi$ và $\eta$?
3. Trong một vật đàn hồi, $A \xi$ là một ma trận đối xứng chỉ phụ thuộc vào $\operatorname{sym} \xi$, và dạng này đối xứng. Vật liệu có bao nhiêu số tự do? Trong @eq:esy-lame-coefficients còn lại bao nhiêu số?
:::

::: exercise exr:esy-rotation-part {level=1}
1. Cho $w \in \mathbb{R}^3$ và $u(x) = w \times x$. Hãy tìm $\nabla u$, $e(u)$ và $\sigma(u)$.
2. Đặt $u(x) = R x - x$ trong mặt phẳng, trong đó $R$ là phép quay góc $\theta$. Hãy tìm $e(u)$. Giá trị khi $\theta = \frac\pi2$ nói gì về @eq:esy-strain?
:::

::: exercise exr:esy-rank-one {level=1}
1. Hãy chứng tỏ rằng $\det(p \otimes q) = 0$ với $p, q \in \mathbb{R}^2$.
2. Hãy chứng tỏ rằng mỗi ma trận $2 \times 2$ có định thức bằng $0$ đều có dạng $p \otimes q$.
3. Hai điều trên nói gì về dạng $|\xi|^2 + t \det \xi$ của @prop:esy-separate? Với những ma trận nào thì dạng này không phụ thuộc vào $t$?
:::

::: exercise exr:esy-hedgehog-power {level=1}
Đặt $u = \frac{x}{|x|}$ trong $\mathbb{R}^n$, $n \ge 3$. Hãy tính $\int_{B_r} |\nabla u|^2 \, dx$ và $E(0, r)$ của @eq:esy-scaled-energy. Hãy kiểm tra kết quả bằng @eq:esy-hedgehog-energy, và tính nó với $n = 4$, trong đó $\omega_4 = \frac{\pi^2}{2}$.
:::

::: exercise exr:esy-separate-proof {level=2}
Hãy chứng minh @prop:esy-separate.

1. Hãy chứng tỏ rằng $|\det \xi| \le \frac12 |\xi|^2$, và tìm các ma trận mà đẳng thức xảy ra.
2. Hãy chứng minh ba phần. Với phần 3, hãy bắt đầu với $u \in C_c^\infty(U; \mathbb{R}^2)$.
:::

::: exercise exr:esy-rigid {level=2}
Một *chuyển động vật rắn* là một trường $u(x) = b + Wx$ với $b \in \mathbb{R}^n$ và một ma trận phản đối xứng $W$.

1. Hãy chứng tỏ rằng $e(u) = 0$ với mỗi chuyển động vật rắn.
2. Hãy chứng tỏ rằng với $u$ trơn và mọi $i, j, k$ ta có $\partial_i \partial_j u^k = \partial_i e_{jk} + \partial_j e_{ik} - \partial_k e_{ij}$, trong đó $e = e(u)$.
3. Giả sử $U$ liên thông, và $u \in H^1(U; \mathbb{R}^n)$ thỏa mãn $e(u) = 0$. Hãy chứng tỏ rằng $u$ là một chuyển động vật rắn.
4. Không gian của mọi chuyển động vật rắn có số chiều bằng bao nhiêu?
:::

::: exercise exr:esy-korn-sharp {level=2}
Giả sử $U \ne \emptyset$.

1. Hãy tìm $u \in C_c^\infty(U; \mathbb{R}^n)$, $u \ne 0$, để đẳng thức xảy ra trong @eq:esy-korn.
2. Hãy chứng tỏ rằng khi $u \in C_c^\infty(U; \mathbb{R}^n)$ thay đổi, $\int |\nabla u|^2 \, dx \, / \int |e(u)|^2 \, dx$ nhận mọi giá trị trong $[1, 2]$ và không nhận giá trị nào khác.
:::

::: exercise exr:esy-triangular {level=2}
Cho $U$ bị chặn, cho $a$ và $b$ là các ma trận thỏa mãn @eq:ewk-elliptic, và cho $c$ là một ma trận $n \times n$ bị chặn bất kỳ. Với $u = (u^1, u^2)$, xét hệ
$$ -\operatorname{div}(a \nabla u^1) = f^1 , \qquad -\operatorname{div}(c \nabla u^1 + b \nabla u^2) = f^2 . $$

1. Hãy chứng tỏ rằng với mỗi $f \in L^2(U; \mathbb{R}^2)$ có đúng một nghiệm yếu $u \in H_0^1(U; \mathbb{R}^2)$, dù $c$ lớn đến đâu.
2. Khi $c$ lớn, điều kiện Legendre có thể sai. Hãy tìm một số $K > 0$ sao cho hệ của $(u^1, \frac1K u^2)$ thỏa mãn điều kiện này.
3. Lấy $f = 0$. Hãy chứng tỏ rằng $u^1$ liên tục Hölder trên các tập con compact của $U$. Hãy chứng tỏ điều tương tự cho $u^2$, nếu các phần tử của $a$ liên tục Hölder.
:::

::: exercise exr:esy-density-curve {level=2}
Gọi $S$ là tập trong @lem:esy-density-set.

1. Đặt $g(x) = |x|^{-a}$ trên $B_1 \subset \mathbb{R}^n$ với $0 < a < n$. Với những $s$ nào thì $S = \{0\}$?
2. Đặt $g(x) = |x_2|^{-a}$ trên $B_1 \subset \mathbb{R}^2$ với $0 < a < 1$. Với những $s \in [0, 2)$ nào thì $S$ là đoạn $\{ x_2 = 0 \}$? Hãy so sánh với bổ đề.
3. Cho $\Gamma \subset U$ là một đường cong có độ dài dương. Hãy chứng tỏ rằng không có $g \in L^1(U)$, $g \ge 0$, nào mà $\limsup_{r \to 0} \frac1r \int_{B_r(x)} g \, dy > 0$ tại mọi điểm $x$ của $\Gamma$.
:::

::: exercise exr:esy-giusti-miranda-proof {level=3}
Lấy $n = N \ge 3$, $u(x) = \omega$ và $B = p I + q \, \omega \otimes \omega$ với các số thực $p$ và $q$.

1. Hãy tính thông lượng $\nabla u + (B : \nabla u) B$ và divergence của nó với $x \ne 0$. Từ đó hãy rút ra @eq:esy-gm-condition.
2. Hãy chứng minh @prop:esy-giusti-miranda.
:::

::: exercise exr:esy-plancherel {level=3}
Giả sử $A$ có các hệ số hằng.

1. Giả sử $U$ khác rỗng, và @eq:esy-garding-constant đúng với mọi $u \in C_c^\infty(U; \mathbb{R}^N)$. Hãy chứng tỏ rằng $A$ thỏa mãn điều kiện Legendre-Hadamard với $a_0$. Hãy thử với $u(x) = \zeta(x) \, p \cos(k q \cdot x)$ và $k \to \infty$.
2. Cho $A$ là ánh xạ @eq:esy-lame-coefficients của lý thuyết đàn hồi. Hãy tính $\int A \nabla u : \nabla u \, dx$ với $u \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ bằng định lý Plancherel. Không dùng @thm:esy-garding, hãy chứng tỏ rằng tích phân này ít nhất là $\min(\mu, \lambda + 2\mu) \int |\nabla u|^2 \, dx$.
:::

::: exercise exr:esy-no-maximum {level=3}
Giả sử $\mu > 0$, $\lambda + 2\mu > 0$ và $\lambda + \mu \ne 0$. Với một số $k$, đặt
$$ u(x) = (1 - |x|^2) \, e_1 + k \, x_1 \, (0, x_2, \dots, x_n) . $$

1. Với $k$ nào thì $u$ thỏa mãn @eq:esy-elasticity với $f = 0$?
2. Hãy chứng tỏ rằng nguyên lý cực đại không đúng với $u^1$ trong $B_1$.
3. Giả sử $n \ge 3$ và $(n - 2) \lambda > 2\mu$. Hãy chứng tỏ rằng $|u(0)|$ lớn hơn giá trị lớn nhất của $|u|$ trên $\partial B_1$.
4. Điều gì xảy ra khi $\lambda + \mu = 0$?
:::

::: exercise exr:esy-diagonal {level=3}
Cho $a$ là một ma trận thỏa mãn @eq:ewk-elliptic trong $U$, và cho $u \in H^1(U; \mathbb{R}^N)$ thỏa mãn $\operatorname{div}(a \nabla u^\alpha) = 0$ trong $U$ với $\alpha = 1, \dots, N$.

1. Với $\varepsilon > 0$, đặt $v = \sqrt{\varepsilon^2 + |u|^2}$. Hãy chứng tỏ rằng $v \in H^1(U)$ nếu $U$ bị chặn, và $-\operatorname{div}(a \nabla v) \le 0$ theo nghĩa yếu. Hãy lấy $\varphi \, \frac{u^\alpha}{v}$ làm hàm thử trong phương trình thứ $\alpha$.
2. Hãy chứng tỏ rằng $|u|$ cũng là một nghiệm dưới, và suy ra $\sup_{B_{R/2}} |u| \le C \, m_2(|u|, B_R)$ với một hằng số không phụ thuộc vào $N$.
3. Giả sử $U$ bị chặn, và $|u| \le K$ trên $\partial U$. Hãy chứng tỏ rằng $|u| \le K$ trong $U$.
4. Chứng minh này dùng việc mọi phương trình có cùng ma trận $a$ ở đâu?
:::

::: exercise exr:esy-harmonic-map {level=3}
1. Cho $u \in H^1(U; \mathbb{R}^N)$ với $|u| = 1$ và $\varphi \in C_c^\infty(U; \mathbb{R}^N)$. Hãy chứng tỏ rằng với $u_t = \frac{u + t\varphi}{|u + t\varphi|}$ ta có $\frac{d}{dt} \int |\nabla u_t|^2 \, dx = 2 \int \nabla u : \nabla \psi \, dx$ tại $t = 0$, trong đó $\psi = \varphi - (u \cdot \varphi) u$ và các tích phân lấy trên giá của $\varphi$. Từ đó hãy rút ra @eq:esy-harmonic-map.
2. Hãy chứng tỏ rằng $u = \frac{x}{|x|}$ thỏa mãn $-\Delta u = |\nabla u|^2 \, u$ với $x \ne 0$.
3. Lấy $n = 3$. Hãy chứng tỏ rằng $\frac{x}{|x|}$ là một ánh xạ điều hòa yếu trong $B_1$.
:::

::: exercise exr:esy-degiorgi {level=4 source=degiorgi1968}
Lấy $n = N \ge 3$ và $B = pI + q \, \omega \otimes \omega$ với các số thực $p$ và $q$.

1. Với những $p$, $q$ và $\gamma < \frac n2$ nào thì $x \, |x|^{-\gamma}$ là một nghiệm yếu của $\operatorname{div} \big( \nabla u + (B : \nabla u) B \big) = 0$ trong $B_1$?
2. Lấy $p = K (n - 2)$ và $q = Kn$ với $K > 0$. Hãy chứng tỏ rằng mỗi số mũ $\gamma \in (0, \frac n2)$ ứng với đúng một $K$. Với những $K$ nào thì nghiệm không bị chặn?
3. Tỉ số $\frac{a_1}{a_0}$ có thể nhỏ đến mức nào đối với một nghiệm không bị chặn của họ này? Hãy so sánh với @rem:esy-close.
4. Hãy đọc bài báo của De Giorgi. Ông viết tích phân biến phân nào, và ông so sánh nó với định lý chính quy nào?
:::

::: exercise exr:esy-giusti-miranda-paper {level=4 source=giustimiranda1968b}
Cho $A(x, z)$ như trong @thm:esy-partial. Bài tập này chứng minh một bước của @lem:esy-small-energy mà không dùng @lem:esy-meyers. Lấy $0 < \tau < \frac14$, và giả sử có các hình cầu $B_{R_k}(x_k) \subset U$ và các nghiệm $u_k$ với $R_k \to 0$, $\varepsilon_k^2 = E(x_k, R_k) \to 0$, $\varepsilon_k > 0$, nhưng $E(x_k, \tau R_k) > K \tau^2 \varepsilon_k^2$, trong đó $E$ ứng với $u_k$.

1. Gọi $m_k$ là giá trị trung bình của $u_k$ trên $B_{R_k}(x_k)$, và đặt $v_k(y) = \frac{1}{\varepsilon_k} \big( u_k(x_k + R_k y) - m_k \big)$. Hàm $v_k$ là nghiệm của hệ nào trong $B_1$? Hãy tính $\int_{B_1} |\nabla v_k|^2 \, dy$.
2. Hãy chứng tỏ rằng một dãy con của $v_k$ hội tụ tới một hàm $v$ trong $L^2(B_1)$, và $v$ là nghiệm của một hệ với hệ số hằng.
3. Hãy suy ra mâu thuẫn khi $K$ đủ lớn, với ngưỡng chỉ phụ thuộc vào $n$, $N$, $a_0$ và $a_1$.
4. Hãy đọc bài báo của Giusti và Miranda. Họ giả sử đại lượng nào nhỏ, và họ thu được kết quả nào về độ đo của tập kỳ dị?
:::

::: exercise exr:esy-residual-compute {level=2 compute=true}
1. Hãy tính phần dư của $x \, |x|^{-p}$ trong hệ của De Giorgi bằng @alg:esy-residual, với $n = 3$, $4$, $5$ và với vài giá trị $p$ giữa $1$ và $\frac n2$. Hãy nhân nó với $|x|^{1+p}$. Ở phía nào của $\gamma$ thì phần dư hướng ra xa $0$?
2. Hãy tìm $\gamma$ bằng phép chia đôi, không dùng công thức @eq:esy-dg-exponent.
3. Hãy thay $B$ bằng $\frac12 B$ và bằng $2B$, và tìm lại các số mũ. Những nghiệm nào không bị chặn?
:::

::: exercise exr:esy-lean-exponent {level=2 lean=true}
Hãy chứng minh bằng Lean rằng số $\gamma = \frac n2 \big( 1 - \frac1s \big)$ với $s > 0$ và $s^2 = (2n - 2)^2 + 1$ thỏa mãn $\gamma (n - \gamma) \big( (2n-2)^2 + 1 \big) = n^2 (n-1)^2$. Ở đây $n$ có thể là số thực bất kỳ.
:::

## Thảo luận

1. Các phương trình đàn hồi không thỏa mãn điều kiện Legendre, vậy mà chúng mô tả những vật có thật. Theo bạn, điều kiện nào là định nghĩa đúng của "eliptic", và cho mục đích nào?
2. Một định lý nói rằng một nghiệm trơn ở ngoài một tập có độ đo không. Điều này có đủ cho một kỹ sư tính ứng suất trong một chi tiết máy không? Bạn còn muốn biết thêm điều gì về tập đó?
3. Trước hết De Giorgi chứng minh một định lý, rồi ông tìm ra ví dụ cho thấy giới hạn của nó. Tiếp theo, bạn muốn thử định lý nào theo cách này?

Dự án: dùng chương trình cho tấm đàn hồi với một cạnh tự do. Hãy để các đỉnh của cạnh phải tự do, kéo chúng sang phải bằng một lực không đổi, và vẽ tấm đã biến dạng như trong @fig:esy-opening. Hãy so sánh bề dày ở giữa với tỉ số Poisson của bài toán phẳng.
