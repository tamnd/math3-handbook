---
title: Bài tập
source: content/G3-curves-and-surfaces/06-gauss-curvature/exercises.md
source_hash: "02cd8966"
translator: agent
reviewed_by: ""
---

::: exercise exr:gcv-ellipsoid-vertices {level=1}
Cho $S$ là ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ với pháp tuyến hướng ra ngoài.

1. Gần $(0, 0, c)$, $S$ là đồ thị của $h(x, y) = c\sqrt{1 - x^2/a^2 - y^2/b^2}$. Tìm ma trận Hesse của $h$ tại gốc tọa độ.
2. Dùng @prop:gcv-graph để tìm $K$ và $H$ tại $(0, 0, c)$, rồi tại năm đỉnh còn lại.
:::

::: exercise exr:gcv-hyperbolic-paraboloid {level=1}
Cho $S$ là mặt paraboloid hyperbolic $z = xy$.

1. Chứng tỏ rằng $K = -1/(1 + x^2 + y^2)^2$ và $H = -xy/(1 + x^2 + y^2)^{3/2}$ với pháp tuyến hướng lên.
2. Trên $S$, $\lvert K \rvert$ lớn nhất ở đâu? Chứng tỏ rằng $K \to 0$ ở xa gốc tọa độ.
:::

::: exercise exr:gcv-cylinder-mean {level=1}
1. Dùng bản đồ $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ và @thm:gcv-formulas để tìm $K$ và $H$ của mặt trụ bán kính $r$.
2. Mặt trụ eliptic $\mathbf{x}(u, v) = (a\cos u, b\sin u, v)$ có $K = 0$. Chứng tỏ rằng $H = -ab/\big(2(a^2\sin^2 u + b^2\cos^2 u)^{3/2}\big)$, và liên hệ $H$ với độ cong của đường elip.
:::

::: exercise exr:gcv-catenoid-helicoid {level=2}
Cho $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ là mặt dây xích và $\mathbf{y}(u, w) = (w\cos u, w\sin u, u)$ là mặt đinh ốc.

1. Chứng tỏ rằng mặt dây xích có $K = -1/\cosh^4 v$ và $H = 0$.
2. Chứng tỏ rằng mặt đinh ốc có $K = -1/(1 + w^2)^2$ và $H = 0$.
3. Trong @ex:ffm-catenoid các bản đồ $\mathbf{x}(u, v)$ và $\mathbf{y}(u, \sinh v)$ có cùng các hệ số $E$, $F$, $G$. Chứng tỏ rằng $K$ như nhau tại các điểm $\mathbf{x}(u, v)$ và $\mathbf{y}(u, \sinh v)$. Chương 7 giải thích điều này.
:::

::: exercise exr:gcv-level-set {level=2}
Cho $S$ là tập mức $F(x, y, z) = c$ của một hàm trơn với $\nabla F \ne \mathbf{0}$ trên $S$, như trong @thm:rsf-level-set. Cho $\operatorname{adj} D^2F$ là ma trận phụ hợp của ma trận Hesse của $F$, tức là chuyển vị của ma trận các phần bù đại số của nó.

1. Quay các trục sao cho $\nabla F(\mathbf{p}) = (0, 0, F_z)$ với $F_z > 0$. Gần $\mathbf{p}$, $S$ là một đồ thị $z = h(x, y)$. Chứng tỏ rằng $h_x = h_y = 0$ tại $\mathbf{p}$ và $h_{xx} = -F_{xx}/F_z$, $h_{xy} = -F_{xy}/F_z$ và $h_{yy} = -F_{yy}/F_z$ tại đó.
2. Suy ra rằng
$$ K = \frac{\nabla F^{\mathsf T}\,(\operatorname{adj} D^2F)\,\nabla F}{\lVert \nabla F \rVert^4} , $$
và giải thích vì sao cả hai vế không đổi qua một phép quay các trục. Gauss tìm ra công thức này trong Mục 9 của [@gauss1827].
3. Áp dụng nó cho ellipsoid $F = x^2/a^2 + y^2/b^2 + z^2/c^2$, và chứng minh công thức $K = 1/\big(a^2b^2c^2\,(x^2/a^4 + y^2/b^4 + z^2/c^4)^2\big)$ của @exr:gmap-ellipsoid-compute.
:::

