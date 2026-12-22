---
title: Lời giải
source: content/G4-manifolds/01-smooth-manifolds/solutions.md
source_hash: "4e9ed8bf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smf-four-examples
1. Với $(x, y, z) = (2, -4, 2)$, ta được $(x/z, y/z) = (1, -2)$ và $(y/x, z/x) = (-2, 1)$. Một điểm thứ hai của đường thẳng, chẳng hạn $(-1, 2, -1)$, cho cùng các số đó.
2. Giá trị $u = \pi$ bị bỏ sót, nên ánh xạ bỏ sót đường tròn $u = \pi$, gồm các điểm $\big( -(a + b\cos v), 0, b\sin v \big)$. Giá trị $v = 0$ bị bỏ sót, nên nó cũng bỏ sót đường tròn ngoài $v = 0$, gồm các điểm $\big( (a + b)\cos u, (a + b)\sin u, 0 \big)$. Hai đường tròn này gặp nhau tại đúng một điểm $(-(a + b), 0, 0)$.
3. Mặt xuyến compact, nên ảnh của một phép đồng phôi sẽ là một tập mở compact của $\mathbb{R}^2$, và nó khác rỗng. Một tập compact của $\mathbb{R}^2$ thì đóng và bị chặn. Một tập khác rỗng vừa mở vừa đóng trong không gian liên thông $\mathbb{R}^2$ là toàn bộ $\mathbb{R}^2$, vốn không bị chặn.
:::

::: answer chk:smf-charts
1. Ở đây $1 - z = 0.2$ và $1 + z = 1.8$. Vậy $\varphi_N(0, 0.6, 0.8) = (0, 3)$ và $\varphi_S(0, 0.6, 0.8) = (0, 1/3)$. Điểm thứ nhất có bình phương độ dài là $9$, và $(0, 3)/9 = (0, 1/3)$.
2. Theo @eq:smf-stereo-inverse với $\lVert \mathbf{u} \rVert^2 = 1$, $\varphi_N^{-1}(1, 0) = (2, 0, 0)/2 = (1, 0, 0)$, một điểm của xích đạo. Với $\mathbf{u} = \mathbf{0}$, $\varphi_N^{-1}(0, 0) = (0, 0, -1)$, cực nam.
3. Không. Giả sử một lân cận của gốc tọa độ đồng phôi với một tập mở của $\mathbb{R}$. Nghịch ảnh của khoảng quanh ảnh của gốc là một lân cận $U$ đồng phôi với một khoảng mở. Vậy $U$ bỏ đi gốc có đúng hai thành phần liên thông. Nhưng $U$ chứa một đoạn ngắn của mỗi nửa trục trong bốn nửa trục, nên $U$ bỏ đi gốc tách thành ít nhất bốn mảnh mở rời nhau.
:::

::: answer chk:smf-atlases
1. Theo @eq:smf-inversion, $\varphi_S \circ \varphi_N^{-1}(3, 4) = (3, 4)/25 = (0.12, 0.16)$. Định thức Jacobi là $-1/\lVert \mathbf{u} \rVert^4 = -1/625$.
2. Có. Ánh xạ $\psi$ trơn, và $\psi'(t) = 3t^2 + 1 > 0$. Vậy $\psi$ là một song ánh từ $\mathbb{R}$ lên $\mathbb{R}$, và nghịch đảo của nó trơn theo định lý hàm ngược một biến. Cả hai ánh xạ chuyển $\psi \circ \mathrm{id}^{-1} = \psi$ và $\mathrm{id} \circ \psi^{-1} = \psi^{-1}$ đều trơn.
3. Có. Các ánh xạ chuyển với bản đồ đồng nhất là $\log$ trên $(0, \infty)$ và $\exp$ trên $\mathbb{R}$, và cả hai đều trơn. Một bản đồ tương thích với mỗi bản đồ của $\mathcal{A}$ thì nằm trong tập bản đồ tối đại.
:::

::: answer chk:smf-examples
1. Không. Ma trận $\mathrm{diag}(1, 0)$ có hạng $1$, và $\mathrm{diag}(1, \varepsilon)$ có hạng $2$ với mỗi $\varepsilon \ne 0$. Vậy không có quả cầu nào quanh $\mathrm{diag}(1, 0)$ nằm trong tập đó.
2. Các tích $\alpha \times \beta \times \gamma$ gồm ba bản đồ chọn từ hai bản đồ góc cho $2^3 = 8$ bản đồ. Số chiều là $1 + 1 + 1 = 3$.
3. Theo @eq:smf-stereographic với $z$ thay bởi $-z$, $\varphi_S^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, 1 - \lVert \mathbf{u} \rVert^2 \big)/(1 + \lVert \mathbf{u} \rVert^2)$. Tọa độ thứ ba của nó dương khi và chỉ khi $\lVert \mathbf{u} \rVert < 1$. Trên tập này, $\gamma_3^+ \circ \varphi_S^{-1}(\mathbf{u}) = 2\mathbf{u}/(1 + \lVert \mathbf{u} \rVert^2)$.
:::

