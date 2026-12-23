---
title: "Bài tập"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/exercises.md
source_hash: "3f0d3b42"
translator: agent
reviewed_by: ""
---

Ở đây $C$ là tập Cantor bỏ phần ba ở giữa, và trong các bài tập về $C$ ta có $s = \log 2 / \log 3$.

::: exercise exr:hcov-omega {level=1}
Tính $\omega_n$ với $n = 1, \dots, 5$ từ @eq:hcov-omega, với $\Gamma(\frac12) = \sqrt\pi$ và $\Gamma(x + 1) = x \Gamma(x)$. Chứng tỏ rằng $\omega_{n+2} = \frac{2\pi}{n+2} \, \omega_n$.
:::

::: exercise exr:hcov-polygon {level=1}
Cho $P \subset \mathbb{R}^2$ là một đa giác đóng cùng với phần trong của nó, có diện tích $a > 0$ và có tổng độ dài các cạnh là $\ell$. Tìm $\mathcal{H}^s(\partial P)$ và $\mathcal{H}^s(P)$ với $s = 1$ và $s = 2$.
:::

::: exercise exr:hcov-reuleaux-ratio {level=1}
1. Diện tích của tam giác Reuleaux bằng bao nhiêu phần trăm diện tích của hình tròn có cùng đường kính?
2. So sánh độ dài của hai đường biên.
:::

::: exercise exr:hcov-half-disc {level=1}
Cho $H = \{ (x, y) : x^2 + y^2 \le 1, \ y \ge 0 \}$. Tìm kết quả của phép đối xứng hóa Steiner tập $H$ theo các hướng $(1, 0)$ và $(0, 1)$, cùng với diện tích và đường kính của chúng.
:::

::: exercise exr:hcov-besicovitch-line {level=2}
Cho $A \subset \mathbb{R}$ là một tập hữu hạn, và cho mỗi điểm của $A$ là tâm của một đoạn.

1. Chọn ít đoạn nhất có thể trong số này mà vẫn phủ $A$. Chứng tỏ rằng không điểm nào nằm trong ba đoạn đã chọn.
2. Suy ra rằng hai họ gồm các đoạn rời nhau là đủ.
3. Tìm một ví dụ với hai điểm mà một họ là không đủ.
:::

::: exercise exr:hcov-unbounded {level=2}
Cho $A = \{ 1, 2, 3, \dots \}$, và cho $\mathcal{F}$ là họ các đoạn $[0, 2k]$ với $k \in A$.

1. Chứng tỏ rằng không thể phủ $A$ bằng hữu hạn họ gồm các đoạn rời nhau của $\mathcal{F}$.
2. Điều gì xảy ra trong @thm:hcov-besicovitch nếu $A$ bị chặn còn các bán kính thì không?
:::

::: exercise exr:hcov-jung {level=2}
Cho $A \subset \mathbb{R}^n$ là một tập có đường kính $1$, lồi hoặc không lồi. Ta chứng minh rằng $A$ nằm trong một hình cầu đóng bán kính $\sqrt{n / (2n + 2)}$. Gọi $K$ là bao đóng của $A$.

1. Chứng tỏ rằng có một hình cầu đóng chứa $K$ với bán kính $\varrho$ nhỏ nhất. Hãy tịnh tiến tâm của nó về $0$.
2. Chứng tỏ rằng $0$ là một tổ hợp lồi $\sum_{i=1}^m \lambda_i x_i$ của các điểm $x_i \in K$ với $|x_i| = \varrho$ và $m \le n + 1$.
3. Tính $\sum_i \lambda_i |x_i - x_k|^2$ rồi kết luận.
4. Chứng tỏ rằng bán kính này là tốt nhất có thể.
:::

::: exercise exr:hcov-isodiametric-equality {level=2}
Cho $K \subset \mathbb{R}^n$ là một tập compact và lồi có $\operatorname{diam} K = 2$ và $|K| = \omega_n$. Ta chứng minh rằng $K$ là một hình cầu.

