---
title: Bài tập
source: content/G2-classical-geometry/11-disc-half-plane/exercises.md
source_hash: "29416673"
translator: agent
reviewed_by: ""
---

::: exercise exr:pdh-invert-line {level=1}
Tìm ảnh của đường thẳng $\operatorname{Re} z = 1$ qua phép nghịch đảo qua đường tròn đơn vị, cùng với bộ ba, tâm và bán kính của nó.
:::

::: exercise exr:pdh-distance-disc {level=1}
Tìm các khoảng cách $d(0, 1/2)$ và $d(-1/2, 1/2)$ trong $\mathbb{D}$. Kiểm tra rằng khoảng cách thứ hai gấp đôi khoảng cách thứ nhất.
:::

::: exercise exr:pdh-distance-half {level=1}
Tìm các khoảng cách $d(i, 2i)$ và $d(i, 2 + i)$ trong $\mathbb{U}$.
:::

::: exercise exr:pdh-cross-ratio-conjugate {level=2}
Chứng minh rằng một phép nghịch đảo $\iota$ biến bốn điểm phân biệt thành bốn điểm có tỉ số kép liên hợp: $(\iota a, \iota b; \iota c, \iota d) = \overline{(a, b; c, d)}$.
:::

::: exercise exr:pdh-half-turn {level=2}
Cho $0 < |a| < 1$ và $h(z) = (a - z)/(1 - \overline{a} z)$. Chứng minh rằng $h$ là một phép đẳng cự của $\mathbb{D}$ hoán đổi $0$ và $a$, và $h \circ h$ là ánh xạ đồng nhất. Đó là phép đẳng cự nào?
:::

::: exercise exr:pdh-orthogonal-through-two {level=2}
Cho $z \ne 0$ nằm trong $\mathbb{D}$. Chứng minh rằng một đường tròn qua $z$ trực giao với đường tròn đơn vị khi và chỉ khi nó đi qua $1 / \overline{z}$. Dùng điều này để tìm đường thẳng của $\mathbb{D}$ qua $1/2$ và $(1 + i)/2$.
:::

::: exercise exr:pdh-circumference-half {level=2}
Dùng @thm:pdh-circles để viết đường tròn hyperbolic trong $\mathbb{U}$ có tâm $i$ và bán kính $r$ dưới dạng $z = i \cosh r + \sinh r \, e^{it}$. Tìm độ dài của nó từ @def:pdh-length. Bạn có thể dùng $\int_0^{2\pi} dt / (a + b \sin t) = 2\pi / \sqrt{a^2 - b^2}$ với $a > |b|$.
:::

::: exercise exr:pdh-triangle-area {level=2}
Tìm diện tích của một tam giác hyperbolic có các góc $\pi/2$, $\pi/4$ và $\pi/6$, và độ dài cạnh dài nhất của nó.
:::

::: exercise exr:pdh-classify-half {level=2}
Tìm các điểm bất động trong $\mathbb{U}$ và trên biên của nó của các ánh xạ $z \mapsto (2z + 1)/(z + 1)$, $z \mapsto (z - 1)/z$ và $z \mapsto z/(z + 1)$, và cho biết ánh xạ nào là eliptic, ánh xạ nào là parabolic và ánh xạ nào là một phép tịnh tiến.
:::

::: exercise exr:pdh-horocycle-length {level=2}
Chứng minh rằng cung của đường horocycle $\operatorname{Im} z = 1$ từ $i$ đến $t + i$ có độ dài $|t|$, và $d(i, t + i) = 2 \operatorname{arsinh}(|t|/2)$. So sánh hai đại lượng này khi $t$ lớn.
:::

::: exercise exr:pdh-inversion-circles-proof {level=3}
Đưa ra một chứng minh thứ hai của @thm:pdh-inversion-circles cho một đường tròn $K$ không đi qua tâm $O$ của đường tròn nghịch đảo $C$, bằng phương tích của một điểm (@prop:cir-power). Chứng minh rằng $\iota_C(K)$ là ảnh của $K$ qua một phép vị tự tâm $O$.
:::

::: exercise exr:pdh-disc-isometric-proof {level=3}
Chứng minh @thm:pdh-disc-isometric bằng tính toán. Cho $n$ là một vectơ đơn vị kiểu không gian, $B = n_1 + i n_2$, $x$ là một điểm của $\mathbf{H}^2$, $z = \sigma(x)$ và $k = (1 - |z|^2) \langle x, n \rangle$. Chứng minh rằng $\sigma(r_n x) = (z - kB)/(1 - k n_3)$, và đây là ảnh của $z$ qua phép nghịch đảo qua $C_n$.
:::

