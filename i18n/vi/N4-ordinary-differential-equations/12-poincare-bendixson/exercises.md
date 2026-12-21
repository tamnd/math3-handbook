---
title: "Bài tập"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/exercises.md
source_hash: "f8f0e63f"
translator: agent
reviewed_by: ""
---

::: exercise exr:pbt-polar-cycle {level=1}
Hãy tìm các quỹ đạo tuần hoàn của hệ $r' = r (r - 1)(r - 2)(3 - r)$, $\theta' = 1$, và cho biết mỗi quỹ đạo hút, đẩy hay không hút cũng không đẩy. Với một điểm $\boldsymbol{\xi}$ có $|\boldsymbol{\xi}| = \frac52$ thì $\omega(\boldsymbol{\xi})$ là gì, và $\alpha(\boldsymbol{\xi})$ là gì?
:::

::: exercise exr:pbt-linear-omega {level=1}
Với mỗi hệ tuyến tính, hãy tìm $\omega(\boldsymbol{\xi})$ và $\alpha(\boldsymbol{\xi})$, ở những chỗ chúng được xác định, cho mọi $\boldsymbol{\xi}$.

1. $x' = -x$, $y' = -2y$.
2. $x' = y$, $y' = -x$.
3. $x' = x$, $y' = -y$.
4. $x' = -x - y$, $y' = x - y$.
:::

::: exercise exr:pbt-is-transversal {level=1}
1. Với những $c > 0$ nào thì đoạn mở $\{ (s, 1) : -c < s < c \}$ là một đoạn cắt ngang của $x' = y$, $y' = -x - y$?
2. Đoạn $\{ (s, 0) : 0 < s < 1 \}$ có phải là một đoạn cắt ngang của con lắc $x' = y$, $y' = -\sin x$ không? Còn đoạn $\{ (s, 0) : \frac12 < s < 1 \}$ thì sao?
3. Với @eq:pbt-van-der-pol, hãy chứng tỏ rằng mỗi đoạn của nửa trục $x$ dương có bao đóng không chứa $\mathbf{0}$ là một đoạn cắt ngang, và tìm chiều mà các quỹ đạo cắt qua nó.
:::

::: exercise exr:pbt-annulus {level=2}
Xét $x' = x - y - x(x^2 + 2y^2)$, $y' = x + y - y(x^2 + 2y^2)$.

1. Chứng tỏ rằng $r' = r \big( 1 - r^2 (1 + \sin^2 \theta) \big)$ và $\theta' = 1$.
2. Hãy tìm một hình vành khăn $a \le r \le b$ là một miền bẫy không chứa điểm cân bằng, và kết luận rằng hệ có một quỹ đạo tuần hoàn.
3. Chứng tỏ rằng mọi quỹ đạo tuần hoàn đều nằm trong hình vành khăn $1/\sqrt2 \le r \le 1$.
:::

::: exercise exr:pbt-polar-map {level=2}
Xét $r' = r (1 - r)$, $\theta' = 1$, tức là hệ $x' = x (1 - r) - y$, $y' = y (1 - r) + x$ với $r = \sqrt{x^2 + y^2}$.

1. Hãy giải phương trình bán kính, và viết dưới dạng tường minh ánh xạ Poincaré $P$ trên nửa trục $x$ dương, với tham số $r_0$.
2. Chứng tỏ rằng $P$ tăng, rằng điểm bất động duy nhất của nó là $1$, và rằng $P'(1) = e^{-2\pi}$.
3. Hãy tính divergence của trường và kiểm tra $P'(1)$ bằng @thm:pbt-cycle-stability.
:::

::: exercise exr:pbt-multiplier {level=2}
Cho $h$ thuộc lớp $C^1$ trên $(0, \infty)$ và xét $r' = r h(r)$, $\theta' = 1$, với $h(\rho) = 0$ cho một $\rho > 0$ nào đó.

1. Hãy tuyến tính hóa phương trình bán kính tại $\rho$ và chứng tỏ rằng ánh xạ Poincaré của đường tròn $r = \rho$ có $P'(\rho) = e^{2\pi \rho h'(\rho)}$.
2. Chứng tỏ rằng divergence của trường là $2h(r) + r h'(r)$, và kiểm tra phần 1 bằng @eq:pbt-multiplier.
3. Hãy tìm các nhân tử của hai chu trình của $r' = r(1 - r^2)(r^2 - 4)$, $\theta' = 1$.
:::

::: exercise exr:pbt-connected {level=2}
Cho $S$ là dải $|x| < 1$, $\varepsilon > 0$, $H(x, y) = (1 - x^2)/(1 + y^2)$, và xét $\mathbf{x}' = J \nabla H - \varepsilon H \nabla H$ với $J$ như trong @eq:pbt-saddle-cycle.

