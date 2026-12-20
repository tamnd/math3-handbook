---
title: Lời giải
source: content/G5-algebraic-topology/02-fundamental-group/solutions.md
source_hash: "40cc7a79"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fgrp-examples
1. $\omega_3(s) = e^{6\pi i s} = \omega_1(s)^3$. Vòng $\omega_{-2}$ ở tại $(-1, 0)$ khi $-4\pi s$ là một bội lẻ của $\pi$, tức là tại $s = \tfrac14$ và $s = \tfrac34$: hai lần.
2. Không. $H(1, t) = f(1 - t)$, điểm này chỉ bằng $x_0$ khi $f(1 - t) = x_0$. Điểm cuối di chuyển ngược lại dọc theo $f$.
3. Đường chéo $s \mapsto q(s, s)$ là vòng $(\omega_1, \omega_1)$, với $m = n = 1$.
:::

::: answer chk:fgrp-path-homotopy
1. Có: $\mathbb{R}^2$ lồi. Đồng luân đường thẳng tại $t = \tfrac12$ là $s \mapsto (\cos \pi s, 0)$, nó đi qua $0$ tại $s = \tfrac12$. Vậy nó ra khỏi $\mathbb{R}^2 \setminus \{ 0 \}$.
2. Không. Tại $s = \tfrac12$ đường đi $(f \cdot g) \cdot h$ ở tại $g(1) = z$, còn $f \cdot (g \cdot h)$ ở tại $f(1) = y$. Chúng khác nhau về tốc độ, không khác nhau về lớp.
3. $\psi(s) = \min(2s, 1)$. Trên $[0, \tfrac12]$, $f(\psi(s)) = f(2s)$, và trên $[\tfrac12, 1]$, $f(\psi(s)) = f(1) = y = c_y(2s - 1)$.
:::

::: answer chk:fgrp-group
1. Với một điểm, vòng duy nhất là vòng hằng, nên nhóm tầm thường. Mặt phẳng bị cắt là hình sao đối với $(1, 0)$. Đoạn thẳng từ $(1, 0)$ tới một điểm $x$ của mặt phẳng bị cắt gồm các điểm $(1 - t, 0) + t x$, có tọa độ thứ hai là $t x_2$. Nếu $x_2 \ne 0$, đoạn thẳng chỉ gặp trục $x$ tại $(1, 0)$. Nếu $x_2 = 0$, thì $x_1 > 0$, và cả đoạn thẳng nằm trên nửa dương của trục $x$. Trong cả hai trường hợp nó không gặp nửa đường thẳng bị bỏ đi, nên nhóm tầm thường theo @exr:fgrp-star-shaped.
2. $\beta_h[f] = [c_{x_0} \cdot f \cdot c_{x_0}] = [f]$, nên $\beta_h$ là ánh xạ đồng nhất.
3. $X$ không liên thông đường, nên nó không đơn liên. Nhưng một vòng tại $x_0$ có ảnh liên thông, ảnh này nằm trong đĩa chứa $x_0$. Đĩa đó lồi, nên $\pi_1(X, x_0)$ tầm thường tại mỗi điểm.
:::

::: answer chk:fgrp-functor
1. $f \circ \gamma$ là vòng hằng, nên $f_*$ là đồng cấu tầm thường.
2. $i_*$ đi tới nhóm tầm thường $\pi_1(\mathbb{R}^2)$, nên nó tầm thường. Không suy ra được điều gì về $\pi_1(S^1)$: một đồng cấu tầm thường có thể xuất phát từ một nhóm bất kỳ. Chỉ một phép co rút mới buộc $i_*$ phải đơn ánh, và $S^1$ không phải là một co rút của $\mathbb{R}^2$.
3. $h(t) = e^{2\pi i t}$ là vòng $\omega_1$. Phần 1 cho $\mathrm{id} = \beta_{\omega_1} \circ \mathrm{id}$, nên $\beta_{\omega_1}$ là ánh xạ đồng nhất. Điều này khớp với công thức $\beta_{\omega_1}[f] = [\omega_1]^{-1} [f] [\omega_1]$, vì $\pi_1(S^1) \cong \mathbb{Z}$ là nhóm abel.
:::