::: answer chk:smf-projective
1. Với đường thẳng qua $(2, -4, 2)$: $\varphi_1 = (-4/2, 2/2) = (-2, 1)$, $\varphi_2 = (2/(-4), 2/(-4)) = (-1/2, -1/2)$ và $\varphi_3 = (2/2, -4/2) = (1, -2)$.
2. Một điểm $[x : y : z]$ không nằm trong bản đồ nào khi $x = 0$ và $y = 0$. Vậy đó là đúng một điểm $[0 : 0 : 1]$.
3. Ma trận $X$ có các hàng $(1, 0)$, $(1, 1)$, $(0, 1)$ và $(1, 0)$. Ở đây $X_I$ có các hàng $(1, 0)$ và $(1, 1)$, với nghịch đảo có các hàng $(1, 0)$ và $(-1, 1)$. Các hàng $3$ và $4$ của $X X_I^{-1}$ là $(-1, 1)$ và $(1, 0)$. Vậy giá trị của bản đồ là $\begin{pmatrix} -1 & 1 \\ 1 & 0 \end{pmatrix}$.
:::

::: answer chk:smf-rotations
1. Ma trận đưa $\mathbf{e}_1 \mapsto \mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$, nên nó giữ nguyên $(1, 1, 1)$. Vết của nó là $0 = 1 + 2\cos\theta$, nên $\theta = 2\pi/3$. Phần phản đối xứng $(A - A^{\mathsf T})/2$ là $\sin\theta \, K$ với $K$ là ma trận mũ của $\mathbf{n} = (1, 1, 1)/\sqrt{3}$. Vậy $A$ là phép quay một góc $2\pi/3$ quanh $(1, 1, 1)/\sqrt{3}$.
2. Nó là phép quay một góc $\pi$ quanh $\mathbf{e}_3$. Trong quả cầu, nó là cặp điểm đối nhau $\pm \pi \mathbf{e}_3$ của mặt cầu biên, mà thương dán lại với nhau. @alg:smf-axis-angle trả về $\pi \mathbf{e}_3$.
3. Theo @eq:smf-cayley với $\theta = \pi/2$ và $\mathbf{n} = \mathbf{e}_1$, vectơ Cayley là $-\tan(\pi/4) \, \mathbf{e}_1 = (-1, 0, 0)$.
:::

::: answer chk:smf-boundary
1. Có. Ánh xạ đồng nhất của $[0, 1)$ là một bản đồ lên tập mở $[0, 1)$ của $\mathbb{H}^1 = [0, \infty)$. Nó đưa $0$ vào $\partial \mathbb{H}^1$ và các điểm còn lại vào $x > 0$. Vậy biên là $\{ 0 \}$.
2. Cả hai đường tròn $\lVert \mathbf{x} \rVert = 1$ và $\lVert \mathbf{x} \rVert = 2$. Gần đường tròn ngoài, dùng bản đồ của @ex:smf-closed-ball với $2 - \lVert \mathbf{x} \rVert$ làm tọa độ cuối, và gần đường tròn trong, dùng $\lVert \mathbf{x} \rVert - 1$.
3. Các điểm của quả cầu mở $\lVert \mathbf{x} \rVert < 1$ là điểm trong, nhờ bản đồ đồng nhất. Các điểm của mặt cầu $S^2$ là điểm biên, theo @ex:smf-closed-ball.
:::

::: answer chk:smf-link-g3
1. Tham số hóa này là nghịch đảo của bản đồ đồ thị $\gamma_3^+(x, y, z) = (x, y)$ trên bán cầu trên mở $z > 0$.
2. Có. Bỏ đi đỉnh, mặt nón là hợp của hai tập rời nhau $z = \sqrt{x^2 + y^2}$ và $z = -\sqrt{x^2 + y^2}$ trên $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$. Hàm $\sqrt{x^2 + y^2}$ trơn ở đó. Vậy hai bản đồ đồ thị tạo thành một tập bản đồ trơn, theo @prop:smf-graph-charts, và mặt nón bỏ đi đỉnh là một $2$-đa tạp trơn có hai thành phần liên thông.
:::

## Bài tập

::: solution exr:smf-circle-graph
Nghịch đảo của $\gamma_2^+$ là $x \mapsto (x, \sqrt{1 - x^2})$ trên $(-1, 1)$. Phần chung của các miền là cung với $x > 0$ và $y > 0$, và $\gamma_2^+$ đưa nó lên $(0, 1)$. Vậy
$$ \gamma_1^+ \circ (\gamma_2^+)^{-1}(x) = \sqrt{1 - x^2} , \qquad 0 < x < 1 . $$
Đạo hàm của nó là $-x/\sqrt{1 - x^2}$, âm trên $(0, 1)$. Ánh xạ là một song ánh từ $(0, 1)$ lên $(0, 1)$, và nghịch đảo $y \mapsto \sqrt{1 - y^2}$ của nó có cùng dạng. Vậy nó là một vi phôi. Các ánh xạ chuyển khác có cùng dạng, với vài dấu thay đổi.
:::

::: solution exr:smf-circle-one-chart
Giả sử $\varphi$ là một phép đồng phôi từ $S^1$ lên một tập mở $W$ của $\mathbb{R}$.

Bằng tính compact: $W$ compact, nên nó đóng và bị chặn. Nó khác rỗng, và vừa mở vừa đóng trong không gian liên thông $\mathbb{R}$. Vậy $W = \mathbb{R}$, vốn không bị chặn.

