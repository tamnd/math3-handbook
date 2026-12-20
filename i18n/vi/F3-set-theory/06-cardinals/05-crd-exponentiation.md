---
title: Phép lũy thừa
source: content/F3-set-theory/06-cardinals/05-crd-exponentiation.md
source_hash: "3f6910bc"
translator: agent
reviewed_by: ""
---

Một hàm từ một tập $\lambda$ phần tử vào một tập $\kappa$ phần tử thực hiện $\lambda$ lựa chọn, mỗi lựa chọn trong $\kappa$ giá trị. Với các tập hữu hạn có $\kappa^\lambda$ hàm như thế. Mục này định nghĩa lũy thừa của hai bản số bất kỳ theo cách này, chứng minh các luật của nó, và tính lực lượng của $\mathbb{R}$.

## Định nghĩa

Tập các hàm từ $B$ vào $A$ là một tập, theo @prop:zrel-functions-set. Chương 2 viết nó là $A^B$. Trong mục này ta viết nó là ${}^{B}A$, để $\kappa^\lambda$ được dành cho bản số.

Từ mục này trở đi, ta dùng tiên đề chọn ở dạng mà Chương 7 chứng minh: mỗi tập có một thứ tự tốt. Tập ${}^{\omega}2$ các dãy nhị phân cùng lực lượng với $\mathbb{R}$, và ZF không chứng minh được rằng nó có một thứ tự tốt. Vậy lũy thừa cần tiên đề chọn ngay cả với $\kappa = 2$ và $\lambda = \aleph_0$.

::: definition def:crd-power (Lũy thừa của các bản số)
Với các bản số $\kappa$ và $\lambda$, lũy thừa là $\kappa^\lambda = |{}^{\lambda}\kappa|$, lực lượng của tập các hàm từ $\lambda$ vào $\kappa$. Phép toán này là **phép lũy thừa bản số**.
:::

::: lean def:crd-power
:::

Như với tổng, bản số không phụ thuộc vào các tập: nếu $A \approx \kappa$ và $B \approx \lambda$, thì $|{}^{B}A| = \kappa^\lambda$. Một song ánh $g \colon A \to \kappa$ và một song ánh $h \colon \lambda \to B$ cho song ánh $f \mapsto g \circ f \circ h$.

Với $m$ và $n$ hữu hạn, một hàm từ $n$ vào $m$ là một danh sách $n$ giá trị, mỗi giá trị là một trong $m$, nên có $m^n$ hàm như vậy, như trong F1. @fig:crd-exponent-tree vẽ $2^3 = 8$ hàm từ $3$ vào $2$. Trường hợp $\lambda = 0$ cho $\kappa^0 = 1$, vì hàm rỗng là hàm duy nhất từ $\emptyset$. Nếu $\lambda \ge 1$, thì $0^\lambda = 0$.

::: figure fig:crd-exponent-tree {fig=f3-crd-exponent-tree width=0.7}
Các hàm từ $3$ vào $2$ như các lá của một cây nhị phân. Cây chọn $f(0)$, rồi $f(1)$, rồi $f(2)$, và mỗi lá là một hàm, viết thành xâu các giá trị của nó. Có $2^3 = 8$ lá.
:::

## Tập lũy thừa

Một tập con $S$ của $A$ được xác định bởi hàm đặc trưng của nó, hàm bằng $1$ trên $S$ và bằng $0$ ngoài nó. Ánh xạ gửi $S$ tới hàm đặc trưng của nó là một song ánh từ $\mathcal{P}(A)$ lên ${}^{A}2$. Vậy

$$
|\mathcal{P}(A)| = 2^{|A|}.
$$

Định lý Cantor, @thm:cantor-power-set, giờ được đọc là $\kappa < 2^\kappa$ với mỗi bản số $\kappa$. Vậy không có bản số lớn nhất, và tập lũy thừa cho các bản số ngày càng lớn hơn. Định lý Hartogs cho bản số tiếp theo $\kappa^+$, và $\kappa^+ \le 2^\kappa$, vì $2^\kappa > \kappa$.

::: pitfall
Với tư cách số thứ tự, $2^\omega = \omega$, theo Chương 5. Với tư cách bản số, $2^{\aleph_0} > \aleph_0$, theo định lý Cantor. Lũy thừa số thứ tự $2^\omega$ đếm các hàm từ $\omega$ vào $2$ bằng $0$ tại mọi chỗ trừ hữu hạn chỗ. Lũy thừa bản số đếm mọi hàm.
:::

## Các luật

::: proposition prop:crd-power-laws (Các luật của lũy thừa)
Với mọi bản số $\kappa$, $\lambda$ và $\mu$:

1. $\kappa^{\lambda + \mu} = \kappa^\lambda \cdot \kappa^\mu$;
2. $(\kappa^\lambda)^\mu = \kappa^{\lambda \cdot \mu}$;
3. $(\kappa \cdot \lambda)^\mu = \kappa^\mu \cdot \lambda^\mu$;
4. nếu $\kappa \le \kappa'$ và $\lambda \le \lambda'$, và không phải $\kappa = \lambda = 0$, thì $\kappa^\lambda \le \kappa'^{\lambda'}$.
:::

