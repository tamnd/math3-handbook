---
title: GMRES như một bài toán xấp xỉ bằng đa thức
source: content/C3-numerical-linear-algebra/11-gmres/03-gmr-polynomial.md
source_hash: "608e1776"
translator: agent
reviewed_by: ""
---

Mỗi vectơ của $\mathcal{K}_k(A, r_0)$ có dạng $q(A) r_0$ với một đa thức $q$ bậc nhỏ hơn $k$. Vậy mỗi phần dư của $x_0 + \mathcal{K}_k$ có dạng $r_0 - A q(A) r_0 = p(A) r_0$ với $p(z) = 1 - z q(z)$.

::: definition def:gmr-residual-polynomial (Đa thức phần dư)
Cho $\mathcal{P}_k^0$ là tập các đa thức thực $p$ bậc không quá $k$ với $p(0) = 1$. **Đa thức phần dư** của bước $k$ của GMRES là $p_k \in \mathcal{P}_k^0$ với $r_k = p_k(A) r_0$.
:::

::: lean def:gmr-residual-polynomial
:::

Vậy GMRES giải một bài toán xấp xỉ,
$$ \lVert r_k \rVert = \min_{p \in \mathcal{P}_k^0} \lVert p(A) r_0 \rVert . $$ {#eq:gmr-minpoly}
Phương pháp gradient liên hợp giải cùng bài toán đó trong chuẩn $A$ của sai số (@prop:itm-cg-polynomial).

::: proposition prop:gmr-finite (Đơn điệu và hữu hạn)
Các chuẩn phần dư của GMRES không tăng. Nếu $d$ là bậc của đa thức tối tiểu của $r_0$ đối với $A$ thì $r_d = 0$.
:::

::: proof
$\mathcal{P}_{k - 1}^0 \subseteq \mathcal{P}_k^0$, nên cực tiểu trong @eq:gmr-minpoly không tăng theo $k$. Cho $\mu$ là đa thức monic bậc $d$ với $\mu(A) r_0 = 0$. Nếu $\mu(0) = 0$ thì $\mu(z) = z \nu(z)$, và $A \nu(A) r_0 = 0$ cho $\nu(A) r_0 = 0$ với $\deg \nu < d$, mâu thuẫn với cách chọn $d$. Vậy $p = \mu / \mu(0)$ nằm trong $\mathcal{P}_d^0$ và $p(A) r_0 = 0$.
:::

::: lean prop:gmr-finite
:::

## Các cận bằng trị riêng

::: theorem thm:gmr-diagonalizable (Cận bằng trị riêng) {lean="none: cận cần chuẩn 2 của p(A) = X p(Lambda) X^(-1) qua chuẩn của X và của nghịch đảo của nó, và Mathlib chỉ có chuẩn 2 của ma trận như một instance có phạm vi, không có cận này"}
Cho $A = X \Lambda X^{-1}$ với $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, và đặt $\kappa(X) = \lVert X \rVert \lVert X^{-1} \rVert$. Khi đó
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le \kappa(X) \min_{p \in \mathcal{P}_k^0} \max_{i} \lvert p(\lambda_i) \rvert . $$ {#eq:gmr-eigbound}
:::

::: proof
Với mọi $p \in \mathcal{P}_k^0$, $p(A) = X p(\Lambda) X^{-1}$ và $\lVert p(\Lambda) \rVert = \max_i \lvert p(\lambda_i) \rvert$. Vậy $\lVert r_k \rVert \le \lVert p(A) r_0 \rVert \le \kappa(X) \max_i \lvert p(\lambda_i) \rvert \, \lVert r_0 \rVert$. Lấy cực tiểu theo $p$.
:::

Với một ma trận chuẩn tắc, $X$ có thể là ma trận unita, nên $\kappa(X) = 1$, và cận chỉ phụ thuộc vào các trị riêng. Với một ma trận không chuẩn tắc, $\kappa(X)$ có thể rất lớn, như với ma trận $A_2$ của @sec:gmr-opening, và khi đó cận nói lên ít điều.

Với một ma trận chuẩn tắc, $\lVert p(A) r_0 \rVert$ chỉ nhỏ khi $p$ nhỏ tại mỗi trị riêng mà $r_0$ có thành phần đáng kể theo đó, trong khi $p(0) = 1$. @fig:gmr-polynomial cho thấy $\lvert p_k \rvert$ với một ma trận đường chéo $A$ có 40 trị riêng trải trên $[1, 4]$. Trên phổ, $\lvert p_k \rvert$ ở dưới 0.32, 0.048 và $5.1 \cdot 10^{-4}$ với $k = 2, 4, 8$. Các nghiệm của $p_k$ nằm trong $[1, 4]$.

::: figure fig:gmr-polynomial {fig=c3-gmr-polynomial width=0.85}
Các đa thức phần dư GMRES $p_2$, $p_4$ và $p_8$ với $A = \operatorname{diag}(\lambda_1, \dots, \lambda_{40})$, các $\lambda_i$ cách đều trong $[1, 4]$ (các chấm), và $b$ có các phần tử bằng nhau. Các chỗ trũng xuống tới 0 tại các nghiệm.
:::

Một cách chọn $p$ đơn giản cho một tốc độ.

::: proposition prop:gmr-disc (Các trị riêng trong một đĩa) {lean="none: kết quả suy ra từ cận theo giá trị riêng, thm:gmr-diagonalizable, cũng chưa được phát biểu; cận của đa thức (1 - z/c)^k trên đĩa là bài tập Lean của chương"}
Nếu mọi trị riêng của ma trận chéo hóa được $A$ nằm trong đĩa $\lvert z - c \rvert \le \rho$ với $\rho < \lvert c \rvert$ thì $\lVert r_k \rVert / \lVert r_0 \rVert \le \kappa(X) (\rho / \lvert c \rvert)^k$.
:::

Chứng minh lấy $p(z) = (1 - z / c)^k$ trong @eq:gmr-eigbound (@exr:gmr-disc). Đa thức $p$ này có mọi nghiệm tại tâm $c$. Nếu $c$ không thực thì $\operatorname{Re} p \in \mathcal{P}_k^0$ và $\lVert (\operatorname{Re} p)(A) r_0 \rVert \le \lVert p(A) r_0 \rVert$, nên cận vẫn đúng. Một đĩa chứa 0 không cho cận nào, vì mọi $p \in \mathcal{P}_k^0$ có $\lvert p(0) \rvert = 1$. @fig:gmr-discs cho thấy tốc độ này có thể sát: với các ma trận chuẩn tắc có trị riêng trải quanh các đường tròn $\lvert z - 1 \rvert = 0.5$ và $0.9$, các phần dư ở hơi thấp hơn $0.5^k$ và $0.9^k$.

::: figure fig:gmr-discs {fig=c3-gmr-discs width=0.9}
(a) Các trị riêng của hai ma trận chuẩn tắc cấp 200, trên các đường tròn bán kính 0.5 và 0.9 tâm 1. (b) Các phần dư GMRES và các tốc độ $0.5^k$ và $0.9^k$ (nét đứt) của @prop:gmr-disc, trong đó $\kappa(X) = 1$. Chúng đạt $10^{-6}$ ở các bước 20 và 124.
:::

## Miền giá trị số

[[field-of-values|Miền giá trị số]] của $A$ là $W(A) = \{ x^{*} A x : x \in \mathbb{C}^n, \lVert x \rVert = 1 \}$. Nó là một tập lồi (@thm:ept-toeplitz-hausdorff) chứa các trị riêng. Phần thực của nó được điều khiển bởi phần đối xứng $M = (A + A^{\mathsf T}) / 2$: với $x$ thực, $x^{\mathsf T} A x = x^{\mathsf T} M x$.

::: theorem thm:gmr-elman (Cận của Elman) {lean="none: chứng minh chặn một bước của phương pháp phần dư cực tiểu qua phần đối xứng của A trong chuẩn 2, và Mathlib chỉ có chuẩn 2 của ma trận như một instance có phạm vi, không có cận này"}
Nếu $M = (A + A^{\mathsf T}) / 2$ xác định dương với trị riêng nhỏ nhất $\mu$ thì
$$ \lVert r_k \rVert \le \Bigl( 1 - \frac{\mu^2}{\lVert A \rVert^2} \Bigr)^{k / 2} \lVert r_0 \rVert . $$ {#eq:gmr-elman}
:::

::: proof
Chỉ cần chứng minh $\lVert r_k \rVert^2 \le (1 - \mu^2 / \lVert A \rVert^2) \lVert r_{k - 1} \rVert^2$, vì GMRES ở bước $k$ có thể lấy $x_{k - 1} + \alpha r_{k - 1}$. Vectơ đó nằm trong $x_0 + \mathcal{K}_k$, nên
$$ \lVert r_k \rVert^2 \le \lVert r - \alpha A r \rVert^2 = \lVert r \rVert^2 - 2 \alpha \, r^{\mathsf T} A r + \alpha^2 \lVert A r \rVert^2 , \qquad r = r_{k - 1} . $$
Ở đây $r^{\mathsf T} A r = r^{\mathsf T} M r \ge \mu \lVert r \rVert^2$ và $\lVert A r \rVert \le \lVert A \rVert \lVert r \rVert$. Với $\alpha = \mu / \lVert A \rVert^2$, vế phải không quá $(1 - 2 \mu^2 / \lVert A \rVert^2 + \mu^2 / \lVert A \rVert^2) \lVert r \rVert^2$.
:::

Elman đã chứng minh cận này trong luận án của ông [@elman1982]. Chứng minh dùng từng bước một, nên cận cũng đúng với GMRES khởi động lại (@exr:gmr-elman-restart). Số $\mu$ là khoảng cách từ 0 đến cạnh trái của $W(A)$ khi $W(A)$ nằm trong nửa mặt phẳng phải.

@fig:gmr-elman cho thấy một trường hợp điển hình. Ở đây $\mu = 0.313$ và $\lVert A \rVert = 1.715$, nên tốc độ của Elman là $0.983$ mỗi bước. Phần dư đo được là $7.2 \cdot 10^{-4}$ ở bước 10 và $2.6 \cdot 10^{-7}$ ở bước 20, một tốc độ gần $0.5$. Cận bằng đĩa với $\kappa(X) = 204$ có tốc độ đúng. Cận của Elman an toàn nhưng còn xa mới sát.

::: figure fig:gmr-elman {fig=c3-gmr-elman width=0.9}
Ma trận $A = I + 0.5 G$ cấp 100, trong đó $G$ có các phần tử ngẫu nhiên với phương sai $1/100$. (a) Miền giá trị số, 100 trị riêng trong đĩa $\lvert z - 1 \rvert \le 0.52$, và đường thẳng $\operatorname{Re} z = \mu$. (b) Các phần dư GMRES so với cận của Elman và cận $\kappa(X) \, 0.52^k$ của @prop:gmr-disc.
:::

## Giả phổ

Với $\varepsilon > 0$, [[pseudospectrum|$\varepsilon$-giả phổ]] là $\Lambda_\varepsilon(A) = \{ z \in \mathbb{C} : \lVert (z I - A)^{-1} \rVert > 1 / \varepsilon \}$, với $\lVert (z I - A)^{-1} \rVert = \infty$ tại các trị riêng. Nó là tập các trị riêng của mọi $A + E$ với $\lVert E \rVert < \varepsilon$ [@trefethen2005].

::: theorem thm:gmr-pseudospectral (Cận bằng giả phổ) {lean="none: chứng minh viết p(A) như một tích phân Cauchy của giải thức trên các đường cong, và Mathlib không có tích phân như vậy cho ma trận trên các đường cong có độ dài cho trước"}
Cho $\Gamma$ là một hợp hữu hạn các đường cong đóng có tổng độ dài $L$, bao quanh $\Lambda_\varepsilon(A)$, và trên đó $\lVert (z I - A)^{-1} \rVert \le 1 / \varepsilon$. Khi đó
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le \frac{L}{2 \pi \varepsilon} \min_{p \in \mathcal{P}_k^0} \max_{z \in \Gamma} \lvert p(z) \rvert . $$ {#eq:gmr-pseudo}
:::

::: proof
$\Gamma$ bao quanh mọi trị riêng, nên với mỗi đa thức $p$, công thức tích phân Cauchy cho ma trận cho
$$ p(A) = \frac{1}{2 \pi i} \oint_\Gamma p(z) (z I - A)^{-1} \, dz . $$
Chuẩn của một tích phân không quá tích phân của chuẩn, nên $\lVert p(A) \rVert \le \frac{L}{2 \pi} \max_{\Gamma} \lvert p \rvert \cdot \frac{1}{\varepsilon}$. Dùng điều này trong $\lVert r_k \rVert \le \lVert p(A) \rVert \lVert r_0 \rVert$ và lấy cực tiểu theo $p$.
:::

Một $\varepsilon$ nhỏ làm hằng số lớn, và một $\varepsilon$ lớn làm tập lớn. Hai số hạng phải được cân bằng [@trefethenbau1997].

@fig:gmr-pseudospectra cho thấy một ma trận kiểu đối lưu-khuếch tán. Các trị riêng $2 + 1.6 \cos(j \pi / 41)$ của nó là thực và nằm trong $[0.4, 3.6]$. Đa thức Chebyshev của khoảng đó cho tốc độ $0.5$ (@thm:itm-cg-chebyshev), nhưng $\kappa(X) > 10^{11}$. Phần dư ở trên $0.45$ trong 30 bước. Các giả phổ giải thích điều này: $\Lambda_\varepsilon$ với $\varepsilon = 10^{-2}$ là một hình bầu dục trải từ $0.1$ đến $3.9$, gần 0, và nằm trong đĩa $\lvert z - 2 \rvert \le 1.93$. Lấy đường tròn này làm $\Gamma$ và $p(z) = (1 - z / 2)^k$, cận giảm như $0.965^k$, gần với điều GMRES làm.

::: figure fig:gmr-pseudospectra {fig=c3-gmr-pseudospectra width=0.9}
Ma trận $\operatorname{tridiag}(-1.6, 2, -0.4)$ cấp 40. (a) Các trị riêng của nó trong $[0.4, 3.6]$ và biên của $\Lambda_\varepsilon$ với $\varepsilon = 10^{-2}, 10^{-4}, 10^{-6}, 10^{-8}$. (b) Các phần dư GMRES so với $0.5^k$, tốc độ mà các trị riêng gợi ý.
:::

::: check chk:gmr-polynomial
1. Vì sao mọi phần dư của $x_0 + \mathcal{K}_k(A, r_0)$ đều có dạng $p(A) r_0$ với $p(0) = 1$?
2. Vì sao một đĩa trị riêng bao quanh 0 không cho cận nào?
3. Trong @thm:gmr-pseudospectral, điều gì hỏng khi $\varepsilon \to 0$?
:::
