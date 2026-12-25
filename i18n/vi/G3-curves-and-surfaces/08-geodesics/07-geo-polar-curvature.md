---
title: Độ cong trong tọa độ cực
source: content/G3-curves-and-surfaces/08-geodesics/07-geo-polar-curvature.md
source_hash: "d19f51b4"
translator: agent
reviewed_by: ""
---

Trong tọa độ cực trắc địa dạng cơ bản thứ nhất chỉ có một hệ số $G$, và công thức của $K$ trong tọa độ trực giao trở thành một phương trình vi phân cho $\sqrt{G}$ dọc theo mỗi đường trắc địa xuyên tâm. Các giá trị ban đầu của nó như nhau trên mọi mặt. Vậy độ cong Gauss cho biết các đường tròn trắc địa lớn lên nhanh đến mức nào, và một mặt dẹt về mặt địa phương là một mảnh của mặt phẳng.

## Phương trình Jacobi

::: theorem thm:geo-jacobi-polar (Mêtric trong tọa độ cực)
Trong tọa độ cực trắc địa quanh $\mathbf{p}$, cho $E = 1$, $F = 0$ và $g = \sqrt{G}$. Khi đó, với $K$ tại điểm $\mathbf{x}(\rho, \theta)$,
$$ g_{\rho\rho} + K\,g = 0 , $$ {#eq:geo-jacobi}
và với mỗi $\theta$, $g \to 0$ và $g_\rho \to 1$ khi $\rho \to 0$. Hơn nữa $g = \rho\,h$ với một hàm trơn $h(\rho, \theta)$ trên $(-\varepsilon, \varepsilon) \times \mathbb{R}$ với $h(0, \theta) = 1$.
:::

::: proof
Với $u = \rho$, $v = \theta$, $E = 1$ và $\sqrt{EG} = g$, công thức @eq:egr-orthogonal trở thành
$$ K = -\frac{1}{2g} \Big( \frac{G_\rho}{g} \Big)_\rho = -\frac{1}{2g}\,(2g_\rho)_\rho = -\frac{g_{\rho\rho}}{g} , $$
vì $G_\rho = 2g\,g_\rho$. Đây là @eq:geo-jacobi.

Với các giới hạn, cho $\mathbf{u}(\theta) = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$ và $\mathbf{u}^\perp(\theta) = -\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2$. Theo quy tắc dây chuyền, $\mathbf{x}_\theta = \rho\,d(\exp_{\mathbf{p}})_{\rho\mathbf{u}}(\mathbf{u}^\perp)$. Cho $h(\rho, \theta) = \lVert d(\exp_{\mathbf{p}})_{\rho\mathbf{u}}(\mathbf{u}^\perp) \rVert$ với $\lvert \rho \rvert < \varepsilon$. Vectơ bên trong chuẩn là một hàm trơn của $(\rho, \theta)$, và nó khác không, vì $\exp_{\mathbf{p}}$ là một vi phôi trên $B_\varepsilon(\mathbf{0})$. Vậy $h$ trơn, và $h(0, \theta) = \lVert \mathbf{u}^\perp \rVert = 1$ theo @thm:geo-exp-diffeo. Với $\rho > 0$ ta có $g = \lVert \mathbf{x}_\theta \rVert = \rho h$. Khi đó $g \to 0$ và $g_\rho = h + \rho h_\rho \to 1$.
:::

Phương trình @eq:geo-jacobi là **phương trình Jacobi** dọc theo một đường trắc địa xuyên tâm. Khi $K$ là hằng số nó có hệ số hằng, và nghiệm của nó với hai giới hạn trên là $\sin(\sqrt{K}\rho)/\sqrt{K}$, $\rho$ hoặc $\sinh(\sqrt{-K}\rho)/\sqrt{-K}$, với $K > 0$, $K = 0$ hoặc $K < 0$. Trên mặt cầu đơn vị đây là $\sqrt{G} = \sin\rho$, như ta đã thấy ở cuối @sec:geo-exponential.

## Độ dài của một đường tròn trắc địa

Hàm $g = \rho h$ trơn theo $(\rho, \theta)$ cho đến $\rho = 0$, nên nó có khai triển Taylor theo $\rho$ tại đó. Ta có $g(0, \theta) = 0$ và $g_\rho(0, \theta) = 1$. Theo @eq:geo-jacobi và tính liên tục, $g_{\rho\rho}(0, \theta) = -K(\mathbf{p}) \cdot 0 = 0$. Đạo hàm của @eq:geo-jacobi theo $\rho$ là $g_{\rho\rho\rho} = -(K \circ \mathbf{x})_\rho\,g - (K \circ \mathbf{x})\,g_\rho$. Ở đây $(K \circ \mathbf{x})_\rho = dK(\mathbf{x}_\rho)$ bị chặn, vì $\lVert \mathbf{x}_\rho \rVert = 1$, và $g \to 0$, nên $g_{\rho\rho\rho}(0, \theta) = -K(\mathbf{p})$. Định lý Taylor, với một cận của đạo hàm cấp bốn trên tập compact $[0, \varepsilon/2] \times [0, 2\pi]$, cho
$$ g(\rho, \theta) = \rho - \frac{K(\mathbf{p})}{6}\,\rho^3 + R(\rho, \theta) , \qquad \lvert R(\rho, \theta) \rvert \le M\rho^4 , $$ {#eq:geo-g-taylor}
với một hằng số $M$ không phụ thuộc vào $\theta$.

::: theorem thm:geo-circumference (Bertrand, Diguet và Puiseux) {lean="none: thư viện này chỉ có bước từ công thức thứ nhất đến công thức thứ hai, chưa có khai triển độ dài của đường tròn trắc địa"}
Cho $C(r)$ là độ dài của đường tròn trắc địa bán kính $r$ quanh $\mathbf{p}$. Khi đó
$$ C(r) = 2\pi r - \frac{\pi}{3}\,K(\mathbf{p})\,r^3 + O(r^4) , \qquad K(\mathbf{p}) = \lim_{r \to 0} \frac{3}{\pi} \cdot \frac{2\pi r - C(r)}{r^3} . $$ {#eq:geo-circumference}
:::

::: proof
Tích phân @eq:geo-g-taylor trên $0 \le \theta \le 2\pi$ với $\rho = r$, và dùng @eq:geo-circle-length.
:::

Một con bọ trên mặt có thể đo $K(\mathbf{p})$ bằng một sợi dây. Nó đi một quãng $r$ từ $\mathbf{p}$ theo mọi hướng, đánh dấu các điểm, và đo độ dài của đường cong đóng đi qua chúng. Nếu đường cong ngắn hơn $2\pi r$, độ cong dương, và nếu nó dài hơn, độ cong âm. Đây là thêm một chứng minh rằng $K$ là nội tại, và nó không cần bản đồ. Tương tự, diện tích của đĩa trắc địa bán kính $r$ là $\pi r^2 - \frac{\pi}{12}K(\mathbf{p})\,r^4 + O(r^5)$ (@exr:geo-area-proof). @fig:geo-circumference so sánh ba mặt có độ cong không đổi.

::: figure fig:geo-circumference {fig=g3-geo-circumference width=0.75}
Tỉ số $C(r)/(2\pi r)$ giữa độ dài của một đường tròn trắc địa bán kính $r$ và độ dài của một đường tròn của mặt phẳng, trên các mặt có độ cong không đổi $K = 1$, $0$ và $-1$. Các tỉ số là $\sin r/r$, $1$ và $\sinh r/r$. Các đường nét đứt là các số hạng đầu $1 - Kr^2/6$ của @eq:geo-circumference. Máy tính đã giải @eq:geo-jacobi bằng phương pháp Runge-Kutta và kiểm tra các công thức dạng đóng với sai số $10^{-10}$.
:::

## Mặt dẹt

Một mặt có $K = 0$ tại mọi điểm là một **mặt dẹt**. Chương 7 đã chứng minh rằng một mặt đẳng cự địa phương với mặt phẳng là mặt dẹt. Bây giờ ta chứng minh chiều ngược lại.

::: corollary cor:geo-flat (Mặt dẹt về mặt địa phương là mặt phẳng)
Nếu $K = 0$ tại mọi điểm của một mặt $S$, thì mỗi điểm $\mathbf{p}$ có một lân cận $V$ đẳng cự với một đĩa mở của mặt phẳng.
:::

::: proof
Cho $V$ là một lân cận chuẩn tắc của $\mathbf{p}$ bán kính $\varepsilon$. Với $K = 0$, @eq:geo-jacobi cho $g_{\rho\rho} = 0$, nên $g = a(\theta)\rho + b(\theta)$ với $0 < \rho < \varepsilon$. Hai giới hạn của @thm:geo-jacobi-polar cho $b = 0$ và $a = 1$, nên $G = \rho^2$. Cho $\boldsymbol{\iota} \colon T_{\mathbf{p}}S \to \mathbb{R}^2$ là phép đẳng cự tuyến tính với $\boldsymbol{\iota}(\mathbf{e}_1) = (1, 0)$ và $\boldsymbol{\iota}(\mathbf{e}_2) = (0, 1)$, và cho $\boldsymbol{\psi} = \boldsymbol{\iota} \circ \exp_{\mathbf{p}}^{-1} \colon V \to B_\varepsilon(\mathbf{0})$. Nó là một vi phôi, và nó biến $\mathbf{x}(\rho, \theta)$ thành $(\rho\cos\theta, \rho\sin\theta)$. Trên mỗi tập $\theta_0 < \theta < \theta_0 + 2\pi$, cả $\mathbf{x}$ lẫn bản đồ cực của mặt phẳng đều có $E = 1$, $F = 0$, $G = \rho^2$ (@ex:egr-polar), nên theo @thm:ffm-isometry-criterion $\boldsymbol{\psi}$ giữ nguyên dạng cơ bản thứ nhất tại mỗi điểm của $V \setminus \{\mathbf{p}\}$. Tại $\mathbf{p}$ vi phân của nó là $\boldsymbol{\iota}$, theo @thm:geo-exp-diffeo, và $\boldsymbol{\iota}$ giữ nguyên tích vô hướng. Vậy $\boldsymbol{\psi}$ là một phép đẳng cự.
:::

Mặt trụ và mặt nón bỏ đỉnh là dẹt, nên mỗi mảnh nhỏ của chúng có thể trải lên mặt phẳng mà không kéo giãn. Chương 12 chứng minh định lý Minding theo cùng cách: hai mặt có cùng độ cong không đổi thì đẳng cự địa phương với nhau.

::: check chk:geo-polar-curvature
1. Kiểm tra @eq:geo-jacobi với $g = \sin\rho$ trên mặt cầu đơn vị.
2. Trên một mặt, đường tròn trắc địa bán kính $0.1$ quanh $\mathbf{p}$ có độ dài $0.6280$. Ước lượng $K(\mathbf{p})$.
3. Cho một mêtric $d\rho^2 + G\,d\theta^2$ với $\sqrt{G} = \rho + \rho^2$ gần $\rho = 0$. Vì sao nó không là mêtric của tọa độ cực trắc địa của một mặt trơn?
:::
