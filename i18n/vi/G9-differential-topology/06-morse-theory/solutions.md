---
title: "Lời giải"
source: content/G9-differential-topology/06-morse-theory/solutions.md
source_hash: "f083deb0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mrse-opening
1. Điểm thấp nhất của mặt cầu và đáy của chỗ lõm là các điểm cực tiểu, và tại mỗi điểm đó một điểm được thêm vào. Nói chung, vành của chỗ lõm có một điểm thấp nhất và một điểm cao nhất. Tại điểm thấp nhất của vành, nước của hồ gặp nước ở bên ngoài, và một đoạn thẳng được thêm vào. Tại điểm cao nhất, một đĩa được thêm vào. Tổng là $1 + 1 - 1 + 1 = 2 = \chi(S^2)$. Nếu vành là một đường tròn nằm ngang thì mọi điểm của nó đều là điểm tới hạn, và danh sách này không áp dụng được.
2. Vẫn các phần đó theo cùng thứ tự: một điểm, hai đoạn thẳng và một đĩa. Điểm cao nhất cũ bây giờ là điểm thấp nhất, và hai điểm của lỗ đổi chỗ cho nhau.
3. $\chi = 1 - k + 1 = 2 - k$.
:::

::: answer chk:mrse-lemma
1. Đạo hàm $(3x^2 - 3, 2y)$ triệt tiêu tại $(\pm 1, 0)$, và ma trận Hesse là $\operatorname{diag}(6x, 2)$. Vậy $(1, 0)$ có chỉ số $0$ và $(-1, 0)$ có chỉ số $1$. Đối với $-f$, các chỉ số là $2$ và $1$.
2. Điểm $p$ có thể không suy biến: $x^2 - y^2$ bằng $0$ trên đường thẳng $x = y$ đi qua điểm yên ngựa. Nếu mỗi điểm của đường cong đều là điểm tới hạn thì $p$ không cô lập, nên nó suy biến theo @cor:mrse-isolated.
3. Chứng minh cần $Q^T H_0 = H_0 Q$, và điều này đúng với một chuỗi lũy thừa theo $B$. Các căn bậc hai khác của $B$ không có tính chất này. Với $H = H_0 = I$, ma trận $B$ là $I$, và $Q = \begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$ thỏa mãn $Q^2 = I$, nhưng $Q^TQ \neq I$.
:::

::: answer chk:mrse-existence
1. Trong tọa độ $x$, hàm là $ax + bx^2$. Với $b \neq 0$, nó có một điểm tới hạn, với đạo hàm cấp hai $2b \neq 0$. Với $b = 0$ và $a \neq 0$, nó không có điểm tới hạn nào. Vậy nó là một hàm Morse với mỗi $(a, b) \neq (0, 0)$.
2. Hàm $l_{\mathbf{a}}$ với $\mathbf{a} \neq \mathbf{0}$ có hai điểm tới hạn $\pm\mathbf{a}/|\mathbf{a}|$, một điểm cực đại và một điểm cực tiểu, và cả hai đều không suy biến. Chỉ $\mathbf{a} = \mathbf{0}$ không cho một hàm Morse. Với chiếc vòng, mọi bội của một vectơ nằm trên trục của nó cũng không cho hàm Morse.
3. Hàm phải có giá trị không đổi $0$ trên $V$ và $1$ trên $V'$, và không có điểm tới hạn nào ở gần $\partial X$. Nói chung $l_{\mathbf{a}}$ không phải là hằng số trên $V$, nên $g + l_{\mathbf{a}}$ không bằng $0$ ở đó. Hơn nữa, $l_{\mathbf{a}}$ chỉ đến từ một phép nhúng của phần trong, và ở gần $\partial X$ nó có thể không bị chặn.
:::

::: answer chk:mrse-regular
1. Tọa độ mang dấu trừ là $y$, nên $\xi = (x, -y)$. Gradient là $(2x, -2y)$. Đạo hàm của gradient tại gốc tọa độ có các giá trị riêng $\pm 2$. Một trường kiểu gradient có các giá trị riêng $\pm 1$ tại đó trong bản đồ Morse của nó, và do đó trong mỗi bản đồ. Vậy gradient này không phải là một trường kiểu gradient theo nghĩa của cuốn này, mặc dù nó có cùng các đường dòng.
2. $M_{-1}$ là nửa mặt phẳng $x \leq -1$. $M_1$ là nửa mặt phẳng $x \leq 1$ bỏ đi một điểm, và nhóm cơ bản của nó là $\mathbb{Z}$. Vậy hai tập này không vi phôi với nhau. Không có điểm tới hạn nào nằm giữa chúng, nhưng $f^{-1}([-1, 1])$ không compact.
3. Lấy gradient đối với mêtric mà trong đó $u$ và $v$ là các tọa độ trực giao, thay đổi ở gần các điểm tới hạn, và lấy một mức cao hơn một ít so với mức tới hạn thấp hơn kế tiếp. Với điểm cực tiểu, đĩa là chính điểm đó. Với điểm ở độ cao $-R + r$, đĩa là một đoạn của đường tròn $v = \pi$ ở cả hai phía của $u = \pi$, và hai đầu của nó đến gần điểm cực tiểu. Với điểm ở độ cao $R - r$, đĩa là một đoạn của đường tròn trong $u = \pi$ ở cả hai phía của $v = 0$, và hai đầu của nó đến gần điểm yên ngựa kia. Với điểm cực đại, đĩa là toàn bộ phần của mặt xuyến nằm trên mức đó.
:::

::: answer chk:mrse-cells
1. $M_a$ tương đương đồng luân với một điểm có dán thêm ba đoạn thẳng tại các đầu mút của chúng, tức là một bó gồm ba đường tròn.
2. Vì $\mu(0) > \varepsilon$, giá trị mới $F(p_i) = c - \mu(0)$ nhỏ hơn $c - \varepsilon$. Vậy $F$ không có giá trị tới hạn nào trong $[c - \varepsilon, c + \varepsilon]$. Vì $\mu' > -1$, đạo hàm $-1 - \mu'$ âm, nên $F$ không có điểm tới hạn mới nào.
3. Với $a < 0$, không gian thứ nhất là $X_a \cup D_-(0) = \{ 0 \}$, vì $X_a$ rỗng. Không gian thứ hai cũng là $\{ 0 \}$, không gian thứ ba là $[-\sqrt\varepsilon, \sqrt\varepsilon]$, và không gian thứ tư là $[-\sqrt b, \sqrt b]$.
:::