Bằng tính liên thông: $W$ liên thông, nên nó là một khoảng mở $(a, b)$. Lấy một điểm $p \in S^1$. Khi đó $S^1 \setminus \{ p \}$ liên thông, vì nó là ảnh của một khoảng mở các góc. Nhưng ảnh của nó $(a, b) \setminus \{ \varphi(p) \}$ có hai thành phần liên thông.
:::

::: solution exr:smf-gr-small
Số chiều của $\mathrm{Gr}(k, \mathbb{R}^n)$ là $k(n - k)$, và có một bản đồ tọa độ cho mỗi tập $I$ gồm $k$ chỉ số, nên có $\binom{n}{k}$ bản đồ. Với $\mathrm{Gr}(2, \mathbb{R}^4)$: số chiều $4$ và $6$ bản đồ. Với $\mathrm{Gr}(3, \mathbb{R}^5)$: số chiều $6$ và $10$ bản đồ. Với $k = n - 1$: số chiều $n - 1$ và $n$ bản đồ. Mỗi siêu phẳng được xác định bởi đường pháp tuyến của nó, nên $\mathrm{Gr}(n - 1, \mathbb{R}^n)$ lại là $\mathbb{R}P^{n-1}$, như @exr:smf-gr-dual cho thấy với $n = 3$.
:::

::: solution exr:smf-odd-powers
Nghịch đảo của $\psi_k$ là căn bậc $k$ thực, $t \mapsto t^{1/k}$, với dấu của $t$. Vậy $\psi_m \circ \psi_k^{-1}(t) = t^{m/k}$, hiểu với dấu của $t$. Nếu $m/k$ không phải là số nguyên, ánh xạ này không trơn tại $0$: một đạo hàm nào đó có cấp không quá $\lceil m/k \rceil$ không bị chặn gần $0$. Nếu $m/k$ là một số nguyên lớn hơn $1$, ánh xạ trơn, nhưng nghịch đảo $t^{k/m}$ của nó thì không. Vậy $\psi_k$ và $\psi_m$ tương thích khi và chỉ khi $k = m$.

Vậy các bản đồ cho vô hạn cấu trúc trơn, một tập bản đồ tối đại cho mỗi $k$ lẻ, và chúng đều khác nhau. Chương 2 chứng minh rằng mỗi cấu trúc trong số đó vi phôi với cấu trúc chuẩn của $\mathbb{R}$, qua ánh xạ $\psi_k$.
:::

::: solution exr:smf-stereo-sn
Viết $s = \lVert \mathbf{u} \rVert^2$. Như trong @eq:smf-stereo-inverse, $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$. Khi đó $1 + x^{n+1} = 2s/(s + 1)$, và
$$ \varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \frac{2\mathbf{u}}{s + 1} \cdot \frac{s + 1}{2s} = \frac{\mathbf{u}}{s} . $$
Các đạo hàm riêng của $u^i/s$ là $\delta^i_j/s - 2u^i u^j/s^2$. Vậy ma trận Jacobi là $s^{-1}(I - 2\mathbf{v}\mathbf{v}^{\mathsf T})$ với vectơ đơn vị $\mathbf{v} = \mathbf{u}/\lVert \mathbf{u} \rVert$. Ma trận $I - 2\mathbf{v}\mathbf{v}^{\mathsf T}$ là phép phản xạ qua siêu phẳng trực giao với $\mathbf{v}$, có định thức $-1$. Vậy định thức Jacobi là $-s^{-n} = -\lVert \mathbf{u} \rVert^{-2n}$.
:::

::: solution exr:smf-circle-charts
Trước hết là đồng nhất thức. Với $h = \theta/2$,
$$ \tan\Big( \frac{\pi}{4} + h \Big) = \frac{\cos h + \sin h}{\cos h - \sin h} = \frac{(\cos h + \sin h)^2}{\cos^2 h - \sin^2 h} = \frac{1 + \sin\theta}{\cos\theta} = \frac{\cos\theta}{1 - \sin\theta} , $$
trong đó bước cuối dùng $(1 + \sin\theta)(1 - \sin\theta) = \cos^2\theta$.

Miền của $\alpha_\pi$ là $S^1 \setminus \{ (-1, 0) \}$, và miền của $\varphi_N$ là $S^1 \setminus \{ (0, 1) \}$. Vậy phần chung gồm các góc $\theta \in (-\pi, \pi/2) \cup (\pi/2, \pi)$, và ánh xạ chuyển ở đó là $\theta \mapsto \tan(\pi/4 + \theta/2)$. Trên $(-\pi, \pi/2)$, góc $\pi/4 + \theta/2$ chạy qua $(-\pi/4, \pi/2)$, và trên $(\pi/2, \pi)$ nó chạy qua $(\pi/2, 3\pi/4)$. Trên mỗi mảnh, $\tan$ trơn với đạo hàm dương $\frac12 \sec^2$, và nghịch đảo của nó là $s \mapsto 2\arctan s - \pi/2$ cộng $0$ hoặc $2\pi$, vốn trơn. Các ảnh là $(-1, \infty)$ và $(-\infty, -1)$, nên ánh xạ chuyển là một vi phôi lên $\mathbb{R} \setminus \{ -1 \} = \varphi_N(\text{phần chung})$.
:::