::: answer chk:fgrp-circle
1. $\tilde{f}(s) = 3 + s^2$. Khi đó $\deg f = 4 - 3 = 1$.
2. Một phép nâng $\tilde{f}$ ánh xạ $I$ vào $p^{-1}(U_+)$, hợp của các khoảng mở rời nhau $(k - \tfrac12, k + \tfrac12)$. Vì $I$ liên thông, $\tilde{f}(I)$ nằm trong một trong các khoảng đó. Vậy $\tilde{f}(1) - \tilde{f}(0)$ là một số nguyên có độ lớn nhỏ hơn $1$, tức là $0$.
3. $(1, 0) + (0, 1) - (1, 0) = (0, 1)$, lớp của $b$.
4. Các bước là $\sigma((1, 0), (0, 1)) = \tfrac{\pi}{2}$, $\sigma((0, 1), (-1, -1)) = \operatorname{atan2}(1, -1) = \tfrac{3\pi}{4}$ và $\sigma((-1, -1), (1, 0)) = \operatorname{atan2}(1, -1) = \tfrac{3\pi}{4}$. Tổng là $2\pi$, nên bậc là $1$.
5. Đỉnh $(1, 0)$ nằm trên nửa trục dương, và cả hai cạnh tại nó đều chạm trục ở đó. Theo quy tắc, cạnh từ $(0, -1)$ tới $(1, 0)$ cắt lên trên, vì $-1 < 0 \le 0$, còn cạnh từ $(1, 0)$ tới $(0, 1)$ không cắt. Số đếm là $1$, đúng bằng bậc. Nếu đếm cả hai cạnh, số đếm sẽ là $2$; nếu không đếm cạnh nào, nó là $0$.
:::

::: answer chk:fgrp-applications
1. Không. Ánh xạ $x \mapsto -x$ ánh xạ hình vành khăn vào chính nó và không có điểm bất động nào ở đó.
2. Ở đây $c_1 = 0$ và $c_0 = 1$, nên mỗi $R > 1$ đều dùng được, chẳng hạn $R = 2$.
3. Cả hai không gian bị thủng, $\mathbb{R}^3 \setminus \{ y \} \simeq S^2$ và $\mathbb{R}^4 \setminus \{ y \} \simeq S^3$, đều đơn liên. Các nhóm của chúng bằng nhau, nên chứng minh không cho mâu thuẫn nào.
:::

::: answer chk:fgrp-link-n2
1. Theo mệnh đề của Mục 2.7, $w(\boldsymbol{\gamma}, \mathbf{p})$ là bậc của $\hat{\gamma}$. Đoạn thẳng từ $(\tfrac12, 0)$ tới $0$ không gặp đường tròn, nên theo đoạn văn sau mệnh đề đó hai điểm cho cùng một giá trị. Với $\mathbf{p} = 0$ vòng $\hat{\gamma}$ chạy hai lần quanh đường tròn đơn vị, nên $w = 2$. Với $\mathbf{p} = (2, 0)$ tọa độ thứ nhất của $\hat{\gamma}$ không vượt quá $1 - 2 < 0$, nên $\hat{\gamma}$ nằm trong nửa mặt phẳng trái, và bậc của nó là $0$ như trong lời giải của @exr:fgrp-punctured-plane.
2. $f \circ \gamma = \omega_3$ có bậc $3$. Nguyên lý acgumen nói rằng $f$ có $3$ không điểm bên trong đường tròn, tính cả bội: không điểm bội $3$ tại $0$.
:::

## Bài tập

::: solution exr:fgrp-star-shaped
Cho $f$ là một vòng tại $a$. Đặt $H(s, t) = (1 - t) f(s) + t a$. Điểm $H(s, t)$ nằm trên đoạn thẳng từ $a$ tới $f(s)$, nên nó nằm trong $A$. Ta có $H(0, t) = H(1, t) = a$, nên $H$ là một đồng luân đường từ $f$ tới $c_a$, và $\pi_1(A, a)$ tầm thường. $A$ liên thông đường, vì các đoạn thẳng xuất phát từ $a$ nối $a$ với mỗi điểm. Với một điểm khác $x_0$, nhóm $\pi_1(A, x_0)$ đẳng cấu với $\pi_1(A, a)$ theo @thm:fgrp-basepoint.
:::

