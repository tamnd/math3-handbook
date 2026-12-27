---
title: Các lớp đồng luân
source: content/G5-algebraic-topology/01-homotopy/02-htpy-classes.md
source_hash: "09b1e513"
translator: agent
reviewed_by: ""
---

Đồng luân chia các ánh xạ từ $X$ vào $Y$ thành các lớp. Mục này chứng tỏ rằng các lớp được định nghĩa tốt, rằng phép hợp thành tôn trọng chúng, và rằng một ánh xạ vào một tập lồi chỉ có một lớp.

## Một quan hệ tương đương

::: theorem thm:htpy-equivalence-relation (Đồng luân là một quan hệ tương đương)
Cho $X$ và $Y$ là các không gian. Trên tập các ánh xạ từ $X$ vào $Y$, quan hệ $f \simeq g$ là một quan hệ tương đương.
:::

::: proof
Phản xạ: $H(x, t) = f(x)$ là một đồng luân từ $f$ đến $f$. Đối xứng: nếu $H$ là một đồng luân từ $f$ đến $g$, thì $\bar{H}(x, t) = H(x, 1 - t)$ là một đồng luân từ $g$ đến $f$. Bắc cầu: cho $F$ đi từ $f$ đến $g$ và $G$ đi từ $g$ đến $h$. Đặt
$$ H(x, t) = \begin{cases} F(x, 2t) & 0 \le t \le \tfrac12 , \\ G(x, 2t - 1) & \tfrac12 \le t \le 1 . \end{cases} $$
Các tập $X \times [0, \tfrac12]$ và $X \times [\tfrac12, 1]$ là đóng và phủ $X \times I$, và tại $t = \tfrac12$ cả hai công thức đều cho $g(x)$. Vậy $H$ liên tục theo bổ đề dán (@thm:tmap-pasting), và nó đi từ $f$ đến $h$.
:::

::: lean thm:htpy-equivalence-relation
:::

Chứng minh chiếu cuộn phim của $F$ với tốc độ gấp đôi rồi đến cuộn phim của $G$. Nó không cần điều kiện nào trên $X$, khác với chứng minh bằng các đường đi trong $C(X, Y)$ của G1.

::: proposition prop:htpy-composition (Phép hợp thành tôn trọng đồng luân)
Cho $f_0 \simeq f_1 \colon X \to Y$ và $g_0 \simeq g_1 \colon Y \to Z$. Khi đó $g_0 f_0 \simeq g_1 f_1$.
:::

::: proof
Cho $F$ đi từ $f_0$ đến $f_1$ và $G$ đi từ $g_0$ đến $g_1$. Khi đó $K(x, t) = G(F(x, t), t)$ là hợp của ánh xạ $(x, t) \mapsto (F(x, t), t)$ từ $X \times I$ vào $Y \times I$ với $G$, nên nó liên tục. Nó đi từ $g_0 f_0$ đến $g_1 f_1$.
:::

::: lean prop:htpy-composition
:::

Thường thì một đồng luân phải giữ cố định một số điểm, chẳng hạn các điểm đầu mút của một đường đi ở Chương 2.

::: definition def:htpy-rel (Đồng luân tương đối với một không gian con)
Cho $A \subseteq X$ và cho $f, g \colon X \to Y$ trùng nhau trên $A$. Một **đồng luân tương đối với một không gian con** $A$ từ $f$ đến $g$ là một đồng luân $H$ với $H(a, t) = f(a)$ với mọi $a \in A$ và $t \in I$. Khi đó ta viết $f \simeq g \ \mathrm{rel}\ A$.
:::

::: lean def:htpy-rel
:::

Ba đồng luân trong chứng minh của @thm:htpy-equivalence-relation giữ $A$ cố định nếu $F$ và $G$ giữ nó cố định. Vậy đồng luân tương đối với $A$ cũng là một quan hệ tương đương.

## Tập các lớp

Lớp của $f$ theo $\simeq$ là **lớp đồng luân** $[f]$ của nó, và $[X, Y]$ là tập các lớp đồng luân của các ánh xạ từ $X$ vào $Y$. Theo @prop:htpy-composition, quy tắc $[g] \circ [f] = [g \circ f]$ được định nghĩa tốt, từ $[Y, Z] \times [X, Y]$ vào $[X, Z]$. Có hai trường hợp dễ tính.

- Một ánh xạ từ một điểm $\{ * \}$ vào $Y$ là một điểm của $Y$, và một đồng luân giữa hai ánh xạ như vậy là một đường đi (@def:mcon-path, @def:tcon-path-connected). Vậy $[\{ * \}, Y]$ là tập các thành phần liên thông đường của $Y$ (@def:tcon-path-component).
- Hai ánh xạ bất kỳ vào $\mathbb{R}^n$ đồng luân với nhau, qua đường thẳng. Vậy $[X, \mathbb{R}^n]$ có đúng một phần tử.

Trường hợp thứ hai đúng cho mọi tập lồi, và đồng luân giữ cố định các điểm tại đó hai ánh xạ trùng nhau.

::: proposition prop:htpy-convex (Các ánh xạ vào một tập lồi)
Cho $C \subseteq \mathbb{R}^n$ là lồi, và cho $f, g \colon X \to C$ là các ánh xạ. Cho $A$ là tập các điểm $x$ với $f(x) = g(x)$. Khi đó $f \simeq g \ \mathrm{rel}\ A$, qua đồng luân đường thẳng
$$ H(x, t) = (1 - t) f(x) + t g(x) . $$
:::

