---
title: "Bậc của một ánh xạ giữa các mặt cầu"
source: content/G5-algebraic-topology/08-cellular-homology/02-cell-degree.md
source_hash: "e07d60f9"
translator: agent
reviewed_by: ""
---

Theo @thm:exc-spheres, $H_n(S^n) \cong \mathbb{Z}$ với $n \ge 1$. Một đồng cấu $\mathbb{Z} \to \mathbb{Z}$ là phép nhân với một số nguyên, và số nguyên này không phụ thuộc vào việc chọn phần tử sinh, vì $-1$ nhân với một phần tử sinh là phần tử sinh duy nhất còn lại. Vậy mỗi ánh xạ $S^n \to S^n$ đi kèm một số nguyên.

::: definition def:cell-degree (Bậc) {lean="none: định nghĩa dùng đồng điều của các mặt cầu, mà Mathlib không có"}
1. Cho $n \ge 1$, và cho $f \colon S^n \to S^n$ là một ánh xạ. Ta gọi **bậc của một ánh xạ giữa các mặt cầu** $f$ là số nguyên $\deg f$ với $f_*(\alpha) = (\deg f) \, \alpha$ với mọi $\alpha \in H_n(S^n)$.
2. Cho $X$ và $Y$ là các không gian với $H_n(X) \cong H_n(Y) \cong \mathbb{Z}$, và chọn các phần tử sinh $[X]$ của $H_n(X)$ và $[Y]$ của $H_n(Y)$. Bậc của một ánh xạ $f \colon X \to Y$ là số nguyên $\deg f$ với $f_*[X] = (\deg f) [Y]$.
:::

Ở phần 2, bậc đổi dấu khi một trong hai phần tử sinh đổi dấu, và không đổi khi cả hai cùng đổi dấu. Phần 2 áp dụng cho các ánh xạ giữa hai mặt cầu cùng số chiều mà không phải là cùng một tập theo đúng nghĩa đen, chẳng hạn biên $\partial D^{n+1}$ và một thương $D^n / \partial D^n$, một khi đã cố định một phần tử sinh trên mỗi mặt cầu. Nó cũng áp dụng cho các mặt đóng định hướng được. Theo @thm:exc-spheres và dãy Mayer-Vietoris của @sec:exc-mayer-vietoris, $H_2(S^2) \cong \mathbb{Z}$ và $H_2(M_g) \cong \mathbb{Z}$ với mặt $M_g$ của từ $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. Việc chọn phần tử sinh đóng vai trò của một hướng trên mặt, và $\deg f$ đếm số lần $f$ phủ mặt đích, có tính dấu.

Với $n = 1$, bậc chính là bậc của một vòng ở Chương 2. Cho $f(1) = 1$, và cho $\omega(t) = e^{2 \pi i t}$ là vòng sinh ra $\pi_1(S^1, 1)$ (@thm:fgrp-circle). Khi đó $f_*[\omega] = [f \circ \omega] = d [\omega]$ trong $\pi_1$, với $d$ là bậc của vòng $f \circ \omega$ theo nghĩa của @def:fgrp-loop-degree. Ánh xạ Hurewicz $h$ của @thm:shom-hurewicz giao hoán với $f_*$. Nó là một đẳng cấu, vì $\pi_1(S^1)$ là abel. Vậy $f_*$ cũng là phép nhân với $d$ trên $H_1(S^1)$, và $\deg f = d$. Nếu $f(1) \neq 1$, hãy hợp $f$ với một phép quay, vốn đồng luân với ánh xạ đồng nhất.

## Các tính chất

*Phép treo* của một ánh xạ $f \colon S^n \to S^n$ là ánh xạ $S f$ của $S(S^n) \cong S^{n+1}$ gửi điểm $(x, t)$ tới $(f(x), t)$. Trên mặt cầu, nó giữ nguyên tọa độ cuối và áp dụng $f$ cho mỗi lát cắt nằm ngang, sau khi co giãn lát cắt thành một mặt cầu đơn vị.

::: theorem thm:cell-degree-properties (Các tính chất của bậc) {lean="none: phát biểu dùng bậc của một ánh xạ giữa các mặt cầu, mà thư viện này chưa định nghĩa"}
Cho $n \ge 1$, và cho $f, g \colon S^n \to S^n$ là các ánh xạ.

