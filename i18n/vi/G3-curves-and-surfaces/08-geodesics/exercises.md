---
title: Bài tập
source: content/G3-curves-and-surfaces/08-geodesics/exercises.md
source_hash: "4593bb9f"
translator: agent
reviewed_by: ""
---

::: exercise exr:geo-sphere-equations {level=1}
Cho $\mathbf{x}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ là bản đồ của mặt cầu đơn vị của @ex:geo-transport-latitude.

1. Viết @eq:geo-equations trong bản đồ này.
2. Chứng minh rằng xích đạo $(t, 0)$ và kinh tuyến $(u_0, t)$ là nghiệm của chúng.
3. Chứng minh rằng phương trình thứ nhất nói rằng $(u'\cos^2 v)' = 0$. Đây là hệ thức nào của @sec:geo-clairaut?
:::

::: exercise exr:geo-torus-kg {level=1}
Cho $\mathbf{x}(u, v) = ((A + R\cos v)\cos u, (A + R\cos v)\sin u, R\sin v)$ là bản đồ của mặt xuyến với $A > R > 0$, cùng pháp tuyến bản đồ của nó.

1. Dùng @eq:geo-kg-lines để tìm $\kappa_g$ của vĩ tuyến $v = v_0$.
2. Những vĩ tuyến nào là đường trắc địa?
3. Vĩ tuyến $v = v_0$ là một đường tròn bán kính $A + R\cos v_0$. Dùng @eq:geo-split để tìm $\lvert k_n \rvert$ trên nó, và so sánh với các độ cong chính của mặt xuyến.
:::

::: exercise exr:geo-cylinder-transport {level=1}
Cho $\mathbf{x}(u, z) = (\cos u, \sin u, z)$ là bản đồ của mặt trụ.

1. Chứng minh rằng cả tám ký hiệu Christoffel của bản đồ này đều bằng không.
2. Chứng minh rằng một trường tiếp xúc $a\,\mathbf{x}_u + b\,\mathbf{x}_z$ dọc theo một đường cong bất kỳ trong bản đồ là song song đúng khi $a$ và $b$ là hằng. Suy ra rằng phép vận chuyển một vòng quanh đường tròn $z = 0$ đưa mỗi vectơ trở về chính nó.
3. Chứng minh rằng dọc theo đường đinh ốc $(\cos t, \sin t, t)$ trường tiếp tuyến là song song, và trường $\mathbf{x}_z$ cũng song song.
:::

::: exercise exr:geo-helix {level=2}
Trên mặt trụ $x^2 + y^2 = 1$ cho $\mathbf{p} = (1, 0, 0)$ và $\mathbf{q} = (1, 0, h)$ với $h > 0$.

1. Dùng @prop:geo-cylinder để chứng minh rằng các đường trắc địa $\boldsymbol{\gamma} \colon [0, 1] \to S$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ và $\boldsymbol{\gamma}(1) = \mathbf{q}$ là các đường cong $\boldsymbol{\gamma}_k(t) = (\cos 2\pi kt, \sin 2\pi kt, ht)$ với $k \in \mathbb{Z}$. Tìm độ dài của chúng.
2. Theo @thm:gpc-lifting, mỗi đường cong $(\cos u(t), \sin u(t), z(t))$ có một hàm góc liên tục $u$. Dùng nó để chứng minh rằng mỗi đường cong trơn từng khúc từ $\mathbf{p}$ tới $\mathbf{q}$ có độ dài ít nhất là $h$. Những đường trắc địa $\boldsymbol{\gamma}_k$ nào là đường cong ngắn nhất?
3. Cho $\mathbf{q}' = (-1, 0, h)$. Tìm các đường trắc địa trên $[0, 1]$ từ $\mathbf{p}$ tới $\mathbf{q}'$ và đường ngắn nhất trong số chúng. Có bao nhiêu đường cong ngắn nhất nối $\mathbf{p}$ và $\mathbf{q}'$?
:::

::: exercise exr:geo-holonomy {level=2}
Trên mặt cầu đơn vị cho $\mathbf{n} = (0, 0, 1)$, $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (0, 1, 0)$. Tam giác trắc địa $T$ với các đỉnh này có ba cạnh là các cung đường tròn lớn, mỗi cung dài $\pi/2$, và có ba góc vuông.

1. Dọc theo một đường trắc địa, trường tiếp tuyến là song song. Dùng @thm:geo-transport-isometry để chứng minh rằng vận chuyển song song dọc theo một đường trắc địa giữ nguyên góc giữa vectơ và tiếp tuyến.
2. Vận chuyển vectơ $(1, 0, 0)$ tại $\mathbf{n}$ dọc theo cung từ $\mathbf{n}$ tới $\mathbf{a}$, rồi dọc theo cung từ $\mathbf{a}$ tới $\mathbf{b}$, rồi dọc theo cung từ $\mathbf{b}$ tới $\mathbf{n}$. Chứng minh rằng kết quả là $(0, 1, 0)$.
3. Vectơ đã quay một góc bao nhiêu? So sánh góc này với diện tích của $T$.
:::

::: exercise exr:geo-cone-clairaut {level=2}
Cho $0 < \alpha < \pi/2$, và cho $\mathbf{x}(u, v) = (v\sin\alpha\cos u, v\sin\alpha\sin u, v\cos\alpha)$, $v > 0$, là mặt nón của @exr:ffm-cone, với nửa góc ở đỉnh $\alpha$.

1. Viết @eq:geo-clairaut-integral cho mặt nón này. Chứng minh rằng một đường trắc địa có tốc độ đơn vị mà không phải là đường sinh thì có $c \ne 0$, và rằng nó luôn cách đỉnh một khoảng ít nhất là $\lvert c \rvert/\sin\alpha$.
2. Đặt $\psi = u\sin\alpha$. Chứng minh rằng mêtric trở thành $dv^2 + v^2\,d\psi^2$, mêtric của mặt phẳng trong tọa độ cực. Suy ra rằng mỗi đường trắc địa không phải là đường sinh thỏa mãn $v\cos(\psi - \psi_0) = d$ với các hằng số $\psi_0$ và $d > 0$, trong đó $\lvert \psi - \psi_0 \rvert < \pi/2$.
3. Chứng minh rằng đường trắc địa của phần 2 tự cắt khi và chỉ khi $\sin\alpha < 1/2$. Nó tự cắt bao nhiêu lần?
:::

::: exercise exr:geo-energy-length {level=2}
Cho $\boldsymbol{\alpha} \colon [a, b] \to S$ là một đường cong trơn từng khúc.

1. Chứng minh $L(\boldsymbol{\alpha})^2 \le 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha})$, với dấu bằng khi và chỉ khi $\boldsymbol{\alpha}$ có tốc độ không đổi.
2. Giả sử $\boldsymbol{\alpha}$ có năng lượng nhỏ nhất trong số các đường cong trơn từng khúc $[a, b] \to S$ từ $\mathbf{p}$ tới $\mathbf{q}$ có các khúc chính quy. Chứng minh rằng nó có tốc độ không đổi và nó là đường ngắn nhất trong số các đường cong này. Bạn có thể dùng điều sau: mỗi đường cong như vậy có một phép tham số hóa lại trên $[a, b]$ với tốc độ không đổi và các khúc chính quy.
3. Ngược lại, cho $\boldsymbol{\alpha}$ là một đường cong ngắn nhất từ $\mathbf{p}$ tới $\mathbf{q}$ có tốc độ không đổi trên $[a, b]$. Chứng minh rằng nó có năng lượng nhỏ nhất trong số các đường cong của phần 2.
:::