::: proof
$H$ liên tục như một ánh xạ vào $\mathbb{R}^n$, vì phép cộng và phép nhân với vô hướng liên tục. Với mỗi $x$ và $t$, $H(x, t)$ nằm trên đoạn thẳng từ $f(x)$ đến $g(x)$, đoạn này nằm trong $C$ vì $C$ lồi. Vậy $H$ là một ánh xạ vào $C$. Ta có $H_0 = f$ và $H_1 = g$, và với $x \in A$ ta có $H(x, t) = (1 - t) f(x) + t f(x) = f(x)$ với mọi $t$.
:::

::: lean prop:htpy-convex
:::

Chẳng hạn, hai ánh xạ của @exr:fsp-homotopy-plane đồng luân với nhau qua đường thẳng. @fig:htpy-straight-line cho thấy hai ánh xạ từ đường tròn vào đĩa $D^2$, một tập lồi, và đồng luân đường thẳng giữa chúng.

::: figure fig:htpy-straight-line {fig=g5-htpy-straight-line width=0.8}
Hai ánh xạ từ đường tròn vào đĩa $D^2$: $f(s) = (-0.45 + 0.3 \cos s, 0.3 \sin s)$, một đường tròn nhỏ, và $g(s) = (0.4 + 0.35 \cos s, 0.35 \sin 2s)$, một đường cong tự cắt. Các đoạn thẳng màu xám nối $f(s)$ với $g(s)$ với mười hai giá trị của $s$, và các đường cong nét đứt là $H_{1/3}$ và $H_{2/3}$. Mỗi điểm $f(s)$ di chuyển dọc theo đoạn thẳng của nó đến $g(s)$.
:::

Chứng minh cần ít hơn tính lồi. Một tập $C$ là hình sao đối với một điểm $c$ khi đoạn thẳng từ $c$ đến mỗi điểm của $C$ nằm trong $C$. Khi đó mỗi ánh xạ $f \colon X \to C$ đồng luân với ánh xạ hằng $c$, qua $H(x, t) = (1 - t) f(x) + t c$. Chữ X, vẽ như hai đoạn thẳng cắt nhau, là hình sao đối với tâm của nó.

## Các ánh xạ đồng luân không

::: definition def:htpy-nullhomotopic (Ánh xạ đồng luân không)
Một ánh xạ $f \colon X \to Y$ là một **ánh xạ đồng luân không** khi nó đồng luân với một ánh xạ hằng.
:::

::: lean def:htpy-nullhomotopic
:::

Mọi ánh xạ vào một tập lồi hoặc hình sao đều đồng luân không. Mỗi ánh xạ $f \colon X \to S^n$ không toàn ánh cũng đồng luân không. Nếu $f$ bỏ qua điểm $p$, thì $f$ ánh xạ vào $S^n \setminus \{ p \}$. Tập này đồng phôi với $\mathbb{R}^n$ qua phép chiếu nổi trong chứng minh của @prop:tcpt-sphere, sau một phép quay, và trong $\mathbb{R}^n$ đường thẳng cho đồng luân. Với các ánh xạ đi ra từ một mặt cầu, có một phép thử bằng mở rộng.

::: proposition prop:htpy-nullhomotopic-extends (Các ánh xạ đồng luân không từ mặt cầu) {lean="none: chứng minh cần đĩa xem như nón trên mặt cầu, mà Mathlib không có"}
Một ánh xạ $f \colon S^n \to Y$ đồng luân không khi và chỉ khi nó mở rộng được thành một ánh xạ $F \colon D^{n+1} \to Y$.
:::

::: proof
Nếu $F$ mở rộng $f$, thì $H(x, t) = F((1 - t) x)$ là một đồng luân từ $f$ đến ánh xạ hằng $F(0)$.

Ngược lại, cho $H$ là một đồng luân từ $f$ đến ánh xạ hằng $y_0$. Cho $p \colon S^n \times I \to D^{n+1}$ là $p(x, t) = (1 - t) x$. Nó liên tục và toàn ánh. Miền xác định của nó compact và $D^{n+1}$ là Hausdorff, nên $p$ đóng (@thm:tcpt-homeomorphism), và do đó nó là một ánh xạ thương (@prop:spq-closed-surjection). Các tập $p^{-1}(z)$ là các điểm đơn với $z \neq 0$, và $p^{-1}(0) = S^n \times \{ 1 \}$, trên đó $H$ nhận giá trị $y_0$. Vậy theo @thm:spq-quotient-universal có một ánh xạ $F \colon D^{n+1} \to Y$ với $F((1 - t) x) = H(x, t)$. Với $t = 0$ điều này cho $F(x) = f(x)$ trên $S^n$.
:::

Vậy câu hỏi ánh xạ đồng nhất của $S^1$ có đồng luân không hay không chính là câu hỏi có một phép co rút từ đĩa lên đường tròn biên của nó hay không, theo nghĩa của @sec:htpy-retraction. Chương 2 chứng tỏ rằng không có phép co rút nào như vậy.

::: check chk:htpy-classes
1. Cho $f, g \colon S^1 \to S^1$ là $f(z) = z$ và $g(z) = -z$, theo ký hiệu phức. Vì sao đồng luân đường thẳng trong $\mathbb{R}^2$ không cho một đồng luân của các ánh xạ vào $S^1$?
2. $[\{ * \}, S^0]$ có bao nhiêu phần tử? Còn $[\{ * \}, S^1 \vee S^1]$ thì sao?
3. Trong chứng minh của @prop:htpy-nullhomotopic-extends, khi $F(x) = |x|^2$ trên $D^2$, $F(0)$ là ánh xạ hằng nào?
:::