::: exercise exr:gcv-torus-regions {level=2}
Cho $T$ là mặt xuyến của @eq:gmap-torus với $A > R > 0$.

1. Tìm giá trị lớn nhất và nhỏ nhất của $K$ trên $T$, và các điểm nơi chúng đạt được.
2. Chứng tỏ rằng $H = 0$ tại một điểm nào đó của $T$ khi và chỉ khi $A \le 2R$, và tìm các điểm này.
3. Chứng tỏ rằng miền $0 \le v \le \pi/2$ của $T$ có độ cong toàn phần $2\pi$, với mọi $A$ và $R$.
:::

::: exercise exr:gcv-revolution-flat {level=2}
Dùng @prop:gcv-revolution.

1. Tìm mọi mặt tròn xoay có $K = 0$ tại mọi điểm. Chứng tỏ rằng mỗi mặt như vậy là một mảnh của một mặt phẳng, một mặt trụ hoặc một mặt nón.
2. Chứng tỏ rằng một mặt nón có $H \ne 0$ tại mọi điểm.
3. Dùng @eq:gcv-revolution-total để chứng tỏ rằng mỗi mảnh $a \le v \le b$ của một mặt nón có độ cong toàn phần $0$.
:::

::: exercise exr:gcv-polyhedron-corners {level=2}
1. Chứng tỏ rằng mỗi đỉnh của hình lập phương có khuyết góc $\pi/2$, và mỗi đỉnh của tứ diện đều có khuyết góc $\pi$.
2. Một hình lăng trụ tam giác có các mặt là hai tam giác đều và ba hình vuông. Tìm khuyết góc tại sáu đỉnh của nó.
3. Trong cả ba trường hợp, tìm tổng các khuyết góc trên mọi đỉnh.
:::

::: exercise exr:gcv-area-ratio-proof {level=3}
Bài tập này hoàn thiện @thm:gcv-area-ratio.

1. Viết $\mathbf{N}_u$ và $\mathbf{N}_v$ trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$ bằng @thm:gmap-weingarten, và tính $\mathbf{N}_u \times \mathbf{N}_v$. Điều này cho một chứng minh thứ hai của @lem:gcv-normal-cross.
2. Gán cho diện tích của một miền trên $S^2$ dấu $+$ khi $\mathbf{N}$ giữ nguyên hướng và dấu $-$ khi nó đảo ngược hướng. Chứng tỏ rằng tỉ số của các diện tích có dấu dần tới $K(\mathbf{p})$.
3. Cho $K(\mathbf{p}) = 0$. Chứng tỏ rằng $\frac{1}{A(R_n)}\iint_{Q_n} \lVert \mathbf{N}_u \times \mathbf{N}_v \rVert\,du\,dv \to 0$.
:::

::: exercise exr:gcv-local-shape-proof {level=3}
Bài tập này chứng minh @thm:gcv-local-shape mà không cần biến $S$ thành một đồ thị. Cho $\mathbf{x}$ là một bản đồ với $\mathbf{x}(u_0, v_0) = \mathbf{p}$, và cho $f(u, v) = \langle \mathbf{x}(u, v) - \mathbf{p}, \mathbf{N}(\mathbf{p}) \rangle$, là độ cao so với mặt phẳng tiếp xúc.

1. Chứng tỏ rằng $(u_0, v_0)$ là một điểm tới hạn của $f$, và ma trận Hesse của $f$ tại đó là ma trận $B$ của @eq:gmap-matrix.
2. Chứng tỏ rằng $\det B = K(\mathbf{p})\,(EG - F^2)$, và khi $K(\mathbf{p}) > 0$, dấu của $e$ là dấu của $H(\mathbf{p})$.
3. Suy ra @thm:gcv-local-shape từ @thm:second-derivative-test-rn.
:::

::: exercise exr:gcv-total-at-least {level=3}
Cho $S$ là một mặt compact, liên thông và định hướng với $K > 0$ tại mọi điểm.

