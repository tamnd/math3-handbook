---
title: "Bài tập"
source: content/G3-curves-and-surfaces/05-gauss-map/exercises.md
source_hash: "11358ca8"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmap-cylinder {level=1}
Cho $C$ là mặt trụ $x^2 + y^2 = r^2$ với pháp tuyến hướng ra ngoài.

1. Chứng minh rằng ánh xạ Gauss của nó là $\mathbf{N}(x, y, z) = (x/r, y/r, 0)$ và ảnh của nó là đường xích đạo của $S^2$.
2. Tìm $d\mathbf{N}_{\mathbf{p}}$ trên các vectơ $(-y, x, 0)/r$ và $(0, 0, 1)$ của $T_{\mathbf{p}}C$, và chứng minh rằng nó có hạng $1$.
3. Tìm các độ cong chính và các phương chính, và độ cong pháp tuyến theo phương lập với vĩ tuyến góc $\theta$.
:::

::: exercise exr:gmap-graph {level=1}
Cho $h$ là một hàm trơn trên một tập mở của $\mathbb{R}^2$, và cho $\mathbf{x}(u, v) = (u, v, h(u, v))$ với $w = \sqrt{1 + h_u^2 + h_v^2}$.

1. Chứng minh rằng pháp tuyến bản đồ là $\mathbf{N} = (-h_u, -h_v, 1)/w$ và $e = h_{uu}/w$, $f = h_{uv}/w$, $g = h_{vv}/w$.
2. Dùng @eq:gmap-det-trace để chứng minh rằng $k_1 k_2 = (h_{uu}h_{vv} - h_{uv}^2)/w^4$.
3. Chứng minh rằng tại một điểm có $\nabla h = \mathbf{0}$, ma trận $B$ là [[hessian-matrix|ma trận Hesse]] của $h$, như trong @prop:gmap-height.
:::

::: exercise exr:gmap-sphere-radius {level=1}
Cho $S$ là mặt cầu bán kính $r$ tâm $\mathbf{c}$, với pháp tuyến hướng ra ngoài.

1. Chứng minh rằng $\mathbf{N}(\mathbf{p}) = (\mathbf{p} - \mathbf{c})/r$, rằng $W_{\mathbf{p}} = -\frac{1}{r}\,\mathrm{id}$, và rằng mọi điểm đều là điểm rốn với $k_1 = k_2 = -1/r$.
2. Chứng minh rằng mọi đường cong trên $S$ có độ cong $\kappa \ge 1/r$ tại mỗi điểm. Những đường tròn nào trên $S$ có $\kappa = 1/r$?
:::

::: exercise exr:gmap-torus-meridian {level=2}
Cho $T$ là mặt xuyến của @eq:gmap-torus với pháp tuyến hướng ra ngoài.

1. Kinh tuyến $u = u_0$ là một đường tròn bán kính $R$. Tìm pháp tuyến chính $\mathbf{n}$ của nó và góc $\theta$ giữa $\mathbf{n}$ và $\mathbf{N}$, và chứng minh rằng độ cong pháp tuyến của nó là $-1/R$.
2. Vĩ tuyến $v = v_0$ là một đường tròn bán kính $A + R\cos v_0$. Dùng @eq:gmap-kn để chứng minh rằng độ cong pháp tuyến của nó là $-\cos v_0/(A + R\cos v_0)$, và so sánh với @eq:gmap-torus.
3. Những vĩ tuyến nào là đường tiệm cận?
:::

::: exercise exr:gmap-hyperbolic-paraboloid {level=2}
Cho $S$ là paraboloid hyperbolic $z = x^2 - y^2$.

1. Tìm các độ cong chính và các phương tiệm cận tại gốc tọa độ.
2. Dùng @eq:gmap-asymptotic-equation để chứng minh rằng các đường tiệm cận của $S$ là các đường cong mà trên đó $x - y$ hoặc $x + y$ không đổi.
3. Chứng minh rằng các đường cong này là các đường thẳng. Qua mỗi điểm của $S$ có hai đường thẳng nằm trên $S$.
:::