1. $\deg \mathrm{id} = 1$ và $\deg (g \circ f) = \deg g \cdot \deg f$.
2. Nếu $f$ và $g$ đồng luân thì $\deg f = \deg g$.
3. Nếu $f$ không là toàn ánh thì $\deg f = 0$.
4. Nếu $f$ là một tương đương đồng luân thì $\deg f = \pm 1$.
5. Phép treo $S f \colon S^{n+1} \to S^{n+1}$ có $\deg S f = \deg f$.
6. Mỗi phép đối xứng của $S^n$ qua một siêu phẳng đi qua $0$ có bậc $-1$.
:::

::: proof
Phần 1 đúng vì $\mathrm{id}_* = \mathrm{id}$ và $(g \circ f)_* = g_* f_*$. Phần 2 là tính bất biến đồng luân (@thm:shom-homotopy-invariance). Với phần 3, gọi $p$ là một điểm mà $f$ bỏ sót. Khi đó $f$ phân tích qua $S^n \setminus \{ p \}$, vốn đồng phôi với $\mathbb{R}^n$ qua phép chiếu nổi và do đó co rút được. Nhóm $H_n$ của nó bằng $0$ vì $n \ge 1$, nên $f_* = 0$. Với phần 4, một nghịch đảo đồng luân $g$ cho $\deg g \cdot \deg f = \deg \mathrm{id} = 1$ theo các phần 1 và 2, và các số nguyên duy nhất có tính chất này là $\pm 1$.

Với phần 5, đẳng cấu $\tilde{H}_{n+1}(S X) \cong \tilde{H}_n(X)$ của @prop:exc-suspension là tự nhiên. Chứng minh của nó dùng ánh xạ biên của cặp $(C X, X)$ và ánh xạ thương $C X \to S X$, và một ánh xạ $f \colon X \to X$ cảm sinh các ánh xạ của nón và của phép treo giao hoán với cả hai. Vậy qua đẳng cấu này, $(S f)_*$ trên $H_{n+1}(S^{n+1})$ tương ứng với $f_*$ trên $H_n(S^n)$, và cả hai đều là phép nhân với cùng một số nguyên.

Với phần 6, trước hết cho $n = 1$ và cho $r(x_0, x_1) = (-x_0, x_1)$. Theo ký hiệu phức, $r(z) = -\bar{z}$, và vòng $r \circ \omega$ là $t \mapsto -e^{-2 \pi i t} = e^{i \pi (1 - 2 t)}$. Nó nâng lên thành $t \mapsto \frac{1}{2} - t$, nên nó có bậc $-1$. Với $n \ge 2$, phép đối xứng $r(x_0, \ldots, x_n) = (-x_0, x_1, \ldots, x_n)$ là phép treo của cùng phép đối xứng đó trên $S^{n-1}$, và phần 5 cho bậc $-1$ bằng quy nạp. Gọi $r_u$ là phép đối xứng qua siêu phẳng trực giao với một vectơ đơn vị $u$, và gọi $R_\theta$ là phép quay một góc $\theta$ trong một mặt phẳng chứa $\nu = (1, 0, \ldots, 0)$ và $u$, với $R_\theta \nu = u$. Khi đó $r_u = R_\theta \, r \, R_\theta^{-1}$. Các phép quay $R_{s \theta}$ với $0 \le s \le 1$ tạo thành một đồng luân từ ánh xạ đồng nhất tới $R_\theta$, nên $\deg r_u = \deg r = -1$ theo các phần 1 và 2.
:::

Một phép đối xứng đảo chiều quay của các đường tròn nhỏ. @fig:cell-reflection cho thấy một đường tròn nhỏ trên $S^2$ quay ngược chiều kim đồng hồ khi nhìn từ bên ngoài, và ảnh của nó qua phép đối xứng qua một mặt phẳng, quay theo chiều kim đồng hồ. Bậc $-1$ là dạng đồng điều của sự đảo chiều này.

::: figure fig:cell-reflection {fig=g5-cell-reflection width=0.75}
Phép đối xứng $r$ của $S^2$ qua mặt phẳng thẳng đứng đi qua tâm. Một đường tròn nhỏ $c$ ở bên phải mặt phẳng, định hướng ngược chiều kim đồng hồ khi nhìn từ bên ngoài, đi tới đường tròn $r(c)$ ở bên trái, định hướng theo chiều kim đồng hồ. Ánh xạ $r$ có bậc $-1$.
:::

Ánh xạ xuyên tâm đối $a(x) = -x$ là hợp của $n + 1$ phép đối xứng qua các siêu phẳng tọa độ. Điều này cho ta bậc của nó, và khi đó bậc kiểm soát mọi ánh xạ không có điểm bất động.