::: proof
1. Cho $B$ và $C$ rời nhau. Một hàm trên $B \cup C$ là một cặp hàm, một hàm trên $B$ và một hàm trên $C$. Ánh xạ $f \mapsto (f \restriction B, f \restriction C)$ là một song ánh từ ${}^{B \cup C}A$ lên ${}^{B}A \times {}^{C}A$.
2. Một hàm $F$ từ $C$ vào ${}^{B}A$ cho hàm $(b, c) \mapsto F(c)(b)$ trên $B \times C$. Mỗi hàm trên $B \times C$ đến từ đúng một $F$, nên đây là một song ánh từ ${}^{C}({}^{B}A)$ lên ${}^{B \times C}A$.
3. Một hàm vào $A \times A'$ là một cặp hàm, một hàm vào $A$ và một hàm vào $A'$, theo hai tọa độ của nó.
4. Nếu $\kappa = 0$, thì $\lambda \ge 1$ và $\kappa^\lambda = 0$. Ngược lại, cố định $a_0 \in \kappa$. Gửi $f \in {}^{\lambda}\kappa$ tới hàm trên $\lambda'$ bằng $f$ trên $\lambda$ và bằng $a_0$ ngoài $\lambda$. Đây là một đơn ánh vào ${}^{\lambda'}\kappa'$.
:::

::: lean prop:crd-power-laws
:::

Phần 2 là quy tắc của F1 rằng một hàm hai biến là một hàm một biến có giá trị là các hàm. Các lập trình viên gọi nó là currying.

## Lực lượng của các số thực

::: proposition prop:crd-continuum (Bản số của continuum)
$|\mathbb{R}| = 2^{\aleph_0} = \aleph_0^{\aleph_0}$. Bản số này được viết là $\mathfrak{c}$, bản số của continuum.
:::

::: proof
Mỗi số thực $x$ được xác định bởi tập $\{q \in \mathbb{Q} : q < x\}$, lát cắt của $x$. Vậy $\mathbb{R} \preceq \mathcal{P}(\mathbb{Q})$, và $|\mathcal{P}(\mathbb{Q})| = 2^{\aleph_0}$, vì $|\mathbb{Q}| = \aleph_0$. Theo chiều ngược lại, gửi một tập $S \subseteq \omega$ tới số thực

$$
x_S = \sum_{n \in S} \frac{2}{3^{n + 1}}.
$$

Hai tập khác nhau $S$ và $T$ cho các số thực khác nhau. Gọi $n$ là phần tử nhỏ nhất thuộc một tập mà không thuộc tập kia, chẳng hạn $n \in S$. Các số hạng trước $n$ trùng nhau. Số hạng của $n$ cộng thêm $2/3^{n + 1}$ vào $x_S$, còn tất cả các số hạng sau của $x_T$ cộng thêm nhiều nhất $1/3^{n + 1}$. Vậy $x_S > x_T$, và $\mathcal{P}(\omega) \preceq \mathbb{R}$. Theo @thm:schroeder-bernstein, $|\mathbb{R}| = 2^{\aleph_0}$.

Với đẳng thức thứ hai, $2 \le \aleph_0 \le 2^{\aleph_0}$. Phần 4 và phần 2 của @prop:crd-power-laws cho

$$
2^{\aleph_0} \le \aleph_0^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0},
$$

với $\aleph_0 \cdot \aleph_0 = \aleph_0$ từ @sec:crd-arithmetic.
:::

::: lean prop:crd-continuum
:::

Cùng phép tính đó cho $|\mathbb{R}^n| = \mathfrak{c}^n = 2^{\aleph_0 \cdot n} = \mathfrak{c}$ với $n \ge 1$, và $|\mathbb{R}^{\omega}| = \mathfrak{c}^{\aleph_0} = \mathfrak{c}$. Vậy mặt phẳng, và không gian mọi dãy số thực, có nhiều điểm như đường thẳng. Cantor chứng minh sự kiện đầu tiên trong số này năm 1878.

Theo định lý Cantor, $\aleph_0 < \mathfrak{c}$, nên $\aleph_1 \le \mathfrak{c}$. Giả thuyết continuum nói rằng $\mathfrak{c} = \aleph_1$. Chương 8 chứng tỏ rằng $\mathfrak{c} \ne \aleph_\omega$, một trong số ít điều ZFC chứng minh được về giá trị của $\mathfrak{c}$.

::: example ex:crd-finite-powers ($\aleph_0^n$ và $n^{\aleph_0}$)
Với mỗi số tự nhiên $n \ge 1$, $\aleph_0^n = \aleph_0$, theo @thm:crd-hessenberg. Với mỗi số tự nhiên $n \ge 2$, $n^{\aleph_0} = 2^{\aleph_0}$, vì $2^{\aleph_0} \le n^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$. Có bao nhiêu dãy nhị phân thì có bấy nhiêu dãy các chữ số từ $0$ đến $9$.
:::

::: check chk:crd-exponentiation
1. Tính $3^2$, $2^3$, $1^{\aleph_0}$ và $\aleph_0^2$ như các bản số.
2. Chứng tỏ rằng $(2^{\aleph_0})^{\aleph_1} = 2^{\aleph_1}$.
3. Cái nào lớn hơn, số thứ tự $2^\omega$ của Chương 5 hay bản số $2^{\aleph_0}$?
:::
