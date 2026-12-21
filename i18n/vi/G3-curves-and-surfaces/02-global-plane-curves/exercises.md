---
title: Bài tập
source: content/G3-curves-and-surfaces/02-global-plane-curves/exercises.md
source_hash: "bce84591"
translator: agent
reviewed_by: ""
---

::: exercise exr:gpc-ellipse-vertices {level=1}
Cho $a > b > 0$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của độ cong có dấu của đường elip $x^2/a^2 + y^2/b^2 = 1$, chạy ngược chiều kim đồng hồ, và bán kính các đường tròn mật tiếp tại bốn đỉnh của nó. Với đường elip nào thì giá trị lớn nhất gấp $4$ lần giá trị nhỏ nhất?
:::

::: exercise exr:gpc-limacon-index {level=1}
Dùng phương pháp của @ex:gpc-index-examples để tìm chỉ số quay của đường limaçon $(b + \cos t)(\cos t, \sin t)$, $0 \le t \le 2\pi$, với $b = 2$. Vẽ đường cong với $b = \frac12$ và với $b = 2$, và đánh dấu các điểm có tiếp tuyến nằm ngang.
:::

::: exercise exr:gpc-rounded-triangle {level=1}
Cho $P$ là một đa giác lồi có chu vi $p$ và diện tích $a$, và cho $C_\rho$ là biên của tập hợp các điểm có khoảng cách tới $P$ không quá $\rho > 0$. Nó gồm các đoạn thẳng song song với các cạnh của $P$ và các cung tròn bán kính $\rho$ quanh các góc.

1. Bằng cách cộng các góc của các cung, chứng tỏ rằng $C_\rho$ là một đường cong lồi thuộc lớp $C^1$ có độ cong toàn phần $2\pi$.
2. Chứng tỏ rằng $C_\rho$ có độ dài $p + 2\pi\rho$ và bao diện tích $a + p\rho + \pi\rho^2$.
3. Kiểm tra bất đẳng thức đẳng chu cho $C_\rho$ khi $P$ là hình vuông đơn vị.
:::

::: exercise exr:gpc-reflection-sign {level=2}
Cho $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ là một phép dời hình của mặt phẳng, với $Q$ là một ma trận trực giao $2 \times 2$.

1. Chứng tỏ rằng $QJ = (\det Q)\,JQ$.
2. Chứng tỏ rằng đường cong $M \circ \boldsymbol{\beta}$ có độ cong có dấu $(\det Q)\,\kappa_s$.
3. Chứng tỏ rằng một đường cong đóng và ảnh gương của nó có chỉ số quay đối nhau.
:::

::: exercise exr:gpc-rectangle-ratio {level=2}
1. Chứng tỏ rằng một hình chữ nhật có các cạnh $a$ và $b$ có tỉ số đẳng chu $\pi ab/(a + b)^2$, và tỉ số này lớn nhất với hình vuông.
2. Chứng tỏ rằng một đường cong đóng có độ dài $L$ bao diện tích $A$ không nằm trong hình tròn nào có bán kính nhỏ hơn $\sqrt{A/\pi}$, và nằm trong một hình tròn bán kính $L/2$ nào đó.
:::

::: exercise exr:gpc-closed-condition {level=2}
Cho $\kappa$ là một hàm liên tục có chu kỳ $L$, và cho $\boldsymbol{\beta}$ là đường cong của @eq:gpc-rebuild với $s_0 = 0$.

1. Chứng tỏ rằng nếu $\boldsymbol{\beta}$ đóng với chu kỳ $L$ thì $\int_0^L \kappa\,ds$ là một bội của $2\pi$.
2. Dùng $\kappa = 0$ để chứng tỏ rằng điều kiện của phần 1 không làm $\boldsymbol{\beta}$ đóng.
3. Chứng tỏ rằng $\boldsymbol{\beta}$ đóng với chu kỳ $L$ khi và chỉ khi $\int_0^L \kappa\,ds = 2\pi n$ với một số nguyên $n$ và $\int_0^L \mathbf{e}(\theta(s))\,ds = \mathbf{0}$.
4. Cho $\kappa(s) = 1 + c\cos s$ với $\lvert c \rvert < 1$ và $L = 2\pi$. Chứng tỏ rằng $\boldsymbol{\beta}$ chỉ đóng khi $c = 0$. Dùng @lem:gpc-moment và @thm:gpc-four-vertex.
:::

