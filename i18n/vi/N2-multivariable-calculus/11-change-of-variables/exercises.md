---
title: Bài tập
source: content/N2-multivariable-calculus/11-change-of-variables/exercises.md
source_hash: "d3ab1946"
translator: agent
reviewed_by: ""
---

::: exercise exr:cov-polar-practice {level=1}
Tính trong tọa độ cực.

1. $\iint_E \frac{dA}{x^2 + y^2}$, trong đó $E$ là hình vành khăn $1 \le x^2 + y^2 \le 4$.
2. $\iint_D \sqrt{x^2 + y^2} \, dA$ trên hình tròn đơn vị $D$.
3. $\int_0^1 \int_0^{\sqrt{1 - x^2}} (x^2 + y^2)^{3/2} \, dy \, dx$. Hãy vẽ miền trước.
:::

::: exercise exr:cov-space-practice {level=1}
Tính trong tọa độ trụ hoặc tọa độ cầu.

1. Thể tích của vật thể nằm giữa paraboloid $z = x^2 + y^2$ và mặt phẳng $z = 4$.
2. $\iiint_B (x^2 + y^2 + z^2) \, dV$ trên quả cầu $B$ bán kính 2 tâm tại gốc tọa độ.
3. $\iiint_H z \, dV$ trên nửa trên $H$ của quả cầu đơn vị, và từ đó suy ra khối tâm của $H$.
:::

::: exercise exr:cov-linear-practice {level=1}
Cho $T$ là hình bình hành với các đỉnh $(0, 0)$, $(2, 1)$, $(3, 3)$ và $(1, 2)$. Hãy viết $T$ dưới dạng ảnh của hình vuông đơn vị qua một ma trận, và tính $\iint_T (x + y) \, dA$.
:::

::: exercise exr:cov-jacobian-practice {level=1}
Tính định thức Jacobi của mỗi ánh xạ.

1. $(u, v) \mapsto (u + v, u - v)$ trên $\mathbb{R}^2$.
2. $(r, \theta) \mapsto (a r \cos\theta, b r \sin\theta)$, trong đó $a, b > 0$.
3. $(u, v) \mapsto (e^u \cos v, e^u \sin v)$ trên $\mathbb{R}^2$. Định thức Jacobi của nó không bao giờ bằng 0. Ánh xạ có phải là đơn ánh trên $\mathbb{R}^2$ không? Nó có phải là đơn ánh trên dải $\mathbb{R} \times (-\pi, \pi)$ không?
:::

::: exercise exr:cov-triangle {level=2}
Cho $T$ là tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$. Tính $\iint_T e^{(x - y)/(x + y)} \, dA$ với các biến mới $u = x - y$, $v = x + y$. Hàm dưới dấu tích phân không xác định tại gốc tọa độ, nhưng nó bị chặn. Trước hết hãy lấy tích phân trên phần của $T$ có $x + y \ge \delta$, rồi cho $\delta \to 0$.
:::

::: exercise exr:cov-rotated-square {level=2}
Cho $R$ là hình vuông với các đỉnh $(\pi, 0)$, $(2\pi, \pi)$, $(\pi, 2\pi)$ và $(0, \pi)$. Tính $\iint_R (x - y)^2 \sin^2(x + y) \, dA$ với các biến mới $u = x - y$ và $v = x + y$.
:::

::: exercise exr:cov-ellipsoid {level=2}
Cho $a, b, c > 0$.

1. Dùng ánh xạ $(r, \theta) \mapsto (ar\cos\theta, \, br\sin\theta)$ để tính diện tích của elip $x^2/a^2 + y^2/b^2 \le 1$, và so sánh với @ex:cov-ellipse.
2. Tìm một ánh xạ từ quả cầu đơn vị lên ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 \le 1$ và tính thể tích của ellipsoid.
3. Cho $A$ là một ma trận đối xứng xác định dương cỡ $2 \times 2$. Chứng minh rằng elip $\mathbf{x} \cdot A\mathbf{x} \le 1$ có diện tích $\pi / \sqrt{\det A}$.
:::