1. Chứng tỏ rằng ánh xạ Gauss là một vi phôi địa phương tại mỗi điểm.
2. Chứng tỏ rằng $\mathbf{N}(S)$ vừa mở vừa đóng trong $S^2$, và suy ra $\mathbf{N}(S) = S^2$.
3. Cắt $S$ thành hữu hạn mảnh, trên mỗi mảnh $\mathbf{N}$ là một đối một. Suy ra $\iint_S K\,dA \ge 4\pi$.
4. Chứng tỏ rằng paraboloid $z = x^2 + y^2$ có $K > 0$ tại mọi điểm và độ cong toàn phần $2\pi$. Bước nào của chứng minh không đúng với nó?
:::

::: exercise exr:gcv-steiner-polyhedron {level=3}
Cho $P$ là một khối đa diện lồi với thể tích $V$ và diện tích bề mặt $A$, và cho $P_t$ là tập các điểm có khoảng cách tới $P$ không quá $t$.

1. Chứng tỏ rằng $P_t$ là hợp của $P$ và các mảnh thuộc ba loại. Đó là một lăng trụ chiều cao $t$ trên mỗi mặt, một cái nêm của một hình trụ dọc theo mỗi cạnh, và một mảnh của một quả cầu tại mỗi đỉnh.
2. Cho cạnh $e$ có độ dài $\ell_e$ và góc nhị diện $\beta_e$. Chứng tỏ rằng cái nêm tại $e$ có thể tích $\frac12 \ell_e(\pi - \beta_e)\,t^2$.
3. Chứng tỏ rằng các mảnh quả cầu tại các đỉnh ghép lại thành một quả cầu. Suy ra rằng
$$ \operatorname{vol}(P_t) = V + At + \frac{t^2}{2}\sum_e \ell_e(\pi - \beta_e) + \frac{4\pi}{3}t^3 . $$
4. Tìm $\operatorname{vol}(P_t)$ với hình lập phương đơn vị, và so sánh các hệ số với @eq:gcv-steiner-volume.
:::

::: exercise exr:gcv-gauss1827 {level=4 source=gauss1827}
Trong Mục 6 của cuốn Disquisitiones năm 1827 [@gauss1827], Gauss định nghĩa độ cong tích phân của một miền là diện tích của hình tương ứng trên mặt cầu. Số đo độ cong tại một điểm là tỉ số diện tích của các phần tử nhỏ tương ứng. Nó dương khi hình trên mặt cầu có vị trí tương tự và âm khi hình đó có vị trí ngược lại. Trong Mục 7 ông tìm được $k = (TV - U^2)/(1 + t^2 + u^2)^2$ cho một mặt $z = z(x, y)$, trong đó $t = \partial z/\partial x$, $u = \partial z/\partial y$, và $T$, $U$, $V$ là các đạo hàm cấp hai của $z$. Trong Mục 8 ông quay các trục sao cho $z = \frac12 Tx^2 + \frac12 Vy^2 + \Omega$, với $\Omega$ có bậc lớn hơn hai.

1. Chứng tỏ rằng $k$ của Gauss trong Mục 7 là $K$ của @prop:gcv-graph.
2. Chứng tỏ rằng quy tắc dấu của ông trong Mục 6 là quy tắc dấu sau @lem:gcv-normal-cross. Vì sao dấu không phụ thuộc vào việc pháp tuyến được vẽ từ phía nào của mặt?
3. Trong các trục của Mục 8, chứng tỏ rằng $1/T$ và $1/V$ là bán kính của các thiết diện pháp tuyến trong các mặt phẳng $xz$ và $yz$. Chứng tỏ rằng $k = TV$ là tích của các độ cong chính.
:::

::: exercise exr:gcv-steiner1840 {level=4 source=steiner1840}
Trong "Über parallele Flächen", được đọc tại Viện Hàn lâm Berlin ngày 14 tháng 5 năm 1840 [@steiner1840], Steiner lăn một quả cầu bán kính $h$ trên một khối đa diện lồi $A$. Tâm của nó vạch ra mặt song song $B$, gồm các mặt phẳng, các mảnh mặt trụ dọc theo các cạnh và các mảnh mặt cầu tại các đỉnh. Ông tìm được $B = A + hk + h^2e$, trong đó $k$ là tổng các cạnh nhân với góc ngoài của chúng và $e$ là tổng độ cong tại các đỉnh. Với một mặt trơn có các bán kính chính $r$ và $r_1$, ông viết phần tử diện tích của $B$ là $a\,(1 + h/r)(1 + h/r_1)$, trong đó $a$ là phần tử diện tích của $A$.

