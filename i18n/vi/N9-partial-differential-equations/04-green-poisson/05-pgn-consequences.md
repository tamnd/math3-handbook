---
title: "Công thức cho ta những gì"
source: content/N9-partial-differential-equations/04-green-poisson/05-pgn-consequences.md
source_hash: "91ed9c32"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức Harnack với các hằng số tốt nhất

@thm:plp-harnack so sánh các giá trị của một hàm điều hòa dương. Công thức Poisson cho các hằng số tốt nhất trên một hình cầu.

::: proposition prop:pgn-harnack (Bất đẳng thức Harnack trong một hình cầu) {lean="none: needs the Poisson formula for a ball in R^n, which Mathlib does not have"}
Cho $u \ge 0$ điều hòa trên $B(a, R)$ trong $\mathbb{R}^n$, và cho $|x - a| = \rho < R$. Khi đó
$$ \frac{R^{n-2} (R - \rho)}{(R + \rho)^{n-1}} \, u(a) \le u(x) \le \frac{R^{n-2} (R + \rho)}{(R - \rho)^{n-1}} \, u(a) . $$ {#eq:pgn-harnack}
Với mỗi $\rho$, có các hàm điều hòa dương đạt dấu bằng ở vế trái và ở vế phải.
:::

::: proof
Cho $a = 0$ và $\rho < r < R$. Hàm $u$ điều hòa trên một tập mở quanh $\bar B(0, r)$, nên nó là tích phân Poisson của các giá trị của nó trên $\partial B(0, r)$. Với $|y| = r$ ta có $r - \rho \le |x - y| \le r + \rho$, và do đó
$$ \frac{(r - \rho)(r + \rho)}{n\omega_n r (r + \rho)^n} \le K(x, y) \le \frac{(r - \rho)(r + \rho)}{n\omega_n r (r - \rho)^n} . $$
Nhân với $u(y) \ge 0$ rồi lấy tích phân. Tích phân của $u$ trên mặt cầu bằng $n\omega_n r^{n-1} u(0)$, theo tính chất giá trị trung bình. Điều này cho @eq:pgn-harnack với $r$ thay cho $R$. Cho $r \to R$.

Để có dấu bằng, lấy $u(x) = K(x, y)$ với một điểm cố định $|y| = R$. Theo bước 1 của chứng minh @thm:pgn-poisson-ball, hàm này điều hòa và dương trên $B(0, R)$. Tại $x = \frac{\rho}{R} y$, khoảng cách là $|x - y| = R - \rho$, và vế phải đạt được. Tại $x = -\frac{\rho}{R} y$, vế trái đạt được.
:::

Với $n = 2$, các hằng số là $\frac{R - \rho}{R + \rho}$ và $\frac{R + \rho}{R - \rho}$, như trong N5 (@thm:harm-harnack). Trong $\mathbb{R}^3$, ở nửa đường tới biên, tức là $\rho = \frac{R}{2}$, chúng bằng $\frac29$ và $6$. Trong số chiều cao, các cận yếu hơn. Với $n = 10$ và $\rho = \frac{R}{2}$, hằng số trên bằng $\frac32 \cdot 2^9 = 768$.

## Phép phản xạ

::: proposition prop:pgn-reflection (Nguyên lý phản xạ trong $\mathbb{R}^n$) {lean="none: needs the converse of the mean value property in R^n, which Mathlib does not have"}
Cho $W$ là một tập mở trong $\mathbb{R}^n$ đối xứng qua $x \mapsto x^*$, phép phản xạ qua mặt phẳng $x_n = 0$. Gọi $W^+$ là phần của nó với $x_n > 0$ và $I$ là phần của nó với $x_n = 0$. Cho $v$ liên tục trên $W^+ \cup I$, điều hòa trên $W^+$ và bằng $0$ trên $I$. Khi đó hàm
$$ V(x) = v(x) \ \text{ trên } W^+ \cup I , \qquad V(x) = -v(x^*) \ \text{ với } x \in W , \ x_n < 0 , $$ {#eq:pgn-reflection}
điều hòa trên $W$.
:::

::: proof
Hàm $V$ liên tục, vì $v = 0$ trên $I$. Với $x_n < 0$, nó điều hòa theo @prop:plp-rotation. Cho $a \in I$ và $\bar B(a, r) \subset W$. Theo @thm:pgn-dirichlet-ball, có một hàm $h$ liên tục trên $\bar B(a, r)$ và điều hòa bên trong, với $h = V$ trên mặt cầu. Hàm $-h(x^*)$ cũng điều hòa, và trên mặt cầu nó bằng $-V(x^*) = V(x)$. Theo tính duy nhất, $-h(x^*) = h(x)$. Đặc biệt $h = 0$ tại những điểm có $x_n = 0$.

Vậy trên biên của nửa trên của hình cầu, $h$ và $V$ trùng nhau: trên phần cong là do cách chọn $h$, còn trên phần phẳng là vì cả hai đều bằng $0$. Cả hai đều điều hòa bên trong, và tính duy nhất trên nửa hình cầu cho $h = V$ ở đó. Nửa dưới cũng vậy. Vậy $V = h$ điều hòa gần $a$.
:::

Đặc biệt, $v$ trơn đến tận phần phẳng $I$ của biên.

## Biến đổi Kelvin

Ánh xạ $x \mapsto \frac{x}{|x|^2}$ là phép nghịch đảo qua mặt cầu đơn vị. Nó hoán đổi phần trong của mặt cầu, bỏ đi điểm $0$, với phần ngoài. Trong mặt phẳng, nó bảo giác sai khác một phép phản xạ, nên $u\big( \frac{x}{|x|^2} \big)$ điều hòa nếu $u$ điều hòa. Với $n \ge 3$, cần thêm một thừa số.

::: definition def:pgn-kelvin (Biến đổi Kelvin)
Cho $u$ là một hàm trên một tập mở $U \subseteq \mathbb{R}^n \setminus \{0\}$, và cho $U^\circ$ là tập các điểm $x \ne 0$ với $\frac{x}{|x|^2} \in U$. **Biến đổi Kelvin** của $u$ là hàm
$$ \mathcal{K}u(x) = |x|^{2 - n} \, u\Big( \frac{x}{|x|^2} \Big) , \qquad x \in U^\circ . $$ {#eq:pgn-kelvin}
:::

::: lean def:pgn-kelvin
:::

::: proposition prop:pgn-kelvin (Toán tử Laplace của một biến đổi Kelvin) {lean="none: thư viện này chỉ có việc phép biến đổi là nghịch đảo của chính nó, chưa có công thức cho Laplace"}
Nếu $u$ thuộc lớp $C^2$ trên $U$ thì trên $U^\circ$
$$ \Delta(\mathcal{K}u)(x) = |x|^{-n-2} \, (\Delta u)\Big( \frac{x}{|x|^2} \Big) . $$ {#eq:pgn-kelvin-laplacian}
Vậy $\mathcal{K}u$ điều hòa khi và chỉ khi $u$ điều hòa. Hơn nữa $\mathcal{K}(\mathcal{K}u) = u$.
:::

@exr:pgn-kelvin yêu cầu chứng minh mệnh đề này. Chẳng hạn, biến đổi Kelvin của hằng số $1$ là $|x|^{2-n}$. Biến đổi của $x_1$ là $\frac{x_1}{|x|^n}$, sai khác một thừa số thì đó là một đạo hàm của $\Phi$. Theo cách này, mỗi đa thức điều hòa thuần nhất bậc $k$ cho một hàm điều hòa giảm như $|x|^{2-n-k}$.

## Ngoài một mặt cầu

Cho $n \ge 3$, và cho $g$ liên tục trên mặt cầu $|y| = r$. Ta tìm một hàm điều hòa trên $|x| > r$ với các giá trị biên $g$. Nếu không có điều kiện ở vô cực thì nghiệm không duy nhất, vì $1 - \big( \frac{r}{|x|} \big)^{n-2}$ điều hòa và bằng $0$ trên mặt cầu. Điều kiện đó là
$$ u(x) \to 0 \qquad \text{khi } |x| \to \infty . $$ {#eq:pgn-decay}
Biến đổi Kelvin chuyển miền ngoài thành hình cầu bỏ đi điểm $0$, và một phép tính cho thấy nghiệm là
$$ u(x) = \frac{|x|^2 - r^2}{n\omega_n r} \int_{|y| = r} \frac{g(y)}{|x - y|^n} \, dS(y) , \qquad |x| > r . $$ {#eq:pgn-exterior}
Chỉ có dấu của $r^2 - |x|^2$ thay đổi. @exr:pgn-exterior-ball chứng minh điều này với $n = 3$. Với $n = 3$ và $|x|$ lớn, nghiệm xấp xỉ bằng $\frac{r}{|x|}$ nhân với trung bình của $g$.

Trong mặt phẳng, điều kiện suy giảm này là sai. Với $g = 1$, không có nghiệm nào dần tới $0$: một hàm điều hòa bị chặn trên $|x| > r$ có giới hạn ở vô cực, và trung bình trên mỗi đường tròn không đổi. Với $n = 2$, người ta đòi hỏi $u$ bị chặn. Khi đó có đúng một nghiệm (@exr:plp-exterior), cho bởi cùng công thức, và giới hạn của nó ở vô cực là trung bình của $g$. Sự khác biệt đến từ $\Phi$: với $n \ge 3$ nó bị chặn gần vô cực, còn với $n = 2$ thì không.

::: example ex:pgn-conducting-sphere (Một điện tích điểm và một mặt cầu dẫn điện)
Một mặt cầu dẫn điện bán kính $r$ trong $\mathbb{R}^3$ có thế điện $0$. Một điện tích $q$ nằm tại một điểm $a$ ở bên ngoài, với $|a| = d > r$. Cùng phép tính như với hình cầu cho ảnh: điện tích $-\frac{qr}{d}$ tại $\tilde a = \frac{r^2}{d^2} a$, ở bên trong mặt cầu. Ở ngoài mặt cầu, thế là
$$ u(x) = \frac{q}{4\pi} \Big( \frac{1}{|x - a|} - \frac{r}{d} \, \frac{1}{|x - \tilde a|} \Big) . $$ {#eq:pgn-conducting-sphere}
Thế này bằng $0$ trên mặt cầu theo @eq:pgn-ratio, và nó dần tới $0$ ở vô cực. Thông lượng của $-\nabla u$ ra khỏi mặt cầu cho thấy mặt cầu mang tổng điện tích $-\frac{qr}{d}$.

Bây giờ cho mặt cầu được cách điện, với một tổng điện tích $Q$ cho trước. Khi đó thế điện của nó là một hằng số chưa biết. Ta thêm điện tích $Q + \frac{qr}{d}$ tại tâm, điện tích này giữ cho thế là hằng trên mặt cầu và làm tổng điện tích bằng $Q$. Lực tác dụng lên $q$ bằng $q$ nhân với trường của hai điện tích trong mặt cầu. Với $r = 1$, $d = 2$ và $q = 1$, hai điện tích này là $Q + \frac12$ ở khoảng cách $2$ và $-\frac12$ ở khoảng cách $\frac32$. Vậy lực hướng ra xa mặt cầu bằng
$$ \frac{1}{4\pi} \Big( \frac{Q + \frac12}{4} - \frac{\frac12}{(3/2)^2} \Big) = \frac{1}{4\pi} \Big( \frac{Q}{4} - \frac{7}{72} \Big) . $$
Lực này âm khi $Q < \frac{7}{18}$. Vậy một mặt cầu mang một điện tích dương nhỏ hút một điện tích điểm dương ở đủ gần.
:::

::: check chk:pgn-consequences
1. Một hàm điều hòa dương trên $B(0, 2) \subset \mathbb{R}^3$ có giá trị $1$ tại $0$. Trên mặt cầu $|x| = 1$, nó nằm giữa những số nào?
2. Cho $v$ điều hòa khi $x_n > 0$ và liên tục khi $x_n \ge 0$, với $v = 0$ trên mặt phẳng và $|v(x)| \le 1 + |x|$. Hàm $v$ là gì?
3. Tìm hàm điều hòa trên $|x| > 1$ trong $\mathbb{R}^3$ bằng $y_3$ trên mặt cầu đơn vị và dần tới $0$ ở vô cực.
:::
