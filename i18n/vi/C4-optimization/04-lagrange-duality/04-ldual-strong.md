---
title: "Đối ngẫu mạnh"
source: content/C4-optimization/04-lagrange-duality/04-ldual-strong.md
source_hash: "2858468a"
translator: agent
reviewed_by: ""
---

Khi $d^* = p^*$, bài toán có **đối ngẫu mạnh**: cận dưới tốt nhất từ các giá chính là giá trị tối ưu. Đối ngẫu yếu đúng với mọi bài toán, nhưng đối ngẫu mạnh thì không. Mục này chứng minh nó cho các bài toán lồi có một điểm Slater, và đưa ra hai ví dụ trong đó nó không đúng.

## Hình ảnh

Hãy xem lại chứng minh của @thm:kkt-convex-slater. Nó làm việc trong không gian các cặp $(u, t)$, với tập
$$ \mathcal{G} = \{ (u, t) \in \mathbb{R}^m \times \mathbb{R} : g(x) \le u \text{ và } f(x) \le t \text{ với ít nhất một } x \} . $$
Với một ràng buộc, một giá $\lambda \ge 0$ cho các đường thẳng $t + \lambda u = c$ có hệ số góc $-\lambda$. Giá trị $q(\lambda) = \inf_x ( f(x) + \lambda g(x) )$ là $c$ lớn nhất sao cho $\mathcal{G}$ nằm trên đường thẳng hoặc ở phía trên nó, nên $q(\lambda)$ là độ cao tại đó đường thẳng cao nhất như vậy cắt trục $u = 0$. Bài toán đối ngẫu tìm đường thẳng cắt trục ở chỗ cao nhất. Giá trị gốc $p^*$ là điểm thấp nhất của $\mathcal{G}$ trên trục. Đối ngẫu mạnh nói rằng một đường thẳng nào đó, hoặc một dãy đường thẳng, lên tới $(0, p^*)$.

Khi $\mathcal{G}$ lồi, định lý siêu phẳng tựa đặt một đường thẳng qua điểm biên $(0, p^*)$ sao cho toàn bộ $\mathcal{G}$ nằm phía trên nó. Nguy cơ duy nhất là một đường thẳng đứng, không có hệ số góc $-\lambda$. Điều kiện Slater đặt một điểm của $\mathcal{G}$ nằm hẳn bên trái trục, và khi đó không thể có một đường thẳng đứng qua $(0, p^*)$ với $\mathcal{G}$ ở bên phải nó. Đó là chứng minh của @thm:kkt-convex-slater, và kết quả của nó là đối ngẫu mạnh.

## Định lý

::: theorem thm:ldual-strong-duality (Đối ngẫu mạnh cho các bài toán lồi) {lean="none: Mathlib không có định lý đối ngẫu mạnh cho bài toán quy hoạch lồi"}
Cho $f, g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}$ lồi, cho các ràng buộc đẳng thức là $Ax = b$ với một ma trận $A$ cỡ $p \times n$, và giả sử có một $\bar x$ với $A \bar x = b$ và $g_i(\bar x) < 0$ với mọi $i$. Nếu $p^*$ hữu hạn, thì $d^* = p^*$, và bài toán đối ngẫu có một cặp tối ưu.
:::

::: proof
Chứng minh có bốn bước, là bốn bước của @thm:kkt-convex-slater, giờ có thêm các phương trình.