::: exercise exr:gmap-all-parabolic {level=2}
1. Cho $h$ là một hàm trơn một biến với $h'' \ne 0$. Chứng minh rằng mọi điểm của mặt $\mathbf{x}(u, v) = (u, v, h(u))$ là điểm parabolic.
2. Cho $C$ là mặt nón $\mathbf{x}(u, v) = v\,(\cos u, \sin u, 1)$, $v > 0$. Chứng minh rằng $\mathbf{N} = (\cos u, \sin u, -1)/\sqrt{2}$, $e = -v/\sqrt2$ và $f = g = 0$, và rằng mọi điểm của $C$ là điểm parabolic.
3. Trên cả hai mặt, tìm các đường tiệm cận.
:::

::: exercise exr:gmap-meusnier-circle {level=2}
Cho $S$ là mặt cầu đơn vị với pháp tuyến hướng ra ngoài, cho $\mathbf{p} \in S$ và cho $\mathbf{T}$ là một tiếp vectơ đơn vị tại $\mathbf{p}$.

1. Một mặt phẳng chứa đường thẳng $\mathbf{p} + t\mathbf{T}$ lập với $\mathbf{N}(\mathbf{p})$ góc $\theta < \pi/2$. Dùng định lý Meusnier để chứng minh rằng nó cắt $S$ theo một đường tròn bán kính $\cos\theta$.
2. Kiểm tra kết quả bằng khoảng cách từ tâm của $S$ đến mặt phẳng.
3. Tìm $\kappa$, $\mathbf{n}$ và $\theta$ cho vĩ tuyến ở vĩ độ $\varphi$, và kiểm tra rằng $\kappa\cos\theta = -1$.
:::

::: exercise exr:gmap-revolution-lines {level=2}
Cho $S$ là mặt tròn xoay của @ex:gmap-revolution.

1. Chứng minh rằng các kinh tuyến và các vĩ tuyến là các đường cong chính.
2. Chứng minh rằng một vĩ tuyến là đường tiệm cận khi và chỉ khi tiếp tuyến của đường cong sinh tại đó nằm ngang, $\psi' = 0$.
3. Chứng minh rằng một kinh tuyến là đường tiệm cận trên một khoảng khi và chỉ khi đường cong sinh là một đoạn thẳng ở đó.
:::

::: exercise exr:gmap-umbilical-proof {level=3}
Chứng minh @thm:gmap-umbilical theo các bước sau.

1. Cho $\mathbf{x}$ là một bản đồ trên một miền liên thông $U$. Chứng minh rằng $\mathbf{N}_u = -\lambda\,\mathbf{x}_u$ và $\mathbf{N}_v = -\lambda\,\mathbf{x}_v$ với một hàm trơn $\lambda$ trên $U$.
2. Lấy đạo hàm phương trình thứ nhất theo $v$ và phương trình thứ hai theo $u$, và suy ra $\lambda_v\,\mathbf{x}_u = \lambda_u\,\mathbf{x}_v$. Kết luận rằng $\lambda$ không đổi trên $U$.
3. Chứng minh rằng $\mathbf{x}(U)$ nằm trong một mặt phẳng nếu $\lambda = 0$, và nằm trên một mặt cầu bán kính $1/\lvert\lambda\rvert$ có tâm là điểm cố định $\mathbf{x} + \mathbf{N}/\lambda$ nếu $\lambda \ne 0$.
4. Chứng minh rằng $\lvert k_1 \rvert$ không đổi trên toàn bộ $S$. Nếu nó khác $0$, chứng minh rằng tâm $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_1(\mathbf{p})$ là như nhau tại mọi điểm, và hoàn tất chứng minh.
:::