::: solution exr:smf-rp1
1. Nhân $(x, y)$ với $\lambda \ne 0$ sẽ nhân tử số và mẫu số của $Q$ với $\lambda^2$. Vậy $Q$ được định nghĩa tốt. Với $x + iy = re^{i\theta}$, tử số là cặp phần thực và phần ảo của $(x + iy)^2 = r^2 e^{2i\theta}$. Vậy $Q[x : y]$ là điểm $e^{2i\theta}$ của $S^1$. Một đường thẳng của $\mathbb{R}^2$ xác định $\theta$ sai khác một bội của $\pi$, nên $2\theta$ được xác định sai khác một bội của $2\pi$. Mỗi điểm $e^{i\beta}$ của $S^1$ đến từ đúng một đường thẳng, với $\theta = \beta/2$. Vậy $Q$ là một song ánh.
2. Ở đây $\varphi_1^{-1}(s) = [1 : s]$, và $Q[1 : s] = (1 - s^2, 2s)/(1 + s^2)$. Tọa độ thứ nhất của nó lớn hơn $-1$, nên nó nằm trong miền của $\sigma_-$. Khi đó $1 + x = 2/(1 + s^2)$, và $\sigma_-(Q[1 : s]) = 2s/2 = s$. Tương tự, $Q[s : 1] = (s^2 - 1, 2s)/(s^2 + 1)$ và $1 - x = 2/(s^2 + 1)$, nên $\sigma_+(Q[s : 1]) = s$.
3. Phần 2 nói rằng $\sigma_- \circ Q = \varphi_1$ trên $U_1$ và $\sigma_+ \circ Q = \varphi_2$ trên $U_2$. Ngoài ra $Q[0 : 1] = (-1, 0)$ và $Q[1 : 0] = (1, 0)$, nên $Q(U_1)$ và $Q(U_2)$ là miền của $\sigma_-$ và $\sigma_+$. Vậy $Q$ là một phép đồng phôi, và nó chuyển tập bản đồ $\{ \varphi_1, \varphi_2 \}$ thành tập bản đồ $\{ \sigma_-, \sigma_+ \}$ của $S^1$. Các bản đồ $\sigma_\pm$ là các bản đồ chiếu nổi từ $(\pm 1, 0)$, và chúng tương thích với $\varphi_N$ và $\varphi_S$. Chẳng hạn, $\sigma_+ \circ \varphi_N^{-1}(t) = (t + 1)/(t - 1)$ với $t \ne 1$, một ánh xạ trơn có nghịch đảo trơn cùng dạng. Chương 2 gọi một ánh xạ $Q$ như vậy là một vi phôi.
:::

::: solution exr:smf-torus-quotient
1. Hai điểm của một hình vuông mở cạnh $1$ sai khác nhau một vectơ có cả hai tọa độ nằm trong $(-1, 1)$. Vậy chúng không bao giờ sai khác nhau một vectơ khác không của $\mathbb{Z}^2$, và $q$ đơn ánh trên $W_{\mathbf{a}}$. Ánh xạ $q$ mở, vì $q^{-1}(q(O))$ là hợp của các tịnh tiến $O + \mathbf{n}$, $\mathbf{n} \in \mathbb{Z}^2$. Vậy $q|_{W_{\mathbf{a}}}$ là một phép đồng phôi lên tập mở $q(W_{\mathbf{a}})$, và $\chi_{\mathbf{a}}$ là một phép đồng phôi lên $W_{\mathbf{a}}$. Riêng bốn hình vuông có tâm $(0, 0)$, $(\frac12, 0)$, $(0, \frac12)$ và $(\frac12, \frac12)$ đã phủ $T$. Với hai bản đồ, $\chi_{\mathbf{b}} \circ \chi_{\mathbf{a}}^{-1}(\mathbf{x})$ là điểm của $W_{\mathbf{b}}$ sai khác $\mathbf{x}$ một vectơ của $\mathbb{Z}^2$. Vậy trên mỗi tập mở rời nhau $W_{\mathbf{a}} \cap (W_{\mathbf{b}} - \mathbf{n})$, nó là $\mathbf{x} \mapsto \mathbf{x} + \mathbf{n}$, vốn trơn.
2. $E$ được định nghĩa tốt, vì $e^{2\pi i(s + n)} = e^{2\pi i s}$, và nó là một song ánh, vì $e^{2\pi i s}$ xác định $s$ sai khác một số nguyên. Nó liên tục, vì $E \circ q$ liên tục. Mỗi điểm của $S^1 \times S^1$ có một tích các bản đồ góc $\alpha \times \beta$ gần nó. Trong một bản đồ như vậy, $(\alpha \times \beta) \circ E \circ \chi_{\mathbf{a}}^{-1}(s, t) = (2\pi s + c_1, 2\pi t + c_2)$ gần mỗi điểm, với các hằng số $c_1, c_2$ là bội của $2\pi$. Ánh xạ này trơn với nghịch đảo trơn. Vậy $E$ là một phép đồng phôi, vì nó là phép đồng phôi trong các bản đồ, và $T$ Hausdorff vì $S^1 \times S^1$ Hausdorff. Các bản đồ $\chi_{\mathbf{a}} \circ E^{-1}$ tương thích với tích của các bản đồ góc.
:::