::: exercise exr:gpc-parallel-curve {level=2}
Cho $\boldsymbol{\beta}$ là một đường oval có độ dài $L$ và độ cong có dấu $\kappa_s$, và cho $r > 0$. [Đường cong song song]{.idx} ở khoảng cách $r$ là $\boldsymbol{\beta}_r = \boldsymbol{\beta} - r\,J\mathbf{T}$, nằm ngoài đường oval.

1. Chứng tỏ rằng $\boldsymbol{\beta}_r$ chính quy với tốc độ $1 + r\kappa_s$ và độ cong có dấu $\kappa_s/(1 + r\kappa_s)$.
2. Chứng tỏ rằng $\boldsymbol{\beta}_r$ có độ dài $L + 2\pi r$.
3. Với những $r$ nào thì đường cong song song phía trong $\boldsymbol{\beta} + r\,J\mathbf{T}$ chính quy?
:::

::: exercise exr:gpc-curvature-bound {level=2}
1. Một đường cong đóng trong không gian có $\kappa \le 1/R$ ở mọi nơi. Chứng tỏ rằng độ dài của nó ít nhất là $2\pi R$.
2. Một đường cong phẳng đóng thuộc lớp $C^2$ có chỉ số quay $n \ne 0$ và $\lvert \kappa_s \rvert \le 1/R$. Chứng tỏ rằng độ dài của nó ít nhất là $2\pi R\lvert n \rvert$.
3. Chứng tỏ rằng cả hai chặn đều đạt được.
:::

::: exercise exr:gpc-epicycle-proof {level=3}
Cho $k \ne 1$ là một số nguyên với $k \ne 0$, cho $a > 0$ với $a\lvert k \rvert \ne 1$, và cho $\boldsymbol{\gamma}(t) = e^{it} + a\,e^{ikt}$ theo ký hiệu phức, với $0 \le t \le 2\pi$.

1. Chứng tỏ rằng $\boldsymbol{\gamma}$ chính quy.
2. Chứng tỏ rằng chỉ số quay của nó bằng $1$ nếu $a\lvert k \rvert < 1$ và bằng $k$ nếu $a\lvert k \rvert > 1$.
3. Đường cong $e^{-it} + 0.4\,e^{2it}$, đường cong thứ tư của @fig:gpc-rotation, có chỉ số nào?
:::

::: exercise exr:gpc-hemisphere-sharp {level=3}
1. Tìm một đường cong đóng thuộc lớp $C^1$ trên $S^2$ có độ dài $2\pi$ không nằm trong nửa mặt cầu mở nào.
2. Chứng tỏ rằng một đường cong đóng trên $S^2$ không nằm trong nửa mặt cầu mở nào khi và chỉ khi nó gặp mọi đường tròn lớn. Suy ra rằng một đường cong đóng trên $S^2$ gặp mọi đường tròn lớn có độ dài ít nhất là $2\pi$.
3. Tính bằng số độ cong toàn phần của đường cong đóng trong không gian $(\cos t, \sin t, c\sin 2t)$ với $c = 0.1$ và $c = 1$, và so sánh với $2\pi$.
:::

::: exercise exr:gpc-wirtinger {level=3}
Cho $f(s) = \sum_{k=-N}^{N} c_k e^{iks}$ và $g(s) = \sum_{k=-N}^{N} d_k e^{iks}$ là các đa thức lượng giác với hệ số phức.

1. Chứng minh công thức Parseval $\frac{1}{2\pi}\int_0^{2\pi} \overline{f}\,g\,ds = \sum \overline{c_k}\,d_k$.
2. Chứng minh bất đẳng thức Wirtinger: nếu $c_0 = 0$ thì $\int_0^{2\pi} \lvert f' \rvert^2\,ds \ge \int_0^{2\pi} \lvert f \rvert^2\,ds$, với dấu bằng khi và chỉ khi $f = c_1 e^{is} + c_{-1}e^{-is}$.
3. Hurwitz chứng minh rằng công thức của phần 1 đúng cho mọi hàm khả tích bị chặn có chu kỳ $2\pi$, khi thay các tổng bằng chuỗi các hệ số Fourier [@hurwitz1902, Nr. 1]. Hãy thừa nhận điều này. Cho $z(s) = x(s) + iy(s)$ là một đường cong đóng đơn định hướng dương thuộc lớp $C^1$ có tốc độ đơn vị và độ dài $2\pi$, với các hệ số Fourier $c_k$. Chứng tỏ rằng $z'$ có các hệ số $ikc_k$, rằng $\sum k^2\lvert c_k \rvert^2 = 1$, và rằng diện tích là $A = \frac12\int_0^{2\pi} \operatorname{Im}(\overline{z}\,z')\,ds = \pi\sum k\lvert c_k \rvert^2$.
4. Suy ra $A \le \pi$, chính là @eq:gpc-isoperimetric với $L = 2\pi$, với dấu bằng chỉ xảy ra cho đường tròn. Đây là chứng minh của Hurwitz.
:::