1. Chứng tỏ rằng các đường thẳng $x = 1$ và $x = -1$ là bất biến, rằng mỗi đường là một quỹ đạo, và rằng $S$ là bất biến.
2. Chứng tỏ rằng $\frac{d}{dt} H = -\varepsilon H \lVert \nabla H \rVert^2$ và rằng $\mathbf{0}$ là điểm cân bằng duy nhất trong $S$.
3. Cho $\boldsymbol{\xi} \in S$, $\boldsymbol{\xi} \ne \mathbf{0}$. Chứng tỏ rằng $\omega(\boldsymbol{\xi})$ không chứa điểm nào của $S$.
4. Một phép tính cho thấy nghiệm xuất phát từ $(0, 1)$ với $\varepsilon = 0.1$ chạy theo những vòng đi sát cả hai đường thẳng và đạt tới $|y|$ ngày càng lớn. Hãy giải thích vì sao khi đó $\omega(\boldsymbol{\xi})$ là hợp của hai đường thẳng, và vì sao điều này không mâu thuẫn với @thm:pbt-limit-set.
:::

::: exercise exr:pbt-torus {level=2}
Cho $a$ là số vô tỉ, và ký hiệu $\{ t \}$ là phần lẻ của $t$.

1. Chứng tỏ rằng các số $\{ k a \}$, $k = 0, 1, 2, \dots$, đôi một khác nhau.
2. Cho $N \ge 1$, hãy chứng tỏ bằng nguyên lý chuồng bồ câu rằng có hai trong các số $\{ 0 \cdot a \}, \dots, \{ N a \}$ cách nhau không quá $1/N$, và suy ra rằng có một $\{ m a \}$ với $m \ge 1$ nằm trong $(0, 1/N)$ hoặc trong $(1 - 1/N, 1)$.
3. Kết luận rằng $\{ k a \}$, $k \ge 0$, trù mật trong $[0, 1]$, và rằng mọi quỹ đạo của dòng trên mặt xuyến trong @sec:pbt-next đều có tập giới hạn $\omega$ là toàn bộ mặt xuyến.
:::

::: exercise exr:pbt-glycolysis-corners {level=2}
Trong @ex:pbt-glycolysis, trường tiếp xúc với biên của ngũ giác $K$ tại một số điểm.

