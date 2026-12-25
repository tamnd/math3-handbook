---
title: Miền nằm giữa hai đồ thị
source: content/N2-multivariable-calculus/10-multiple-integrals/05-mult-regions.md
source_hash: "bececf08"
translator: agent
reviewed_by: ""
---

Phần lớn các miền trong mặt phẳng mà ta gặp trong thực tế nằm giữa hai đồ thị. @fig:mult-region-type-1 vẽ một miền $D$ bị chặn dưới bởi đồ thị của $g$ và bị chặn trên bởi đồ thị của $h$, trên một khoảng $[a, b]$. Phía trên một điểm $x$, các điểm của $D$ lập thành đoạn thẳng từ $(x, g(x))$ đến $(x, h(x))$.

::: figure fig:mult-region-type-1 {fig=n2-region-type-1 width=0.45}
Một miền loại 1, $D = \{(x, y) : a \le x \le b, \ g(x) \le y \le h(x)\}$. Với $x$ cố định, tích phân trong chạy trên đoạn thẳng từ $g(x)$ đến $h(x)$.
:::

::: definition def:mult-region-types (Miền thuộc hai loại)
Cho $g, h \colon [a, b] \to \mathbb{R}$ liên tục với $g \le h$. Tập
$$ D = \{ (x, y) : a \le x \le b, \ g(x) \le y \le h(x) \} $$
là một miền loại 1. Cho $p, q \colon [c, d] \to \mathbb{R}$ liên tục với $p \le q$. Tập
$$ D = \{ (x, y) : c \le y \le d, \ p(y) \le x \le q(y) \} $$
là một miền loại 2.
:::

::: lean def:mult-region-types
:::

Biên của một miền loại 1 gồm hai đồ thị và nhiều nhất hai đoạn thẳng đứng. Chúng có thể tích không theo @prop:content-zero-graph, nên miền đó đo được Jordan, và mọi hàm liên tục trên nó đều khả tích theo @prop:mult-continuous-region. Điều tương tự đúng với loại 2, vẽ trong @fig:mult-region-type-2.

::: figure fig:mult-region-type-2 {fig=n2-region-type-2 width=0.45}
Một miền loại 2, $D = \{(x, y) : c \le y \le d, \ p(y) \le x \le q(y)\}$. Với $y$ cố định, tích phân trong chạy trên đoạn thẳng từ $p(y)$ đến $q(y)$.
:::

