---
title: Bài tập
source: content/N5-complex-analysis/09-conformal/exercises.md
source_hash: "44b059c3"
translator: agent
reviewed_by: ""
---

::: exercise exr:conf-images {level=1}
1. Tìm ảnh của đường thẳng $\operatorname{Im} z = 1$ qua $z \mapsto \frac{1}{z}$.
2. Tìm ảnh của đường tròn đơn vị qua $T(z) = \frac{z + 1}{z - 2}$, và ảnh của đĩa $\mathbb{D}$.
3. Tìm ảnh của trục ảo qua $T(z) = \frac{z - 1}{z + 1}$.
:::

::: exercise exr:conf-zero-one-inf {level=1}
Tìm ánh xạ Möbius gửi $0, 1, \infty$ tới

1. $i, -1, -i$;
2. $\infty, 0, 1$;
3. $1, 2, 3$.

Trong mỗi trường hợp, viết ma trận có định thức $1$.
:::

::: exercise exr:conf-fixed-types {level=1}
Tìm các điểm bất động và kiểu của mỗi ánh xạ, và hệ số nhân tại một điểm bất động.

1. $T(z) = \frac{z}{2z + 1}$.
2. $T(z) = \frac{3z - 1}{z + 1}$.
3. $T(z) = \frac{iz + 1}{z + i}$.
4. $T(z) = 2z + 3$.
:::

::: exercise exr:conf-concyclic {level=2}
Cho $z, z_1, z_2, z_3$ là các điểm phân biệt của $\mathbb{C}$.

1. Chứng tỏ rằng $\arg (z, z_1, z_2, z_3) = \arg \frac{z - z_1}{z - z_3} - \arg \frac{z_2 - z_1}{z_2 - z_3}$ theo môđun $2\pi$.
2. Dùng định lý góc nội tiếp để chứng tỏ, không dùng @thm:conf-circles, rằng tỉ số kép là số thực khi bốn điểm nằm trên một đường tròn.
3. Chứng tỏ rằng tỉ số kép là số thực khi bốn điểm nằm trên một đường thẳng.
:::

::: exercise exr:conf-half-plane-disc {level=2}
1. Chứng tỏ rằng các ánh xạ bảo giác từ $\mathbb{H}$ lên $\mathbb{D}$ gửi $i$ tới $0$ là các ánh xạ $e^{i\theta} \frac{z - i}{z + i}$.
2. Tìm ánh xạ bảo giác từ $\mathbb{H}$ lên $\mathbb{D}$ với $f(i) = 0$ và $f'(i) > 0$.
3. Tìm một ánh xạ bảo giác từ nửa mặt phẳng phải lên $\mathbb{D}$ gửi $1$ tới $0$.
:::

::: exercise exr:conf-sector-power {level=2}
1. Tìm ảnh của hình quạt $0 < \arg z < \frac{\pi}{4}$ qua $z^3$, và ảnh của cùng hình quạt đó bỏ đi đĩa $\overline{\mathbb{D}}$.
2. Tìm một ánh xạ bảo giác từ hình quạt $0 < \arg z < \frac{\pi}{4}$ lên $\mathbb{D}$ gửi $e^{i\pi/8}$ tới $0$.
3. Tìm một ánh xạ bảo giác từ $\mathbb{C} \setminus [0, \infty)$ lên $\mathbb{D}$.
:::

::: exercise exr:conf-distance-zero-r {level=2}
1. Chứng tỏ rằng $\int_0^r \frac{2 \, dt}{1 - t^2} = \log \frac{1 + r}{1 - r}$ với $0 \le r < 1$, và rằng đây là $d(0, r)$.
2. Chứng tỏ rằng $d(0, z) = d(0, |z|)$, và tính $d(0, \frac{i}{2})$ và $d(\frac12, \frac{i}{2})$.
3. Chứng tỏ rằng $d(0, r) + d(r, s) = d(0, s)$ với $0 < r < s < 1$.
:::

::: exercise exr:conf-finite-order {level=2}
1. Cho $T$ eliptic với hệ số nhân $e^{i\alpha}$. Chứng tỏ rằng $T^n$ là ánh xạ đồng nhất đúng khi $n \alpha$ là một bội của $2\pi$.
2. Chứng tỏ rằng $T(z) = \frac{1}{1 - z}$ thỏa mãn $T^3 = \operatorname{id}$, và tìm các điểm bất động và vết của nó.
3. Chứng tỏ rằng một ánh xạ Möbius có ma trận thực với định thức $1$ và vết $\tau$ thỏa $|\tau| < 2$ liên hợp với một phép quay qua một ánh xạ Möbius.
:::