1. Giả sử $K^s$ là hình cầu đơn vị đóng quanh $0$ với một hướng $e$. Với $x \in e^\perp$, $|x| \le 1$, gọi $c(x)$ là trung điểm của dây cung $K_x$. Chứng tỏ rằng $c(x) = c(-x)$.
2. Chứng tỏ rằng $2 |c(x) - c(z)| \, (H(x) + H(z)) \le |x - z|^2 + (H(x) - H(z))^2$ với $H(x) = \sqrt{1 - |x|^2}$, và suy ra rằng $c$ là hằng số.
3. Đi ngược lại qua $n$ phép đối xứng hóa trong chứng minh của @thm:hcov-isodiametric.
:::

::: exercise exr:hcov-line-density {level=2}
Cho $L \subset \mathbb{R}^2$ là một đường thẳng và $\mu = \mathcal{H}^1 \llcorner L$.

1. Tìm $\Theta^s(\mu, x)$ với mọi $x \in \mathbb{R}^2$ và mọi $s \ge 0$.
2. Cho $x$ cách $L$ một khoảng $a > 0$. Với những $r$ nào thì $\mu(\overline{B}(x, r)) > \frac12 \cdot 2r$?
:::

::: exercise exr:hcov-different-densities {level=2}
Cho $\mu = \mathcal{H}^s \llcorner C$. Chứng tỏ rằng $\Theta_*^s(\mu, x) < \Theta^{*s}(\mu, x)$ với mọi $x \in C$. Trước hết hãy xét các đầu mút của các đoạn trong cách xây dựng.
:::

::: exercise exr:hcov-spherical-segment {level=2}
1. Chứng tỏ trực tiếp từ các định nghĩa rằng $\mathcal{S}^1(E) = \mathcal{H}^1(E)$ với một đoạn thẳng $E \subset \mathbb{R}^n$.
2. Cho $V \subset \mathbb{R}^n$ là một không gian con tuyến tính có số chiều $m \ge 1$. Chứng tỏ rằng $\mathcal{S}^m(A) = \mathcal{H}^m(A)$ với mọi $A \subset V$.
:::

::: exercise exr:hcov-lost-mass {level=2}
1. Trên $\Omega = (0, 1)$, cho $\mu_j$ có mật độ $j \, 1_{(0, 1/j)}$. Tìm giới hạn yếu-sao trong $\Omega$. Giới hạn trong $\mathbb{R}$ là gì?
2. Cho $\mu_j \to \mu$ là các độ đo Radon hội tụ yếu-sao có giá trị trong $[0, \infty)$ trên một tập mở $\Omega$. Giả sử với mỗi $\varepsilon > 0$ có một tập compact $K \subset \Omega$ sao cho $\mu_j(\Omega \setminus K) \le \varepsilon$ với mọi $j$. Chứng tỏ rằng $\mu_j(\Omega) \to \mu(\Omega)$.
:::

::: exercise exr:hcov-greedy-random {level=2 compute=true}
1. Chạy @alg:hcov-greedy trên $m$ hình tròn ngẫu nhiên có tâm trong hình vuông đơn vị và bán kính nằm giữa $0$ và $0.1$, với $m = 100$, $1000$ và $10000$. Bạn cần bao nhiêu họ?
2. Trong bước 1, hãy đặt các hình tròn nhỏ nhất lên trước, và lấy các hình tròn bán kính $3^{-j}$ quanh $(3^{-j}, 0)$ với $j = 1, \dots, m$. So sánh hai thứ tự.
:::

::: exercise exr:hcov-counting {level=2}
Cho $\lambda$ là độ đo Lebesgue và $\kappa$ là độ đo đếm trên các tập Borel của $\mathbb{R}$.

1. Chứng tỏ rằng $\kappa(B) = 0$ kéo theo $\lambda(B) = 0$.
2. Chứng tỏ rằng không có hàm Borel $f \ge 0$ nào thỏa mãn $\lambda(B) = \int_B f \, d\kappa$ với mọi $B$.
3. Độ đo $\kappa$ vi phạm giả thiết nào của @thm:radn-radon-nikodym và của @thm:hcov-differentiation?
:::