::: exercise exr:gmap-rodrigues-proof {level=3}
1. Chứng minh @thm:gmap-rodrigues.
2. Cho $\boldsymbol{\alpha}$ là một đường cong chính mà trên đó độ cong chính $k$ là một hằng số $k \ne 0$. Chứng minh rằng $\boldsymbol{\alpha}$ nằm trên một mặt cầu bán kính $1/\lvert k \rvert$.
3. Cho $\boldsymbol{\alpha}$ là một đường cong chính quy trên $S$ với $(\mathbf{N} \circ \boldsymbol{\alpha})' \ne \mathbf{0}$. Chứng minh rằng tồn tại một số $s$ với $\boldsymbol{\alpha}'(t) + s\,(\mathbf{N} \circ \boldsymbol{\alpha})'(t) = \mathbf{0}$ khi và chỉ khi $\boldsymbol{\alpha}'(t)$ là một phương chính. Suy ra rằng khi đó các điểm $\boldsymbol{\alpha}(t + h) + s\,\mathbf{N}(\boldsymbol{\alpha}(t + h))$ và $\boldsymbol{\alpha}(t) + s\,\mathbf{N}(\boldsymbol{\alpha}(t))$ sai khác nhau $O(h^2)$, nên các đường pháp tuyến tại các điểm gần nhau cắt nhau đến cấp một.
:::

::: exercise exr:gmap-joachimsthal {level=3}
Cho $S_1$ và $S_2$ là các mặt được định hướng cắt nhau theo một đường cong chính quy $\boldsymbol{\alpha}$, và cho các pháp tuyến $\mathbf{N}_1$ và $\mathbf{N}_2$ của chúng độc lập tuyến tính tại mỗi điểm của $\boldsymbol{\alpha}$.

1. Giả sử $\boldsymbol{\alpha}$ là một đường cong chính của $S_1$. Chứng minh rằng nó là một đường cong chính của $S_2$ khi và chỉ khi $\langle \mathbf{N}_1, \mathbf{N}_2 \rangle$ không đổi dọc theo $\boldsymbol{\alpha}$. Đây là định lý Joachimsthal.
2. Suy ra rằng một đường cong dọc theo đó một mặt cắt một mặt phẳng hay một mặt cầu dưới một góc không đổi là một đường cong chính của mặt đó.
3. Dùng phần 2 để đưa ra một chứng minh thứ hai cho việc các vĩ tuyến của một mặt tròn xoay là các đường cong chính.
:::

::: exercise exr:gmap-ellipsoid-umbilics {level=3}
Cho $S$ là ellipsoid $F(x, y, z) = x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ với $a > b > c > 0$ và pháp tuyến hướng ra ngoài $\mathbf{N} = \nabla F/\lVert \nabla F \rVert$.

1. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ với $\boldsymbol{\alpha}(0) = \mathbf{p}$ và $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Lấy đạo hàm hai lần của $F(\boldsymbol{\alpha}(t)) = 1$, và chứng minh rằng $II_{\mathbf{p}}(\mathbf{w}) = -2Q(\mathbf{w})/\lVert \nabla F(\mathbf{p}) \rVert$ với $Q(\mathbf{w}) = w_1^2/a^2 + w_2^2/b^2 + w_3^2/c^2$.
2. Chứng minh rằng $\mathbf{p}$ là một điểm rốn khi và chỉ khi $Q = \mu\,\lVert \mathbf{w} \rVert^2$ trên $T_{\mathbf{p}}S$ với một số $\mu$ nào đó. Dùng thương Rayleigh để chứng minh rằng khi đó $\mu = 1/b^2$.
3. Chứng minh rằng $Q(\mathbf{w}) - \lVert \mathbf{w} \rVert^2/b^2$ triệt tiêu đúng trên hai mặt phẳng chứa trục $y$. Suy ra rằng các điểm rốn của $S$ là bốn điểm
$$ \Big( \pm a\sqrt{\frac{a^2 - b^2}{a^2 - c^2}}, \ 0, \ \pm c\sqrt{\frac{b^2 - c^2}{a^2 - c^2}} \Big) . $$
:::