::: solution exr:fgrp-power-degree
Tích $\omega_1 \cdot \omega_1 \cdots \omega_1$, với các dấu ngoặc dồn về bên phải, là một vòng có bậc $n$, vì bậc là một đồng cấu. Theo @thm:fgrp-circle, hai vòng tại $(1, 0)$ có cùng bậc thì đồng luân đường với nhau, nên nó đồng luân đường với $\omega_n$. Trong ký hiệu phức $g(\omega_1(s)) = e^{2\pi i n s} = \omega_n(s)$. Với một vòng $f$ có bậc $k$, $[f] = [\omega_1]^k$, nên $g_*[f] = [\omega_n]^k$, lớp này có bậc $n k$. Vậy $g_*$ là phép nhân với $n$, một đẳng cấu của $\mathbb{Z}$ đúng khi $n = \pm 1$.
:::

::: solution exr:fgrp-torus-meridian
Theo @cor:fgrp-torus, $(\omega_m, \omega_n) \simeq_p a$ đúng khi $(m, n) = (1, 0)$. Tọa độ thứ hai của vòng $s \mapsto (\omega_1(s), \omega_1(2s(1 - s)))$ có phép nâng $2s(1 - s)$, phép nâng này bắt đầu và kết thúc tại $0$, nên nó có bậc $0$. Tọa độ thứ nhất có bậc $1$, nên vòng đồng luân đường với $a$. Lớp của $a \cdot b \cdot \bar{b}$ là $(1, 0) + (0, 1) - (0, 1) = (1, 0)$.
:::

::: solution exr:fgrp-punctured-plane
Đồng luân đường thẳng từ elip tới đường tròn đơn vị, $(1 - t)\gamma(s) + t \omega_1(s) = ((3 - 2t) \cos 2\pi s, \sin 2\pi s)$, không bao giờ đi qua $0$. Theo @lem:fgrp-degree-homotopy, áp dụng cho các vòng đã chuẩn hóa, elip có bậc $1$. Vòng $\gamma - (5, 0)$ có tọa độ thứ nhất $3 \cos 2\pi s - 5 \le -2$, nên nó nằm trong nửa mặt phẳng trái, nơi góc có một nhánh liên tục với giá trị trong $(\tfrac{\pi}{2}, \tfrac{3\pi}{2})$. Một phép nâng ở lại trong một khoảng có độ dài $\tfrac12$, nên bậc là $0$. Với khẳng định cuối, phép co rút xuyên tâm $r(x) = x / |x|$ cảm sinh một đẳng cấu $\pi_1(\mathbb{R}^2 \setminus \{ 0 \}, (1, 0)) \to \pi_1(S^1, (1, 0))$, theo @prop:htpy-punctured-space và @thm:fgrp-homotopy-invariance. Bậc quanh $0$ là $\deg \circ \, r_*$, một đẳng cấu tới $\mathbb{Z}$ theo @thm:fgrp-circle. Vậy hai vòng có cùng lớp đúng khi chúng có cùng bậc.
:::

::: solution exr:fgrp-lean-circle
Mathlib chứng minh định lý dưới tên `AddCircle.windingNumberIso`, cho mỗi đường tròn `AddCircle p` với `p > 0`. Điều kiện `0 < p` được truyền vào như một thể hiện của `Fact`, và ta cung cấp nó. Đẳng cấu là một hàm, không phải một chứng minh, nên phát biểu bọc nó trong `Nonempty`.

```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

example (x : AddCircle (1 : ℝ)) :
    Nonempty (FundamentalGroup (AddCircle (1 : ℝ)) x ≃* Multiplicative ℤ) := by
  have : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩
  exact ⟨AddCircle.windingNumberIso x⟩
```

Số vòng quấn của Mathlib là `AddCircle.windingNumber`, và `AddCircle.windingNumber_zsmulLoop` nói rằng vòng đi $n$ lần quanh đường tròn có số vòng quấn $n$, cũng như $\deg \omega_n = n$.
:::