::: solution exr:smf-hemisphere
Gần một điểm của xích đạo với $x > 0$, cho $\varphi(x, y, z) = (y, z)$ trên $H \cap \{ x > 0 \}$. Nó đưa tập này lên nửa đĩa $\{ y^2 + z^2 < 1, z \ge 0 \}$, một tập mở của $\mathbb{H}^2$, với nghịch đảo $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, y, z)$. Nghịch đảo mở rộng được thành một ánh xạ trơn trên đĩa mở, nên nó trơn theo nghĩa của @sec:smf-boundary. Tương tự, $(x, y, z) \mapsto (y, z)$ trên $x < 0$ và $(x, y, z) \mapsto (x, z)$ trên $y > 0$ và trên $y < 0$ là các bản đồ. Cùng với $\gamma_3^+$ trên $z > 0$, chúng phủ $H$.

Các ánh xạ chuyển là trơn. Từ bản đồ trên $x > 0$ sang $\gamma_3^+$, nó là $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, y)$ trên $z > 0$. Từ bản đồ trên $x > 0$ sang bản đồ trên $y > 0$, nó là $(y, z) \mapsto (\sqrt{1 - y^2 - z^2}, z)$ trên $y > 0$. Các ánh xạ còn lại có cùng dạng. Các bản đồ đưa các điểm với $z = 0$ vào $\partial \mathbb{H}^2$, và các điểm với $z > 0$ vào nửa mặt phẳng mở. Vậy $\partial H$ là xích đạo.
:::

::: solution exr:smf-two-subspaces
Lấy $\mathbf{a} \notin A$. Nếu $\mathbf{a} \notin B$, thì $\mathbf{a} \notin A \cup B$. Trái lại, $\mathbf{a} \in B$. Lấy $\mathbf{b} \notin B$. Nếu $\mathbf{b} \notin A$, ta lại xong. Trái lại, $\mathbf{b} \in A$. Bây giờ xét $\mathbf{a} + \mathbf{b}$. Nếu nó nằm trong $A$, thì $\mathbf{a} = (\mathbf{a} + \mathbf{b}) - \mathbf{b} \in A$. Nếu nó nằm trong $B$, thì $\mathbf{b} = (\mathbf{a} + \mathbf{b}) - \mathbf{a} \in B$. Cả hai đều sai, nên $\mathbf{a} + \mathbf{b} \notin A \cup B$.
:::

::: solution exr:smf-gr-dual
Phần bù trực giao của một mặt phẳng qua $0$ trong $\mathbb{R}^3$ là một đường thẳng qua $0$, và phần bù trực giao của một đường thẳng là một mặt phẳng. Vì $(S^\perp)^\perp = S$, ánh xạ $D$ là một song ánh với nghịch đảo $L \mapsto L^\perp$.

Mặt phẳng $z = ax + by$ là tập các điểm trực giao với $(a, b, -1)$. Vậy $D$ đưa nó tới $[a : b : -1]$, và $\varphi_3[a : b : -1] = (-a, -b)$. Miền của bản đồ là tập các mặt phẳng không chứa trục $z$, và $D$ đưa nó lên tập $U_3$ các đường thẳng có tọa độ thứ ba khác không. Trong hai bản đồ, $D$ là $(a, b) \mapsto (-a, -b)$, một ánh xạ tuyến tính có nghịch đảo tuyến tính. Các bản đồ khác cho cùng kết quả sau một phép hoán vị các tọa độ, nên $D$ trơn với nghịch đảo trơn.
:::

::: solution exr:smf-chart-lemma-conditions
1. Cho $M$ là đường thẳng có hai gốc, với các bản đồ $\varphi_1, \varphi_2$ từ hai bản sao lên $\mathbb{R}$. Mỗi bản đồ là một song ánh lên $\mathbb{R}$, và $\varphi_1(U_1 \cap U_2) = \mathbb{R} \setminus \{ 0 \}$ mở. Các ánh xạ chuyển là ánh xạ đồng nhất của $\mathbb{R} \setminus \{ 0 \}$, và hai bản đồ đã phủ. Vậy các điều kiện 1 đến 4 thỏa. Với hai gốc $0_1$ và $0_2$, không có bản đồ nào chứa cả hai, và các miền bản đồ duy nhất chứa chúng là $U_1$ và $U_2$, vốn giao nhau. Vậy điều kiện 5 không thỏa. Tôpô không Hausdorff, theo @prop:smf-two-origins.
2. Bây giờ điểm $t \ne 0$ của bản sao thứ nhất là điểm $1/t$ của bản sao thứ hai. Các điều kiện 1 đến 4 thỏa như trước, và ánh xạ chuyển $t \mapsto 1/t$ trên $\mathbb{R} \setminus \{ 0 \}$ trơn. Các điểm $0_1$ và $0_2$ lại không nằm trong bản đồ chung nào, và $U_1, U_2$ giao nhau. Vậy điều kiện 5 không thỏa với hai bản đồ. Thêm thu hẹp của $\varphi_1$ và $\varphi_2$ trên các tập $U'_1 = \varphi_1^{-1}(-1, 1)$ và $U'_2 = \varphi_2^{-1}(-1, 1)$. Một điểm của $U'_1$ khác $0_1$ là điểm $1/t$ của bản sao thứ hai, với $\lvert 1/t \rvert > 1$. Vậy $U'_1$ và $U'_2$ rời nhau, và chúng tách $0_1$ khỏi $0_2$. Hai điểm khác $0_2$ cùng nằm trong $U_1$, và hai điểm khác $0_1$ cùng nằm trong $U_2$. Các điều kiện 2 và 3 cho các bản đồ mới thỏa, vì $\varphi_1(U_1 \cap U'_2) = \{ \lvert t \rvert > 1 \}$, và tương tự. Ánh xạ cho bởi $\varphi_N^{-1}$ của $S^1$ trên bản sao thứ nhất, và bởi $\varphi_S^{-1}$ trên bản sao thứ hai, là một song ánh lên $S^1$, vì $\varphi_S \circ \varphi_N^{-1}(t) = 1/t$. Nó chuyển các bản đồ thành các bản đồ chiếu nổi.
3. Lấy $M = \mathbb{R} \times \mathbb{R}$ như một tập hợp, và với mỗi $a \in \mathbb{R}$, lấy bản đồ $U_a = \mathbb{R} \times \{ a \}$, $\varphi_a(t, a) = t$. Các bản đồ là song ánh lên $\mathbb{R}$, các bản đồ khác nhau có miền rời nhau, và ánh xạ chuyển của một bản đồ với chính nó là ánh xạ đồng nhất. Vậy các điều kiện 1, 2, 3 và 5 thỏa. Không có họ đếm được nào trong các $U_a$ phủ $M$, nên điều kiện 4 không thỏa. Với tôpô của bổ đề, $M$ là một hợp không đếm được các đường thẳng mở rời nhau. Nó không đếm được thứ hai.
:::