::: exercise exr:geo-half-plane {level=2}
Cho $E = G = 1/v^2$ và $F = 0$ trên nửa mặt phẳng $v > 0$, mặt trừu tượng của @ex:egr-half-plane. Các đường trắc địa của nó là các nghiệm của @eq:geo-geodesic cho mêtric này.

1. Dùng các ký hiệu của @exr:egr-half-plane-symbols để viết @eq:geo-equations. Chứng minh rằng $(u_0, e^t)$ là một đường trắc địa có tốc độ đơn vị.
2. Chứng minh rằng $u'/v^2$ không đổi dọc theo mỗi đường trắc địa.
3. Chứng minh rằng $(a + R\tanh t, R/\cosh t)$ là một đường trắc địa có tốc độ đơn vị với $a \in \mathbb{R}$ và $R > 0$, và rằng vết của nó là một nửa đường tròn có tâm trên trục $u$. Dùng @thm:geo-existence để suy ra rằng mỗi đường trắc địa chạy trên một nửa đường thẳng đứng hoặc trên một nửa đường tròn như thế.
:::

::: exercise exr:geo-area-proof {level=3}
Cho $A(r)$ là diện tích của đĩa trắc địa $\exp_{\mathbf{p}}(B_r(\mathbf{0}))$, trong đó $r$ đủ nhỏ để đĩa nằm trong một lân cận chuẩn tắc của $\mathbf{p}$.