::: solution exr:fgrp-basepoint-iso
Với một vòng $f$ tại $x_0$, $\beta_{h \cdot k}[f] = [\overline{h \cdot k} \cdot f \cdot h \cdot k]$. Đường ngược của $h \cdot k$ là $\bar{k} \cdot \bar{h}$, như một phép kiểm tra trực tiếp các công thức cho thấy. Vậy $\beta_{h \cdot k}[f] = [\bar{k} \cdot (\bar{h} \cdot f \cdot h) \cdot k] = \beta_k \beta_h [f]$, trong đó các dấu ngoặc được dời chỗ nhờ phần 1 của @prop:fgrp-path-laws, đó là một đồng luân đường cho bởi một phép tham số hóa lại. Nếu $h$ là một vòng với $h \simeq_p c_{x_0}$, thì theo @lem:fgrp-product-classes $\bar{h} \cdot f \cdot h \simeq_p c_{x_0} \cdot f \cdot c_{x_0}$, và theo phần 2 của @prop:fgrp-path-laws vòng này $\simeq_p f$. Bây giờ $h \cdot \bar{h} \simeq_p c_{x_0}$ theo phần 3, nên $\beta_{\bar{h}} \beta_h = \beta_{h \cdot \bar{h}} = \mathrm{id}$, và tương tự $\beta_h \beta_{\bar{h}} = \beta_{\bar{h} \cdot h} = \mathrm{id}$.
:::

::: solution exr:fgrp-product-group
Ánh xạ được định nghĩa tốt: một đồng luân đường $F$ từ $\gamma$ tới $\gamma'$ cho các đồng luân đường $\mathrm{pr}_X \circ F$ và $\mathrm{pr}_Y \circ F$. Nó là một đồng cấu, vì $\mathrm{pr}_X \circ (\gamma \cdot \delta) = (\mathrm{pr}_X \circ \gamma) \cdot (\mathrm{pr}_X \circ \delta)$ như các ánh xạ, theo @eq:fgrp-product, và điều tương tự đúng với $\mathrm{pr}_Y$. Với các vòng $\alpha$ tại $x_0$ và $\beta$ tại $y_0$, vòng $s \mapsto (\alpha(s), \beta(s))$ liên tục theo @thm:spq-product-universal, và nó đi tới $([\alpha], [\beta])$. Vậy ánh xạ là toàn ánh. Cho $\gamma = (\alpha, \beta)$ đi tới $(1, 1)$, với các đồng luân đường $H$ từ $\alpha$ tới $c_{x_0}$ và $G$ từ $\beta$ tới $c_{y_0}$. Khi đó $(s, t) \mapsto (H(s, t), G(s, t))$ liên tục theo @thm:spq-product-universal. Nó bằng $\gamma$ tại $t = 0$ và hằng tại $t = 1$, và nó bằng $(x_0, y_0)$ tại $s = 0$ và $s = 1$. Vậy $[\gamma] = 1$, và hạt nhân tầm thường. Bằng quy nạp, $\pi_1((S^1)^n) \cong \mathbb{Z}^n$. Tiếp theo, $\pi_1(S^1 \times S^2) \cong \mathbb{Z} \times \{ 1 \} \cong \mathbb{Z}$ theo @prop:fgrp-sphere, và $\pi_1(S^1 \times D^2) \cong \mathbb{Z}$ và $\pi_1(S^1 \times I) \cong \mathbb{Z}$, vì $D^2$ và $I$ lồi. Không không gian nào trong số này đơn liên.
:::

::: solution exr:fgrp-abelian-basepoint
Theo công thức sau @thm:fgrp-basepoint, $\beta_{h'}[f] = \gamma^{-1} \beta_h[f] \gamma$ với $\gamma = [\bar{h} \cdot h'] \in \pi_1(X, x_1)$. Nếu nhóm là abel, thì $\beta_{h'} = \beta_h$, vì $\pi_1(X, x_1) \cong \pi_1(X, x_0)$ cũng là abel. Ngược lại, lấy $x_1 = x_0$, $h = c_{x_0}$ và $h'$ là một vòng bất kỳ tại $x_0$. Khi đó $\beta_h$ là ánh xạ đồng nhất, và $\beta_{h'}$ là phép liên hợp bởi $[h']$. Nếu chúng bằng nhau với mọi $h'$, thì mỗi phần tử giao hoán với mỗi $[h']$, nên nhóm là abel.
:::