1. Chứng tỏ rằng phần tử diện tích của Steiner là @eq:gcv-parallel-area với một mặt lồi có pháp tuyến hướng ra ngoài, trong đó $k_1 = -1/r$ và $k_2 = -1/r_1$.
2. Tìm $k$ và $e$ với hình lập phương đơn vị, và kiểm tra $B = A + hk + h^2e$ bằng đạo hàm của thể tích trong @exr:gcv-steiner-polyhedron.
3. Steiner nhận xét rằng Gauss chỉ đặt tên độ cong toàn phần cho $\iint a/(rr_1)$, tức là phần $e$ ở các đỉnh. Với một mặt cực tiểu $r_1 = -r$, nên $k = 0$. Chứng tỏ rằng khi đó $B = A + h^2\iint K\,dA \le A$, và các mặt song song ở các khoảng cách $h$ và $-h$ có cùng diện tích.
:::

::: exercise exr:gcv-meyer2003 {level=4 source=meyer2003}
Meyer, Desbrun, Schröder và Barr [@meyer2003] dẫn ra công thức cotang như gradient của diện tích các tam giác quanh một đỉnh. Họ định nghĩa độ cong Gauss rời rạc là $2\pi$ trừ tổng các góc tại đỉnh, chia cho một diện tích. Với một tam giác không có góc tù, họ lấy diện tích của ô Voronoi của đỉnh $P$ trong tam giác $PQR$, bằng $\frac18\big( \lVert PR \rVert^2\cot\angle Q + \lVert PQ \rVert^2\cot\angle R \big)$.

1. Chứng tỏ rằng các ô Voronoi của ba đỉnh của một tam giác không có góc tù lấp đầy tam giác. Để làm điều này, hãy chứng minh rằng $a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma = 4\,\mathrm{area}$ với một tam giác có các cạnh $a$, $b$, $c$ đối diện với các góc $\alpha$, $\beta$, $\gamma$.
2. Chứng tỏ rằng với một tam giác đều, diện tích Voronoi của một đỉnh bằng một phần ba diện tích tam giác, như trong @alg:gcv-discrete.
3. Một khối hai mươi mặt đều nội tiếp trong mặt cầu đơn vị. Tìm khuyết góc tại một đỉnh và $D_i/A_i$, và so sánh với $K = 1$. Tìm tổng các khuyết góc.
:::

::: exercise exr:gcv-torus-mesh-compute {level=2 compute=true}
Dùng `Torus` và `Curvatures` của gói `examples/G3/mesh` với $A = 2$ và $R = 0.8$ và các lưới điểm gồm $n \times n/2$ điểm.

1. Tái tạo bảng của @sec:gcv-discrete cho các lưới đều, và tìm đường tròn trên mặt xuyến mà trên đó sai số của $K$ lớn nhất.
2. Trên các lưới xen kẽ, tìm sai số lớn nhất của $K$ tại các đỉnh có bốn tam giác và tại các đỉnh có tám tam giác.
3. Trên các lưới xen kẽ, thay $D_i/A_i$ bằng $(D_i + D_j)/(A_i + A_j)$, trong đó $j$ là đỉnh kế tiếp theo hướng $u$. Tìm sai số lớn nhất với $n = 32$, $64$, $128$, và giải thích kết quả.
:::

::: exercise exr:gcv-lean {level=2 lean=true}
Thừa số của @eq:gcv-parallel-area là định thức của $I - tW$, và các độ cong chính là $H \pm \sqrt{H^2 - K}$. Hãy hoàn thành chứng minh của đẳng thức ma trận và của tích hai nghiệm. Các bổ đề `Matrix.det_fin_two`, `Matrix.trace_fin_two`, `Matrix.det_fin_two_of` và `Real.sq_sqrt` sẽ giúp ích.

```lean
example (a b c d t H K : ℝ) (hK : K ≤ H ^ 2) :
    Matrix.det (1 - t • !![a, b; c, d])
        = 1 - t * Matrix.trace !![a, b; c, d] + t ^ 2 * Matrix.det !![a, b; c, d] ∧
      (H + Real.sqrt (H ^ 2 - K)) * (H - Real.sqrt (H ^ 2 - K)) = K := by
  sorry
```
:::

::: lean exr:gcv-lean
:::