::: solution exr:smf-gr-atlas
Các hàng của $X$ có chỉ số trong $J = \{ 1, 3 \}$ tạo thành $X_J = \begin{pmatrix} 1 & 0 \\ a & b \end{pmatrix}$, với $\det X_J = b$. Vậy miền là tập $b \ne 0$. Trên đó $X_J^{-1} = \begin{pmatrix} 1 & 0 \\ -a/b & 1/b \end{pmatrix}$. Các hàng $2$ và $4$ của $X X_J^{-1}$ là $(0, 1) X_J^{-1} = (-a/b, 1/b)$ và $(c, d) X_J^{-1} = (c - ad/b, d/b)$. Vậy ánh xạ chuyển là
$$ \begin{pmatrix} a & b \\ c & d \end{pmatrix} \mapsto \begin{pmatrix} -a/b & 1/b \\ c - ad/b & d/b \end{pmatrix} , \qquad b \ne 0 . $$
Nó là một ánh xạ hữu tỉ với mẫu $b$, nên nó trơn trên miền của nó, như @prop:smf-grassmannian-dimension khẳng định.
:::

::: solution exr:smf-gr-compact
Tập $\mathcal{V}$ đóng trong $\mathbb{R}^{nk}$, vì nó là tập nơi ánh xạ liên tục $X \mapsto X^{\mathsf T} X$ nhận giá trị $I$. Nó bị chặn, vì mỗi cột của $X$ là một vectơ đơn vị. Vậy $\mathcal{V}$ compact. Mỗi không gian con $k$ chiều có một cơ sở trực chuẩn, theo quá trình Gram-Schmidt, và ma trận có các cột là cơ sở đó nằm trong $\mathcal{V}$. Vậy $\pi$ là toàn ánh.

Với một bản đồ tọa độ có tập chỉ số $I$, tập $\mathcal{V}_I = \{ X \in \mathcal{V} : \det X_I \ne 0 \}$ mở trong $\mathcal{V}$, và $\pi(X) \in U_I$ khi và chỉ khi $X \in \mathcal{V}_I$. Trên $\mathcal{V}_I$, giá trị bản đồ $\varphi_I(\pi(X))$ là ma trận gồm các hàng của $X X_I^{-1}$ nằm ngoài $I$. Các phần tử của nó là các hàm hữu tỉ theo các phần tử của $X$, nên nó liên tục. Vì $\varphi_I$ là một phép đồng phôi của tập mở $U_I$, ánh xạ $\pi$ liên tục trên mỗi $\mathcal{V}_I$, và các tập này phủ $\mathcal{V}$. Vậy $\pi$ liên tục, và $\mathrm{Gr}(k, \mathbb{R}^n) = \pi(\mathcal{V})$ compact.
:::

::: solution exr:smf-log-chart
Theo @prop:smf-so3-ball, $F$ liên tục và đơn ánh trên $B$. Một phép quay góc $\theta < \pi$ quanh $\mathbf{n}$ là $F(\theta\mathbf{n})$, nên $F(B) = V$. Theo @eq:smf-cayley, với $\theta = \lVert \mathbf{v} \rVert$ và $\mathbf{n} = \mathbf{v}/\lVert \mathbf{v} \rVert$,
$$ h(\mathbf{v}) = c \circ F(\mathbf{v}) = -\tan(\lVert \mathbf{v} \rVert/2) \, \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} , \qquad h(\mathbf{0}) = \mathbf{0} . $$
Hàm $r \mapsto \tan(r/2)$ tăng từ $0$ tới $\infty$ trên $[0, \pi)$. Vậy $h$ là một song ánh từ $B$ lên $\mathbb{R}^3$, với nghịch đảo $\mathbf{w} \mapsto -2\arctan(\lVert \mathbf{w} \rVert) \, \mathbf{w}/\lVert \mathbf{w} \rVert$. Ngoài $\mathbf{0}$, cả hai ánh xạ đều trơn. Tại $\mathbf{0}$, viết $h(\mathbf{v}) = -g(\lVert \mathbf{v} \rVert^2) \, \mathbf{v}$, trong đó $g(r^2) = \tan(r/2)/r$. Chuỗi lũy thừa của $\tan(r/2)/r$ chỉ có các lũy thừa chẵn của $r$, nên $g$ trơn gần $0$, và $h$ trơn. Nghịch đảo trơn tại $\mathbf{0}$ theo cùng cách, vì $\arctan(r)/r$ cũng chỉ có các lũy thừa chẵn.

