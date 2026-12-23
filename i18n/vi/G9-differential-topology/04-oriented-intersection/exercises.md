---
title: "Bài tập"
source: content/G9-differential-topology/04-oriented-intersection/exercises.md
source_hash: "1a762d0f"
translator: agent
reviewed_by: ""
---

::: exercise exr:oint-sine {level=1}
Cho $X$ là đồ thị của $y = \sin x$ trong mặt phẳng, hướng sang phải, và cho $Z$ là trục $x$, hướng sang phải.

1. Hãy tìm dấu của mỗi giao điểm của $X$ với $Z$ theo @eq:oint-sign.
2. Lấy phần của $X$ trên $[-10, 10]$. Tổng các dấu là bao nhiêu? Tại sao tổng này không nhất thiết là $0$, và tại sao tổng trên một phần như vậy chỉ có thể là $-1$, $0$ hoặc $1$?
:::

::: exercise exr:oint-double {level=1}
Cho $V(x, y) = (x^2 - y^2, 2xy)$.

1. Hãy tìm chỉ số của không điểm $\mathbf{0}$ từ góc của $V$ trên đường tròn đơn vị.
2. Hãy tìm các không điểm của $(x^2 - y^2 - \varepsilon, 2xy)$ khi $\varepsilon > 0$ và khi $\varepsilon < 0$, và tìm chỉ số của chúng từ định thức. Hãy so sánh với phần 1.
:::

::: exercise exr:oint-gradients {level=1}
1. Hãy tìm chỉ số tại $\mathbf{0}$ của gradient của $xy$ và của gradient của $x^3 - 3xy^2$.
2. Cho $f$ là phần thực của $z^n$ với $n \geq 2$. Hãy chứng tỏ rằng gradient của nó là $n \bar{z}^{n-1}$, và tìm chỉ số.
3. Có bao nhiêu thung lũng đi xuống từ điểm $\mathbf{0}$ của đồ thị của $f$? Hãy biểu diễn chỉ số qua số này.
:::

::: exercise exr:oint-square-plus-one {level=1}
Cho $f(z) = z^2 + 1$ và $f(\infty) = \infty$, một ánh xạ từ mặt cầu $\mathbb{C} \cup \{\infty\}$ vào chính nó.

1. Hãy chứng tỏ rằng $f$ trơn ở gần $\infty$, và tìm bậc của nó từ các nghịch ảnh của $0$.
2. Bậc của $z \mapsto \bar{z}^2 + 1$ là bao nhiêu?
3. Hãy tìm các điểm bất động của $f$ và kiểm tra @eq:oint-lefschetz.
:::

