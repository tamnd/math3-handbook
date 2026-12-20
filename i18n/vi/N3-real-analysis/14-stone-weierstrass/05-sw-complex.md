---
title: Dạng phức và các đa thức lượng giác
source: content/N3-real-analysis/14-stone-weierstrass/05-sw-complex.md
source_hash: "f5c8e255"
translator: agent
reviewed_by: ""
---

Cho $C(K, \mathbb{C})$ là không gian các hàm liên tục từ $K$ vào $\mathbb{C}$, với chuẩn $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$. Một đại số con phức của $C(K, \mathbb{C})$ là một không gian con tuyến tính phức đóng với phép nhân. Tách điểm và không triệt tiêu tại điểm nào có cùng nghĩa như trong @def:sw-separates-points. Với các đại số phức, hai điều kiện này không đủ.

## Một đại số phức không trù mật

Cho $K = \{ z \in \mathbb{C} : |z| = 1 \}$ là đường tròn đơn vị, và cho $A$ là đại số các đa thức $p(z) = \sum_{k=0}^{n} c_k z^k$ với hệ số phức, xem như các hàm trên $K$. Đại số này chứa $1$, và $z$ tách điểm. Trên $K$ ta có $\bar z = 1/z$. Ta khẳng định rằng $\bar z$ không phải là giới hạn đều của các đa thức theo $z$.

Viết $z = e^{i\theta}$. Với $k \ge 0$, hàm $z^k \cdot z = e^{i(k + 1)\theta} = \cos (k + 1)\theta + i \sin (k + 1)\theta$ có phần thực và phần ảo với tích phân bằng $0$ trên $[0, 2\pi]$. Vậy phần thực của $p(z) z$ có tích phân bằng $0$ với mỗi đa thức $p$. Nhưng $\bar z z = 1$ có tích phân bằng $2\pi$. Nếu $\lVert \bar z - p \rVert_\infty < \varepsilon$, thì phần thực của $(\bar z - p(z)) z$ nhiều nhất là $\varepsilon$ tại mỗi điểm, và
$$ 2\pi = \int_0^{2\pi} \operatorname{Re}\big( (\bar z - p(z)) z \big) \, d\theta \le 2\pi \varepsilon . $$
Vậy $\lVert \bar z - p \rVert_\infty \ge 1$ với mỗi đa thức $p$. Chứng minh thực của @thm:sw-stone-weierstrass thất bại ở đây vì $|f|$ với một hàm phức $f$ là $\sqrt{f \bar f}$, và $\bar f$ không nhất thiết thuộc $A$.

## Định lý dạng phức

::: theorem thm:sw-complex (Định lý Stone-Weierstrass dạng phức)
Cho $K$ là một không gian mêtric compact, và cho $A$ là một đại số con phức của $C(K, \mathbb{C})$ tách điểm và không triệt tiêu tại điểm nào. Nếu $\bar f \in A$ với mỗi $f \in A$, thì $A$ trù mật trong $C(K, \mathbb{C})$.
:::

::: proof
Cho $A_{\mathbb{R}}$ là tập các hàm nhận giá trị thực trong $A$. Nó là một đại số con thực của $C(K)$. Với $f \in A$, phần thực và phần ảo
$$ \operatorname{Re} f = \frac{f + \bar f}{2} , \qquad \operatorname{Im} f = \frac{f - \bar f}{2i} $$
thuộc $A_{\mathbb{R}}$, vì $A$ đóng với phép lấy liên hợp. Nếu $f(x) \ne f(y)$, thì $\operatorname{Re} f$ hoặc $\operatorname{Im} f$ nhận các giá trị khác nhau tại $x$ và $y$, nên $A_{\mathbb{R}}$ tách điểm. Tương tự, nó không triệt tiêu tại điểm nào. Theo @thm:sw-stone-weierstrass, $A_{\mathbb{R}}$ trù mật trong $C(K)$.

Cho $h = u + iv \in C(K, \mathbb{C})$ với $u$ và $v$ thực, và cho $\varepsilon > 0$. Chọn $a, b \in A_{\mathbb{R}}$ với $\lVert u - a \rVert_\infty < \varepsilon/2$ và $\lVert v - b \rVert_\infty < \varepsilon/2$. Khi đó $a + ib \in A$, và $\lVert h - (a + ib) \rVert_\infty \le \lVert u - a \rVert_\infty + \lVert v - b \rVert_\infty < \varepsilon$.
:::

::: lean thm:sw-complex
:::

## Các đa thức lượng giác