::: solution exr:fgrp-topological-group
Tích $f \ast g$ liên tục, vì nó là phép nhân $G \times G \to G$ hợp với $(f, g)$. Nếu $F$ và $G'$ là các đồng luân đường từ $f$ tới $f_1$ và từ $g$ tới $g_1$, thì $F \ast G'$ là một đồng luân đường từ $f \ast g$ tới $f_1 \ast g_1$, vì $e e = e$. Bây giờ $(f \cdot c_e) \ast (c_e \cdot g)$ bằng $f(2s) e = f(2s)$ trên $[0, \tfrac12]$ và bằng $e \, g(2s - 1)$ trên $[\tfrac12, 1]$, tức là $f \cdot g$. Vì $f \cdot c_e \simeq_p f$ và $c_e \cdot g \simeq_p g$, ta được $f \cdot g \simeq_p f \ast g$. Theo cùng cách $(c_e \cdot f) \ast (g \cdot c_e) = g \cdot f$, nên cũng có $g \cdot f \simeq_p f \ast g$. Do đó $[f][g] = [g][f]$. Với $S^1 \subseteq \mathbb{C}$ điều này khớp với $\pi_1(S^1) \cong \mathbb{Z}$, và với mặt xuyến $S^1 \times S^1$, một nhóm tôpô với phép nhân trên từng thừa số, nó khớp với $\mathbb{Z}^2$.
:::

::: solution exr:fgrp-simply-connected-paths
Cho $X$ đơn liên, và cho $f$ và $g$ là các đường đi từ $x_0$ tới $x_1$. Khi đó $f \cdot \bar{g}$ là một vòng tại $x_0$, nên $f \cdot \bar{g} \simeq_p c_{x_0}$. Theo @prop:fgrp-path-laws, $f \simeq_p f \cdot \bar{g} \cdot g \simeq_p c_{x_0} \cdot g \simeq_p g$. Ngược lại, nếu hai đường đi bất kỳ có cùng các đầu mút đều đồng luân đường với nhau, thì mỗi vòng tại $x_0$ đồng luân đường với $c_{x_0}$, và $X$ liên thông đường theo giả thiết.
:::

::: solution exr:fgrp-mobius-boundary
Trong mô hình của @ex:htpy-mobius, cạnh $y = 1$ chạy từ $(0, 1)$ tới $(1, 1)$, điểm này được dán vào $(0, -1)$. Cạnh $y = -1$ chạy từ $(0, -1)$ tới $(1, -1)$, điểm này được dán vào $(0, 1)$. Đặt $g(s, 1) = e^{\pi i s}$ và $g(s, -1) = -e^{\pi i s}$. Ánh xạ này tôn trọng phép dán, vì $g(0, 1) = 1 = g(1, -1)$ và $g(0, -1) = -1 = g(1, 1)$. Vậy nó cho một song ánh liên tục $E \to S^1$ (@thm:spq-quotient-universal), từ một không gian compact tới một không gian Hausdorff, và $E \cong S^1$ theo @thm:tcpt-homeomorphism. Cho $e$ chạy dọc cạnh $y = 1$ rồi dọc cạnh $y = -1$: $e(s) = (2s, 1)$ trên $[0, \tfrac12]$ và $e(s) = (2s - 1, -1)$ trên $[\tfrac12, 1]$. Khi đó $g \circ e = \omega_1$, nên $[e]$ sinh ra $\pi_1(E) \cong \mathbb{Z}$.

Đồng luân $H$ của @ex:htpy-mobius di chuyển $e$ qua các vòng $H_t \circ e$, chúng chạy dọc theo các độ cao $1 - t$ và $-(1 - t)$. Tại $t = 1$ vòng chạy dọc $C$ hai lần, theo cùng một hướng. Theo phần 1 của @thm:fgrp-homotopy-invariance, lớp của $e$ trong $\pi_1(M)$ là một liên hợp của lớp của vòng này. Vì $\pi_1(M) \cong \pi_1(C) \cong \mathbb{Z}$ là abel, liên hợp đó chính là lớp này, tức là $2$ lần một phần tử sinh. Vậy phép nhúng $i \colon E \to M$ cảm sinh phép nhân với $\pm 2$. Một phép co rút $\rho \colon M \to E$ sẽ cho $\rho_* i_* = \mathrm{id}$ trên $\mathbb{Z}$, nên $2 \rho_*(1) = \pm 1$, phương trình này không có nghiệm trong $\mathbb{Z}$.
:::