1. *Bớt phương trình.* Nếu các hàng của $A$ phụ thuộc tuyến tính, bỏ từng hàng một cho tới khi các hàng còn lại độc lập. Tập chấp nhận được không đổi, vì $A \bar x = b$ tương thích. Một cặp đối ngẫu của bài toán nhỏ hơn trở thành một cặp đối ngẫu của bài toán đầy đủ, với giá $0$ trên các hàng bị bỏ và cùng giá trị của $q$. Vậy giả sử các hàng của $A$ độc lập.
2. *Tách.* Tập $\mathcal{G}$ gồm các bộ ba $(u, v, t)$ với $g(x) \le u$, $Ax - b = v$ và $f(x) \le t$ với một $x$ nào đó là tập lồi, vì các $g_i$ và $f$ lồi và $Ax - b$ là afin. Nó không giao với tập lồi gồm các điểm $(0, 0, s)$ với $s < p^*$. Theo @prop:cvxs-disjoint-separation, có $(\lambda, \nu, \mu) \ne 0$ với
$$ \langle \lambda, u \rangle + \langle \nu, v \rangle + \mu t \ge \mu p^* \quad \text{với mọi } (u, v, t) \in \mathcal{G} , $$
sau khi cho $s \to p^*$, như trong bước 2 của @thm:kkt-convex-slater. Vì cùng với mỗi điểm, $\mathcal{G}$ chứa mọi điểm có $u$ lớn hơn và $t$ lớn hơn, nên cũng có $\lambda \ge 0$ và $\mu \ge 0$.
3. *Không thẳng đứng.* Giả sử $\mu = 0$. Điểm $\bar x$ cho $(g(\bar x), 0, f(\bar x)) \in \mathcal{G}$, nên $\langle \lambda, g(\bar x) \rangle \ge 0$. Với $\lambda \ge 0$ và $g(\bar x) < 0$, điều này buộc $\lambda = 0$. Khi đó $\langle \nu, Ax - b \rangle \ge 0$ với mọi $x$. Một hàm afin của $x$ bị chặn dưới thì là hằng, nên $A^{\mathsf T} \nu = 0$, và $\nu = 0$ vì các hàng của $A$ độc lập. Điều này mâu thuẫn với $(\lambda, \nu, \mu) \ne 0$. Vậy $\mu > 0$.
4. *Một cặp tối ưu đối ngẫu.* Đặt $\lambda^* = \lambda / \mu \ge 0$ và $\nu^* = \nu / \mu$. Mỗi $x$ cho điểm $(g(x), Ax - b, f(x))$ của $\mathcal{G}$, nên $\mathcal{L}(x, \lambda^*, \nu^*) \ge p^*$. Do đó $q(\lambda^*, \nu^*) \ge p^*$. Theo đối ngẫu yếu $q(\lambda^*, \nu^*) \le d^* \le p^*$, nên cả ba bằng nhau, và $(\lambda^*, \nu^*)$ là tối ưu đối ngẫu.
:::

Đây là nửa thứ hai của cột mốc của cuốn sách này. Với các bài toán lồi có một điểm Slater, giá trị nhỏ nhất của bài toán gốc bằng giá trị lớn nhất của bài toán đối ngẫu. Các nhân tử của Chương 3 là các nghiệm của bài toán đối ngẫu, và có thể giải bài toán đối ngẫu thay cho chúng. Với các ràng buộc bất đẳng thức afin thì không cần bất đẳng thức ngặt $g_i(\bar x) < 0$: một điểm chấp nhận được là đủ [@boyd2004, Section 5.2.3]. Nói riêng, một quy hoạch tuyến tính có giá trị hữu hạn luôn có đối ngẫu mạnh, và Chương 5 chứng minh điều này bằng phương pháp đơn hình.

## Các điều kiện KKT như một khe bằng không

Khi có đối ngẫu mạnh, các cặp tối ưu là các điểm KKT của Chương 3. Phần 1 của mệnh đề sau đúng với mọi bài toán có các hàm khả vi, lồi hay không. Phần 2 cần tính lồi.

::: proposition prop:ldual-kkt-gap (Các điều kiện KKT và khe)
Cho $f$, $g_i$ và $h_j$ khả vi trên $\mathbb{R}^n$.

1. Nếu $x^*$ là tối ưu gốc, $(\lambda^*, \nu^*)$ là tối ưu đối ngẫu và $p^* = d^*$, thì $x^*$ là một điểm KKT với các nhân tử $(\lambda^*, \nu^*)$.
2. Nếu bài toán lồi và $x^*$ là một điểm KKT với các nhân tử $(\lambda^*, \nu^*)$, thì $x^*$ là tối ưu gốc, $(\lambda^*, \nu^*)$ là tối ưu đối ngẫu và $p^* = d^*$.
:::

::: proof
Với 1, dãy
$$ f(x^*) = q(\lambda^*, \nu^*) \le \mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*) + \sum_i \lambda^*_i g_i(x^*) \le f(x^*) $$
là một dãy đẳng thức. Vậy $\sum_i \lambda^*_i g_i(x^*) = 0$, cho điều kiện bù theo từng số hạng, và $x^*$ cực tiểu hóa $\mathcal{L}(\cdot, \lambda^*, \nu^*)$ trên $\mathbb{R}^n$. Theo quy tắc Fermat, gradient của nó bằng $0$ tại $x^*$. Tính chấp nhận được và $\lambda^* \ge 0$ đúng theo giả thiết. Với 2, chứng minh của @thm:kkt-sufficient đã chỉ ra rằng $x^*$ cực tiểu hóa $\mathcal{L}(\cdot, \lambda^*, \nu^*)$, với giá trị $f(x^*)$. Vậy $q(\lambda^*, \nu^*) = f(x^*)$, và @cor:ldual-certificate hoàn tất chứng minh.
:::

