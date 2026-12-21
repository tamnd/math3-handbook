---
title: "Bài tập"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/exercises.md
source_hash: "238de2b9"
translator: agent
reviewed_by: ""
---

::: exercise exr:ffm-ellipsoid {level=1}
Cho $a, b, c > 0$ và cho $\mathbf{x}(u, v) = (a\cos v\cos u, \ b\cos v\sin u, \ c\sin v)$ là bản đồ của ellipsoid trong @exr:rsf-ellipsoid. Tìm $E$, $F$ và $G$. Với những $a$, $b$, $c$ nào thì $F = 0$ trên toàn bộ bản đồ?
:::

::: exercise exr:ffm-loxodrome-length {level=1}
Cho $\beta \in (0, \pi/2)$. Chứng minh rằng đường tà hành @eq:ffm-loxodrome giữa các vĩ độ $\varphi_0 < \varphi_1$ có độ dài $(\varphi_1 - \varphi_0)/\cos\beta$. Một đường tà hành với $\beta = 75^\circ$ từ cực nam đến cực bắc trên mặt cầu đơn vị dài bao nhiêu, và nó quay quanh các cực bao nhiêu lần?
:::

::: exercise exr:ffm-band {level=1}
Chứng minh rằng đới của mặt cầu đơn vị giữa các vĩ độ $\varphi_0 < \varphi_1$ có diện tích $2\pi(\sin\varphi_1 - \sin\varphi_0)$. Phần nào của Trái Đất nằm giữa hai chí tuyến, tại các vĩ độ $\pm 23.44^\circ$?
:::

::: exercise exr:ffm-cone {level=2}
Cho $0 < \alpha < \pi/2$, và cho $C$ là mặt nón $\mathbf{x}(r, \theta) = (r\sin\alpha\cos\theta, \ r\sin\alpha\sin\theta, \ r\cos\alpha)$, $r > 0$, với nửa góc ở đỉnh bằng $\alpha$.

1. Tìm $E$, $F$, $G$.
2. Cho $\bar{\mathbf{x}}(r, \theta) = (r\cos(\theta\sin\alpha), \ r\sin(\theta\sin\alpha), \ 0)$. Chứng minh rằng $\bar{\mathbf{x}}$ có cùng các hệ số, và suy ra rằng $C$ đẳng cự địa phương với mặt phẳng.
3. Mô tả ảnh của $C$ bỏ đi một đường sinh qua phép đẳng cự. Bạn được gì khi cắt một mặt nón bằng giấy dọc theo một đường sinh và trải phẳng nó ra?
:::

::: exercise exr:ffm-meridians {level=2}
1. Hai kinh tuyến $\theta = \theta_1$ và $\theta = \theta_2$ của mặt cầu đơn vị, với $0 < \theta_2 - \theta_1 \le \pi$, gặp nhau tại cực bắc. Tính vận tốc của chúng tại đó như các đường cong trong $\mathbb{R}^3$, và chứng minh rằng chúng cắt nhau dưới góc $\theta_2 - \theta_1$.
2. Vì sao bạn không thể tìm góc này bằng @eq:ffm-angle trong bản đồ @eq:rsf-spherical?
3. Đường tà hành @eq:ffm-loxodrome cắt các vĩ tuyến dưới góc nào?
:::

::: exercise exr:ffm-revolution-area {level=2}
Cho $S$ là mặt tròn xoay của một đường cong sinh $(f(s), g(s))$, $c \le s \le d$, có tốc độ đơn vị và $f > 0$.

1. Chứng minh rằng diện tích của nó là $2\pi \int_c^d f(s)\,ds$, tức là $2\pi \bar f L$, trong đó $L$ là độ dài của đường cong sinh và $\bar f$ là khoảng cách trung bình từ đường cong sinh đến trục.
2. Dùng phần 1 để tìm diện tích của mặt xuyến và của mặt cầu.
:::

::: exercise exr:ffm-mercator-formulas {level=2}
Cho $Y = \psi(\varphi)$ là độ cao trên bản đồ Mercator.

1. Chứng minh rằng $\varphi = 2\arctan e^{Y} - \pi/2$, và tìm $Y$ với các vĩ độ $30^\circ$, $60^\circ$ và $80^\circ$.
2. Greenland nằm gần vĩ độ $72^\circ$. Bản đồ phóng to diện tích của nó lên bao nhiêu lần, so với một quốc gia có cùng kích thước ở xích đạo?
3. Một con tàu đi theo một hướng cố định từ điểm có $\theta = 0$, $\varphi = 0$ đến điểm có $\theta = 90^\circ$, $\varphi = 60^\circ$. Tìm góc $\beta$ của hướng đi với các kinh tuyến và độ dài của đường đi trên một mặt cầu bán kính $6371$ km.
:::

::: exercise exr:ffm-isometry-revolution {level=3}
Cho $(f(s), g(s))$, $s \in I$, là một đường cong sinh có tốc độ đơn vị và $f > 0$, và cho $c > 0$ với $c\,\lvert f'(s) \rvert < 1$ trên $I$.