Vậy $h$ là một vi phôi từ $B$ lên $\mathbb{R}^3$. Vì $c$ là một phép đồng phôi từ $V$ lên $\mathbb{R}^3$ theo @prop:smf-cayley, $F = c^{-1} \circ h$ là một phép đồng phôi từ $B$ lên $V$. Các ánh xạ chuyển của $(V, F^{-1})$ với bản đồ Cayley $(V, c)$ là $h$ và $h^{-1}$, vốn trơn. Với một bản đồ Cayley thứ hai $c_B$, ánh xạ chuyển là $(c_B \circ c^{-1}) \circ h$, trơn theo @thm:smf-so3, và nghịch đảo của nó cũng vậy. Vậy $(V, F^{-1})$ tương thích với tập bản đồ của @thm:smf-so3, và nó nằm trong tập bản đồ tối đại.
:::

::: solution exr:smf-product-boundary
Với một bản đồ $(U, \varphi)$ của $M$, cho
$$ \Phi_0(p, t) = (\varphi(p), t) \text{ trên } U \times [0, 1) , \qquad \Phi_1(p, t) = (\varphi(p), 1 - t) \text{ trên } U \times (0, 1] . $$
Cả hai đi lên các tập mở của $\mathbb{R}^n \times [0, \infty) = \mathbb{H}^{n+1}$, và chúng là các phép đồng phôi. Chúng phủ $M \times [0, 1]$, vốn Hausdorff và đếm được thứ hai vì là một tích. Một ánh xạ chuyển có dạng $(\mathbf{x}, t) \mapsto (\psi \circ \varphi^{-1}(\mathbf{x}), t)$ hoặc $(\psi \circ \varphi^{-1}(\mathbf{x}), 1 - t)$, vốn trơn, với một mở rộng trơn lên một tập mở của $\mathbb{R}^{n+1}$. Vậy các bản đồ này tạo thành một tập bản đồ trơn. Chúng đưa các điểm với $t = 0$ hoặc $t = 1$ vào $\partial \mathbb{H}^{n+1}$, và các điểm còn lại vào nửa không gian mở. Vậy $\partial(M \times [0, 1]) = M \times \{ 0, 1 \}$.

Với hình vuông, nhân tử thứ nhất $[0, 1]$ cũng có biên. Bản đồ tích tại góc $(0, 0)$ đưa một lân cận lên một mảnh $\{ x \ge 0, y \ge 0 \}$ của một phần tư mặt phẳng, vốn không phải là một tập mở của $\mathbb{H}^2$. Vậy các bản đồ tích không phải là bản đồ theo nghĩa của @def:smf-manifold-with-boundary. Có những phép đồng phôi từ một lân cận của góc lên một tập mở của $\mathbb{H}^2$, nhưng theo phần lỗi hay gặp của @sec:smf-boundary, không phép nào trong số đó trơn với nghịch đảo trơn trong các tọa độ tích.
:::

::: solution exr:smf-riemann
Trong Phần I, §1, Riemann phân biệt các đa tạp rời rạc với các đa tạp liên tục, và gọi các trường hợp riêng của một đa tạp liên tục là các điểm của nó. Trong §2, ông dựng từng bước các đa tạp mở rộng. Một điểm di chuyển theo một cách xác định qua một đa tạp liên tục cho một đa tạp mở rộng một lần. Một đa tạp mở rộng một lần chuyển sang một đa tạp khác theo một cách xác định cho một đa tạp mở rộng hai lần. Tổng quát, một đa tạp mở rộng $n$ lần đến từ một đa tạp mở rộng $(n - 1)$ lần theo cách này.

Trong §3, ông đi theo chiều ngược lại. Một hàm liên tục của vị trí có các tập mức là các đa tạp có số chiều ít hơn một sẽ cắt đa tạp thành các tập mức này. Lặp lại bước này quy việc xác định một vị trí về $n$ phép xác định đại lượng, tức $n$ tọa độ.

Vắng mặt là tôpô, với tính Hausdorff và tính đếm được thứ hai, các bản đồ như những phép đồng phôi lên các tập mở, và mọi điều kiện trên các phép đổi tọa độ, chẳng hạn tính trơn của chúng. Riemann làm việc với từng hệ tọa độ một, và việc chuyển giữa các hệ không phải là chủ đề của ông trong Phần I.

Ở cuối §3, ông nêu tên các đa tạp trong đó một vị trí không cần một số hữu hạn phép xác định đại lượng, mà cần một dãy vô hạn hoặc một đa tạp liên tục các phép xác định như vậy. Các ví dụ của ông là các cách xác định có thể có của một hàm trên một miền cho trước, và các hình dạng có thể có của một hình trong không gian. Trong tiếng Đức: “Solche Mannigfaltigkeiten bilden z. B. die möglichen Bestimmungen einer Function für ein gegebenes Gebiet, die möglichen Gestalten einer räumlichen Figur u. s. w.”
:::