::: solution exr:fgrp-compute-polygons
Các phép thử của gói cho các kết quả sau.

| đa giác | bậc | tổng góc | lên | xuống |
| --- | --- | --- | --- | --- |
| hình vuông, theo chiều kim đồng hồ | $-1$ | $-2\pi$ | $0$ | $1$ |
| ngôi sao năm cánh | $2$ | $4\pi$ | $2$ | $0$ |
| ngôi sao năm cánh có một đỉnh tại $(1, 0)$ | $2$ | $4\pi$ | $2$ | $0$ |
| $\omega_3$, $12$ đỉnh | $3$ | $6\pi$ | $3$ | $0$ |
| $\omega_{-2}$, $9$ đỉnh | $-2$ | $-4\pi$ | $0$ | $2$ |
| hình vuông bên phải $0$ | $0$ | $0$ | $1$ | $1$ |

Đa giác của $\omega_n$ có các đỉnh tại các góc $2\pi k n / m$. Mỗi bước là góc $2\pi n / m$ quy về $(-\pi, \pi)$. Nếu $m > 2|n|$, thì $|2\pi n / m| < \pi$, không có phép quy nào xảy ra, và tổng là $2\pi n$. Nếu $m = 2|n|$, bước là $\pm \pi$ và mỗi cạnh đi qua $0$; gói báo điều này với $\omega_2$ có $4$ đỉnh. Nếu $m < 2|n|$, bước là $2\pi n / m - 2\pi j$ với $j \ne 0$, và bậc là $n - j m \ne n$. Với $\omega_2$ có $3$ đỉnh gói tìm được bậc $-1$.
:::

::: solution exr:fgrp-homotopy-lifting
Hình vuông compact, nên $F$ liên tục đều, và $\delta$ tồn tại. Với $z \in I \times I$ các điểm $z_k$ nằm trên đoạn thẳng từ $(0, 0)$ tới $z$, trong hình vuông lồi, và $|z_{k+1} - z_k| = |z| / N \le \sqrt{2} / N < \delta$. Vậy $|F(z_{k+1}) - F(z_k)| < 2$, và $F(z_{k+1}) \ne -F(z_k)$. Hàm $\sigma(u, v)$ liên tục tại những chỗ $v \ne -u$, vì $\operatorname{atan2}$ liên tục ngoài nửa đường thẳng $\{ (x, 0) : x \le 0 \}$. Vậy mỗi số hạng, và $\tilde{F}$, liên tục theo $z$. Vectơ đơn vị $F(z_{k+1})$ là $F(z_k)$ quay đi góc $\sigma(F(z_k), F(z_{k+1}))$. Vậy $F(z)$ là $F(0, 0) = p(\tilde{x}_0)$ quay đi tổng các góc, tức là $p(\tilde{F}(z))$. Cuối cùng $\tilde{F}(0, 0) = \tilde{x}_0$, vì khi đó mọi $z_k$ đều là $(0, 0)$ và mỗi $\sigma$ bằng $0$.
:::