::: proposition prop:cell-antipodal (Ánh xạ xuyên tâm đối) {lean="none: phát biểu dùng bậc của một ánh xạ giữa các mặt cầu, mà thư viện này chưa định nghĩa"}
Cho $n \ge 1$, và cho $a \colon S^n \to S^n$ là ánh xạ xuyên tâm đối.

1. $\deg a = (-1)^{n+1}$.
2. Nếu $f \colon S^n \to S^n$ không có điểm bất động thì $f$ đồng luân với $a$, và $\deg f = (-1)^{n+1}$.
3. Nếu $f(x) \neq -x$ với mọi $x$ thì $f$ đồng luân với ánh xạ đồng nhất, và $\deg f = 1$.
:::

::: proof
Phần 1 suy ra từ phần 6 và phần 1 của @thm:cell-degree-properties. Với phần 2, đoạn thẳng từ $f(x)$ tới $-x$ không đi qua $0$. Thật vậy, nếu $(1 - t) f(x) - t x = 0$ thì lấy độ dài cho $1 - t = t$, nên $t = \frac{1}{2}$ và $f(x) = x$. Vậy
$$ h_t(x) = \frac{(1 - t) f(x) - t x}{| (1 - t) f(x) - t x |} $$
là một đồng luân từ $f$ tới $a$. Phần 3 là cùng lập luận với đoạn thẳng từ $f(x)$ tới $x$.
:::

Với $n$ chẵn, $a$ có bậc $-1$, nên $a$ không đồng luân với ánh xạ đồng nhất. Với $n$ lẻ thì có: trong tọa độ phức trên $S^{2k-1} \subseteq \mathbb{C}^k$, các ánh xạ $x \mapsto e^{i \pi t} x$ với $0 \le t \le 1$ tạo thành một đồng luân từ ánh xạ đồng nhất tới $a$. Cũng các tọa độ đó cho một trường tiếp xúc trên mỗi mặt cầu có số chiều lẻ.

::: proposition prop:cell-hairy-ball (Trường tiếp xúc trên các mặt cầu) {lean="none: chứng minh cần bậc của ánh xạ xuyên tâm đối, mà thư viện này chưa phát biểu"}
Cho $n \ge 1$. Mặt cầu $S^n$ có một trường vectơ tiếp xúc liên tục không có không điểm, tức là một ánh xạ $v \colon S^n \to \mathbb{R}^{n+1}$ với $v(x) \perp x$ và $v(x) \neq 0$ với mọi $x$, đúng khi $n$ lẻ.
:::

::: proof
Với $n = 2k - 1$, đặt $v(x_0, x_1, \ldots, x_{2k-2}, x_{2k-1}) = (-x_1, x_0, \ldots, -x_{2k-1}, x_{2k-2})$. Khi đó $v(x) \cdot x = 0$ và $|v(x)| = |x| = 1$. Ngược lại, cho $v$ là một trường như vậy, và chia nó cho độ dài của nó, để $|v(x)| = 1$. Khi đó
$$ h_t(x) = \cos(\pi t) \, x + \sin(\pi t) \, v(x) $$
có độ dài $1$, vì $x \perp v(x)$. Nó là một đồng luân từ ánh xạ đồng nhất tới $a$. Vậy $1 = \deg a = (-1)^{n+1}$ theo @prop:cell-antipodal, và $n$ lẻ.
:::

Với $n = 2$, đây là định lý quả cầu lông: một quả cầu phủ đầy lông không thể chải mượt mà không có một xoáy lông. G3 chứng minh định lý này cho các trường trơn trên các mặt có $\chi \neq 0$. Ở đây trường chỉ cần liên tục, và số chiều là một số chẵn bất kỳ. Một không điểm là đủ. Trường của @fig:cell-hairy-ball đến từ trường hằng $(1, 0)$ trên mặt phẳng qua phép chiếu nổi từ cực bắc $N$, và $N$ là không điểm duy nhất của nó.

::: figure fig:cell-hairy-ball {fig=g5-cell-hairy-ball width=0.8}
Một trường tiếp xúc trên $S^2$ với một không điểm, tại cực bắc $N$. (a) Trường gần $N$ trong bản đồ $w = 1 / \bar{z}$ của phép chiếu nổi, ở đó nó là $-w^2$. (b) Dọc theo một đường tròn nhỏ quanh $N$, hướng của trường quay hai vòng, nên vòng các hướng có bậc $2$.
:::