::: exercise exr:cov-ball-mass {level=2}
Một hành tinh là một quả cầu bán kính $R$ có khối lượng riêng giảm từ tâm ra bề mặt theo $\delta(\rho) = \delta_0 (1 - \rho/R)$.

1. Tìm khối lượng $m$ của nó.
2. Tìm mômen quán tính $I$ của nó đối với một trục đi qua tâm, và viết nó dưới dạng $I = k m R^2$. So sánh $k$ với giá trị $\frac25$ ứng với khối lượng riêng không đổi, và giải thích sự khác biệt.
3. Tìm khối tâm của nửa quả cầu đặc $x^2 + y^2 + z^2 \le R^2$, $z \ge 0$, với khối lượng riêng không đổi.
:::

::: exercise exr:cov-half-disc {level=2}
Cho $H$ là nửa hình tròn $x^2 + y^2 \le R^2$, $y \ge 0$.

1. Chứng minh trong tọa độ cực rằng khối tâm của $H$ (với khối lượng riêng không đổi) là $(0, \frac{4R}{3\pi})$.
2. Quay $H$ quanh trục $x$. Nó quét nên quả cầu bán kính $R$. Kiểm tra rằng thể tích của quả cầu bằng $2\pi \bar y A$, trong đó $A$ là diện tích của $H$ và $\bar y$ là độ cao của khối tâm của nó.
3. Cho $D$ là một tập compact đo được Jordan trong nửa mặt phẳng $y \ge 0$, và cho $S$ là vật thể mà $D$ quét nên khi nó quay quanh trục $x$. Dùng tọa độ trụ quanh trục $x$ để chứng minh rằng $v(S) = 2\pi \bar y \, v(D)$. Đây là định lý Pappus.
:::

::: exercise exr:cov-ball-recursion {level=3}
Bài tập này tìm thể tích $\omega_n$ của quả cầu đơn vị trong $\mathbb{R}^n$ theo hai cách nữa.

1. Cắt quả cầu bởi các siêu phẳng $x_n = t$. Chứng minh rằng $\omega_n = \omega_{n-1} W_n$ với $W_n = \int_{-1}^1 (1 - t^2)^{(n-1)/2} \, dt$.
2. Với $t = \sin s$ và các tích phân $\int_0^{\pi/2} \cos^k s \, ds$ của N1, hãy tính $W_n$ và kiểm tra @thm:volume-ball với $n \le 5$.
3. Chứng minh rằng $\omega_n = \pi^{n/2} / \Gamma\big( \frac{n}{2} + 1 \big)$, bằng quy nạp từ @eq:cov-ball-recursion, với $\Gamma(x + 1) = x \, \Gamma(x)$ và $\Gamma(\frac12) = \sqrt\pi$.
4. Cho $g \colon [0, \infty) \to [0, \infty)$ liên tục và giảm đủ nhanh. Thừa nhận công thức $\int_{\mathbb{R}^n} g(\lVert \mathbf{x} \rVert) \, d\mathbf{x} = n\omega_n \int_0^\infty g(r) \, r^{n-1} \, dr$, công thức này nói rằng vỏ cầu bán kính $r$ có diện tích $n \omega_n r^{n-1}$ (@rem:cov-sphere-area). Áp dụng nó cho $g(r) = e^{-r^2}$ cùng với @eq:cov-gauss-standard để tìm $\omega_n$ lần thứ ba.
:::