1. Chứng minh rằng $A(r) = \int_0^{2\pi}\!\int_0^r g(\rho, \theta)\,d\rho\,d\theta$, với $g$ như trong @thm:geo-jacobi-polar. Giải thích vì sao tia mà bản đồ cực bỏ sót không làm thay đổi diện tích.
2. Dùng @eq:geo-g-taylor để chứng minh $A(r) = \pi r^2 - \frac{\pi}{12}K(\mathbf{p})\,r^4 + O(r^5)$. So sánh $A'(r)$ với @eq:geo-circumference.
3. Trên mặt cầu đơn vị, $A(r) = 2\pi(1 - \cos r)$. Dùng điều này để kiểm tra công thức của phần 2.
:::

::: exercise exr:geo-clairaut-region {level=3}
Cho $\boldsymbol{\gamma}$ là một đường trắc địa có tốc độ đơn vị trên một mặt tròn xoay như trong @sec:geo-clairaut, với hằng số Clairaut $c$.

1. Chứng minh rằng $\varphi \ge \lvert c \rvert$ dọc theo $\boldsymbol{\gamma}$, và rằng $\boldsymbol{\gamma}$ tiếp xúc với vĩ tuyến tại mỗi điểm mà $\varphi = \lvert c \rvert$.
2. Cho $S$ là mặt dây xích $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$. Chứng minh rằng $G v'^2 = 1 - c^2/\cosh^2 v$. Với $\lvert c \rvert < 1$, chứng minh rằng $v$ đơn điệu và rằng $v(t) \to \pm\infty$ khi $t \to \pm\infty$, hoặc ngược lại.
3. Với $\lvert c \rvert > 1$, chứng minh rằng đường trắc địa không vượt qua cổ $v = 0$, và rằng $v'$ đổi dấu đúng một lần. Điều gì xảy ra khi $\lvert c \rvert = 1$?
:::

::: exercise exr:geo-sphere-shortest {level=3}
Cho $\mathbf{p}$ và $\mathbf{q}$ là hai điểm của mặt cầu đơn vị với $\langle \mathbf{p}, \mathbf{q} \rangle = \cos r$, $0 < r < \pi$, và cho $\boldsymbol{\alpha} \colon [a, b] \to S$ là một đường cong trơn từng khúc từ $\mathbf{p}$ tới $\mathbf{q}$. Đặt $\psi(t) = \arccos\langle \boldsymbol{\alpha}(t), \mathbf{p} \rangle$.

1. Ở những nơi $0 < \psi < \pi$, viết $\boldsymbol{\alpha} = \cos\psi\,\mathbf{p} + \sin\psi\,\mathbf{e}$ với một vectơ đơn vị $\mathbf{e}(t)$ trực giao với $\mathbf{p}$. Chứng minh rằng $\lVert \boldsymbol{\alpha}' \rVert^2 = \psi'^2 + \sin^2\psi\,\lVert \mathbf{e}' \rVert^2$.
2. Suy ra rằng $L(\boldsymbol{\alpha}) \ge r$. Hãy xử lý cẩn thận các thời điểm mà $\psi = 0$ hoặc $\psi = \pi$.
3. Chứng minh rằng $L(\boldsymbol{\alpha}) = r$ chỉ khi $\boldsymbol{\alpha}$ chạy một lần dọc theo cung ngắn của đường tròn lớn qua $\mathbf{p}$ và $\mathbf{q}$. Điều gì thay đổi khi $r = \pi$?
:::