::: answer chk:mrse-inequalities
1. Theo @cor:mrse-lacunary, $H_0 \cong \mathbb{Z}$, $H_2 \cong \mathbb{Z}^3$ và $H_4 \cong \mathbb{Z}$, còn mọi nhóm khác bằng $0$. Vậy $\chi(M) = 5$.
2. Không thể có đúng ba điểm, vì $\sum b_k = 4$. Cũng không thể có đúng năm điểm: $c_0 - c_1 + c_2 = 0$, nên số điểm tới hạn là $2c_1$, là một số chẵn.
3. Bất đẳng thức mạnh với $k = 1$ là $c_1 - 2 \geq b_1 - 1$, nên $c_1 \geq b_1 + 1 \geq 1$. Mặt cầu có một chỗ lõm của @chk:mrse-opening có đúng một điểm như thế.
4. Theo bất đẳng thức yếu, $H_k(M; F) = 0$ với mỗi trường $F$.
:::

::: answer chk:mrse-examples
1. Chỉ số của $p_k$ gấp đôi số các hệ số nhỏ hơn. Các hệ số là $5, -1, 2$, nên các chỉ số là $4, 0, 2$.
2. Với $D = I$, các điểm tới hạn là các ma trận đối xứng trong $SO(3)$. Đó là $I$ và các phép quay nửa vòng $2uu^T - I$ với một vectơ đơn vị $u$. Các phép quay nửa vòng tạo thành một bản sao của $\mathbb{R}P^2$. Chúng không cô lập, nên $\operatorname{tr} X$ không phải là một hàm Morse.
3. Tổng là $(-1)^0 + (-1)^4 + (-1)^3 + (-1)^7 = 0$. Theo @thm:oint-poincare-hopf, với một trường kiểu gradient $\xi$ và với trường $-\xi$, tổng các chỉ số đều là $\chi$. Khi số chiều là $7$, mỗi chỉ số đổi dấu, nên $\chi = -\chi = 0$.
:::

::: answer chk:mrse-affine
1. Ở đây $n = 2$, và $H_2(S^2) \cong \mathbb{Z}$ là nhóm tự do, còn $H_k(S^2) = 0$ với $k > 2$. Với $z = x + iy$, phương trình nói rằng $|x|^2 - |y|^2 = 1$ và $x \cdot y = 0$. Vậy $|z|^2 = 1 + 2|y|^2$. Các điểm tới hạn của hàm này là các điểm của mặt cầu thực $y = \mathbf{0}$: khi $y \neq \mathbf{0}$, dọc theo đường cong $t \mapsto \bigl( \sqrt{1 + t^2|y|^2} \; x/|x|, \, ty \bigr)$ trong $V$, hàm $|z|^2$ thay đổi với đạo hàm khác $0$. Các điểm tới hạn không cô lập, nên $p = \mathbf{0}$ là một trong các ngoại lệ tạo thành một tập có độ đo không.
2. Cho $V$ compact với $n \geq 1$. Theo @thm:pdual-closed, đồng điều $H_{2n}(V; \mathbb{Z}/2)$ khác $0$. Nhưng $V$ tương đương đồng luân với một phức có số chiều không vượt quá $n < 2n$.
3. $B(v, v')$ là đạo hàm của $w \mapsto dg_w(v')$ theo hướng $v$. Để có $B(v, iv') = iB(v, v')$, ta cần $dg_w(iv') = i\,dg_w(v')$ với mọi $w$ ở gần $\mathbf{0}$. Với $w = \mathbf{0}$, điều này chỉ nói rằng $0 = 0$.
:::

::: answer chk:mrse-computing
1. Khi đó ánh xạ $T$ không nhất thiết là một ánh xạ co. Hình vuông có thể chứa hai điểm tới hạn, và phép lặp tìm được một trong hai điểm đó hoặc một điểm ở ngoài hình vuông. Hơn nữa, phép thử $|T(m) - m| > \frac32 R$ có thể bỏ một hình vuông có điểm tới hạn.
2. Gọi các đỉnh theo thứ tự vòng quanh là $v_1, \dots, v_n$, và gọi $e_i$ là cạnh từ $v_i$ đến đỉnh kế tiếp. Các cặp $(v_i, e_i)$ với $i < n$ là một gradient rời rạc với các ô tới hạn $v_n$ và $e_n$. Nếu không có đỉnh tới hạn nào thì theo @thm:mrse-discrete $H_0$ sẽ bằng $0$, và điều này sai.
3. Thuật toán chỉ dùng thứ tự của các giá trị. Hãy đánh số các đỉnh, và quy ước rằng trong hai đỉnh có cùng độ cao, đỉnh có số lớn hơn là đỉnh cao hơn.
:::

::: answer chk:mrse-g29-link
1. Đạo hàm $4x^3 + 2ax + b$ có một, hai hoặc ba không điểm thực. Nếu có hai không điểm thì một trong hai là không điểm kép, và điểm tới hạn này suy biến. Nếu mọi điểm tới hạn đều không suy biến thì có một điểm tới hạn, là điểm cực tiểu, hoặc có ba điểm, gồm hai điểm cực tiểu và một điểm cực đại nằm giữa chúng, vì $f \to \infty$ ở cả hai phía.
:::

## Bài tập

::: solution exr:mrse-cosines
1. Các đạo hàm $-\sin x$ và $-\sin y$ cùng triệt tiêu tại bốn điểm. Ma trận Hesse là $\operatorname{diag}(-\cos x, -\cos y)$. Vậy $(0, 0)$ có giá trị $2$ và chỉ số $2$, các điểm $(\pi, 0)$ và $(0, \pi)$ có giá trị $0$ và chỉ số $1$, còn $(\pi, \pi)$ có giá trị $-2$ và chỉ số $0$. Tổng $1 - 2 + 1 = 0$ là $\chi$ của mặt xuyến.
2. Không có giá trị tới hạn nào nằm giữa $-2$ và $-1$, nên $M_{-1}$ vi phôi với một tập mức dưới nhỏ tại điểm cực tiểu, tức là một đĩa. Tương tự, $\{ f \geq 1 \}$ là một đĩa quanh điểm cực đại. Vậy $M_1$ là mặt xuyến bỏ đi một đĩa mở. Tại mức $0$, hai ô $1$ chiều được dán thêm cùng một lúc. Sai khác đồng luân, $M_1$ là một bó gồm hai đường tròn.
:::