::: exercise exr:cov-gaussian-matrix {level=3}
1. Tính $\iint_{\mathbb{R}^2} e^{-(2x^2 + 2xy + 5y^2)} \, dA$.
2. Cho $A$ đối xứng xác định dương và $\mathbf{b}$ là một vectơ trong $\mathbb{R}^n$. Hãy bổ sung thành bình phương để chứng minh rằng
$$ \int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x} + \mathbf{b} \cdot \mathbf{x}} \, d\mathbf{x} = \frac{\pi^{n/2}}{\sqrt{\det A}} \, e^{\mathbf{b} \cdot A^{-1}\mathbf{b} / 4} . $$
3. Cho $\mathbf{X}$ có hàm mật độ chuẩn của @sec:cov-gaussian với kỳ vọng $\mathbf{0}$ và ma trận hiệp phương sai $\Sigma$. Chứng minh rằng hàm $\mathbf{t} \mapsto \int e^{\mathbf{t} \cdot \mathbf{x}} \varphi(\mathbf{x}) \, d\mathbf{x}$, trong đó $\varphi$ là hàm mật độ, bằng $e^{\mathbf{t} \cdot \Sigma \mathbf{t} / 2}$.
:::

::: exercise exr:cov-improper {level=3}
1. Chứng minh rằng $\iint_{\mathbb{R}^2} \frac{dA}{(1 + x^2 + y^2)^p}$ hữu hạn khi và chỉ khi $p > 1$, và khi đó hãy tìm giá trị của nó.
2. Với những $p$ nào thì $\iiint_{\mathbb{R}^3} \frac{dV}{(1 + x^2 + y^2 + z^2)^p}$ hữu hạn?
3. Cho $E$ là miền không bị chặn $x \ge 1$, $0 \le y \le x$. Với những $p$ nào thì $\iint_E (x^2 + y^2)^{-p} \, dA$ hữu hạn? Hãy dùng tọa độ cực và so sánh với tích phân trên một hình quạt.
:::

::: exercise exr:cov-ball-monte-carlo {level=2 compute=true}
Ước lượng thể tích $\omega_n$ của quả cầu đơn vị trong $\mathbb{R}^n$ bằng phương pháp Monte Carlo: lấy $N$ điểm phân phối đều trong hình lập phương $[-1, 1]^n$, và nhân tỉ lệ các điểm có $\lVert \mathbf{x} \rVert \le 1$ với $2^n$. Hãy dùng hàm `MonteCarlo` của `examples/N2/cubature` với hàm bằng 1 trên quả cầu và bằng 0 ở những chỗ khác.

1. Với $n = 2, 4, 6, 8, 10, 12$ và $N = 10^6$, hãy lập bảng gồm giá trị ước lượng, sai số chuẩn của nó, giá trị đúng từ @thm:volume-ball, và sai số tương đối.
2. Giải thích vì sao sai số chuẩn tương đối tăng theo $n$, dựa vào tỉ lệ $p = \omega_n / 2^n$ của hình lập phương mà quả cầu chiếm. Trong chiều 20, bạn cần bao nhiêu điểm để có sai số tương đối 10 phần trăm?
:::

::: exercise exr:cov-disc-lean {level=2 lean=true}
Trong Mathlib, `polarCoord` là ánh xạ tọa độ cực dưới dạng một đồng phôi bộ phận của `ℝ × ℝ`, và `integral_comp_polarCoord_symm` là @thm:polar-integral cho tích phân Lebesgue trên toàn mặt phẳng, `∫ p in polarCoord.target, p.1 • f (polarCoord.symm p) = ∫ p, f p`. Tập đích là `Set.Ioi 0 ×ˢ Set.Ioo (-π) π`. Hãy chứng minh trong Lean rằng tích phân trên `ℝ × ℝ` của hàm bằng 1 trên tập `{p | p.1 ^ 2 + p.2 ^ 2 < 1}` và bằng 0 ở những chỗ khác là `π`. Lưu ý rằng chuẩn trên `ℝ × ℝ` trong Mathlib là chuẩn max, nên quả cầu bán kính 1 ở đó là một hình vuông, và ta phải viết hình tròn bằng phương trình của nó.
:::