::: exercise exr:geo-clairaut1733 {level=4 source=clairaut1733}
Trong một khảo luận đọc trước Viện Hàn lâm Paris vào tháng 12 năm 1733 [@clairaut1733], Clairaut nghiên cứu đường cong mà Cassini đã vạch trên Trái Đất vuông góc với kinh tuyến Paris. Ông chứng minh rằng phương pháp của các nhà đo đạc vạch ra một đường cong mà các cạnh liên tiếp của nó, cùng với phần kéo dài của cạnh trước, luôn nằm trong một mặt phẳng vuông góc với mặt. Ông kết luận rằng đường cong này là đường ngắn nhất giữa các điểm của nó. Trong khảo luận này xuất hiện hệ thức của @thm:geo-clairaut, với góc so với kinh tuyến.

1. Dùng @prop:geo-principal-normal và @eq:geo-split để chứng minh rằng một đường cong có tốc độ đơn vị và $\kappa \ne 0$ mà các mặt phẳng mật tiếp chứa pháp tuyến của mặt là một đường trắc địa.
2. Cho $\psi$ là góc giữa một đường trắc địa có tốc độ đơn vị trên một mặt tròn xoay và kinh tuyến. Chứng minh rằng @eq:geo-clairaut-integral là $r\sin\psi = c$ khi $0 \le \theta \le \pi/2$.
3. Cho $S$ là phỏng cầu $(a\cos v\cos u, a\cos v\sin u, b\sin v)$ với $a > b > 0$. Đường vuông góc với kinh tuyến tại vĩ độ $v_0 \in (0, \pi/2)$ là đường trắc địa xuất phát tại đó theo hướng của $\mathbf{x}_u$. Chứng minh rằng nó nằm giữa các vĩ độ $-v_0$ và $v_0$, và rằng nó cắt xích đạo dưới góc $v_0$ so với xích đạo.
:::

::: exercise exr:geo-gauss1827 {level=4 source=gauss1827}
Trong Mục 15 của cuốn Disquisitiones [@gauss1827], Gauss chứng minh điều sau. Từ cùng một điểm trên một mặt cong, vẽ vô số đường ngắn nhất có độ dài bằng nhau; khi đó đường nối các đầu mút của chúng vuông góc với từng đường đó. Ông thêm một chứng minh không cần tính toán. Cho $AB$ và $AB'$ là hai đường ngắn nhất có cùng độ dài với một góc nhỏ tại $A$, và cho góc tại $B$ giữa $BB'$ và $BA$ là $\pi/2 - \omega$ với $\omega > 0$. Lấy $C$ trên $BA$ với $BC = BB'/\sin\omega$, và coi tam giác nhỏ $BB'C$ là phẳng.

1. Chứng minh rằng định lý của Gauss là một phần của @thm:geo-gauss-lemma.
2. Chứng minh rằng $CB' = BC\cos\omega$ trong một tam giác phẳng $BB'C$ với các dữ kiện này. Suy ra rằng đường đi từ $A$ tới $C$ rồi tới $B'$ có độ dài $AB' - BC(1 - \cos\omega)$, và đây là một mâu thuẫn. Bước nào không chính xác, và vì sao lập luận vẫn thuyết phục với các tam giác nhỏ?
3. Trong Mục 19 Gauss viết mêtric dưới dạng $dp^2 + m^2\,dq^2$, trong đó $p$ là độ dài dọc theo các đường ngắn nhất xuất phát từ một điểm và $q$ là góc của chúng tại điểm đó. Ông tìm được số đo độ cong $k = -\frac{1}{m}\frac{\partial^2 m}{\partial p^2}$, với $m = 0$ và $\partial m/\partial p = 1$ tại $p = 0$. So sánh điều này với @thm:geo-jacobi-polar, và chứng minh rằng $\int_0^P k\,m\,dp = 1 - \frac{\partial m}{\partial p}(P, q)$. Gauss dùng tích phân này trong Mục 20 cho độ cong của một tam giác trắc địa, và Chương 9 phát triển nó xa hơn.
:::

::: exercise exr:geo-bertrand1848 {level=4 source=bertrand1848}
Năm 1848 Bertrand đưa ra một chứng minh ngắn rằng $K$ là nội tại [@bertrand1848]. Ông giữ cố định một đầu của một sợi chỉ ngắn tại một điểm $O$ của mặt và cho sợi chỉ quay, luôn căng trên mặt. Đầu kia vạch ra một đường cong có độ dài không đổi khi mặt bị uốn, và ông tính độ dài này. Diguet [@diguet1848] và Puiseux [@puiseux1848] đưa ra các chứng minh khác trong cùng tập đó. Cho $k_1$, $k_2$ là các độ cong chính tại $O$, cho $\omega$ là góc so với phương chính thứ nhất, và cho $s$ là độ dài của sợi chỉ. Bỏ qua các số hạng cấp $s^4$.