::: exercise exr:oint-lean-index {level=1 lean=true}
Chỉ số của trường $z^k$ tại $0$ là $\frac{1}{2\pi i} \oint \frac{(z^k)'}{z^k} \, dz$ trên một đường tròn quanh $0$. Hãy chứng minh trong Lean rằng số này là $k$ với mỗi số nguyên $k$. Với $k < 0$, trường $z^k$ là $\bar{z}^{|k|}$ nhân với một hàm dương.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral
import Mathlib.Analysis.Calculus.Deriv.ZPow

open Complex Real

example (k : ℤ) (R : ℝ) (hR : 0 < R) :
    (2 * π * I)⁻¹ * ∮ z in C(0, R), deriv (fun w : ℂ => w ^ k) z / z ^ k = k := by
  sorry
```
:::

::: exercise exr:oint-circle-self {level=2}
Cho $N$ là một mặt liên thông có định hướng, không có biên, và cho đường tròn $C \subset N$ là một đa tạp con có định hướng.

1. Hãy chứng tỏ $C \cdot C = 0$ mà không dùng @prop:oint-symmetry: tìm một đường cong đồng luân với $C$ và không gặp $C$.
2. Hãy chứng tỏ rằng $N \setminus C$ liên thông khi và chỉ khi có một vòng $f$ trong $N$ với $I(f, C) = 1$.
:::

::: exercise exr:oint-symmetry-linear {level=2}
Cho $V$ là một không gian vectơ có định hướng, và cho $A, B \subseteq V$ là các không gian con có định hướng với $A + B = V$, có đối chiều $\alpha$ và $\beta$. Định hướng $A \cap B$ như nghịch ảnh của $B$ qua phép bao hàm $A \to V$.

1. Hãy chứng tỏ $A \cap B = (-1)^{\alpha\beta} \, B \cap A$ như các không gian có định hướng.
2. Trường hợp $\alpha + \beta = \dim V$ là phần nào của @prop:oint-symmetry?
3. Trong $\mathbb{R}^3$, cho $A$ là mặt phẳng $z = 0$ với cơ sở $(\mathbf{e}_1, \mathbf{e}_2)$ và cho $B$ là mặt phẳng $x = 0$ với cơ sở $(\mathbf{e}_2, \mathbf{e}_3)$. Hãy tìm hướng của $A \cap B$ và hướng của $B \cap A$.
:::

::: exercise exr:oint-outward-ball {level=2}
Cho $D \subset \mathbb{R}^m$ là quả cầu đơn vị đóng, $m \geq 1$, và cho $V \colon D \to \mathbb{R}^m$ liên tục.

1. Giả sử $V(\mathbf{x}) \cdot \mathbf{x} > 0$ trên $\partial D$. Hãy dùng bậc của $V/|V|$ trên $\partial D$ để chứng tỏ rằng $V$ có một không điểm.
2. Hãy chứng tỏ rằng chỉ cần giả sử rằng tại mọi điểm $\mathbf{x}$ của $\partial D$, vectơ $V(\mathbf{x})$ không có dạng $-c\mathbf{x}$ với $c \geq 0$.
3. Hãy suy ra định lý Brouwer: mỗi ánh xạ liên tục $f \colon D \to D$ có một điểm bất động.
4. Trong phần 1, giả sử $V$ có hữu hạn không điểm. Tổng các chỉ số của chúng là bao nhiêu?
:::

::: exercise exr:oint-hairy-sphere {level=2}
1. Hãy dùng @thm:oint-poincare-hopf để chứng tỏ rằng mỗi trường vectơ liên tục trên $S^{2n}$ có một không điểm, với $n \geq 1$.
2. Hãy tìm một trường trên $S^2$ có đúng một không điểm, và tìm chỉ số của không điểm này.
3. Có trường nào trên $S^2$ mà mọi không điểm đều có chỉ số $-1$ không? Có trường nào có đúng ba không điểm và cả ba đều có chỉ số $1$ không?
:::

::: exercise exr:oint-product-field {level=2}
1. Hãy viết ra một trường không có không điểm trên $S^1 \times S^2$.
2. Cho $M$ và $N$ là các đa tạp đóng. Hãy dùng trường $(V(x), W(y))$ trên $M \times N$ để suy ra $\chi(M \times N) = \chi(M)\chi(N)$ từ @thm:oint-poincare-hopf.
3. Cho $M$ và $N$ liên thông và giả sử $M \times N$ có một trường không có không điểm. $M$ hoặc $N$ có một trường như vậy không?
:::

::: exercise exr:oint-link-direction {level=2}
Cho $K$ và $L$ là các đường cong đóng có hướng, rời nhau, trong $\mathbb{R}^3$.

1. Số $\operatorname{lk}(K, L)$ thay đổi thế nào nếu một đường cong đổi hướng, và nếu cả hai đổi hướng?
2. Cho $\rho$ là một phép phản xạ của $\mathbb{R}^3$. Hãy chứng tỏ rằng $\operatorname{lk}(\rho(K), \rho(L)) = - \operatorname{lk}(K, L)$.
3. Một chuyển động liên tục của $\mathbb{R}^3$ là một họ phép đồng phôi bắt đầu từ ánh xạ đồng nhất. Giả sử một chuyển động như vậy đưa $K$ đến ảnh gương $\rho(K)$ của nó và đưa $L$ đến $\rho(L)$, kèm theo các hướng. Số $\operatorname{lk}(K, L)$ là bao nhiêu?
:::

::: exercise exr:oint-surface-sphere {level=2}
Cho $\Sigma$ là một mặt đóng liên thông có định hướng.

1. Hãy chứng tỏ rằng một ánh xạ $f \colon \Sigma \to S^2$ đồng luân với một ánh xạ hằng khi và chỉ khi $\int_\Sigma f^* \sigma = 0$, trong đó $\sigma$ là dạng diện tích của $S^2$.
2. Cho $\Sigma \subset \mathbb{R}^3$, và cho $n \colon \Sigma \to S^2$ là vectơ pháp tuyến đơn vị thỏa mãn $\mathbb{R}n(x) \oplus T_x\Sigma = \mathbb{R}^3$. Giả sử $\pm \mathbf{v}$ là các giá trị chính quy của $n$. Hãy chứng tỏ rằng $V(x) = \mathbf{v} - (\mathbf{v} \cdot n(x)) \, n(x)$ là một trường trên $\Sigma$ có các không điểm không suy biến, và rằng $\deg n = \chi(\Sigma)/2$.
3. Với những mặt $\Sigma \subset \mathbb{R}^3$ nào thì $n$ đồng luân với một ánh xạ hằng?
:::

::: exercise exr:oint-gauss-random {level=2 compute=true}
Lấy các đường cong đóng ngẫu nhiên $x(t) = \sum_{f=1}^3 (\mathbf{a}_f \cos ft + \mathbf{b}_f \sin ft)$ trong $\mathbb{R}^3$ có các hệ số tuân theo phân phối chuẩn với độ lệch chuẩn $1/f$.

1. Với $50$ cặp đường cong có khoảng cách ít nhất là $0.15$, hãy so sánh tích phân Gauss tính bằng công thức hình thang với số cho bởi @alg:oint-linking đối với các đa giác nội tiếp trong các đường cong. Những số móc nối nào xuất hiện? Sai số của tích phân lớn đến đâu với $400$ điểm trên mỗi đường cong?
2. Có gì không ổn với hai đường cong đến gần nhau? Đa giác cần thỏa mãn điều gì để số móc nối của nó là số móc nối của đường cong?
:::

::: exercise exr:oint-torus-fixed {level=3}
Cho $A$ là một ma trận nguyên $n \times n$ với $\det(1 - A) \neq 0$, và cho $f_A$ là ánh xạ của $T^n = \mathbb{R}^n/\mathbb{Z}^n$ với ma trận này. Theo @thm:lef-torus, nó có $|\det(1 - A)|$ điểm bất động. Cho $f \colon T^n \to T^n$ liên tục và đồng luân với $f_A$.

1. Hãy chứng tỏ rằng $f$ được cho bởi một ánh xạ $F(x) = Ax + g(x)$ của $\mathbb{R}^n$, trong đó $g$ liên tục và tuần hoàn theo $\mathbb{Z}^n$.
2. Hãy chứng tỏ rằng $F(x) = x + c$ có nghiệm với mỗi $c \in \mathbb{Z}^n$.
3. Hãy suy ra rằng $f$ có ít nhất $|\det(1 - A)|$ điểm bất động.
4. Cho $f$ trơn với các điểm bất động không suy biến. Tổng các dấu của chúng là bao nhiêu?
:::

::: exercise exr:oint-odd-euler {level=3}
Cho $M$ là một đa tạp đóng có số chiều $m$.

1. Hãy so sánh các chỉ số của $V$ và $-V$, và chứng minh $\chi(M) = 0$ với $m$ lẻ mà không dùng đồng điều với hệ số modulo $2$. Có cần một định hướng không?
2. Cho $M$ liên thông và có định hướng. Hãy chứng tỏ rằng $\Delta \cdot \Delta = \chi(M)$ trong $M \times M$, và cho một chứng minh thứ hai khi $m$ lẻ.
3. Cho $\phi_t$ là một dòng liên tục trên một đa tạp đóng $M$ có $\chi(M) \neq 0$. Hãy chứng tỏ rằng tất cả các $\phi_t$ có một điểm bất động chung.
:::

::: exercise exr:oint-hopf-map {level=3}
Cho $S^3 = \{(z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1\}$, và cho $p \colon S^3 \to S^2 = \mathbb{C} \cup \{\infty\}$, $p(z, w) = z/w$, là ánh xạ Hopf. Với hai đường cong có hướng, rời nhau, trong $S^3$, hãy lấy một điểm nằm ngoài cả hai, và định nghĩa số móc nối của chúng là số móc nối của các ảnh qua phép chiếu nổi từ điểm này, một phép chiếu bảo toàn định hướng. Bạn được dùng mà không cần chứng minh rằng số này không phụ thuộc vào điểm đã chọn.

1. Hãy chứng tỏ rằng $p^{-1}(0)$ và $p^{-1}(\infty)$ có số móc nối $\pm 1$. Hãy chứng tỏ rằng hai thớ khác nhau bất kỳ của $p$ có cùng số móc nối $h = \pm 1$, với các định hướng nghịch ảnh.
2. Cho $q \colon S^2 \to S^2$ trơn có bậc $d$, và cho $a \neq b$ là các giá trị chính quy của $q$. Hãy chứng tỏ rằng $(q \circ p)^{-1}(a)$ và $(q \circ p)^{-1}(b)$ có số móc nối $d^2 h$.
:::

::: exercise exr:oint-cp2-maps {level=3}
1. Cho $d \geq 2$ và $f([x, y, z]) = [x^d, y^d, z^d]$ trên $\mathbb{C}P^2$. Hãy tìm mọi điểm bất động, chứng tỏ rằng chúng không suy biến và có dấu $+1$, rồi đếm chúng.
2. Cho $f \colon \mathbb{C}P^2 \to \mathbb{C}P^2$ liên tục. Theo G5, $f$ tác động lên $H^2$ như một số nguyên $d$ và lên $H^4$ như $d^2$. Hãy chứng tỏ rằng $f$ có một điểm bất động (so sánh với @prop:lef-even-projective), và rằng một ánh xạ $f$ trơn có các điểm bất động không suy biến và có $d \neq 0, -1$ thì có ít nhất ba điểm bất động.
3. Hãy chứng tỏ rằng $\mathbb{C}P^2$ không có ánh xạ nào vào chính nó có bậc $-1$.
:::

::: exercise exr:oint-calugareanu {level=4 source=fuller1971}
Một dải băng gồm một đường cong đóng trơn $x(s)$ trong $\mathbb{R}^3$ không có điểm kép, với độ dài cung $s \in \mathbb{R}/\ell\mathbb{Z}$, và một trường trơn $u(s)$ các vectơ đơn vị với $u \perp T = x'$. Khi $\varepsilon > 0$ đủ nhỏ, đường cong $K$ và mép thứ hai $K_\varepsilon$ của dải băng, $x + \varepsilon u$, rời nhau. Đặt $\operatorname{Lk} = \operatorname{lk}(K, K_\varepsilon)$, và
$$ \operatorname{Tw} = \frac{1}{2\pi} \oint \det(T, u, u') \, ds , \qquad \operatorname{Wr} = \frac{1}{4\pi} \oint \oint \frac{\det \bigl( x(s) - x(t), \, x'(s), \, x'(t) \bigr)}{|x(s) - x(t)|^3} \, ds \, dt . $$
Đó là số móc nối, *độ xoắn* (twist) và *độ vặn* (writhe). Hãy chứng minh công thức Călugăreanu
$$ \operatorname{Lk} = \operatorname{Wr} + \operatorname{Tw} . $$ {#eq:oint-calugareanu}

1. Cho $A$ là tập các cặp $(s, t)$ với $s \leq t \leq s + \ell$, trong đó $(s, t)$ và $(s + \ell, t + \ell)$ được đồng nhất với nhau. Hãy chứng tỏ rằng $e(s, t) = (x(t) - x(s))/|x(t) - x(s)|$ mở rộng được thành một ánh xạ trơn $A \to S^2$, với $e(s, s) = T(s)$ và $e(s, s + \ell) = -T(s)$. Hãy suy ra rằng $4\pi \operatorname{Wr} = \int_A e^*\sigma$ hữu hạn.
2. Với $c(s, \varphi) = \cos\varphi \, u(s) + \sin\varphi \, T(s)$, $|\varphi| \leq \pi/2$, hãy chứng tỏ rằng $\int c^* \sigma = 4\pi \operatorname{Tw}$.
3. Cho $\lambda_\varepsilon$ là ánh xạ @eq:oint-linking của $K$ và $K_\varepsilon$, và cho $h > 0$ nhỏ. Hãy khảo sát $\int \lambda_\varepsilon^*\sigma$ trên phần $|t - s| \geq h$ và trên dải $|t - s| \leq h$, trước hết cho $\varepsilon \to 0$ rồi cho $h \to 0$, và chứng minh @eq:oint-calugareanu.
4. Hãy tính $\operatorname{Wr}$ của một đường cong nằm trong một mặt phẳng. Trong ba số trên, những số nào chỉ phụ thuộc vào đường cong $x$, và những số nào là số nguyên?
:::

## Cùng trao đổi

- Hãy cầm một chiếc thắt lưng, xoắn nó đúng một vòng rồi cài khóa lại. Bây giờ đặt chiếc thắt lưng đã khép kín lên bàn sao cho nó nằm phẳng, tạo thành một vòng tự bắt chéo. Vòng xoắn đã đi đâu? Hãy trả lời bằng các thuật ngữ trong @exr:oint-calugareanu.
- Một bản đồ gió trên trái đất cho thấy một số điểm lặng gió. Một người bạn của bạn đếm được ba điểm lặng gió và nói rằng mỗi điểm là tâm của một cơn bão với các vòng tròn quanh nó. Điều này có thể xảy ra không? Phải có thêm loại điểm lặng gió nào khác?
- Hai người đếm các điểm bắt chéo của hai đường cong đóng trong cùng một sơ đồ và được các dấu khác nhau tại mọi điểm bắt chéo. Các quy ước của họ có thể khác nhau ở điểm nào? Những phát biểu nào của chương này vẫn đúng với cả hai người?

*Dự án.* Hãy viết một chương trình đọc hình vẽ của một trường trên mặt phẳng, dưới dạng một lưới mũi tên. Từ số vòng quay của các mũi tên trên biên của các ô vuông nhỏ, chương trình tìm các ô vuông có chỉ số khác $0$. Hãy thử nó trên @ex:oint-powers với một sai số nhỏ được cộng vào mỗi mũi tên. Khi nào một lưới thô cho một chỉ số sai, dù tổng trên mọi ô vuông vẫn đúng?