::: lean exr:cov-disc-lean
:::

::: exercise exr:cov-full-proof {level=4 source=schwartz1954}
Bài tập này hoàn thành chứng minh của @thm:change-of-variables. Công thức với định thức Jacobi bắt nguồn từ Jacobi năm 1841 [@jacobi1841]. Chứng minh dùng các hình lập phương nhỏ và ánh xạ ngược, mà @sec:cov-theorem đi theo, gần với chứng minh mà Schwartz công bố năm 1954 [@schwartz1954].

1. Cho $D$ compact và đo được Jordan, và cho $h$ liên tục trên $D$, được mở rộng bằng 0 bên ngoài $D$. Với một lưới các hình lập phương cạnh $s$, gọi $S_s$ là tổng của $(\sup_C h) \, v(C)$ trên các hình lập phương $C$ của lưới có giao với $D$. Chứng minh rằng $S_s \to \int_D h$ khi $s \to 0$. Hãy xét riêng các hình lập phương nằm trong phần trong của $D$ và các hình lập phương có giao với $\partial D$.
2. Chứng minh rằng $\partial \boldsymbol{\Phi}(D) = \boldsymbol{\Phi}(\partial D)$ với một vi phôi $\boldsymbol{\Phi} \colon U \to V$ và một tập compact $D \subseteq U$.
3. Chứng minh rằng một hình lập phương $C$ và ảnh của nó qua một ma trận $T$ thỏa mãn $v\big( \mathbf{p} + T(C) \big) = |\det T| \, v(C)$ với mỗi vectơ $\mathbf{p}$. Giải thích vì sao một phép tịnh tiến không làm thay đổi thể tích.
4. Viết đầy đủ chứng minh của @thm:change-of-variables, với các kết quả của các phần 1 đến 3, @lem:cov-near-parallelogram và @cor:cov-boundary.
5. Cho $\boldsymbol{\Phi}(u, v) = (u^3, v)$ trên $D = [-1, 1]^2$. Ánh xạ này thuộc lớp $C^1$ và là đơn ánh, nhưng định thức Jacobi của nó bằng 0 trên đường thẳng $u = 0$ nằm trong $D$, nên @thm:change-of-variables không áp dụng được. Hãy kiểm tra rằng @eq:cov-formula vẫn đúng với $f = 1$, và giải thích vì sao @cor:cov-boundary cho ta điều đó với mỗi $f$ liên tục khi ta cắt $D$ làm hai.
:::

## Cùng trao đổi

- Trong một biến, quy tắc đổi biến có thừa số $\varphi'(t)$ cùng với dấu của nó, nhưng định lý đổi biến có $|\det J_{\boldsymbol{\Phi}}|$ không có dấu. Hãy giải thích cho một người bạn vì sao dấu biến mất.
- Ánh xạ $(u, v) \mapsto (e^u \cos v, e^u \sin v)$ có định thức Jacobi không bao giờ bằng 0, nhưng nó không phải là đơn ánh. Nó vi phạm giả thiết nào của định lý, và điều gì sai trong công thức nếu bạn bỏ qua giả thiết đó?
- Quả cầu đơn vị trong $\mathbb{R}^{20}$ chiếm ít hơn một phần mười triệu hình lập phương bao quanh nó. Hãy thảo luận điều này có ý nghĩa gì đối với một máy tính tìm kiếm trong một không gian 20 tham số bằng các điểm ngẫu nhiên.
- Hãy giảng về thừa số $r$ trong $dA = r \, dr \, d\theta$ cho một người chỉ biết tọa độ Descartes, kèm theo hình vẽ một hình chữ nhật cực.
- Một dự án nhỏ: viết một chương trình tính diện tích của một elip, thể tích của một quả cầu và tích phân của $e^{-x^2 - y^2}$ trên một hình tròn bằng phương pháp Monte Carlo. Trình bày kết quả bên cạnh các giá trị đúng của chương này.