::: exercise exr:gmap-euler1767 {level=4 source=euler1767b}
Trong công trình "Recherches sur la courbure des surfaces", trong tập kỷ yếu Berlin năm 1760, in năm 1767 [@euler1767b], Euler cắt một mặt bằng các mặt phẳng chứa pháp tuyến của nó tại một điểm. Ở §23 ông tìm ra rằng bán kính $r$ của thiết diện tại góc $\phi$ có dạng $1/r = L + M\cos 2\phi + N\sin 2\phi$. Ở §25 ông nhận xét rằng ba thiết diện xác định mọi thiết diện khác. Trong Réflexion thứ ba, ông phát biểu rằng các thiết diện có độ cong lớn nhất và nhỏ nhất vuông góc với nhau. Trong Réflexion thứ sáu, ông viết $r = 2fg/(f + g + (f - g)\cos 2\phi)$, với $f$ là bán kính lớn nhất và $g$ là bán kính nhỏ nhất.

1. Cho $\mathbf{u}_1$, $\mathbf{u}_2$ là một cơ sở trực chuẩn của $T_{\mathbf{p}}S$ mà trong đó $II$ có ma trận $\begin{pmatrix} \ell & m \\ m & n \end{pmatrix}$. Chứng minh rằng $k_n(\cos\phi\,\mathbf{u}_1 + \sin\phi\,\mathbf{u}_2) = L + M\cos 2\phi + N\sin 2\phi$, và tìm $L$, $M$, $N$.
2. Chứng minh rằng khi $(M, N) \ne (0, 0)$, giá trị lớn nhất và nhỏ nhất đạt được tại hai phương vuông góc. Chứng minh rằng công thức của Euler trong Réflexion thứ sáu là @eq:gmap-euler với $f = 1/k_2$ và $g = 1/k_1$, khi $k_1 > k_2 > 0$.
3. Ba thiết diện pháp tuyến tại các góc $0^\circ$, $60^\circ$, $120^\circ$ có các độ cong $c_0$, $c_1$, $c_2$. Tìm $L$, $M$ và $N$ theo chúng.
:::

::: exercise exr:gmap-meusnier1785 {level=4 source=meusnier1785}
Meusnier đọc công trình "Mémoire sur la courbure des surfaces" của ông trước Viện Hàn lâm Paris vào tháng Hai năm 1776, và nó được in năm 1785 [@meusnier1785]. Ở Mục 18, ông so sánh thiết diện của một mặt bởi một mặt phẳng xiên với thiết diện pháp tuyến qua cùng tiếp tuyến. Ông tìm ra $R = R'\sin\omega$, trong đó $R$ và $R'$ là các bán kính cong của hai thiết diện và $\omega$ là góc giữa mặt phẳng xiên và mặt phẳng tiếp xúc.

1. Chứng minh rằng $\sin\omega = \lvert\cos\theta\rvert$, với $\theta$ là góc giữa $\mathbf{n}$ và $\mathbf{N}$, và suy ra công thức Meusnier từ @thm:gmap-meusnier.
2. Một mặt phẳng chứa tiếp tuyến của một vĩ tuyến của mặt trụ $x^2 + y^2 = r^2$ lập với mặt phẳng tiếp xúc góc $\omega$. Chứng minh rằng nó cắt mặt trụ theo một đường elip với các bán trục $r$ và $r/\sin\omega$. Dùng độ cong của một đường elip tại đầu mút trục lớn để kiểm tra công thức Meusnier.
3. Meusnier cũng chứng minh rằng mặt duy nhất có hai bán kính chính bằng nhau tại mọi điểm là mặt cầu. Đây là kết quả nào của chương này, và phát biểu đó bỏ sót trường hợp nào?
:::

