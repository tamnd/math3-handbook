---
title: "Từ H đến L"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/06-phj-duality.md
source_hash: "1dffb283"
translator: agent
reviewed_by: ""
---

Dọc theo một đường đặc trưng, giá trị của $u$ tăng với tốc độ $p \cdot DH(p) - H(p)$, và vận tốc là $q = DH(p)$. Để có một công thức cho $u$, ta muốn viết tốc độ tăng này như một hàm của vận tốc $q$. Với $H = \frac12 |p|^2$, nó bằng $\frac12 |q|^2$.

Cho $H \colon \mathbb{R}^n \to \mathbb{R}$ lồi và [siêu tuyến tính]{.idx}, nghĩa là
$$ \frac{H(p)}{|p|} \to \infty \qquad \text{khi } |p| \to \infty . $$ {#eq:phj-superlinear}
Hàm
$$ L(q) = \max_{p \in \mathbb{R}^n} \big( p \cdot q - H(p) \big) $$ {#eq:phj-lagrangian}
là Lagrangian của $H$. Trong giải tích lồi, nó được gọi là liên hợp lồi hay biến đổi Legendre của $H$. Định nghĩa cho ngay
$$ p \cdot q \le H(p) + L(q) \qquad \text{với mọi } p, q \in \mathbb{R}^n . $$ {#eq:phj-young}

Khi $n = 1$ và $q$ cố định, $p \cdot q - H(p)$ là độ cao của đường thẳng hệ số góc $q$ đi qua gốc tọa độ so với đồ thị của $H$. Độ cao lớn nhất đạt được ở nơi đồ thị có hệ số góc $q$. Nếu ta dời đường thẳng xuống một đoạn $L(q)$ thì nó tiếp xúc với đồ thị từ phía dưới, và nó cắt trục thẳng đứng tại $-L(q)$. @fig:phj-duality cho thấy điều này.

::: figure fig:phj-duality {fig=n9-phj-duality width=0.65}
Đồ thị của $H(p) = \frac12 p^2 + \frac18 p^4$ và đường thẳng hệ số góc $q = \frac32$ đi qua gốc tọa độ. Độ cao lớn nhất của đường thẳng so với đồ thị là $L(q) = \frac78$, tại $p = 1$. Đường thẳng song song tiếp xúc với đồ thị tại đó cắt trục tại $-L(q)$.
:::

::: example ex:phj-powers (Các lũy thừa)
Cho $H(p) = \frac{|p|^a}{a}$ với $a > 1$, và cho $b$ là số thỏa mãn $\frac1a + \frac1b = 1$. Với $|p| = r$ cố định, tích $p \cdot q$ không vượt quá $r|q|$, với dấu bằng nếu $p$ cùng hướng với $q$. Hàm $r|q| - \frac{r^a}{a}$ lớn nhất tại $r^{a - 1} = |q|$. Điều này cho $L(q) = r^a \big( 1 - \frac1a \big) = \frac{|q|^b}{b}$, vì $r^a = |q|^{a/(a - 1)} = |q|^b$. Vậy @eq:phj-young là bất đẳng thức Young. Với $a = 2$ ta có $L = H$.
:::

::: proposition prop:phj-duality (L xác định H) {lean="none: Mathlib has no Legendre transform of a convex superlinear function with the duality H = L*"}
Cho $H \colon \mathbb{R}^n \to \mathbb{R}$ lồi và siêu tuyến tính.

1. Cực đại trong @eq:phj-lagrangian tồn tại với mỗi $q$, và $L$ lồi và siêu tuyến tính.
2. Với mỗi $p$ có một $q$ sao cho $H(r) \ge H(p) + q \cdot (r - p)$ với mọi $r \in \mathbb{R}^n$.
3. $H(p) = \max_{q \in \mathbb{R}^n} \big( p \cdot q - L(q) \big)$ với mỗi $p$.
:::

::: proof
Trước hết, một hàm lồi trên $\mathbb{R}^n$ là Lipschitz trên mỗi hình cầu $|p| \le R$, nên $H$ liên tục. Hình lập phương $[-R - 1, R + 1]^n$ chứa hình cầu $|p| \le R + 1$, và trên đó $H$ không vượt quá giá trị lớn nhất $M$ của nó tại các đỉnh. Theo tính lồi, ở đó $H(p) \ge 2H(0) - H(-p) \ge 2H(0) - M$. Vậy ở đó $|H| \le M'$. Với $|p|, |r| \le R$ và $p \ne r$, hãy kéo dài đoạn thẳng từ $p$ qua $r$ thêm một độ dài $1$. Dọc theo đường thẳng này, các tỉ sai phân của $H$ tăng, nên $\frac{H(r) - H(p)}{|r - p|} \le 2M'$.

Phần 1. Với $q$ cố định, $p \cdot q - H(p) \le |p| \big( |q| - \frac{H(p)}{|p|} \big) \to -\infty$ khi $|p| \to \infty$. Vậy các giá trị bên ngoài một hình cầu lớn nhỏ hơn giá trị tại $0$, và hàm liên tục này có cực đại. Với $q = (1 - \lambda)q_1 + \lambda q_2$, $0 \le \lambda \le 1$, và mỗi $p$,
$$ p \cdot q - H(p) = (1 - \lambda)(p \cdot q_1 - H(p)) + \lambda(p \cdot q_2 - H(p)) \le (1 - \lambda)L(q_1) + \lambda L(q_2) , $$
nên $L$ lồi. Cho $M > 0$ và $q \ne 0$. Với $p = M\frac{q}{|q|}$ ta được $L(q) \ge M|q| - \max_{|p| = M} H(p)$. Vậy $\liminf_{|q| \to \infty} \frac{L(q)}{|q|} \ge M$, và $M$ là tùy ý.

Phần 2. Nếu $H$ khả vi tại $p$ thì $q = DH(p)$ thỏa mãn (@prop:ext-convex-tangent). Trong trường hợp tổng quát, đặt $H_\varepsilon(r) = \int \varphi_\varepsilon(y) H(r - y) \, dy$ với một hàm làm trơn $\varphi$ và $0 < \varepsilon \le 1$. Hàm này trơn, và nó lồi vì là trung bình của các hàm lồi. Vậy $H_\varepsilon(r) \ge H_\varepsilon(p) + q_\varepsilon \cdot (r - p)$ với $q_\varepsilon = DH_\varepsilon(p)$. Gần $p$, mọi $H_\varepsilon$ có cùng một hằng số Lipschitz, nên các vectơ $q_\varepsilon$ bị chặn. Một dãy các vectơ đó hội tụ tới một vectơ $q$ (@thm:bolzano-weierstrass-rn). Vì $H$ liên tục nên $H_\varepsilon(r) \to H(r)$ với mỗi $r$, và bất đẳng thức được bảo toàn khi qua giới hạn.

Phần 3. Theo @eq:phj-young, $H(p) \ge p \cdot q - L(q)$ với mọi $q$. Cho $q$ là vectơ của phần 2. Khi đó $q \cdot r - H(r) \le q \cdot p - H(p)$ với mọi $r$, nên $L(q) = q \cdot p - H(p)$. Đây chính là $H(p) = p \cdot q - L(q)$.
:::

Nếu $H$ khả vi tại $p$ thì
$$ H(p) + L(q) = p \cdot q \quad \text{khi và chỉ khi} \quad q = DH(p) , $$ {#eq:phj-equality}
vì $p \cdot q - H(p)$ là một hàm lõm của $p$, và các điểm cực đại của nó là các điểm tới hạn của nó. Vậy $L(DH(p)) = p \cdot DH(p) - H(p)$ là tốc độ tăng của $u$ trong @eq:phj-lines, đúng như ta muốn. Với $H$ không lồi, phần 3 không đúng, vì vế phải của nó lồi theo $p$.

::: check chk:phj-duality
1. Hãy tìm $L$ cho $H(p) = \frac12 |p|^2 + b \cdot p$ với một $b \in \mathbb{R}^n$ cố định.
2. Hãy tìm $L$ cho $H(p) = e^p$, $n = 1$, ở những nơi nó tồn tại. Vì sao nó không tồn tại với mọi $q$?
:::