::: exercise exr:conf-sine-rectangle {level=2}
1. Chứng tỏ rằng $\sin$ ánh xạ đoạn $\{ x + iy : -\frac{\pi}{2} \le x \le \frac{\pi}{2} \}$ với $y > 0$ cố định lên nửa trên của một đường elip có các tiêu điểm $\pm 1$.
2. Tìm ảnh qua $\sin$ của hình chữ nhật $\{ -\frac{\pi}{2} < x < \frac{\pi}{2}, \ 0 < y < 1 \}$.
3. Chứng tỏ rằng $J(z) = z + \frac1z$ ánh xạ hình vành khăn $\{ 1 < |z| < 2 \}$ lên phần trong của một đường elip bỏ đi đoạn $[-2, 2]$.
:::

::: exercise exr:conf-harmonic-measure {level=2}
Cho $u(z) = \frac{1}{\pi} \big( \arg (z - 1) - \arg (z + 1) \big)$ trên $\mathbb{H}$, với các acgumen trong $(0, \pi)$.

1. Chứng tỏ rằng $u$ điều hòa, bị chặn, và có giới hạn $1$ trên $(-1, 1)$ và $0$ trên $|x| > 1$.
2. Chứng tỏ rằng các đường mức của $u$ là các cung của những đường tròn qua $-1$ và $1$.
:::

::: exercise exr:conf-schwarz-general {level=3}
Chứng minh các dạng sau của @thm:conf-schwarz-lemma.

1. Nếu $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình và có một không điểm cấp $m$ tại $0$, thì $|f(z)| \le |z|^m$.
2. Nếu $f$ chỉnh hình trên đĩa $|z| < R$, với $|f| \le M$ và $f(0) = 0$, thì $|f(z)| \le \frac{M |z|}{R}$ và $|f'(0)| \le \frac{M}{R}$.
3. Suy ra định lý Liouville (@thm:cif-liouville) từ phần 2.
:::

::: exercise exr:conf-automorphisms-proof {level=3}
Đưa ra một chứng minh thứ hai cho @thm:conf-disc-automorphisms.

1. Cho $g$ là một tự đẳng cấu của $\mathbb{D}$ với $g(0) = 0$. Áp dụng $|g'(0)| \le 1$ cho $g$ và cho $g^{-1}$, và chứng tỏ rằng $|g'(0)| = 1$.
2. Kết luận bằng trường hợp đẳng thức cho $f'(0)$ trong bổ đề Schwarz, và hoàn tất chứng minh như trong bài.
3. Chứng tỏ rằng các tự đẳng cấu của $\mathbb{D}$ giữ cố định một điểm $a$ là các ánh xạ $\varphi_{-a} \circ (e^{i\theta} \varphi_a)$.
:::