1. Đặt $\bar f = cf$ và $\bar g(s) = \int_{s_0}^{s} \sqrt{1 - c^2 f'(t)^2}\,dt$. Chứng minh rằng $(\bar f, \bar g)$ có tốc độ đơn vị.
2. Chứng minh rằng ánh xạ $\mathbf{x}(u, s) \mapsto \bar{\mathbf{x}}(u/c, s)$ giữa hai mặt tròn xoay là một phép đẳng cự địa phương.
3. Áp dụng điều này cho mặt cầu đơn vị với $c = \frac12$ và với $c = 2$. Mỗi trường hợp phủ những phần nào của mặt cầu, và các mặt mới trông như thế nào?
:::

::: exercise exr:ffm-angle-linear {level=3}
Cho $L$ là một ánh xạ tuyến tính giữa hai mặt phẳng có tích trong, với $L\mathbf{w} \ne \mathbf{0}$ khi $\mathbf{w} \ne \mathbf{0}$. Giả sử $L\mathbf{w}_1 \perp L\mathbf{w}_2$ mỗi khi $\mathbf{w}_1 \perp \mathbf{w}_2$. Chứng minh rằng có một $\lambda > 0$ với $\langle L\mathbf{w}_1, L\mathbf{w}_2 \rangle = \lambda^2 \langle \mathbf{w}_1, \mathbf{w}_2 \rangle$ với mọi $\mathbf{w}_1$, $\mathbf{w}_2$. Hãy dùng một cơ sở trực chuẩn $\mathbf{e}_1$, $\mathbf{e}_2$ và các vectơ $\mathbf{e}_1 \pm \mathbf{e}_2$. Suy ra rằng một vi phôi địa phương giữ nguyên góc giữa mọi đường cong là bảo giác.
:::

::: exercise exr:ffm-stereo-circles {level=3}
Một đường tròn trên $S^2$ là giao của $S^2$ với một mặt phẳng $ax + by + cz = d$ với $a^2 + b^2 + c^2 > d^2$.

1. Dùng @eq:rsf-stereo-inverse để chứng minh rằng ảnh của nó qua $\pi_{\mathbf{n}}$ là tập $(c - d)(u^2 + v^2) + 2au + 2bv - (c + d) = 0$.
2. Chứng minh rằng tập này là một đường thẳng khi đường tròn đi qua $\mathbf{n}$, và là một đường tròn bán kính $\sqrt{a^2 + b^2 + c^2 - d^2}/\lvert c - d \rvert$ trong trường hợp còn lại.
3. Những đường tròn nào của $S^2$ có ảnh đi qua gốc tọa độ?
:::

::: exercise exr:ffm-sphere-plane {level=3}
1. Chứng minh rằng hợp của các ánh xạ bảo giác là bảo giác, và các hệ số phóng nhân với nhau.
2. Chứng minh rằng ánh xạ $\boldsymbol{\epsilon}(X, Y) = e^{Y}(\cos X, \sin X)$ từ mặt phẳng lên mặt phẳng bỏ đi gốc tọa độ là bảo giác với hệ số phóng $e^{Y}$.
3. Chứng minh rằng $\boldsymbol{\epsilon}$ hợp với phép chiếu Mercator là phép chiếu nổi $\pi_{\mathbf{n}}$ trên mặt cầu bỏ đi nửa kinh tuyến $C$. Kết luận rằng $\pi_{\mathbf{n}}$ là một ánh xạ bảo giác từ mặt cầu bỏ đi một điểm lên mặt phẳng, và nó ánh xạ mặt cầu bỏ đi cả hai cực lên mặt phẳng bỏ đi một điểm.
:::

::: exercise exr:ffm-mercator-1569 {level=4}
Gerardus Mercator công bố bản đồ thế giới cho người đi biển năm 1569. Ông đặt khoảng cách giữa các vĩ tuyến sao cho các đường tà hành là các đường thẳng, mà không dùng giải tích và không có công thức cho $\psi$. Năm 1599, Edward Wright tính các khoảng cách đó bằng cách cộng các secant của các vĩ độ theo những bước nhỏ.

1. Giải thích vì sao tổng $\Delta \sum_{k=1}^{n} \sec(k\Delta)$ xấp xỉ $\psi(n\Delta)$, và vì sao điều kiện các đường tà hành là thẳng buộc $\psi' = \sec\varphi$.
2. Tính tổng với $\Delta = 1^\circ$ đến $60^\circ$, và với các trung điểm $(k - \frac12)\Delta$ thay cho $k\Delta$. So sánh cả hai với $\psi(60^\circ)$.
:::

::: exercise exr:ffm-lambert {level=4 source=lambert1772}
Năm 1772, Lambert công bố các ghi chú của ông về việc vẽ bản đồ Trái Đất và bầu trời [@lambert1772]. Ở mục 101, ông chiếu mặt cầu lên một mặt trụ sao cho mọi quốc gia giữ đúng tỉ lệ kích thước thật của chúng. Ở mục 103, ông tìm một bản đồ trên đó các kinh tuyến là các đường thẳng đi qua cực với đúng góc thật của chúng và diện tích được giữ nguyên. Ông viết $x\,dx = \sin\varepsilon\,d\varepsilon$ cho bán kính $x$ của ảnh của vĩ tuyến ở khoảng cách $\varepsilon$ từ cực.

1. Chứng minh rằng ánh xạ $(\theta, \varphi) \mapsto (\theta, \sin\varphi)$ từ mặt cầu vào mặt phẳng là bảo toàn diện tích, và liên hệ nó với @thm:ffm-archimedes.
2. Cho ảnh của điểm có kinh độ $\theta$ và khoảng cách $\varepsilon$ từ cực bắc có tọa độ cực $(\rho(\varepsilon), \theta)$. Chứng minh rằng ánh xạ bảo toàn diện tích đúng khi $\rho\rho' = \sin\varepsilon$, đó là phương trình của Lambert, và $\rho = 2\sin(\varepsilon/2)$.
3. Chứng minh rằng mặt cầu bỏ đi cực nam được ánh xạ lên đĩa mở bán kính $2$, và kiểm tra diện tích.
:::

::: exercise exr:ffm-gauss1825 {level=4 source=gauss1825}
Trong bài luận đoạt giải năm 1822 [@gauss1825], Gauss tìm các ánh xạ từ một mặt lên một mặt khác đồng dạng trong những phần nhỏ nhất. Ở Mục 3, ông thấy rằng ba đại lượng $E$, $F$, $G$ của ảnh phải tỉ lệ với các đại lượng của mặt. Ở Mục 5, ông phân tích bình phương của yếu tố đường thành nhân tử bằng đơn vị ảo $i$.

1. Chứng minh rằng trên mặt cầu $\cos^2\varphi\,d\theta^2 + d\varphi^2 = \cos^2\varphi\,(d\theta + i\,d\psi)(d\theta - i\,d\psi)$, trong đó $\psi = \psi(\varphi)$. Suy ra rằng $(\theta, \psi)$ là tọa độ đẳng nhiệt.
2. Cho $f = X + iY$ là một đa thức theo $w = \theta + i\psi$ với hệ số phức, sao cho $X_\theta = Y_\psi$ và $X_\psi = -Y_\theta$. Chứng minh rằng ánh xạ $(\theta, \psi) \mapsto (X, Y)$ là bảo giác tại nơi $X_\theta^2 + Y_\theta^2 \ne 0$. Đây là một trường hợp của lời giải tổng quát của Gauss $X + iY = f(\theta + i\psi)$.
3. Hàm $f$ nào cho phép chiếu Mercator? Chứng minh rằng $e^{\psi}(\cos\theta + i\sin\theta) = e^{i(\theta - i\psi)}$, nên phép chiếu nổi có dạng $f(\theta - i\psi)$, dạng mà Gauss cũng cho phép.
:::

::: exercise exr:ffm-mesh-area {level=2 compute=true}
Dùng `Area` và `Grid(...).Area()` của gói `examples/G3/surface` trên mặt cầu đơn vị với $2n \times n$ ô, với $n = 25, 50, 100, 200$.

1. Chứng minh rằng sai số của công thức trung điểm gần bằng $\pi^3/(6n^2)$ và sai số của lưới gần bằng $-5$ lần sai số đó.
2. Tính $(5A_{\text{mid}} + A_{\text{mesh}})/6$ và sai số của nó. Sai số này giảm nhanh đến mức nào?
3. Vì sao công thức trung điểm là chính xác, sai khác chỉ do làm tròn, với mặt xuyến trên một lưới thô?
:::

::: exercise exr:ffm-lean {level=2 lean=true}
Đồng nhất thức @eq:ffm-gram nói rằng định thức của ma trận gồm $E$, $F$, $G$ là bình phương độ dài của $\mathbf{x}_u \times \mathbf{x}_v$. Hệ số $E$ của mặt dây xích bằng hệ số đó của mặt đinh ốc (@ex:ffm-catenoid). Hãy hoàn thành chứng minh của cả hai sự kiện. Các bổ đề `Matrix.det_fin_two_of`, `Fin.sum_univ_three` và `Real.cosh_sq` sẽ giúp ích.

```lean
open Matrix in
example (a b : Fin 3 → ℝ) (u v : ℝ) :
    !![a ⬝ᵥ a, a ⬝ᵥ b; a ⬝ᵥ b, b ⬝ᵥ b].det
        = (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 + (a 0 * b 1 - a 1 * b 0) ^ 2 ∧
      (-(Real.cosh v * Real.sin u)) ^ 2 + (Real.cosh v * Real.cos u) ^ 2
        = (-(Real.sinh v * Real.sin u)) ^ 2 + (Real.sinh v * Real.cos u) ^ 2 + 1 := by
  sorry
```
:::

::: lean exr:ffm-lean
:::