::: theorem thm:fubini-region (Định lý Fubini trên miền nằm giữa hai đồ thị) {lean="none: thư viện này chỉ có kết quả cho miền loại 1 và hàm liên tục trên cả mặt phẳng"}
Cho $f$ liên tục trên một miền $D$ loại 1. Khi đó
$$ \iint_D f \, dA = \int_a^b \Big( \int_{g(x)}^{h(x)} f(x, y) \, dy \Big) dx . $$ {#eq:mult-fubini-type-1}
Nếu $D$ thuộc loại 2, thì $\iint_D f \, dA = \int_c^d \int_{p(y)}^{q(y)} f(x, y) \, dx \, dy$.
:::

::: proof
Chọn $c$ và $d$ với $c \le g$ và $h \le d$ trên $[a, b]$; chúng tồn tại vì $g$ và $h$ bị chặn. Khi đó $D$ nằm trong hộp $Q = [a, b] \times [c, d]$. Hàm $f_D$ của @def:integral-over-region khả tích trên $Q$. Cố định $x$ trong $[a, b]$. Hàm $y \mapsto f_D(x, y)$ bằng $f(x, y)$ trên $[g(x), h(x)]$ và bằng 0 ở phần còn lại của $[c, d]$. Nó bị chặn, và liên tục trừ có thể tại hai điểm $g(x)$ và $h(x)$, nên nó khả tích theo @thm:mult-integrable-content-zero, với
$$ \int_c^d f_D(x, y) \, dy = \int_{g(x)}^{h(x)} f(x, y) \, dy . $$
Vậy các giả thiết của @thm:fubini-box thỏa mãn với $f_D$, $A = [a, b]$ và $B = [c, d]$, và định lý đó cho @eq:mult-fubini-type-1. Loại 2 được chứng minh tương tự, với vai trò của $x$ và $y$ đổi cho nhau.
:::

Với $f = 1$, định lý cho diện tích $v(D) = \int_a^b \big( h(x) - g(x) \big) dx$, công thức của N1 cho diện tích giữa hai đồ thị.

::: example ex:mult-region (Một miền thuộc cả hai loại)
Cho $D$ là miền nằm giữa đường thẳng $y = x$ và parabol $y = x^2$ với $0 \le x \le 1$. Nó là miền loại 1 với $g(x) = x^2$ và $h(x) = x$, và
$$ \iint_D xy \, dA = \int_0^1 x \Big( \int_{x^2}^{x} y \, dy \Big) dx = \int_0^1 x \, \frac{x^2 - x^4}{2} \, dx = \frac12 \Big( \frac14 - \frac16 \Big) = \frac{1}{24} . $$
Nó cũng là miền loại 2: với $0 \le y \le 1$, các điểm của $D$ có $y \le x \le \sqrt{y}$. Theo thứ tự này,
$$ \iint_D xy \, dA = \int_0^1 y \Big( \int_y^{\sqrt y} x \, dx \Big) dy = \int_0^1 y \, \frac{y - y^2}{2} \, dy = \frac12 \Big( \frac13 - \frac14 \Big) = \frac{1}{24} . $$
:::

## Thứ tự lấy tích phân

Một miền thuộc cả hai loại có thể được mô tả theo hai thứ tự, và @thm:fubini-region cho hai tích phân lặp có cùng giá trị. Khi một thứ tự dẫn đến một tích phân mà ta không tính được, thứ tự kia có thể giúp ích. Để đổi thứ tự, trước hết hãy vẽ miền, rồi đọc các cận theo chiều kia, như trong @fig:mult-order-swap.

::: figure fig:mult-order-swap {fig=n2-order-swap width=0.8}
Tam giác $T = \{(x, y) : 0 \le x \le y \le 1\}$ đọc theo hai thứ tự. (a) Với $x$ cố định trong $[0, 1]$, $y$ chạy từ $x$ đến 1. (b) Với $y$ cố định trong $[0, 1]$, $x$ chạy từ 0 đến $y$.
:::

::: example ex:mult-order-swap (Một tích phân cần thứ tự kia)
Ta tính $I = \int_0^1 \int_x^1 e^{y^2} \, dy \, dx$. Tích phân trong không có nguyên hàm biểu diễn qua các hàm sơ cấp, nên thứ tự này bế tắc. Các cận nói rằng $0 \le x \le 1$ và $x \le y \le 1$, nên miền là tam giác $T$ của @fig:mult-order-swap. Đọc theo thứ tự kia, $T$ là $0 \le y \le 1$ và $0 \le x \le y$. Vậy
$$ I = \int_0^1 \Big( \int_0^y e^{y^2} \, dx \Big) dy = \int_0^1 y e^{y^2} \, dy = \Big[ \tfrac12 e^{y^2} \Big]_0^1 = \frac{e - 1}{2} \approx 0.859 . $$
:::

::: pitfall pit:mult-order-bounds
Khi đổi thứ tự, các cận mới không suy ra từ các cận cũ bằng một công thức. Các cận ngoài phải là hằng số, và các cận trong chỉ được phụ thuộc vào biến ngoài. Trong @ex:mult-order-swap, cách đoán sai $\int_x^1 \int_0^1 e^{y^2} \, dx \, dy$ có biến ngoài $x$ nằm trong một cận của tích phân ngoài, điều này vô nghĩa.
:::

## Tích phân bội ba

Trong $\mathbb{R}^3$, cùng chứng minh đó cho một định lý về các vật thể nằm giữa hai đồ thị phía trên một miền phẳng. Cho $D$ là một miền phẳng loại 1 hoặc loại 2, và cho $\varphi \le \psi$ liên tục trên $D$. Đặt
$$ E = \{ (x, y, z) : (x, y) \in D, \ \varphi(x, y) \le z \le \psi(x, y) \} . $$
Khi đó với mọi hàm $f$ liên tục trên $E$,
$$ \iiint_E f \, dV = \iint_D \Big( \int_{\varphi(x, y)}^{\psi(x, y)} f(x, y, z) \, dz \Big) dA . $$ {#eq:mult-fubini-solid}
Chứng minh là chứng minh của @thm:fubini-region, với $\mathbf{x} = (x, y)$. Cần thêm một điểm mới: đồ thị của $\varphi$ và $\psi$ trên $D$ có thể tích không. Để thấy điều này, chia một hộp chứa $D$ thành các hình vuông nhỏ $S$. Hàm $\varphi$ liên tục đều trên tập compact $D$. Vậy khi các hình vuông đủ nhỏ, $\varphi$ biến thiên ít hơn $\varepsilon$ trên mỗi $S \cap D$, và phần đồ thị của nó phía trên $S$ nằm trong một hộp có thể tích $\varepsilon \, v(S)$. Với $f = 1$, điều này cho $v(E) = \iint_D (\psi - \varphi) \, dA$. Vậy thể tích của vật thể nằm dưới đồ thị của $f \ge 0$ phía trên $D$ là $\iint_D f \, dA$, như hình ảnh của mục đầu tiên đã nói.

Ta cũng có thể cắt một vật thể thành các lát nằm ngang. Cho $E$ nằm giữa các độ cao $c$ và $d$, và cho $E_z$ là lát cắt của nó ở độ cao $z$, một miền phẳng. Áp dụng @thm:fubini-box cho $1_E$ với biến ngoài $z$ và các biến trong $(x, y)$: nếu mỗi lát cắt $E_z$ đo được Jordan với diện tích $a(z)$, và $E$ đo được Jordan, thì
$$ v(E) = \int_c^d a(z) \, dz . $$ {#eq:mult-slices}
Đây là nguyên lý Cavalieri: hai vật thể có các lát cắt ở mỗi độ cao cùng diện tích thì có cùng thể tích.

::: example ex:mult-tetrahedron (Thể tích của một tứ diện)
Cho $a, b, c > 0$, và cho $E$ là tứ diện gồm các điểm có $x, y, z \ge 0$ và $x/a + y/b + z/c \le 1$, vẽ trong @fig:mult-tetrahedron-volume. Lát cắt của nó ở độ cao $z$, với $0 \le z \le c$, là tam giác $x, y \ge 0$, $x/a + y/b \le 1 - z/c$, có các cạnh góc vuông $a(1 - z/c)$ và $b(1 - z/c)$. Diện tích của nó là $a(z) = \frac{ab}{2} (1 - z/c)^2$, và theo @eq:mult-slices
$$ v(E) = \frac{ab}{2} \int_0^c \Big( 1 - \frac{z}{c} \Big)^2 dz = \frac{ab}{2} \cdot \frac{c}{3} = \frac{abc}{6} . $$
Ta được cùng kết quả từ @eq:mult-fubini-solid với $D$ là tam giác $x, y \ge 0$, $x/a + y/b \le 1$, $\varphi = 0$ và $\psi = c(1 - x/a - y/b)$. Thể tích bằng một phần sáu thể tích của hộp có các cạnh $a$, $b$ và $c$.
:::

::: figure fig:mult-tetrahedron-volume {fig=n2-tetrahedron-volume width=0.5}
Tứ diện $x/a + y/b + z/c \le 1$ trong góc phần tám thứ nhất, với $a = 2$, $b = 1.5$, $c = 1.2$, và lát cắt của nó ở độ cao $z = 0.5$. Lát cắt là bản sao của mặt đáy thu nhỏ theo tỉ số $1 - z/c$, nên diện tích của nó là $\frac{ab}{2}(1 - z/c)^2$. Thể tích là $abc/6 = 0.6$.
:::

::: check chk:mult-regions
1. Tìm diện tích của miền nằm giữa $y = x$ và $y = x^2$ bằng @thm:fubini-region, theo cả hai thứ tự.
2. Đổi thứ tự lấy tích phân trong $\int_0^1 \int_y^1 \sin(x^2) \, dx \, dy$ và tính nó.
:::