::: lean prop:ldual-kkt-gap
:::

Vậy với một bài toán lồi khả vi có một điểm Slater, có ba cách nói cùng một điều. Điểm $x^*$ và cặp $(\lambda^*, \nu^*)$ thỏa mãn các điều kiện KKT. Chúng tạo thành một điểm yên ngựa của hàm Lagrange. Chúng giải bài toán gốc và bài toán đối ngẫu mà không có khe. Chương 9 và Chương 10 xây dựng các phương pháp dựa trên từng cách trong ba cách này.

## Khi khe dương

Khi không có tính lồi, hoặc không có điểm Slater, khe có thể dương.

::: proposition prop:ldual-positive-gap (Hai bài toán có khe dương)
1. Bài toán "cực tiểu hóa $(x^2 - 1)^2 - 2x$ với ràng buộc $x \le 0$" trên $\mathbb{R}$ có $p^* = 1$ và $d^* = 0$.
2. Bài toán "cực tiểu hóa $e^{-x}$ với ràng buộc $x^2 / y \le 0$" trên $D = \{ (x, y) : y > 0 \}$ là bài toán lồi và có $p^* = 1$ và $d^* = 0$.
:::

::: proof
1. Đạo hàm $f'(x) = 4x^3 - 4x - 2$ âm với $x \le 0$, vì ở đó $4x(x^2 - 1) \le \frac{8}{3\sqrt3} < 2$. Vậy $f$ giảm trên $(-\infty, 0]$, và $p^* = f(0) = 1$. Với bài toán đối ngẫu,
$$ q(\lambda) = \inf_x \big( (x^2 - 1)^2 + (\lambda - 2) x \big) \le \min \big( \lambda - 2, \ 2 - \lambda \big) = -\lvert \lambda - 2 \rvert , $$
từ $x = 1$ và $x = -1$. Tại $\lambda = 2$, hàm $(x^2 - 1)^2$ có infimum $0$. Vậy $d^* = q(2) = 0$.
2. Hàm $x^2 / y$ lồi trên $D$, vì nó là phối cảnh của $x^2$ (@prop:cvxf-perspective). Một điểm chấp nhận được có $x = 0$, nên $p^* = e^0 = 1$. Với $\lambda \ge 0$, lấy $x = t$ và $y = t^3$ với $t \to \infty$. Khi đó $e^{-t} + \lambda / t \to 0$, và hàm Lagrange dương, nên $q(\lambda) = 0$ và $d^* = 0$.
:::

::: lean prop:ldual-positive-gap
:::

@fig:ldual-gap vẽ bài toán thứ nhất. Tập $\mathcal{G}$, ở đây là tập các cặp $(x, f(x))$, không lồi, và đường thẳng tốt nhất chạm nó tại hai điểm ở hai phía của trục. Trong bài toán thứ hai, tập $\mathcal{G}$ lồi, nhưng không điểm nào của miền xác định có $x^2 / y < 0$. Tập $\mathcal{G}$ không vươn sang bên trái trục, và đường thẳng tách là đường thẳng đứng.

::: figure fig:ldual-gap {fig=c4-ldual-gap width=0.75}
Đường cong các cặp $(u, t) = (x, (x^2 - 1)^2 - 2x)$ với $-1.6 \le x \le 1.6$, với phần chấp nhận được $u \le 0$ màu nhấn. Điểm thấp nhất của nó trên trục là $(0, 1) = (0, p^*)$. Đường thẳng nét đứt $t = -2u$ chạm đường cong tại $u = -1$ và $u = 1$ và cắt trục tại $d^* = 0$. Khe bằng $1$.
:::

::: check chk:ldual-strong
Với "cực tiểu hóa $x$ với ràng buộc $x^2 \le 0$", tính $q(\lambda)$ với $\lambda > 0$ và tìm $d^*$. Khe có dương không? Có một $\lambda$ tối ưu đối ngẫu không?
:::