1. Đường trắc địa xuyên tâm theo hướng $\omega$ có độ cong $\lvert k_n(\omega) \rvert$ tại $O$, với $k_n(\omega) = k_1\cos^2\omega + k_2\sin^2\omega$ theo công thức Euler @thm:gmap-euler. Giải thích vì sao. Chứng minh rằng hình chiếu của đường cong lên mặt phẳng tiếp xúc tại $O$ có bán kính cực $\rho(\omega) = s - k_n(\omega)^2 s^3/6$.
2. Đường cong nằm ở độ cao $h(\omega) = k_n(\omega)s^2/2$ phía trên mặt phẳng tiếp xúc. Chứng minh rằng độ dài của nó là $\int_0^{2\pi} \big( \rho + h_\omega^2/(2s) \big)\,d\omega = 2\pi s - \frac{\pi}{3}k_1k_2\,s^3$.
3. Trên mặt cầu đơn vị, đường cong là một đường tròn có độ dài $2\pi\sin s$. Chứng minh rằng ở đó ước lượng $\frac{3}{\pi}(2\pi s - C(s))/s^3$ của @eq:geo-circumference có sai số $s^2/20 + O(s^4)$.
:::

::: exercise exr:geo-shooting-compute {level=2 compute=true}
Dùng `TorusSymbols`, `Shoot` và `Geodesic` của gói `examples/G3/geodesic`, với mặt xuyến $A = 2$, $R = 0.8$ và các điểm $\mathbf{p} = (0, 0.3)$ và $\mathbf{q} = (1.5, 2.0)$ trong bản đồ, như trong @sec:geo-numeric.

1. Các điểm $(1.5, 2.0 - 2\pi)$ và $(1.5 - 2\pi, 2.0)$ của bản đồ cho cùng một điểm của mặt xuyến với $\mathbf{q}$. Bắn tới từng điểm từ $\mathbf{p}$ với giá trị đoán $\mathbf{w}$ bằng điểm đích trừ $\mathbf{p}$, và $400$ bước. Báo cáo số bước của phương pháp Newton, $\mathbf{w}$ và độ dài của đường trắc địa.
2. Với điểm đích $\mathbf{q}$ và giá trị đoán $(1.5, 1.7)$, tính $\mathbf{w}$ với $n = 25, 50, 100, 200, 400$ bước, và so sánh với giá trị ứng với $n = 800$. Chứng minh rằng sai số giảm khoảng $16$ lần khi $n$ tăng gấp đôi. Vì sao?
3. Dọc theo đường trắc địa của phép thử, tính hằng số Clairaut của @eq:geo-clairaut-integral tại điểm đầu, và kiểm tra rằng nó không đổi tại các điểm mà `Geodesic` trả về.
:::

::: exercise exr:geo-lean {level=2 lean=true}
Chứng minh rằng một trường song song có độ dài không đổi dùng $\langle \mathbf{w}, \mathbf{w} \rangle' = 2\langle \mathbf{w}', \mathbf{w} \rangle$, và chứng minh của @thm:geo-transport-isometry dùng cùng quy tắc đó cho hai trường. Hãy hoàn thành hai chứng minh trong Lean, cho các đường cong trong $\mathbb{R}^3$ có đạo hàm đã biết. Các bổ đề `HasDerivAt.inner`, `is_const_of_deriv_eq_zero`, `real_inner_self_eq_norm_sq` và `sq_eq_sq₀` sẽ giúp ích.

```lean
example (v a : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (s t : ℝ) : ‖v s‖ = ‖v t‖ := by
  sorry

example (v w a b : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (hw : ∀ t, HasDerivAt w (b t) t) (h : ∀ t, inner ℝ (a t) (w t) + inner ℝ (v t) (b t) = 0)
    (s t : ℝ) : inner ℝ (v s) (w s) = inner ℝ (v t) (w t) := by
  sorry
```
:::

::: lean exr:geo-lean
:::