::: solution exr:mrse-cusp
1. Gốc tọa độ là một điểm tới hạn, và ma trận Hesse tại đó là $\operatorname{diag}(2, 0)$. Ma trận này không khả nghịch.
2. Gradient là $(2x, 3y^2 - \varepsilon)$ và ma trận Hesse là $\operatorname{diag}(2, 6y)$. Khi $\varepsilon > 0$, có một điểm cực tiểu tại $(0, \sqrt{\varepsilon/3})$ và một điểm chỉ số $1$ tại $(0, -\sqrt{\varepsilon/3})$. Khi $\varepsilon < 0$, không có điểm tới hạn nào.
3. Tổng là $1 - 1 = 0$ trong trường hợp thứ nhất và là $0$ trong trường hợp thứ hai. Vậy hai điểm tới hạn tiến lại gần nhau rồi biến mất, và tổng đan dấu giữ nguyên.
:::

::: solution exr:mrse-genus
1. Theo @prop:cell-surfaces, các số Betti của $M_g$ là $1, 2g, 1$. Vậy có ít nhất $2g + 2$ điểm tới hạn.
2. Trên $\mathbb{Q}$, các số Betti của $N_h$ là $1, h - 1, 0$, và cận là $h$. Trên $\mathbb{Z}/2$, từ $H_1(N_h) \cong \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2$ và @thm:coh-uct-homology ta được các số $1, h, 1$, vì hạng tử $\mathbb{Z}/2$ được tính trong cả hai bậc $1$ và $2$. Vậy có ít nhất $h + 2$ điểm tới hạn. Trường $\mathbb{Z}/2$ cho cận tốt hơn.
:::

::: solution exr:mrse-negative
1. $\operatorname{Hess}_p(-f) = -\operatorname{Hess}_p f$. Các hướng dương trở thành các hướng âm, nên chỉ số là $n - \lambda$.
2. $d(\varphi \circ f) = \varphi'(f) \, df$, nên các điểm tới hạn là như nhau. Tại một điểm tới hạn, số hạng có $\varphi''$ chứa $df_p = 0$. Vậy dạng Hesse là $\varphi'(f(p)) \operatorname{Hess}_p f$, một bội dương. Hàm $\varphi \circ f$ là một hàm Morse với cùng các chỉ số.
3. $d(f^2) = 2f \, df$, và vì $f$ khác $0$ tại mọi điểm nên các điểm tới hạn là như nhau. Dạng Hesse tại $p$ là $2f(p) \operatorname{Hess}_p f$. Vậy $f^2$ là một hàm Morse, với chỉ số $\lambda$ khi $f(p) > 0$ và $n - \lambda$ khi $f(p) < 0$. Tại một không điểm $q$ của $f$ cũng có $d(f^2)_q = 0$, nên mọi không điểm là điểm tới hạn của $f^2$, với dạng Hesse $2 \, df_q(v) \, df_q(w)$. Dạng này có hạng không vượt quá $1$. Với $n \geq 2$, nó suy biến. Với $n = 1$, nó không suy biến khi và chỉ khi $df_q \neq 0$. Với $n = 0$, mọi điểm đều là điểm tới hạn không suy biến của mỗi hàm.
:::

::: solution exr:mrse-one-variable
1. Phép tích phân từng phần như trong @lem:mrse-hadamard cho $f(x) = x^2 g(x)$. Hàm $g$ trơn, và $g(0) = \frac12 f''(0) > 0$. Vậy $\sqrt g$ trơn ở gần $0$, và $y = x\sqrt{g(x)}$ có đạo hàm $\sqrt{g(0)} \neq 0$ tại $0$.
2. Cho $z$ là một tọa độ ở gần $0$ với $z^2 = f = y^2$. Khi đó $z(0) = 0$ và $z = \pm y$ tại mỗi điểm. Ở mỗi phía của $0$, cả $y$ và $z$ đều khác $0$, nên dấu không đổi ở phía đó. Nếu dấu ở hai phía khác nhau thì $z$ là $|y|$ hoặc $-|y|$, và hàm này không có đạo hàm tại $0$. Vậy $z = y$ hoặc $z = -y$.
3. Từ $1 - \cos x = 2\sin^2(x/2)$ ta được $y = \sqrt2 \sin(x/2)$. Quanh $0$, đạo hàm $\cos(x/2)/\sqrt2$ của nó dương đúng trên $(-\pi, \pi)$, và tại $\pm\pi$ có các điểm tới hạn kế tiếp của $f$. Tương tự, từ $\cosh x - 1 = 2\sinh^2(x/2)$ ta được $y = \sqrt2 \sinh(x/2)$, là một tọa độ trên cả $\mathbb{R}$.
:::

::: solution exr:mrse-odd
1. Theo @exr:mrse-negative, $c_k(-f) = c_{n-k}(f)$. Áp dụng @eq:mrse-euler cho cả hai hàm, ta được
$$ \chi(M) = \sum_k (-1)^k c_{n-k}(f) = (-1)^n \sum_k (-1)^k c_k(f) = (-1)^n \chi(M) . $$
Khi $n$ lẻ, từ đó suy ra $\chi(M) = 0$.
2. Số $\sum c_k$ có cùng tính chẵn lẻ với $\sum (-1)^k c_k = 0$.
3. Số này có cùng tính chẵn lẻ với $\chi(M)$. Với một mặt liên thông, nó là số lẻ khi và chỉ khi $M$ là một $N_h$ với $h$ lẻ, vì $\chi(M_g) = 2 - 2g$ và $\chi(N_h) = 2 - h$. Với một mặt có nhiều thành phần hơn, nó là số lẻ khi và chỉ khi số các thành phần như thế là số lẻ.
:::

::: solution exr:mrse-product
1. $dh = (df, dg)$ triệt tiêu tại $(x, y)$ khi và chỉ khi $x$ và $y$ là các điểm tới hạn. Trong các tọa độ tích, ma trận Hesse có hai ma trận Hesse của $f$ và $g$ là các khối và có $0$ ở những chỗ khác. Vậy nó khả nghịch, và các chỉ số được cộng lại. Từ đó ta được công thức. Để tính $\chi$, khai triển tích:
$$ \sum_k (-1)^k c_k(h) = \Bigl( \sum_i (-1)^i c_i(f) \Bigr) \Bigl( \sum_j (-1)^j c_j(g) \Bigr) . $$
2. Theo @thm:mrse-cw, $M$ và $N$ tương đương đồng luân với các phức CW hữu hạn. Vậy @thm:cup-kunneth cho $\dim H^k(M \times N; F) = \sum_{i+j=k} \dim H^i(M; F) \dim H^j(N; F)$. Trên một trường, đồng điều và đối đồng điều có cùng số chiều (@thm:coh-uct). Vậy các số Betti thỏa mãn cùng công thức với các $c_k$, và $h$ hoàn hảo.
3. Hàm $\cos x$ trên $S^1$ có các số $1, 1$, nên nó hoàn hảo. Theo phần 2, hàm $\cos x_1 + \dots + \cos x_n$ hoàn hảo trên $T^n$ với $c_k = b_k = \binom{n}{k}$. Vậy mỗi hàm Morse có ít nhất $\sum_k b_k = 2^n$ điểm tới hạn, và hàm này có đúng ngần ấy điểm.
:::