::: solution exr:smf-whitney
Các ánh xạ $\phi_i \colon Q \to M$ của Whitney là đơn ánh, với các ảnh $U_i$. Các nghịch đảo $\phi_i^{-1} \colon U_i \to Q$ của chúng là các bản đồ lên quả cầu mở $Q$, như trong điều kiện 1. Giả thiết $(\alpha)$, rằng các $U_i$ phủ $M$, với hữu hạn hoặc đếm được ánh xạ, là điều kiện 4. Giả thiết $(\beta)$, rằng mỗi $Q_{ij} = \phi_i^{-1}(U_j)$ mở, là điều kiện 2. Giả thiết $(\delta)$, rằng $h_{ij} = \phi_j^{-1}\phi_i$ thuộc lớp $C^r$ với định thức Jacobi không bao giờ bằng $0$, là điều kiện 3, với $C^r$ thay cho trơn. Với một $h_{ij}$ trơn có nghịch đảo trơn $h_{ji}$, điều kiện về định thức Jacobi suy ra từ quy tắc dây chuyền.

Giả thiết $(\gamma)$ cấm một dãy $x_k$ trong $Q_{ij}$ với $x_k \to x \in Q - Q_{ij}$ và $h_{ij}(x_k) \to x' \in Q - Q_{ji}$. Trong trường hợp đó, các điểm $\phi_i(x)$ và $\phi_j(x')$ sẽ là hai điểm khác nhau cùng là giới hạn của một dãy $\phi_i(x_k)$. Vậy $(\gamma)$ làm cho $M$ Hausdorff, như điều kiện 5. Trên đường thẳng có hai gốc, với $x_k = 1/k$, dãy $h_{12}(x_k) = 1/k$ dần tới $0 \notin Q_{21}$, điều mà $(\gamma)$ loại trừ. Sau đó Whitney định nghĩa các điểm giới hạn trong $M$ từ các ánh xạ, như bổ đề định nghĩa tôpô.

Trong phần mở đầu, “định lý cơ bản thứ nhất” nói rằng định nghĩa thứ nhất, bằng các lân cận với các phép đổi tọa độ khả vi, không tổng quát hơn định nghĩa thứ hai, bằng các tập con của một không gian Euclid. Mỗi đa tạp khả vi có thể được nhúng vào một không gian Euclid, và thực ra có thể được biến thành một đa tạp giải tích trong một $E_n$ nào đó. Chương 4 chứng minh phần nhúng. Trong một chú thích, ông nêu tên “đa tạp các $k$-phẳng qua một điểm trong không gian $n$ chiều”, tức đa tạp Grassmann của @def:smf-grassmannian.
:::

::: solution exr:smf-compute
1. Theo @eq:smf-stereo-inverse, $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$ với $s = \lVert \mathbf{u} \rVert^2$. Tọa độ thứ ba của nó dương khi và chỉ khi $s > 1$, và khi đó $\gamma_3^+ \circ \varphi_N^{-1}(\mathbf{u}) = 2\mathbf{u}/(s + 1)$. Ma trận Jacobi là $\frac{2}{s + 1} \big( I - \frac{2\mathbf{u}\mathbf{u}^{\mathsf T}}{s + 1} \big)$. Trong số chiều $2$, định thức của nó là $\frac{4}{(s + 1)^2} \big( 1 - \frac{2s}{s + 1} \big) = \frac{4(1 - s)}{(1 + s)^3}$.
2. Phép thử `TestNorthToUpperGraph` so sánh các công thức đóng với `Transition` và `Jacobian` tại $1000$ điểm ngẫu nhiên của $[-3, 3]^2$, và kiểm tra rằng `Transition` báo có phần chung khi và chỉ khi $s > 1$. Tại $\mathbf{u} = (2, 0)$, định thức là $4(1 - 4)/125 = -12/125 = -0.096$.
3. `TestGraphAtlas` chạy `Check` trên $56$ cặp có thứ tự gồm hai bản đồ khác nhau. Mọi cặp đều chồng lên nhau trừ $6$ cặp có thứ tự gồm hai bản đồ đồ thị đối nhau, $\gamma_i^+$ và $\gamma_i^-$ với $i = 1, 2, 3$, có miền là hai bán cầu mở đối nhau. Vậy $50$ cặp chồng lên nhau, và mỗi cặp đều qua phép thử.
:::

::: solution exr:smf-lean
Mathlib có thể hiện `EuclideanSpace.instIsManifoldSphere`, biến mỗi mặt cầu trong một không gian Euclid thành một đa tạp trơn, với các bản đồ chiếu nổi. Vậy `inferInstance` tìm ra nó. Chứng minh thứ hai là bổ đề `mem_chart_source`, đúng trong mọi không gian có bản đồ:

```lean
open Manifold in
example : IsManifold (𝓡 2) ⊤ (Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) := by
  exact inferInstance

example (p : Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) :
    p ∈ (chartAt (EuclideanSpace ℝ (Fin 2)) p).source := by
  exact mem_chart_source _ p
```
:::