::: exercise exr:pdh-area-gauss {level=3}
Cho $f(\theta)$ là diện tích của một tam giác có hai đỉnh lý tưởng và một đỉnh hữu hạn với góc $\pi - \theta$, với $0 < \theta < \pi$. Đặt một điểm $P$ bên trong một tam giác lý tưởng và nối nó với ba đỉnh, để chứng minh rằng $f(\theta_1) + f(\theta_2) + f(\theta_3) = \pi$ khi $\theta_1 + \theta_2 + \theta_3 = \pi$. Giả sử $f$ liên tục và tiến tới $0$ khi $\theta$ tiến tới $0$. Suy ra $f(\theta) = \theta$, điều này chứng minh @thm:pdh-area-defect cho các tam giác này từ @prop:pdh-ideal-area mà không cần tích phân.
:::

::: exercise exr:pdh-tiling-angles {level=3}
Cho $p \ge 3$. Chứng minh rằng $p$-giác đều trong $\mathbb{D}$ có các đỉnh $s e^{2\pi i k/p}$ có các góc thay đổi liên tục từ $(p - 2)\pi/p$ đến $0$ khi $s$ tăng từ $0$ đến $1$. Suy ra rằng một viên lát cho $\{p, q\}$ tồn tại khi $1/p + 1/q < 1/2$, mà không cần định lý côsin cho các góc.
:::

::: exercise exr:pdh-tiling-count {level=3 compute=true}
Chạy @alg:pdh-tiling cho $\{7, 3\}$ đến độ sâu $5$ và đếm số viên lát. Làm tương tự cho $\{5, 4\}$ và $\{4, 5\}$. So sánh sự tăng của các số đếm với sự tăng của diện tích $4\pi \sinh^2(r/2)$ của một hình tròn.
:::

::: exercise exr:pdh-fuchsian {level=4 source=poincare1882}
Poincaré nghiên cứu các nhóm sinh bởi các phép phản xạ qua các cạnh của một tam giác hyperbolic có các góc $\pi/l$, $\pi/m$ và $\pi/n$. Chứng minh rằng tích của các phép phản xạ qua hai cạnh gặp nhau theo góc $\pi/l$ là một phép quay cấp $l$. Với $(l, m, n) = (2, 3, 7)$, tìm diện tích của tam giác, và số bản sao tạo thành một viên lát của $\{7, 3\}$.
:::

::: exercise exr:pdh-beltrami {level=4 source=beltrami1868}
Beltrami vẽ mặt phẳng hyperbolic trong một đĩa mà các đường thẳng là các dây cung. Chứng minh rằng phép chiếu xuyên tâm $x \mapsto (x_1, x_2)/x_3$ từ $\mathbf{H}^2$ xuống mặt phẳng $x_3 = 1$ biến mỗi đường thẳng thành một dây cung của đĩa đơn vị, và trong $\mathbb{D}$ nó là ánh xạ $z \mapsto 2z / (1 + |z|^2)$.
:::

::: exercise exr:pdh-circle-limit {level=4 source=coxeter1979}
Trong bản khắc gỗ Circle Limit III của Escher, các cung trắng không phải là đường thẳng. Coxeter đã chứng tỏ rằng chúng là các đường cách đều. Chúng cắt biên theo một góc $\omega$ gần $80^\circ$, và giá trị chính xác thỏa $\cos \omega = (2^{1/4} - 2^{-1/4})/2$ [@coxeter1979]. Chứng minh rằng một đường cách đều ở khoảng cách $h$ từ một đường thẳng cắt biên theo góc $\varphi$ với $\cosh h = 1 / \sin \varphi$. Sau đó tìm $\omega$ theo độ và khoảng cách $h$ từ các cung trắng đến các đường thẳng của chúng.
:::

## Cùng trao đổi

- Đĩa và nửa mặt phẳng là hai bức tranh của cùng một mặt phẳng. Những sự kiện nào dễ thấy hơn trong mỗi mô hình, và những công thức nào đơn giản hơn?
- Một đường horocycle là giới hạn của các đường tròn, và một đường cách đều có cùng các đầu mút với một đường thẳng. Vì sao mặt phẳng Euclid không cần các đường cong này?
- Escher làm các bản in Circle Limit của ông từ hình vẽ một phép lát của Coxeter. Một bức tranh của toàn bộ mặt phẳng hyperbolic trên một trang giấy che giấu điều gì?