::: solution exr:fgrp-borsuk-ulam
1. Cho $\tilde{f}$ là một phép nâng của $h \circ \omega_1$. Với $s \in [0, \frac12]$, $p(\tilde{f}(s + \frac12)) = h(-\omega_1(s)) = h(\omega_1(s)) = p(\tilde{f}(s))$. Vậy $\tilde{f}(s + \frac12) - \tilde{f}(s)$ là một hàm liên tục nhận giá trị nguyên trên $[0, \frac12]$, tức là một hằng số $k$, như trong chứng minh của @lem:fgrp-unique-lift. Khi đó $\deg h = (\tilde{f}(1) - \tilde{f}(\frac12)) + (\tilde{f}(\frac12) - \tilde{f}(0)) = 2k$. Ánh xạ $z \mapsto z^2$ trong ký hiệu phức là chẵn, và bậc của nó là $2$ (@exr:fgrp-power-degree).
2. Phép chiếu $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ là một song ánh liên tục từ bán cầu trên đóng lên $D^2$, với nghịch đảo liên tục $(x_1, x_2) \mapsto (x_1, x_2, \sqrt{1 - x_1^2 - x_2^2})$. Vậy $g$ hợp với nghịch đảo này là một ánh xạ $D^2 \to S^1$ trùng với $h$ trên $S^1$. Do đó $h$ mở rộng được lên $D^2$, và nó đồng luân không theo @prop:htpy-nullhomotopic-extends. Một đồng luân $H$ từ $h$ tới một ánh xạ hằng cho ánh xạ $(s, t) \mapsto H(\omega_1(s), t)$, ánh xạ này thỏa @lem:fgrp-degree-homotopy. Vậy $\deg h = 0$, là một số chẵn.
3. Khoảng cách $d(x, F)$ cần $F \ne \emptyset$. Nếu $F_1$ và $F_2$ đều rỗng, thì $F_3 = S^2$, và nó chứa mọi cặp $x$, $-x$. Nếu một trong hai tập rỗng, thay nó bằng tập kia. Ba tập vẫn phủ $S^2$, và một cặp xuyên tâm đối trong một trong các tập mới nằm trong một trong các tập cũ. Vậy cho $F_1$ và $F_2$ khác rỗng, và cho $f(x) = (d(x, F_1), d(x, F_2))$, một ánh xạ liên tục $S^2 \to \mathbb{R}^2$. Theo @thm:fgrp-borsuk-ulam-two có $x$ với $f(x) = f(-x)$. Nếu $d(x, F_1) = 0$, thì $x \in F_1$, vì $F_1$ đóng, và $d(-x, F_1) = 0$, nên $-x \in F_1$. Điều tương tự đúng với $F_2$. Trong trường hợp còn lại cả $x$ lẫn $-x$ đều không nằm trong $F_1 \cup F_2$, nên cả hai nằm trong $F_3$.
:::

::: solution exr:fgrp-sphere
Với $n \ge 1$, $\mathbb{R}^{n+1} \setminus \{ 0 \}$ liên thông đường: nối $x$ và $y$ bằng đoạn thẳng nếu nó không đi qua $0$, và nếu không thì đi qua một điểm nằm ngoài đường thẳng qua $x$ và $y$, như trong @ex:mcon-line-plane. Ánh xạ $x \mapsto x / |x|$ ánh xạ nó lên $S^n$, nên $S^n$ liên thông đường.

Cho $f$ là một vòng tại $x_0$. Các bán cầu mở $U_v = \{ x \in S^n : x \cdot v > 0 \}$, $v \in S^n$, phủ $S^n$. Theo @thm:cpt-lebesgue-number có $0 = s_0 < s_1 < \dots < s_m = 1$ sao cho mỗi $f([s_{j-1}, s_j])$ nằm trong một bán cầu $U_{v_j}$. Phép chiếu xuyên tâm $c(x) = x / (x \cdot v_j)$ liên tục trên $U_{v_j}$, với giá trị trong mặt phẳng $L = \{ y : y \cdot v_j = 1 \}$. Nghịch đảo của nó là $y \mapsto y / |y|$, nên nó là một phép đồng phôi lên $L$. Nó ánh xạ cung của một đường tròn lớn trong $U_{v_j}$, tức là giao của $U_{v_j}$ với một mặt phẳng qua $0$, thành một đoạn thẳng của $L$. Cho $g_j$ là cung từ $f(s_{j-1})$ tới $f(s_j)$; ảnh của nó qua $c$ là đoạn thẳng nối ảnh của hai đầu mút. Hạn chế của $f$ lên $[s_{j-1}, s_j]$, chạy trên $I$, đồng luân đường trong $U_{v_j}$ với $g_j$, vì $c$ mang đồng luân đường thẳng trong tập lồi $L$ trở lại $U_{v_j}$. Vậy $f \simeq_p g_1 \cdot g_2 \cdots g_m$, sai khác một phép tham số hóa lại (@lem:fgrp-reparametrize).