::: definition def:sw-trigonometric-polynomial (Đa thức lượng giác)
Một **đa thức lượng giác** bậc nhiều nhất là $n$ là một hàm
$$ P(\theta) = \sum_{k=-n}^{n} c_k e^{ik\theta} \qquad (\theta \in \mathbb{R}) $$
với các hệ số phức $c_k$. Với $e^{ik\theta} = \cos k\theta + i \sin k\theta$, nó cũng có dạng $a_0 + \sum_{k=1}^{n} (a_k \cos k\theta + b_k \sin k\theta)$, và $P$ là thực đúng khi các $a_k$ và $b_k$ là thực.
:::

::: lean def:sw-trigonometric-polynomial
:::

Mỗi đa thức lượng giác có chu kỳ $2\pi$. Một hàm $f \colon \mathbb{R} \to \mathbb{C}$ có chu kỳ $2\pi$ xác định một hàm $F$ trên đường tròn bởi $F(e^{i\theta}) = f(\theta)$. Nếu $f$ liên tục thì $F$ cũng vậy. Để thấy điều này, cho $C$ là một tập đóng của $\mathbb{C}$. Tập $F^{-1}(C)$ là ảnh của tập compact $\{ \theta \in [0, 2\pi] : f(\theta) \in C \}$ qua ánh xạ liên tục $\theta \mapsto e^{i\theta}$. Vậy nó compact theo @thm:mcont-compact-image, do đó đóng, và $F$ liên tục.

::: corollary cor:sw-trigonometric (Các đa thức lượng giác trù mật)
Cho $f \colon \mathbb{R} \to \mathbb{C}$ liên tục với chu kỳ $2\pi$. Với mỗi $\varepsilon > 0$ có một đa thức lượng giác $P$ với $|f(\theta) - P(\theta)| < \varepsilon$ với mọi $\theta \in \mathbb{R}$. Nếu $f$ thực, có thể chọn $P$ thực.
:::

::: proof
Trên đường tròn đơn vị $K$, cho $A$ là tập các hàm $\sum_{k=-n}^{n} c_k z^k$. Nó là một đại số phức, vì $z^j z^k = z^{j + k}$. Nó chứa $1$, hàm $z$ tách điểm, và $\overline{z^k} = z^{-k}$ trên $K$, nên $A$ đóng với phép lấy liên hợp. Theo @thm:sw-complex, có một $Q \in A$ với $\lVert F - Q \rVert_\infty < \varepsilon$. Khi đó $P(\theta) = Q(e^{i\theta})$ là một đa thức lượng giác với $|f(\theta) - P(\theta)| < \varepsilon$. Nếu $f$ thực, thì $\operatorname{Re} P$ là một đa thức lượng giác thực, và $|f - \operatorname{Re} P| = |\operatorname{Re}(f - P)| < \varepsilon$.
:::

@fig:sw-trigonometric cho thấy các đa thức lượng giác gần hàm sóng tam giác, hàm có chu kỳ $2\pi$ bằng $|\theta|$ trên $[-\pi, \pi]$.

::: figure fig:sw-trigonometric {fig=n3-sw-trigonometric width=0.85}
Hàm sóng tam giác, bằng $|\theta|$ trên $[-\pi, \pi]$ (màu xám), với các đa thức lượng giác $S_1(\theta) = \frac\pi2 - \frac4\pi \cos \theta$ và $S_5(\theta) = \frac\pi2 - \frac4\pi \big( \cos \theta + \frac19 \cos 3\theta + \frac1{25} \cos 5\theta \big)$. Các sai số lớn nhất là $0.2976$ và $0.1052$, tại các điểm gãy $\theta = 0$ và $\theta = \pm\pi$.
:::

Các đa thức của @fig:sw-trigonometric đến từ chuỗi Fourier của hàm sóng tam giác, chuỗi này hội tụ đều. Với một hàm liên tục $f$ tổng quát, chuỗi Fourier có thể phân kỳ tại một số điểm (@cor:baire-fourier-divergence), nên các tổng riêng của nó không phải là các đa thức của @cor:sw-trigonometric. Các trung bình của các tổng riêng thì hội tụ đều, theo một định lý của Lipót Fejér mà N8 chứng minh.

::: check chk:sw-complex
1. Viết $\cos^3 \theta$ thành một đa thức lượng giác bậc $3$.
2. Tập các đa thức lượng giác $\sum_{k=0}^{n} a_k \cos k\theta$ với $a_k$ thực có phải là một đại số không? Nó tách điểm trên khoảng nào?
3. Chứng minh rằng giới hạn đều của các đa thức lượng giác có chu kỳ $2\pi$.
:::