::: exercise exr:conf-schwarz-pick-proof {level=3}
1. Chứng minh chi tiết @thm:conf-schwarz-pick, kể cả trường hợp đẳng thức.
2. Cho $f \colon \mathbb{H} \to \mathbb{H}$ chỉnh hình. Chứng tỏ rằng $\frac{|f'(z)|}{\operatorname{Im} f(z)} \le \frac{1}{\operatorname{Im} z}$ bằng phép biến đổi Cayley.
3. Cho $f \colon \mathbb{D} \to \mathbb{D}$ chỉnh hình với $f(0) = \frac12$. Chứng tỏ rằng $|f(z)| \le \frac{|z| + \frac12}{1 + \frac12 |z|}$.
:::

::: exercise exr:conf-symmetry-orthogonal {level=3}
Cho $C$ là đường tròn $|z - c| = R$, và cho $z \ne c$ là một điểm không nằm trên $C$.

1. Chứng tỏ rằng một đường tròn có tâm $m$ và bán kính $\rho$ cắt $C$ theo góc vuông đúng khi $|m - c|^2 = R^2 + \rho^2$.
2. Chứng tỏ rằng mọi đường tròn qua $z$ và $z^* = c + \frac{R^2}{\overline{z - c}}$ đều cắt $C$ theo góc vuông, và rằng $z^*$ là điểm duy nhất khác $z$ có tính chất này.
3. Chứng minh lại @thm:conf-symmetry, từ phần 2 và sự kiện rằng các ánh xạ Möbius bảo toàn đường tròn và góc.
:::

::: exercise exr:conf-lorentz {level=4 source=needham2023}
Đồng nhất một điểm $(t, x, y, w)$ của không-thời gian với ma trận Hermite $X = \begin{pmatrix} t + w & x + iy \\ x - iy & t - w \end{pmatrix}$, sao cho $\det X = t^2 - x^2 - y^2 - w^2$.

1. Cho $A$ là một ma trận phức $2 \times 2$ với $\det A = 1$. Chứng tỏ rằng $X \mapsto A X A^*$ là một ánh xạ tuyến tính của các ma trận Hermite bảo toàn định thức, một phép biến đổi Lorentz.
2. Một tia sáng từ gốc tọa độ là một ma trận $X = \binom{\xi}{\eta} \binom{\xi}{\eta}^*$ có định thức $0$. Chứng tỏ rằng $A$ tác động lên các tia này như ánh xạ Möbius $T_A$ tác động lên $\frac{\xi}{\eta} \in \hat{\mathbb{C}}$, nên mỗi phép biến đổi Lorentz tác động lên bầu trời, mặt cầu các hướng, như một ánh xạ Möbius.
:::

::: exercise exr:conf-lemniscate {level=4 source=driscolltrefethen2002}
Cho $\varpi = 2 \int_0^1 \frac{dt}{\sqrt{1 - t^4}}$, hằng số lemniscate.

1. Chứng tỏ rằng $f(z) = \int_0^z \frac{d\zeta}{\sqrt{1 - \zeta^4}}$ ánh xạ các đoạn $[0, 1]$ và $[0, i]$ lên $[0, \frac{\varpi}{2}]$ và $[0, \frac{i\varpi}{2}]$, và rằng $f(iz) = i f(z)$.
2. Dạng trên đĩa của công thức Schwarz-Christoffel có $f'(z) = A \prod (1 - \frac{z}{z_k})^{-\alpha_k}$ với các tiền đỉnh $z_k$ trên đường tròn đơn vị. Dùng nó để giải thích tại sao $f$ ánh xạ $\mathbb{D}$ lên một hình vuông có các góc $\pm \frac{\varpi}{2}$ và $\pm \frac{i\varpi}{2}$.
3. Viết cả hai tích phân với $t = \sin u$, và chứng tỏ rằng $K(\frac{1}{\sqrt2}) = \sqrt2 \int_0^{\pi/2} \frac{du}{\sqrt{1 + \cos^2 u}} = \frac{\varpi}{\sqrt2}$, trong đó $K$ là @eq:conf-k. Tính $\varpi = 2.6221$ bằng chương trình của @alg:conf-schwarz-christoffel.
:::

::: exercise exr:conf-three-points-compute {level=2 compute=true}
Dùng chương trình của @alg:conf-three-points.

1. Tìm ma trận của ánh xạ gửi $1, i, -1$ tới $0, 1, \infty$, và kiểm tra các giá trị của nó tại ba điểm.
2. Tính $(z, 1, i, -1)$ với $z = -i$, $z = 2$ và $z = \frac{1 + i}{2}$, và xác định điểm nào trong số này nằm trên đường tròn đơn vị.
3. Lấy một ánh xạ Möbius ngẫu nhiên $T$ và bốn điểm ngẫu nhiên, và kiểm tra @thm:conf-cross-ratio bằng số. Sai số làm tròn lớn đến mức nào?
:::

::: exercise exr:conf-lean {level=2 lean=true}
Mathlib phát biểu bổ đề Schwarz dưới dạng `Complex.norm_le_norm_of_mapsTo_ball`: nếu `f` khả vi phức trên `ball 0 R`, ánh xạ nó vào `closedBall 0 R`, và `f 0 = 0`, thì `‖f z‖ ≤ ‖z‖` với `‖z‖ < R`.

1. Phát biểu @thm:conf-schwarz-lemma với $R = 1$ trong Lean và chứng minh nó bằng bổ đề này.
2. Tại sao chỉ cần $f$ ánh xạ đĩa mở vào đĩa đóng là đủ?
3. Phát biểu và chứng minh $|f'(0)| \le 1$ bằng `Complex.norm_deriv_le_one_of_mapsTo_ball`.
:::

::: lean exr:conf-lean
:::