::: solution exr:mrse-spheres
1. Hàm $x_0$ trên $S^p$ có các điểm tới hạn $\pm\mathbf{e}_0$. Ở gần các điểm này, $x_0 = \pm\sqrt{1 - |x'|^2}$ theo các tọa độ còn lại $x'$. Vậy $\mathbf{e}_0$ là một điểm cực đại không suy biến có chỉ số $p$, và $-\mathbf{e}_0$ là một điểm cực tiểu có chỉ số $0$. Theo @exr:mrse-product, $f$ có bốn điểm tới hạn.

| $(x_0, y_0)$ | $(-1, -1)$ | $(1, -1)$ | $(-1, 1)$ | $(1, 1)$ |
| --- | --- | --- | --- | --- |
| Giá trị | $-3$ | $-1$ | $1$ | $3$ |
| Chỉ số | $0$ | $p$ | $q$ | $p + q$ |

2. Các hiệu của các chỉ số là $p$, $q$, $|p - q|$ và $p + q$. Vậy ta cần $p \geq 2$, $q \geq 2$ và $|p - q| \neq 1$.
3. Hợp của phép bao hàm $x \mapsto (x, y_0)$ của $S^p$ và phép chiếu lên $S^p$ là ánh xạ đồng nhất. Vậy $H_p(S^p \times S^q) \to H_p(S^p) \cong \mathbb{Z}$ là toàn ánh, và tương tự $H_q(S^p \times S^q) \to H_q(S^q)$ là toàn ánh. Khi $p = q$, hai phép chiếu cùng nhau cho một toàn ánh lên $\mathbb{Z}^2$, vì hợp của phép bao hàm của một nhân tử và phép chiếu lên nhân tử kia là ánh xạ hằng. Vậy trên $\mathbb{Q}$ ta có $b_p \geq 1$ và $b_q \geq 1$, và $b_p \geq 2$ khi $p = q$. Hơn nữa $b_0 = 1$, vì không gian tích liên thông. Các cận này là các số $c_0$, $c_p$ và $c_q$, nên theo các bất đẳng thức yếu chúng là các đẳng thức. Các số $c_k$ và $b_k$ có cùng tổng đan dấu, nên cũng có $b_{p+q} = c_{p+q} = 1$.

Vậy $f$ hoàn hảo trên $\mathbb{Q}$, và mọi ánh xạ biên tế bào có hạng $0$. Chúng là các ma trận nguyên, nên chúng bằng $0$. Do đó $H_k(S^p \times S^q; \mathbb{Z})$ là nhóm tự do hạng $c_k$: một hạng tử $\mathbb{Z}$ cho mỗi bậc $0$, $p$, $q$ và $p + q$, và là $\mathbb{Z}^2$ trong bậc $p$ nếu $p = q$.
:::

::: solution exr:mrse-three
1. Trên mỗi thành phần, $f$ có một điểm cực tiểu và một điểm cực đại. Đó là hai điểm khác nhau, vì một hàm hằng trên một mặt chỉ có các điểm tới hạn suy biến. Vậy mỗi thành phần có ít nhất hai điểm tới hạn, và chỉ có một thành phần.
2. Có một điểm chỉ số $0$ và một điểm chỉ số $2$. Theo @eq:mrse-strong với $k = 1$, ta có $c_1 \geq c_0 - 1 + b_1 \geq c_0 - 1$, và với $-f$ điều này trở thành $c_1 \geq c_2 - 1$. Nếu chỉ số thứ ba là $0$ hoặc $2$ thì $c_1 = 0$ và $c_0 = 2$ hoặc $c_2 = 2$, một mâu thuẫn. Vậy chỉ số thứ ba là $1$.
3. Bây giờ $\chi(M) = 1 - 1 + 1 = 1$. Theo @thm:cw-rado và @lem:cw-one-polygon, $M$ đồng phôi với mặt của một từ, và @thm:cw-classification liệt kê các mặt này. Các mặt $S^2$ và $M_g$ có đặc trưng Euler chẵn, còn $N_h$ có đặc trưng Euler $2 - h$. Vậy $M$ đồng phôi với $N_1 = \mathbb{R}P^2$. Hàm $x_1^2 + 2x_2^2$ của @ex:mrse-rpn với $n = 2$ có ba điểm tới hạn.
:::

::: solution exr:mrse-focal
1. Đạo hàm của $L_p$ theo hướng $w \in T_xM$ là $2\langle x - p, w \rangle$. Nó triệt tiêu với mọi $w$ khi và chỉ khi $p - x \perp T_xM$.
2. Cho $x(u)$ là một phép tham số hóa của $M$ ở gần điểm này, với các đạo hàm riêng $x_i$ và $x_{ij}$, và đặt $v = p - x$. Dạng Hesse của $L_p$ được cho bởi
$$ \tfrac12 \operatorname{Hess}(x_i, x_j) = \langle x_i, x_j \rangle - \langle x_{ij}, v \rangle . $$
Lấy một đường cong $(x(t), v(t))$ trong $\nu_M$ đi qua $(x, v)$ với $\dot x = w = \sum_i a_i x_i$. Lấy đạo hàm của $\langle x_j(x(t)), v(t) \rangle = 0$, ta được $\langle x_j, \dot v \rangle = -\sum_i a_i \langle x_{ij}, v \rangle$. Do đó
$$ \langle x_j, \dot x + \dot v \rangle = \tfrac12 \operatorname{Hess}(w, x_j) , \qquad dE(\dot x, \dot v) = \dot x + \dot v . $$
Giả sử $dE$ triệt tiêu tại $(\dot x, \dot v) \neq 0$. Nếu $w = \mathbf{0}$ thì $\dot x + \dot v = \dot v \neq \mathbf{0}$, một mâu thuẫn. Vậy $w \neq \mathbf{0}$ và $\operatorname{Hess}(w, \cdot) = 0$, nên điểm tới hạn suy biến.

Ngược lại, cho $w \neq \mathbf{0}$ và $\operatorname{Hess}(w, \cdot) = 0$. Khi đó, với mỗi đường cong có $\dot x = w$, vectơ $m = \dot x + \dot v$ trực giao với $T_xM$. Vectơ $(\mathbf{0}, m)$ tiếp xúc với thớ của $\nu_M$ tại $(x, v)$, và do đó $(w, \dot v - m)$ là một vectơ tiếp xúc của $\nu_M$. Vectơ này khác $0$, và $dE$ biến nó thành $\mathbf{0}$. Số chiều của $\nu_M$ và của $\mathbb{R}^N$ bằng nhau, nên $(x, v)$ là một điểm tới hạn của $E$.

Vậy $L_p$ là một hàm Morse khi và chỉ khi $p$ là một giá trị chính quy của $E$. Theo @thm:msrd-morse-sard, hầu hết mọi $p$ là giá trị chính quy.

3. Với $p = x(s) + \rho n(s)$, công thức của phần 2 với $|x'| = 1$ và $\langle x'', p - x \rangle = \rho\kappa$ cho $\operatorname{Hess}(x', x') = 2(1 - \rho\kappa)$. Điểm này suy biến khi và chỉ khi $\rho = 1/\kappa$, tức là khi $p$ là tâm cong. Chỉ số là $1$ khi $\rho\kappa > 1$, tức là khi $p$ nằm xa hơn tâm cong. Với mọi $\rho \neq 1/\kappa$ khác, chỉ số là $0$.
4. Trong tọa độ $x$, ta có $L_p = x^2 + (x^2 - t)^2$, với đạo hàm cấp một $2x(1 + 2x^2 - 2t)$ và đạo hàm cấp hai $2 + 12x^2 - 4t$. Khi $t < \frac12$, điểm tới hạn duy nhất là $x = 0$, với chỉ số $0$. Khi $t > \frac12$, điểm $x = 0$ có chỉ số $1$, và có thêm hai điểm $x = \pm\sqrt{t - \frac12}$, với đạo hàm cấp hai $8t - 4 > 0$ và chỉ số $0$. Khi $t = \frac12$, điểm $x = 0$ suy biến, và $(0, \frac12)$ là tâm cong tại đỉnh.
:::

::: solution exr:mrse-strong
Đặt $s_k = \sum_{i \leq k} (-1)^{k-i}(c_i - b_i)$ và $s_{-1} = 0$. Khi đó $s_k + s_{k-1} = c_k - b_k$ với mọi $k \geq 0$, và các bất đẳng thức mạnh nói rằng $s_k \geq 0$.

1. Tổng của $s_k \geq 0$ và $s_{k-1} \geq 0$ là $c_k - b_k \geq 0$. Với $k = n + 1$, ta có $s_{n+1} = -s_n$, vì $c_{n+1} = b_{n+1} = 0$. Cả hai số đều ít nhất là $0$, nên $s_n = 0$. Đây là công thức cho các tổng đan dấu.
2. Nếu các bất đẳng thức mạnh đúng thì theo phần 1, $s_k = 0$ với mọi $k \geq n$. Đặt $r_k = s_k$. Hệ số của $t^k$ trong $(1 + t)\sum r_kt^k$ là $r_k + r_{k-1} = c_k - b_k$, và đây là @eq:mrse-polynomial. Ngược lại, giả sử @eq:mrse-polynomial đúng với $r_k \geq 0$. Khi đó $r_k + r_{k-1} = c_k - b_k$ với $r_{-1} = 0$. Bằng quy nạp ta được $r_k = s_k$, nên $s_k \geq 0$.
3. Từ $0 = c_{k-1} \geq b_{k-1} \geq 0$ ta được $r_{k-1} + r_{k-2} = 0$, nên $r_{k-1} = 0$. Tương tự, $r_{k+1} + r_k = 0$ cho $r_k = 0$. Vậy $c_k - b_k = r_k + r_{k-1} = 0$.
4. Với $k = 1$, bất đẳng thức mạnh là $c_1 - c_0 \geq b_1 - b_0$, và ở đây $b_0 = 1$ và $b_1 \geq 0$.
:::

::: solution exr:mrse-grassmannian
1. Phép chiếu lên $e^{tY}S$ là $e^{tY}P_Se^{-tY}$, vì $e^{tY}$ là ma trận unita. Với $P = P_S$, đạo hàm của $f$ là
$$ \operatorname{tr}\bigl( D(YP - PY) \bigr) = \operatorname{tr}\bigl( Y(PD - DP) \bigr) . $$
Ma trận $Z = PD - DP$ là phản Hermite. Tại một điểm tới hạn, đạo hàm này triệt tiêu với $Y = Z$. Nhưng $\operatorname{tr}(Z^2) = -\operatorname{tr}(ZZ^*)$ là số đối của tổng các bình phương của giá trị tuyệt đối của các phần tử của $Z$. Vậy $Z = 0$, và $P$ giao hoán với $D$. Các phần tử trên đường chéo của $D$ khác nhau, nên $P$ là ma trận đường chéo, với các phần tử $0$ và $1$. Vậy $S$ là không gian sinh bởi hai trong các vectơ $\mathbf{e}_i$, và có $\binom42 = 6$ không gian như thế.
2. Sắp thứ tự cơ sở với $I$ đứng trước. Các cột của $B = \begin{pmatrix} 1 \\ A \end{pmatrix}$ là một cơ sở của $S$, và $P_S = B(B^*B)^{-1}B^*$. Gọi $D_I$ và $D_J$ là các khối của $D$. Khi đó
$$ f(S) = \operatorname{tr}\bigl( (1 + A^*A)^{-1}(D_I + A^*D_JA) \bigr) = \operatorname{tr} D_I + \operatorname{tr}(A^*D_JA) - \operatorname{tr}(A^*A D_I) + O(|A|^4) . $$
Hai vết bậc hai là $\sum j|a_{ji}|^2$ và $\sum i|a_{ji}|^2$. Từ đó ta được khẳng định. Nói riêng, cả sáu điểm đều là điểm tới hạn không suy biến.
3. Mỗi cặp $(i, j)$ với $j < i$ cho hai hướng âm, là phần thực và phần ảo của $a_{ji}$. Vậy chỉ số của không gian ứng với $I$ gấp đôi số các cặp $i \in I$, $j \in J$ với $j < i$.

| $I$ | $1, 2$ | $1, 3$ | $1, 4$ | $2, 3$ | $2, 4$ | $3, 4$ |
| --- | --- | --- | --- | --- | --- | --- |
| Giá trị | $3$ | $4$ | $5$ | $5$ | $6$ | $7$ |
| Chỉ số | $0$ | $2$ | $4$ | $4$ | $6$ | $8$ |

Mọi chỉ số đều chẵn. Theo @cor:mrse-lacunary, $H_k(X; \mathbb{Z})$ là $\mathbb{Z}$ với $k = 0, 2, 6, 8$, là $\mathbb{Z}^2$ với $k = 4$, và bằng $0$ trong mọi bậc khác. Vậy $\chi(X) = 6$.

4. Với $Y$ phản đối xứng và $A$ thực, cũng phép tính đó đúng, và mỗi cặp cho một hướng âm. Vậy các chỉ số là $0, 1, 2, 2, 3, 4$, và $\chi(X') = 1 - 1 + 2 - 1 + 1 = 2$. Các số Betti trên mỗi trường lần lượt không vượt quá $1, 1, 2, 1, 1$. Nguyên lý lỗ hổng không áp dụng được, và để tìm đồng điều ta sẽ phải nghiên cứu các ánh xạ biên.
:::

::: solution exr:mrse-orthogonal
1. Ta có $\operatorname{tr}(U\Sigma VX) = \operatorname{tr}(\Sigma \cdot VXU)$, và $X \mapsto VXU$ là một vi phôi của $O(3)$. Vi phôi này biến điểm tới hạn thành điểm tới hạn và giữ nguyên các dạng Hesse. Nó có thể đổi chỗ hai thành phần.
2. Cho $D = \Sigma$. Như trong @ex:mrse-so3, $X$ là điểm tới hạn khi và chỉ khi $S = \Sigma X$ đối xứng, và tại một điểm tới hạn dạng đường chéo $X = \operatorname{diag}(e_1, e_2, e_3)$, dạng Hesse được cho bởi @eq:mrse-so3 với $d_i = \sigma_i$.

Nếu $\sigma_i = \sigma_j$ với một cặp $i \neq j$ nào đó, lấy một ma trận đường chéo $X$ với $e_i = 1$ và $e_j = -1$. Đây là một điểm tới hạn, và hệ số của $a_{ij}^2$ bằng $0$. Vậy $f$ không phải là một hàm Morse.

Giả sử các $\sigma_i$ đôi một khác nhau. Nếu $S = \Sigma X$ đối xứng thì $S^2 = SS^T = \Sigma^2$, nên $S$ giao hoán với $\Sigma^2$ và là ma trận đường chéo. Hàng $i$ của $\Sigma X$ là $\sigma_i$ nhân với hàng $i$ của $X$. Vậy khi $\sigma_i > 0$, hàng $i$ của $X$ là $\pm\mathbf{e}_i$. Có nhiều nhất một $\sigma_i$ bằng $0$. Hàng ứng với nó là một vectơ đơn vị trực giao với hai hàng kia, nên cũng là $\pm\mathbf{e}_i$. Do đó $X$ là ma trận đường chéo. Với $i < j$, số $\sigma_ie_i + \sigma_je_j$ có dấu của $e_j$, vì $\sigma_j > \sigma_i \geq 0$. Vậy mọi hệ số của dạng Hesse đều khác $0$, và $f$ là một hàm Morse.

3. Các điểm tới hạn là tám ma trận $\operatorname{diag}(e_1, e_2, e_3)$. Chỉ số là số các cặp $i < j$ với $e_j = 1$, nên $e_2 = 1$ đóng góp $1$ và $e_3 = 1$ đóng góp $2$. Dấu $e_1$ không ảnh hưởng đến chỉ số. Với mỗi cách chọn $e_2$ và $e_3$, dấu này được định thức xác định. Vậy trên mỗi thành phần có một điểm tới hạn với mỗi chỉ số $0, 1, 2, 3$.
4. Với các giá trị kỳ dị khác nhau $\sigma_1 < \dots < \sigma_n$, trong trường hợp $D = \Sigma$ các điểm tới hạn là các ma trận $\operatorname{diag}(e_1, \dots, e_n)$, và chỉ số là tổng của mọi $j - 1$ với $e_j = 1$. Chứng minh vẫn như trên. Trên mỗi thành phần, dấu $e_1$ được các dấu khác xác định. Vậy các số $c_k$ là các hệ số của
$$ (1 + t)(1 + t^2) \cdots (1 + t^{n-1}) . $$
Với $n = 4$, đây là $1 + t + t^2 + 2t^3 + t^4 + t^5 + t^6$. Vậy $SO(4)$ có hai điểm tới hạn chỉ số $3$ và một điểm với mỗi chỉ số khác từ $0$ đến $6$.
:::

::: solution exr:mrse-fundamental-group
1. Theo @thm:mrse-cw, $M$ tương đương đồng luân với một phức CW hữu hạn $K$ có $c_k$ ô số chiều $k$. Phức $K$ liên thông, và khung $1$ chiều của nó cũng liên thông, vì biên của một ô có số chiều ít nhất là $2$ có ảnh liên thông. Cho $T$ là một cây cực đại trong khung $1$ chiều. Cây này chứa cả $c_0$ đỉnh, nên nó có $c_0 - 1$ cạnh. Theo @prop:cw-presentation, $\pi_1(K)$ có một phần tử sinh cho mỗi cạnh trong $c_1 - c_0 + 1$ cạnh còn lại và một hệ thức cho mỗi ô trong $c_2$ ô $2$ chiều.
2. Các cực tiểu địa phương là các điểm tới hạn chỉ số $0$, nên $c_0 = 1$ và $c_1 = 0$. Vậy không có phần tử sinh nào.
3. Ở đây $c_0 = c_3 = 1$. Theo @prop:pdual-odd-euler, $0 = \chi(M) = c_0 - c_1 + c_2 - c_3$, nên $c_1 = c_2$. Phép trình bày của phần 1 có $c_1$ phần tử sinh và $c_2$ hệ thức.
:::

::: solution exr:mrse-hypersurface
1. $V$ có số chiều phức $n = 2$. Theo @thm:mrse-affine-varieties, đồng điều của nó bằng $0$ trong mọi bậc $k > 2$, và $H_2$ là nhóm tự do.
2. Đặt $G = w\,g(z_1, z_2) - 1$. Trên $V = \{ G = 0 \}$ ta có $\partial G/\partial w = g \neq 0$, nên $V$ là một siêu mặt afin không kỳ dị. Ánh xạ $(z_1, z_2) \mapsto (z_1, z_2, 1/g(z_1, z_2))$ từ $U$ đến $V$ là trơn, và phép chiếu là nghịch đảo trơn của nó. Vậy $H_k(U; \mathbb{Z}) = 0$ với $k \geq 3$, và $H_2(U; \mathbb{Z})$ là nhóm tự do có hạng hữu hạn.
3. Với $g = z_1z_2$, ta được $U = (\mathbb{C} \setminus \{ 0 \})^2$, tương đương đồng luân với mặt xuyến $S^1 \times S^1$. Vậy $H_2(U) \cong \mathbb{Z}$. Không gian $\mathbb{C}^2 \setminus \{ \mathbf{0} \}$ tương đương đồng luân với $S^3$ và có $H_3 \cong \mathbb{Z}$. Vậy nó không phải là $U$ của một đa thức khác hằng số. Với $g$ hằng, tập $U$ rỗng hoặc bằng $\mathbb{C}^2$.
4. Đó là bước @eq:mrse-minus. Một không gian tiếp xúc thực không có phép nhân với $i$, và dạng toàn phương $B(v, v)$ có thể có cùng một dấu với mọi $v$. Trên mặt cầu, với mỗi $p \neq \mathbf{0}$, hàm $L_p$ có một điểm cực đại có chỉ số $2$.
:::

::: solution exr:mrse-lefschetz
1. Tập $\{ x \in V : L_p(x) < a \}$ mở trong $V$, và $V$ mở trong $W$. Vậy phần bù $W_a$ của nó đóng. Tập $\{ x \in V : L_p(x) \leq a \}$ compact, vì $L_p$ là hàm riêng. Vậy phần bù của nó trong $W$ mở. Phần bù này chứa $A$ và nằm trong $W_a$. Cho $O$ là một lân cận mở của $A$. Khi đó $W \setminus O$ là một tập con compact của $V$, nên $L_p < a$ trên tập này khi $a$ đủ lớn, và khi đó $W_a \subseteq O$.
2. Theo @prop:mrse-half-index, một điểm tới hạn của $L_p$ có chỉ số $\lambda \leq n$. Đối với $-L_p$, chỉ số của nó là $2n - \lambda \geq n$. Theo @prop:mrse-finite, có hữu hạn điểm tới hạn. Đặt $V^s = \{ x \in V : L_p(x) \geq s \}$, là một tập mức dưới của $-L_p$. Các tập nằm giữa hai mức đều compact. Vậy @thm:mrse-regular-interval và @thm:mrse-cell áp dụng được cho $-L_p$, và khi $s < s'$ với nhiều nhất một giá trị tới hạn ở giữa, $V^s$ tương đương đồng luân với $V^{s'}$ có dán thêm các ô có số chiều ít nhất là $n$. Phép tương đương trong @thm:mrse-cell là một phép bao hàm, nên $H_k(V^s, V^{s'}) = 0$ với $k < n$. Đi xuống từ $s' = a$ qua hữu hạn bước đến một mức $s < 0$, nơi mà $V^s = V$. Các dãy khớp của các bộ ba cho $H_k(V, V^a) = 0$ với $k < n$.

Theo phần 1, tập đóng $A$ nằm trong phần trong của $W_a$. Vậy @thm:exc-excision với $Z = A$ cho
$$ H_k(W, W_a) \cong H_k(W \setminus A, W_a \setminus A) = H_k(V, V^a) = 0 \qquad \text{với } k < n . $$

3. Cho $a$ lớn hơn mọi giá trị tới hạn. Phần trong của $W_a$ là một lân cận của $A$, nên @thm:tubn-tubular cho một ống của $A$ trong lân cận này. Vì $A$ compact, ta có thể lấy $T$ là một ống đóng có bán kính nhỏ. Ống này co rút dọc theo các thớ về $A$, nên $A \to T$ là một tương đương đồng luân. Theo phần 1, có một $a' > a$ với $W_{a'} \subseteq T$.

Theo phần 1 của @thm:mrse-regular-interval cho $-L_p$, có một phép biến dạng của $V^a$ lên $V^{a'}$ không di chuyển các điểm của $V^{a'}$. Mở rộng nó bằng ánh xạ đồng nhất trên $A$. Tập $W_a$ là hợp của hai tập đóng $W_{a'}$ và $\{ x \in V : a \leq L_p(x) \leq a' \}$, và phép biến dạng liên tục trên cả hai tập. Vậy $W_{a'} \to W_a$ là một tương đương đồng luân.

Trong dãy $H_k(A) \to H_k(W_{a'}) \to H_k(T) \to H_k(W_a)$, gọi các ánh xạ lần lượt là $\alpha$, $\beta$ và $\gamma$. Ta biết rằng $\beta\alpha$ và $\gamma\beta$ là các đẳng cấu. Vậy $\beta$ là toàn ánh và đơn ánh, do đó là một đẳng cấu. Khi đó $\alpha$ và $\gamma$ cũng là các đẳng cấu, và $\gamma\beta\alpha$ cũng vậy.

4. Theo phần 3, $H_k(W_a, A) = 0$ với mọi $k$. Khi đó dãy khớp của bộ ba $(W, W_a, A)$ cho $H_k(W, A) \cong H_k(W, W_a)$, và nhóm này bằng $0$ với $k < n$. Phát biểu về $H_k(A) \to H_k(W)$ là dãy khớp của cặp (@prop:exc-pair-sequence).

Với $W = \mathbb{C}P^n$, tập $A$ là một siêu phẳng $\mathbb{C}P^{n-1}$ trong nó. Phép bao hàm cảm sinh các đẳng cấu với $k \leq 2n - 2$, và kết quả này mạnh hơn khẳng định của định lý. Với mặt đã cho, lấy siêu phẳng $z_0 = z_3$. Đường conic $A$ là $z_0^2 = z_1z_2$, và nó vi phôi với $\mathbb{C}P^1$. Định lý nói rằng $H_0(A) \to H_0(W)$ là một đẳng cấu và $H_1(A) = 0 \to H_1(W)$ là toàn ánh. Theo @exr:mrse-spheres, $H_1(W) = 0$, đúng như phải có, và $H_2(W) \cong \mathbb{Z}^2$. Vậy $H_2(A) \cong \mathbb{Z} \to H_2(W)$ không phải là toàn ánh, và cận cho $k$ không thể lớn hơn.
:::

::: solution exr:mrse-random
Các con số dưới đây đến từ phép thử `TestRandomPolynomials` trong `examples/G9/morse`, với một hạt giống cố định.

1. Phép tìm kiếm kết thúc với cả $200$ hàm. Trong mỗi trường hợp $c_0 - c_1 + c_2 = 0$, $c_0 \geq 1$ và $c_1 \geq c_0 + 1$. Bất đẳng thức cuối là bất đẳng thức mạnh với $k = 1$, vì $b_1 - b_0 = 1$.
2. Số các điểm tới hạn như sau.

| Số điểm tới hạn | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số hàm | 2 | 1 | 2 | 17 | 31 | 50 | 31 | 32 | 13 | 11 | 3 | 4 | 3 |

Từ $c_1 = c_0 + c_2$ ta thấy số điểm tới hạn là $2c_1$, nên nó chẵn. Số nhỏ nhất có thể là $4$, và số này không xuất hiện ở đây.

3. Hai trăm hàm này có $971$ điểm cực tiểu, $1953$ điểm yên ngựa và $982$ điểm cực đại, tức là khoảng $4.9$, $9.8$ và $4.9$ điểm cho mỗi hàm. Số điểm yên ngựa bằng đúng tổng của hai số kia. Nếu ta thay $a_{jk}$ bằng $-a_{jk}$ thì phân phối không thay đổi, và $f$ trở thành $-f$. Vậy kỳ vọng của số điểm cực tiểu và kỳ vọng của số điểm cực đại bằng nhau, và sự chênh lệch trong thí nghiệm là do ngẫu nhiên.
:::

::: solution exr:mrse-lean
Định lý thứ nhất chia một hàm trơn $k$ có $k(0) = 0$ cho $x$, và thương là tích phân $\int_0^1 k'(xt) \, dt$. Ta dùng nó hai lần và được $f(x) = x^2q(x)$. Đạo hàm cấp hai tại $0$ là $2q(0)$, nên $q(0) > 0$, và $y = x\sqrt{q(x)}$ là hàm mà ta cần tìm.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open scoped ContDiff Topology

/-- A smooth function that vanishes at `0` is `x` times a smooth function. -/
theorem exists_eq_mul (k : ℝ → ℝ) (hk : ContDiff ℝ ∞ k) (h0 : k 0 = 0) :
    ∃ g : ℝ → ℝ, ContDiff ℝ ∞ g ∧ ∀ x, k x = x * g x := by
  have hd : ContDiff ℝ ∞ (deriv k) := (contDiff_infty_iff_deriv.1 hk).2
  refine ⟨fun x ↦ ∫ t in (0 : ℝ)..1, deriv k (x * t), ?_, fun x ↦ ?_⟩
  · exact ContDiff.parametric_intervalIntegral (f := fun p : ℝ × ℝ ↦ deriv k (p.1 * p.2))
      (hd.comp (contDiff_fst.mul contDiff_snd))
  · have h (t : ℝ) : HasDerivAt (fun t ↦ k (x * t)) (x * deriv k (x * t)) t := by
      have h1 : HasDerivAt (fun t : ℝ ↦ x * t) x t := by
        simpa using (hasDerivAt_id t).const_mul x
      have h2 := (hk.differentiable (by simp) (x * t)).hasDerivAt
      rw [mul_comm]
      exact h2.comp t h1
    have hc : Continuous fun t ↦ x * deriv k (x * t) := by
      have := hd.continuous
      fun_prop
    have h3 := intervalIntegral.integral_eq_sub_of_hasDerivAt (a := 0) (b := 1)
      (fun t _ ↦ h t) (hc.intervalIntegrable _ _)
    rw [intervalIntegral.integral_const_mul] at h3
    simpa [h0] using h3.symm

/-- The product rule for `x * g x`. -/
theorem hasDerivAt_mul_self {g : ℝ → ℝ} {g' x : ℝ} (h : HasDerivAt g g' x) :
    HasDerivAt (fun t ↦ t * g t) (g x + x * g') x := by
  simpa using (hasDerivAt_id' x).fun_mul h

example (f : ℝ → ℝ) (hf : ContDiff ℝ ∞ f) (h0 : f 0 = 0) (h1 : deriv f 0 = 0)
    (h2 : 0 < deriv (deriv f) 0) :
    ∃ y : ℝ → ℝ, ContDiffAt ℝ ∞ y 0 ∧ y 0 = 0 ∧ 0 < deriv y 0 ∧
      ∀ᶠ x in 𝓝 0, f x = y x ^ 2 := by
  obtain ⟨g, hg, hfg⟩ := exists_eq_mul f hf h0
  have dg (x : ℝ) : HasDerivAt g (deriv g x) x := (hg.differentiable (by simp) x).hasDerivAt
  have df : deriv f = fun x ↦ g x + x * deriv g x := by
    funext x
    rw [show f = fun x ↦ x * g x from funext hfg]
    exact (hasDerivAt_mul_self (dg x)).deriv
  have g0 : g 0 = 0 := by simpa [df] using h1
  obtain ⟨q, hq, hgq⟩ := exists_eq_mul g hg g0
  have dq (x : ℝ) : HasDerivAt q (deriv q x) x := (hq.differentiable (by simp) x).hasDerivAt
  have hg' : ContDiff ℝ ∞ (deriv g) := (contDiff_infty_iff_deriv.1 hg).2
  have g1 : deriv g 0 = q 0 := by
    rw [show g = fun x ↦ x * q x from funext hgq]
    simpa using (hasDerivAt_mul_self (dq 0)).deriv
  have q0 : 0 < q 0 := by
    have h3 := (dg 0).fun_add
      (hasDerivAt_mul_self (hg'.differentiable (by simp) 0).hasDerivAt)
    have h4 : deriv (deriv f) 0 = q 0 + q 0 := by
      rw [df]
      simpa [g1] using h3.deriv
    linarith
  have hs : ContDiffAt ℝ ∞ (fun x ↦ √(q x)) 0 := hq.contDiffAt.sqrt q0.ne'
  refine ⟨fun x ↦ x * √(q x), contDiffAt_id.mul hs, by simp, ?_, ?_⟩
  · rw [(hasDerivAt_mul_self (hs.differentiableAt (by simp)).hasDerivAt).deriv]
    simpa using q0
  · filter_upwards [hq.continuous.continuousAt.eventually (lt_mem_nhds q0)] with x hx
    rw [mul_pow, Real.sq_sqrt hx.le, hfg, hgq]
    ring
```
:::