::: exercise exr:hcov-cantor-densities {level=3}
Cho $\mu = \mathcal{H}^s \llcorner C$. Khi đó $\mu(C) = \omega_s 2^{-s}$ theo @ex:hcov-cantor-value.

1. Chứng tỏ rằng $\Theta^{*s}(\mu, x) \ge 2^{-s} = 0.6458$ với mọi $x \in C$, và đẳng thức xảy ra tại $x = 0$.
2. Chứng tỏ rằng $\Theta^{*s}(\mu, x) \le (\frac34)^s = 0.8340$ với mọi $x \in C$.
3. Chứng tỏ rằng đẳng thức ở phần 2 xảy ra với $\mu$-hầu hết mọi $x$.
4. Từ @thm:hcov-density-comparison, ta được những cận nào giữa $\mu(C)$ và $\mathcal{H}^s(C)$? Ở đây hai số bằng nhau. Có phải cả hai hằng số đều là $1$ không?
:::

::: exercise exr:hcov-cubes {level=3}
Đặt $Q(x, r) = x + [-r, r]^n$, và cho $\mu$ và $\nu$ là các độ đo Radon trên một tập mở $\Omega \subset \mathbb{R}^n$.

1. Chứng tỏ rằng @thm:hcov-besicovitch đúng cho các hình lập phương $Q(x, r)$, với cùng số $9^n$.
2. Chứng tỏ rằng $\lim_{r \to 0} \nu(Q(x, r)) / \mu(Q(x, r)) = D_\mu \nu(x)$ với $\mu$-hầu hết mọi $x$.
:::

::: exercise exr:hcov-lean {level=3 lean=true}
Trong Mathlib, độ đo `μH[d]` không có hằng số, và kiểu `Fin 2 → ℝ` có khoảng cách $\max_i |x_i - y_i|$.

1. Chứng minh trong Lean rằng `μH[2]` trên kiểu này là thể tích. Vì sao không có nhân tử nào xuất hiện?
2. Chứng minh trong Lean rằng $\omega_2 2^{-2} = \frac\pi4$ cho công thức @eq:hcov-omega.
:::

::: exercise exr:hcov-many-balls {level=4 source=furediloeb1994}
Giả sử phần 1 của @thm:hcov-besicovitch đúng trong $\mathbb{R}^n$ với một số $N(n)$. Ta chứng minh $N(n) \ge (2/\sqrt3)^n$. Cho $P$ là một tập các điểm trên mặt cầu đơn vị cách nhau những khoảng lớn hơn $1$, với nhiều điểm nhất có thể.

1. Chứng tỏ rằng $N(n) \ge \kappa$, trong đó $\kappa$ là số điểm của $P$. Hãy xét các hình cầu đơn vị đóng có tâm trong $P$.
2. Chứng tỏ rằng với mỗi điểm của mặt cầu có một $p \in P$ sao cho từ $0$ hai điểm được nhìn dưới một góc không quá $60$ độ.
3. Chứng tỏ rằng phần của hình cầu đơn vị trong hình nón $60$ độ quanh $p$ nằm trong một hình cầu bán kính $\frac{\sqrt3}2$, rồi kết luận.
:::

## Cùng trao đổi

1. Bạn đo diện tích của một đất nước bằng các viên gạch nhỏ. Bạn chọn hình dạng nào nếu chỉ tính số viên gạch, và hình dạng nào nếu chỉ tính các đường kính?
2. Định lý Besicovitch không đúng cho các hình cầu không có tâm trong $A$. Ở đâu trong chương này ta cần các hình cầu mà ta không biết tâm của chúng?
3. Một dãy độ đo mất dao động của nó trong giới hạn. Bạn có thể lưu thêm điều gì ngoài giới hạn để nhớ được dao động đó?

Dự án: viết một chương trình lấp đầy một hình tùy chọn bằng các hình tròn rời nhau, hết vòng này đến vòng khác như trong @fig:hcov-fill. Sau mỗi vòng, phần nào của diện tích còn lại? Hãy so sánh nó với $1 - \frac\pi4$, và thử các hình lục giác thay cho các hình vuông.