Gần $N$, trường hằng của mặt phẳng trở thành một trường quay hai vòng quanh một đường tròn nhỏ. Vòng các hướng của nó có bậc $2 = 1 + (-1)^2$, và @exr:cell-hopf1927 chứng tỏ rằng một trường trên $S^n$ với một không điểm luôn quay $1 + (-1)^n$ vòng quanh không điểm đó.

## Các bậc địa phương

Một ánh xạ phủ một điểm nhiều lần có bậc cộng dồn phần đóng góp của các nghịch ảnh. Cho $f \colon S^n \to S^n$ với $n \ge 1$, và cho $y$ là một điểm có nghịch ảnh là một tập hữu hạn $\{ x_1, \ldots, x_m \}$. Chọn một tập mở $V$ chứa $y$, và các tập mở rời nhau $U_i$ với $x_i \in U_i$ và $f(U_i) \subseteq V$. Khi đó $f$ ánh xạ cặp $(U_i, U_i \setminus x_i)$ vào $(V, V \setminus y)$.

Với mỗi điểm $x$ của một tập mở $U$ của $S^n$, các ánh xạ
$$ H_n(S^n) \xrightarrow{j} H_n(S^n, S^n \setminus x) \xleftarrow{k} H_n(U, U \setminus x) $$ {#eq:cell-local-groups}
là các đẳng cấu. Ánh xạ $j$ là đẳng cấu theo dãy của cặp (@prop:exc-pair-sequence), vì $S^n \setminus x \cong \mathbb{R}^n$ co rút được. Ánh xạ $k$ là đẳng cấu theo định lý cắt bỏ (@thm:exc-excision), với tập đóng $S^n \setminus U$ bị cắt bỏ khỏi tập mở $S^n \setminus x$. Vậy phần tử sinh đã chọn của $H_n(S^n)$ cho một phần tử sinh của mỗi nhóm địa phương $H_n(U, U \setminus x)$.

::: definition def:cell-local-degree (Bậc địa phương) {lean="none: định nghĩa dùng đồng điều tương đối, mà Mathlib không có"}
Trong tình huống này, **bậc địa phương** $\deg f |_{x_i}$ của $f$ tại $x_i$ là số nguyên $d$ với $f_*(\alpha_i) = d \, \beta$, trong đó $\alpha_i$ và $\beta$ là các phần tử sinh của $H_n(U_i, U_i \setminus x_i)$ và $H_n(V, V \setminus y)$ cho bởi @eq:cell-local-groups.
:::

Các tập $U_i$ và $V$ nhỏ hơn cho cùng một số nguyên, vì các phép nhúng của các cặp nhỏ hơn giao hoán với các ánh xạ của @eq:cell-local-groups. Vậy bậc địa phương chỉ phụ thuộc vào dáng điệu của $f$ gần $x_i$. Nếu $f$ trùng ở gần $x_i$ với một phép đồng phôi $h$ của $S^n$ thì $\deg f |_{x_i}$ là bậc địa phương của $h$ tại $x_i$. Theo bổ đề tiếp theo, bậc đó là $\deg h = \pm 1$, vì $h$ phủ mỗi điểm đúng một lần.

::: lemma lem:cell-local-sum (Bậc là tổng các bậc địa phương) {lean="none: phát biểu dùng bậc địa phương, mà thư viện này chưa định nghĩa"}
Trong tình huống này, $\deg f = \sum_{i=1}^{m} \deg f |_{x_i}$.
:::

::: proof
Đặt $U = U_1 \cup \cdots \cup U_m$ và $F = \{ x_1, \ldots, x_m \}$. Xét biểu đồ
$$ \begin{array}{ccc} H_n(S^n) & \xrightarrow{f_*} & H_n(S^n) \\ \downarrow & & \downarrow \\ H_n(S^n, S^n \setminus F) & \xrightarrow{f_*} & H_n(S^n, S^n \setminus y) \\ \uparrow & & \uparrow \\ \bigoplus_i H_n(U_i, U_i \setminus x_i) & \xrightarrow{\oplus f_*} & H_n(V, V \setminus y) \end{array} $$
trong đó các ánh xạ dọc đến từ các phép nhúng cặp. Biểu đồ giao hoán. Ánh xạ dưới bên trái là một đẳng cấu nhờ cắt bỏ $S^n \setminus U$, vì các xích của hợp rời $U$ tách thành tổng theo các $U_i$. Các ánh xạ dọc bên phải là các đẳng cấu của @eq:cell-local-groups.

Gọi $\gamma$ là phần tử sinh đã chọn của $H_n(S^n)$. Phép nhúng $(S^n, S^n \setminus F)$ vào $(S^n, S^n \setminus x_i)$ triệt tiêu các hạng tử có chỉ số $\ne i$ và ánh xạ hạng tử thứ $i$ bởi $k$. Vậy ảnh của $\gamma$ trong nhóm dưới bên trái là $\alpha_1 + \cdots + \alpha_m$, theo định nghĩa của các $\alpha_i$. Ảnh của nó trong $H_n(V, V \setminus y)$ là $\sum_i (\deg f |_{x_i}) \, \beta$ theo hàng dưới và $(\deg f) \, \beta$ theo hàng trên.
:::

Ánh xạ $f(z) = z^k$ của đường tròn, với $k \ge 1$, cho thấy điều này vận hành ra sao. Điểm $1$ có $k$ nghịch ảnh $e^{2 \pi i j / k}$ (@fig:cell-local-degree). Gần mỗi nghịch ảnh, $f$ ánh xạ một cung nhỏ lên một cung quanh $1$ và giữ chiều ngược chiều kim đồng hồ. Ở đó nó trùng với một phép đồng phôi của đường tròn giữ nguyên chiều. Một phép đồng phôi như vậy có một phép nâng tăng thêm $2 \pi$, nên bậc của nó là $1$. Vậy mỗi bậc địa phương bằng $1$, và $\deg f = k$, như ở Chương 2.

::: figure fig:cell-local-degree {fig=g5-cell-local-degree width=0.8}
Ánh xạ $f(z) = z^3$ của đường tròn. Ba nghịch ảnh của điểm $1$ là các căn bậc ba của đơn vị. Một cung nhỏ quanh mỗi nghịch ảnh đi đúng một lần lên một cung nhỏ quanh $1$, theo chiều ngược chiều kim đồng hồ, nên mỗi bậc địa phương bằng $1$, và $\deg f = 1 + 1 + 1 = 3$.
:::

Ánh xạ $z \mapsto \bar{z}^k$ có bậc $-k$, và ánh xạ hằng có bậc $0$. Theo phần 5 của @thm:cell-degree-properties, phép treo của các ánh xạ này có cùng bậc trong mọi số chiều. Vậy với mỗi $n \ge 1$ và mỗi số nguyên $k$, có một ánh xạ $S^n \to S^n$ bậc $k$. Một định lý của Hopf, không được chứng minh trong tập này, nói rằng bậc phân loại các ánh xạ này: hai ánh xạ $S^n \to S^n$ đồng luân với nhau đúng khi bậc của chúng bằng nhau.

## Ánh xạ giữa các mặt

Phần 2 của @def:cell-degree cho bậc của một ánh xạ giữa hai mặt đóng có $H_2 \cong \mathbb{Z}$, một khi đã chọn các phần tử sinh. Một ánh xạ $f \colon S^2 \to T^2$ có bậc $0$. Thật vậy, mặt phẳng $\mathbb{R}^2$ phủ $T^2$, và $S^2$ đơn liên, nên $f$ nâng lên thành một ánh xạ $S^2 \to \mathbb{R}^2$ (@cor:covr-simply-connected-lift). Do đó $f$ phân tích qua một không gian co rút được, và $f_* = 0$ trên $H_2$. Theo chiều ngược lại, co khung $1$ chiều của $T^2$ về một điểm cho một ánh xạ $T^2 \to T^2 / T^1 \cong S^2$ bậc $\pm 1$. @sec:cell-computations chứng minh điều này, với phần tử sinh của $H_2$ cho bởi ô $2$ chiều.

::: check chk:cell-degree
1. Hãy tìm bậc của ánh xạ xuyên tâm đối trên $S^1$, $S^2$ và $S^3$. Ánh xạ nào trong ba ánh xạ này đồng luân với ánh xạ đồng nhất?
2. Cho $f(x_0, x_1, x_2) = (x_0, x_1, |x_2|)$ trên $S^2$. Hãy tìm các nghịch ảnh của cực bắc $(0, 0, 1)$ và các bậc địa phương của chúng, và kiểm tra @lem:cell-local-sum.
3. Hãy chứng tỏ rằng một ánh xạ $S^2 \to S^2$ bậc $0$ có một điểm bất động và một điểm $x$ với $f(x) = -x$.
:::