::: exercise exr:gmap-dupin1813 {level=4 source=dupin1813}
Trong cuốn Développements de géométrie năm 1813 [@dupin1813], Dupin đưa ra chỉ đồ. Ông nhận xét rằng bán kính cong của một thiết diện pháp tuyến tỉ lệ với bình phương đường kính của chỉ đồ theo phương của nó. Ông gọi hai tiếp tuyến là liên hợp khi chúng nằm dọc theo hai đường kính liên hợp của chỉ đồ. Ông tìm ra rằng dọc theo hai tiếp tuyến liên hợp, tổng các bán kính cong luôn không đổi. Trong bài tập này, $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$ là liên hợp khi $\langle W\mathbf{w}_1, \mathbf{w}_2 \rangle = 0$.

1. Dùng @prop:gmap-dupin để chứng minh rằng bán kính cong $1/\lvert k_n(\mathbf{T}) \rvert$ là bình phương khoảng cách từ $\mathbf{0}$ đến chỉ đồ theo phương $\mathbf{T}$.
2. Chứng minh rằng các phương chính là liên hợp, và rằng tại một điểm hyperbolic, mỗi phương tiệm cận liên hợp với chính nó.
3. Cho $\mathbf{p}$ là điểm eliptic với $k_1, k_2 > 0$, và cho $\mathbf{w}_1$, $\mathbf{w}_2$ là các vectơ đơn vị liên hợp. Chứng minh rằng $1/k_n(\mathbf{w}_1) + 1/k_n(\mathbf{w}_2) = 1/k_1 + 1/k_2$.
:::

::: exercise exr:gmap-ellipsoid-compute {level=2 compute=true}
Dùng `Ellipsoid` và `Principal` của gói `examples/G3/surface` cho ellipsoid với các bán trục $a = 3$, $b = 2$, $c = 1$. Lấy $400 \times 200$ trung điểm của một lưới trên $(0, 2\pi) \times (-\pi/2, \pi/2)$ và bước $h = 10^{-4}$.

1. So sánh $k_1 k_2$ với $K = 1/\big(a^2b^2c^2\,(x^2/a^4 + y^2/b^4 + z^2/c^4)^2\big)$ tại mọi điểm lưới. Chương 6 chứng minh công thức này.
2. Tìm điểm lưới mà tại đó $k_1 - k_2$ nhỏ nhất, và so sánh nó với các điểm rốn của @exr:gmap-ellipsoid-umbilics.
3. Tìm giá trị nhỏ nhất của $k_2$ và giá trị lớn nhất của $k_1$ trên lưới. Giải thích các giới hạn này bằng các thiết diện pháp tuyến tại các đầu mút của các trục.
:::

::: exercise exr:gmap-lean {level=2 lean=true}
Các độ cong chính là số thực vì biệt thức của một ma trận đối xứng $2 \times 2$ không âm. Theo công thức Euler, tổng các độ cong pháp tuyến theo hai phương trực giao bằng $k_1 + k_2$. Hoàn thành chứng minh của cả hai sự kiện. Các bổ đề `Matrix.trace_fin_two_of`, `Matrix.det_fin_two_of`, `Real.cos_add_pi_div_two` và `Real.sin_add_pi_div_two` sẽ giúp ích.

```lean
example (a b c k₁ k₂ θ : ℝ) :
    0 ≤ (Matrix.trace !![a, b; b, c]) ^ 2 - 4 * Matrix.det !![a, b; b, c] ∧
      (k₁ * Real.cos θ ^ 2 + k₂ * Real.sin θ ^ 2)
        + (k₁ * Real.cos (θ + Real.pi / 2) ^ 2 + k₂ * Real.sin (θ + Real.pi / 2) ^ 2) = k₁ + k₂ := by
  sorry
```
:::

::: lean exr:gmap-lean
:::