1. Hãy tìm các điểm này: các đỉnh $(0, 0)$, $(0, b/a)$ và $(b, b/a)$, và đầu trên của cạnh thẳng đứng trên đường đẳng khuynh không.
2. Tại mỗi điểm đó, hãy chứng tỏ rằng nghiệm ở lại trong $K$ với $t \ge 0$ nhỏ, để @lem:pbt-boundary áp dụng được. Tại $(0, b/a)$, hãy tính $x'$, $y'$, $y''$ và $y'''$.
3. Chứng tỏ rằng với $a = 0.08$ và $b = 0.6$, cạnh thẳng đứng nằm tại $x \approx 7.97$, nơi đường thẳng $x + y = b + b/a$ gặp đường đẳng khuynh không $y = x/(a + x^2)$.
:::

::: exercise exr:pbt-compute {level=2 compute=true}
Hãy tính chu trình van der Pol với $\mu = 0.1, 0.5, 1, 2, 5, 10$ bằng gói Go `poincare` hoặc bằng bộ giải của riêng bạn.

1. Hãy tìm điểm $(s^*, 0)$ nơi chu trình cắt nửa trục $x$ dương, và chu kỳ $T(\mu)$. So sánh $T$ với $2\pi$ khi $\mu$ nhỏ và với $(3 - 2\ln 2)\mu$ khi $\mu$ lớn.
2. So sánh giá trị lớn nhất của $|x|$ trên chu trình với $2$.
3. Hãy tính $\log P'(s^*)$ bằng một tỉ sai phân và bằng @eq:pbt-multiplier, tích phân $\mu (1 - x^2)$ dọc theo một chu kỳ.
:::

::: exercise exr:pbt-lean {level=2 lean=true}
Chứng minh trong Lean rằng hàm hằng $r(t) = 1$ là nghiệm của $r' = r(1 - r^2)$, dùng `norm_num` cho giá trị của trường và `hasDerivAt_const`. Sau đó chứng minh rằng một điểm bất động $\mathbf{p}$ của một dòng $\varphi \colon \mathbb{R} \to \alpha \to \alpha$ trên một không gian tôpô nằm trong chính tập giới hạn $\omega$ của nó, tức là `omegaLimit atTop ϕ {p}` của Mathlib.
:::

::: lean exr:pbt-lean
:::

::: exercise exr:pbt-semistable {level=3}
Xét $r' = r (1 - r)^2$, $\theta' = 1$.

1. Chứng tỏ rằng đường tròn đơn vị $\Gamma$ là một quỹ đạo tuần hoàn, rằng các nghiệm bên trong nó tiến tới nó, và rằng các nghiệm bên ngoài nó rời khỏi mọi tập bị chặn.
2. Chứng tỏ rằng ánh xạ Poincaré của nó có $P'(1) = 1$, cả từ @exr:pbt-multiplier lẫn từ divergence.
3. $\Gamma$ có phải là một chu trình giới hạn theo nghĩa của @def:pbt-limit-cycle không? Nó có hút không?
:::

::: exercise exr:pbt-omega-intersection {level=3}
Giả sử nghiệm của $\boldsymbol{\xi}$ tồn tại với mọi $t \ge 0$.

1. Hãy chứng minh @eq:pbt-omega-intersection.
2. Suy ra rằng $\omega(\boldsymbol{\xi})$ đóng, mà không cần một chặn nào cho nghiệm.
3. Chứng tỏ rằng $\omega(\varphi_s(\boldsymbol{\xi})) = \omega(\boldsymbol{\xi})$ với $s \ge 0$.
4. Giả sử nghiệm của $\boldsymbol{\xi}$ nằm trong một tập compact $K \subseteq W$ với mọi $t \le 0$. Hãy phát biểu và chứng minh kết quả tương tự @thm:pbt-limit-set cho $\alpha(\boldsymbol{\xi})$, dùng trường $-\mathbf{f}$.
:::

::: exercise exr:pbt-encloses {level=3}
Cho $\mathbf{f}$ thuộc lớp $C^2$ trên $\mathbb{R}^2$, và cho $K = \{ a \le r \le b \}$ là một miền bẫy không chứa điểm cân bằng.

1. Chứng tỏ rằng $K$ chứa một quỹ đạo tuần hoàn $\Gamma$.
2. Chứng tỏ rằng phần bên trong của $\Gamma$ chứa một điểm cân bằng và rằng $\Gamma$ bao quanh đĩa $r < a$.
3. Chứng tỏ rằng nếu $\operatorname{div} \mathbf{f} < 0$ trên $K$ thì $K$ chứa đúng một quỹ đạo tuần hoàn.
:::

::: exercise exr:pbt-saddle-square {level=3}
Xét @eq:pbt-saddle-cycle trên hình vuông $Q = [0, \pi]^2$ với $\varepsilon > 0$.

1. Chứng tỏ rằng $Q$ là một miền bẫy.
2. Chứng tỏ rằng tâm $\mathbf{c} = (\pi/2, \pi/2)$ là một điểm tiêu đẩy và rằng bốn đỉnh là các điểm yên ngựa.
3. Chứng tỏ rằng $Q$ không chứa quỹ đạo tuần hoàn nào.
4. Giả thiết nào của @thm:pbt-trapping không được thỏa mãn?
:::

::: exercise exr:pbt-lienard-apply {level=3}
1. Chứng tỏ rằng $x'' + \mu (x^4 - 1) x' + x = 0$ với $\mu > 0$ thỏa mãn các giả thiết của @prop:pbt-lienard, và tìm $a$.
2. Phương trình Rayleigh $x'' - (1 - x'^2) x' + x = 0$ không có dạng Liénard. Dùng @exr:phpl-lienard, hãy chứng tỏ rằng nó có đúng một quỹ đạo tuần hoàn, và rằng quỹ đạo này hút mọi quỹ đạo khác trừ $\mathbf{0}$.
3. Với $g(x) = (x^2 - 1)(x^2 - 4)$ và $h(x) = x$, hãy tính $G$ và chứng tỏ rằng các giả thiết không được thỏa mãn. Hãy đếm số lần đổi dấu của $G$ trên $(0, \infty)$.
:::

::: exercise exr:pbt-bendixson-paper {level=4 source=bendixson1901}
Chuyên khảo năm 1901 của Bendixson [@bendixson1901] nghiên cứu các đường cong tích phân của $\frac{dy}{dx} = \frac{Y(x, y)}{X(x, y)}$.

1. Hãy đọc phần về giới hạn của một nửa quỹ đạo, và phát biểu kết quả của ông theo ký hiệu của @thm:pbt-poincare-bendixson. Ông giả thiết gì về $X$ và $Y$, và ông giả thiết gì về các điểm kỳ dị?
2. Hãy so sánh lập luận của ông cho các lần cắt đơn điệu với chứng minh của @thm:pbt-monotone. Ông dùng gì thay cho định lý đường cong Jordan?
3. Hãy tìm tiêu chuẩn của ông cho việc không có đường cong đóng, và so sánh nó với @thm:phpl-dulac.
:::

::: exercise exr:pbt-vanderpol-paper {level=4 source=vanderpol1926}
Bài báo năm 1926 của van der Pol về dao động hồi phục [@vanderpol1926] nghiên cứu phương trình mang tên ông.

1. Hãy đọc bài báo và viết phương trình của ông dưới dạng @eq:pbt-van-der-pol. Ý nghĩa vật lý của $\mu$ trong mạch điện của ông là gì?
2. Ông vẽ các đường cong tích phân bằng phương pháp đường đẳng khuynh. Hãy vẽ các đường đẳng khuynh của $\frac{dy}{dx} = \frac{-x + \mu (1 - x^2) y}{y}$ với $\mu = 1$ và phác họa chu trình bằng tay.
3. Ông ước lượng chu kỳ khi $\mu$ lớn. Hãy so sánh ước lượng của ông với $(3 - 2\ln 2)\mu$ và với các chu kỳ tính được $11.61$ khi $\mu = 5$ và $19.08$ khi $\mu = 10$.
:::