Mỗi đường tròn lớn là $S^n \cap V$ với một mặt phẳng $V$ có số chiều $2$. Với $n \ge 2$, $V \ne \mathbb{R}^{n+1}$, nên $S^n \cap V$ đóng và có phần trong rỗng trong $S^n$: mỗi điểm của $V$ có các điểm của $S^n$ nằm ngoài $V$ ở gần nó. Một hợp hữu hạn các tập đóng có phần trong rỗng thì có phần trong rỗng, nên nó không phải là toàn bộ $S^n$. Cho $N$ là một điểm nằm ngoài vòng mới. Khi đó vòng nằm trong $S^n \setminus \{ N \}$, không gian này đồng phôi với $\mathbb{R}^n$ qua phép chiếu nổi từ $N$ (chứng minh của @prop:tcpt-sphere, sau một phép quay đưa $N$ tới cực bắc). Theo @ex:fgrp-convex vòng đồng luân đường với $c_{x_0}$ ở đó, và do đó trong $S^n$.
:::

::: solution exr:fgrp-no-fixed-point
Đặt $H(z, t) = ((1 - t) g(z) - t z) / |(1 - t) g(z) - t z|$. Mẫu số không bao giờ bằng $0$. Nếu $(1 - t) g(z) = t z$, thì lấy độ dài hai vế cho $1 - t = t$, nên $t = \tfrac12$ và $g(z) = z$, điều này bị loại trừ. Vậy $H$ là một đồng luân từ $g$ tới $z \mapsto -z$, và nó di chuyển $g(z)$ dọc theo cung ngắn hơn từ $g(z)$ tới $-z$, cung này tránh $z$. Ánh xạ xuyên tâm đối là $\omega_1(s + \tfrac12)$ trên $I$, với phép nâng $s + \tfrac12$, nên bậc của nó là $1$. Theo @lem:fgrp-degree-homotopy, $\deg g = 1$. Vậy một ánh xạ có bậc khác $1$ phải có một điểm bất động.
:::

::: solution exr:fgrp-poincare
Cho $\gamma$ là một vòng tại $1$ trong $\mathbb{C} \setminus \{ 0 \}$, và viết $\gamma = |\gamma| e^{2\pi i \tilde{u}}$, trong đó $\tilde{u}$ là phép nâng của $\gamma / |\gamma|$ với $\tilde{u}(0) = 0$. Hàm $L(s) = \log|\gamma(s)| + 2\pi i \tilde{u}(s)$ liên tục, có $e^{L(s)} = \gamma(s)$ và bắt đầu tại $0$. Vậy nó là thác triển của $\log z$ dọc theo $\gamma$, và nó kết thúc tại $L(1) = 2\pi i \tilde{u}(1) = 2\pi i \deg \gamma$. Tương tự $\sqrt{\gamma(s)}$ thác triển thành $e^{L(s)/2}$, hàm này kết thúc tại $e^{\pi i \deg \gamma} = (-1)^{\deg \gamma}$. Các ánh xạ $[\gamma] \mapsto \deg \gamma$ và $[\gamma] \mapsto (-1)^{\deg \gamma}$ là các đồng cấu lên $\mathbb{Z}$ và $\{ \pm 1 \}$. Trong trường hợp tổng quát, một đồng luân đường có thể được cắt thành các hình vuông nhỏ như trong @fig:fgrp-lifting-square, và trên mỗi hình vuông nhỏ các giá trị thác triển không thay đổi. Vậy sự thay đổi của các giá trị chỉ phụ thuộc vào lớp của vòng, và nó tôn trọng tích. Điều này cho một đồng cấu từ $\pi_1$ lên nhóm các thay đổi của Poincaré, nhóm này do đó là một thương của $\pi_1$.
:::

::: solution exr:fgrp-borsuk-antipodes
Một tứ diện đều có tâm tại $0$ có các đỉnh cách nhau góc $\arccos(-\tfrac13)$, nhìn từ $0$. Mỗi mặt, nhìn từ $0$, nằm trong góc $\arccos(\tfrac13) < \tfrac{\pi}{2}$ quanh tâm $v$ của mặt đó. Vậy hình chiếu của nó nằm trong bán cầu mở $\{ x : x \cdot v > 0 \}$, bán cầu này không chứa hai điểm xuyên tâm đối nào. Bốn mặt đã chiếu là các tập đóng và phủ $S^2$, nên bốn tập đóng không đủ để buộc có một cặp xuyên tâm đối. Với khẳng định cuối, @thm:fgrp-borsuk-ulam-two cho $x$ với $f(x) = f(-x) = -f(x)$, nên $f(x) = 0$.
:::