::: exercise exr:gpc-limacon-vertices {level=3}
1. Cho $\boldsymbol{\gamma}(t) = r(t)(\cos t, \sin t)$ với $r > 0$ thuộc lớp $C^2$. Chứng tỏ rằng độ cong có dấu của nó là $(r^2 + 2r'^2 - rr'')/(r^2 + r'^2)^{3/2}$.
2. Suy ra @eq:gpc-limacon-curvature và công thức của $d\kappa_s/dt$ trong @sec:gpc-four-vertex.
3. Chứng tỏ rằng với $b > 2$, đường limaçon là một đường oval có đúng bốn đỉnh, và tìm các đỉnh đó. Điều gì xảy ra khi $1 < b < 2$?
:::

::: exercise exr:gpc-rotation-compute {level=2 compute=true}
Dùng chương trình của @alg:gpc-rotation-index cho các đường cong $e^{it} + a\,e^{3it}$ với $a = 0.2$, $0.3$ và $0.5$, lấy mẫu với $2000$ điểm. Đối chiếu các chỉ số với @exr:gpc-epicycle-proof. Sau đó tìm, đến hai chữ số, giá trị của $a$ mà gần đó chương trình bắt đầu sai với $100$ điểm, và giải thích vì sao.
:::

::: exercise exr:gpc-lean {level=2 lean=true}
Đường tròn có $\kappa_s = 1$ khép lại sau độ dài cung $2\pi$, và độ cong toàn phần của nó là $2\pi$. Trong Mathlib, `∫ s in a..b, f s` là tích phân của `f` trên $[a, b]$, và `Real.pi` là $\pi$. Hoàn thành chứng minh của ba tích phân đứng sau phát biểu này.

```lean
open Real in
example : (∫ s in (0:ℝ)..2 * π, cos s) = 0 ∧ (∫ s in (0:ℝ)..2 * π, sin s) = 0 ∧
    (∫ s in (0:ℝ)..2 * π, (1:ℝ)) = 2 * π := by
  sorry
```

Hai tích phân đầu liên hệ thế nào với @eq:gpc-rebuild?
:::

::: lean exr:gpc-lean
:::

::: exercise exr:gpc-hopf-paper {level=4 source=hopf1935}
Đọc Nr. 1 và Nr. 2 trong bài báo của Hopf về Umlaufsatz [@hopf1935]. Hopf chứng minh phép nâng cho một ánh xạ trên một tập hình sao đối với một điểm. So sánh chứng minh của ông với chứng minh của @thm:gpc-lifting, và giải thích tam giác của ông và việc xuất phát tại một điểm thấp nhất khớp thế nào với chứng minh của @thm:gpc-hopf. Hopf ghi công định lý cho ai, và ông nêu tên ai cho phát biểu tường minh đầu tiên kèm chứng minh?
:::

::: exercise exr:gpc-whitney-paper {level=4 source=whitney1937}
Đọc bài báo của Whitney [@whitney1937]. Phát biểu Định lý 1 và Định lý 2 của ông về các đường cong mà các điểm tự cắt đều là điểm cắt đơn, và giải thích Định lý 2 cho @thm:gpc-hopf như thế nào. Kiểm tra Định lý 2 trên đường hình số tám và trên đường limaçon của @ex:gpc-index-examples.
:::

::: exercise exr:gpc-hurwitz-paper {level=4 source=hurwitz1902}
Đọc Nr. 2 và Nr. 6 trong bài báo của Hurwitz [@hurwitz1902]. Viết các công thức của ông cho $L^2$ và diện tích $F$ theo các hệ số Fourier, với ký hiệu của @exr:gpc-wirtinger. Chứng minh của ông trong Nr. 2 dùng được cho những đường cong nào, và Nr. 6 bổ sung điều gì?
:::

::: exercise exr:gpc-four-vertex-survey {level=4 source=deturck2006}
Đọc các Mục 1 đến 3 trong bài tổng quan [@deturck2006] của DeTurck, Gluck, Pomerleano và Vick. Giải thích chứng minh định lý bốn đỉnh của Osserman: vì sao đường cong gặp đường tròn bao nhỏ nhất của nó tại ít nhất hai điểm hoặc theo một cung, và vì sao mỗi mảnh cho hai đỉnh? So sánh việc dùng một đường tròn ở đây với việc dùng một đường thẳng trong chứng minh của @thm:gpc-four-vertex.
:::
