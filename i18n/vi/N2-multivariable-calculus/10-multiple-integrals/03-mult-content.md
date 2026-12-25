---
title: Tập có thể tích không
source: content/N2-multivariable-calculus/10-multiple-integrals/03-mult-content.md
source_hash: "fbf48bd3"
translator: agent
reviewed_by: ""
---

Ta muốn lấy tích phân trên một hình tròn, một tam giác hay miền nằm dưới một đường cong, và không cái nào trong số đó là một hộp. Kế hoạch là đặt miền $D$ vào một hộp $Q$ và mở rộng $f$ bằng 0 bên ngoài $D$. Hàm mới nhảy trên mép của $D$, nên nó không liên tục, và @thm:continuous-integrable-box không áp dụng được. Ta chứng minh rằng các bước nhảy không gây hại khi tập nơi chúng xảy ra là nhỏ theo nghĩa sau.

::: definition def:content-zero (Thể tích không)
Một tập $Z \subseteq \mathbb{R}^n$ có **thể tích không** nếu với mỗi $\varepsilon > 0$ có hữu hạn hộp $B_1, \dots, B_k$ với
$$ Z \subseteq B_1 \cup \dots \cup B_k \qquad \text{và} \qquad v(B_1) + \dots + v(B_k) < \varepsilon . $$
:::

::: lean def:content-zero
:::

Một điểm của $\mathbb{R}^n$ có thể tích không: nó nằm trong một hình lập phương cạnh $s$, và $s^n < \varepsilon$ khi $s$ nhỏ. Vậy mỗi tập hữu hạn có thể tích không. Một tập con của một tập có thể tích không cũng có thể tích không. Một hợp hữu hạn các tập có thể tích không cũng có thể tích không: phủ tập thứ $j$ bằng các hộp có tổng thể tích nhỏ hơn $\varepsilon/m$, trong đó $m$ là số tập. Một đoạn thẳng trong $\mathbb{R}^2$ song song với một trục có thể tích không, vì nó nằm trong một hình chữ nhật mỏng. Tương tự, mỗi mặt của một hộp có thể tích không, nên biên của một hộp có thể tích không.

Trong định nghĩa, ta có thể đòi hỏi $Z$ nằm trong hợp các phần trong của các hộp. Thật vậy, thay mỗi $B_j$ bằng một hộp cùng tâm có các cạnh dài hơn một chút, với thể tích nhỏ hơn $2 v(B_j)$. Các hộp mới có tổng thể tích nhỏ hơn $2\varepsilon$, và phần trong của chúng phủ $Z$.

## Đồ thị có thể tích không

Các đường cong trong mặt phẳng là các ví dụ chính. @fig:mult-content-zero cho thấy cách phủ một đồ thị bằng các hình chữ nhật mỏng.

::: figure fig:mult-content-zero {fig=n2-content-zero width=0.45}
Đồ thị của $f(x) = x^2$ trên $[0, 1]$, được phủ bởi 8 hình chữ nhật. Trên đoạn $[\frac{k-1}{8}, \frac{k}{8}]$, hình chữ nhật chạy từ giá trị nhỏ nhất đến giá trị lớn nhất của $f$ trên đoạn đó. Tổng các chiều cao bằng $f(1) - f(0) = 1$, nên tổng diện tích là $\frac18$. Với $n$ đoạn, tổng diện tích là $\frac1n$.
:::

::: proposition prop:content-zero-graph (Đồ thị có thể tích không) {lean="none: chứng minh cần một phân hoạch của hộp thành các hộp nhỏ, và chứng minh này dài"}
Cho $K$ là một hộp trong $\mathbb{R}^{n-1}$ và $\varphi \colon K \to \mathbb{R}$ liên tục. Khi đó đồ thị
$$ \Gamma = \{ (\mathbf{x}, \varphi(\mathbf{x})) : \mathbf{x} \in K \} \subseteq \mathbb{R}^n $$
có thể tích không.
:::

::: proof
Cho $\varepsilon > 0$. Hàm $\varphi$ liên tục trên tập compact $K$, nên theo @thm:continuous-integrable-box có một phân hoạch $P$ của $K$ với $U(\varphi, P) - L(\varphi, P) < \varepsilon$. Với mỗi hộp con $S$ của $P$, phần đồ thị trên $S$ nằm trong hộp
$$ S \times [m_S(\varphi), M_S(\varphi)] \subseteq \mathbb{R}^n , $$
có thể tích $\big( M_S(\varphi) - m_S(\varphi) \big) v(S)$. Nếu $m_S(\varphi) = M_S(\varphi)$, thay vào đó dùng cạnh $[m_S, m_S + \eta]$ với một $\eta > 0$ nhỏ. Các hộp này phủ $\Gamma$, và tổng thể tích của chúng là $U(\varphi, P) - L(\varphi, P) < \varepsilon$, cộng thêm nhiều nhất $\eta \, v(K)$.
:::

Điều tương tự đúng với các đồ thị theo các tọa độ khác, chẳng hạn $x = \psi(y)$ trong mặt phẳng. Vậy đường tròn $x^2 + y^2 = 1$ có thể tích không: nó là hợp của các đồ thị của $\pm\sqrt{1 - x^2}$ trên $[-1, 1]$. Tổng quát hơn, mỗi đường cong là hợp hữu hạn các đồ thị của hàm liên tục đều có thể tích không, và mỗi mặt trong $\mathbb{R}^3$ gồm hữu hạn đồ thị cũng vậy.

## Hàm khả tích có bước nhảy

::: theorem thm:mult-integrable-content-zero (Gián đoạn trên một tập có thể tích không) {lean="none: phát biểu dùng tính khả tích theo tổng dưới và tổng trên, mà thư viện này chưa định nghĩa"}
Cho $Q$ là một hộp và $f \colon Q \to \mathbb{R}$ bị chặn. Giả sử các điểm của $Q$ tại đó $f$ không liên tục lập thành một tập $Z$ có thể tích không. Khi đó $f$ khả tích trên $Q$.
:::

::: proof
Cho $|f| \le M$ trên $Q$ và $\varepsilon > 0$. Phủ $Z$ bằng các hộp $B_1, \dots, B_k$ có tổng thể tích nhỏ hơn $\varepsilon$, sao cho $Z$ nằm trong hợp $V$ các phần trong của chúng. Tập $K = Q \setminus V$ đóng và bị chặn, nên nó compact. Hàm $f$ liên tục tại mỗi điểm của $K$, nên thu hẹp của nó lên $K$ liên tục, và theo @thm:uniform-continuity-rn nó liên tục đều. Chọn $\delta > 0$ với $|f(\mathbf{x}) - f(\mathbf{y})| < \varepsilon$ khi $\mathbf{x}, \mathbf{y}$ thuộc $K$ và $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$.

Cho $P$ là một phân hoạch của $Q$ có các hộp con với đường kính nhỏ hơn $\delta$. Ngoài ra, cho các điểm chia của nó trên mỗi cạnh của $Q$ chứa mỗi đầu mút của một cạnh của một hộp $B_j$ nằm trong cạnh đó của $Q$. Lấy một hộp con $R$ của $P$. Nhờ các điểm đã chọn, hoặc $R$ nằm trong một $B_j$ nào đó, hoặc phần trong của nó không gặp $B_j$ nào, và khi đó $R$ nằm trong $K$. Các hộp con loại thứ nhất có tổng thể tích không vượt quá $v(B_1) + \dots + v(B_k) < \varepsilon$, và trên mỗi hộp con đó $M_R(f) - m_R(f) \le 2M$. Trên mỗi hộp con loại thứ hai, $M_R(f) - m_R(f) \le \varepsilon$, như trong chứng minh của @thm:continuous-integrable-box. Do đó
$$ U(f, P) - L(f, P) \le 2M\varepsilon + \varepsilon \, v(Q) . $$
Số này nhỏ tùy ý, nên $f$ khả tích theo @prop:mult-riemann-criterion.
:::

Cùng phân hoạch đó chứng minh thêm một sự kiện mà ta cần. Nếu $f$ bị chặn và $f = 0$ bên ngoài một tập $Z$ có thể tích không, thì $f$ khả tích và $\int_Q f = 0$. Thật vậy, một hộp con loại thứ hai nằm trong $Q \setminus V$, nên nó không gặp $Z$, và $f$ bằng 0 trên nó. Vậy $|L(f, P)|$ và $|U(f, P)|$ không vượt quá $M\varepsilon$.

## Tích phân trên các miền

::: definition def:jordan-measurable (Tập đo được Jordan)
Một tập bị chặn $D \subseteq \mathbb{R}^n$ là **đo được Jordan** nếu biên $\partial D$ của nó (@def:boundary) có thể tích không.
:::

::: lean def:jordan-measurable
:::

Một hình tròn, một tam giác, một đa giác, và một miền nằm giữa hai đồ thị của các hàm liên tục đều đo được Jordan, theo @prop:content-zero-graph.

::: definition def:integral-over-region (Tích phân trên một miền)
Cho $D \subseteq \mathbb{R}^n$ đo được Jordan và $f \colon D \to \mathbb{R}$ bị chặn. Chọn một hộp $Q$ chứa $D$, và cho $f_D \colon Q \to \mathbb{R}$ bằng $f$ trên $D$ và bằng 0 trên $Q \setminus D$. Nếu $f_D$ khả tích trên $Q$, thì $f$ khả tích trên $D$ và
$$ \int_D f = \int_Q f_D . $$
Thể tích của $D$ là $v(D) = \int_D 1$. Trong $\mathbb{R}^2$ ta cũng gọi nó là diện tích của $D$.
:::

::: lean def:integral-over-region
:::

Tích phân không phụ thuộc vào hộp. Nếu $Q \subseteq Q'$ là hai hộp chứa $D$, lấy một phân hoạch của $Q'$ nhận $Q$ làm một hộp con. Hàm $f_D$ bằng 0 trên mọi hộp con khác, nên phần 5 của @thm:mult-integral-properties cho cùng một tích phân trên $Q$ và trên $Q'$. Với hai hộp tổng quát, so sánh cả hai với một hộp chứa cả hai.

::: proposition prop:mult-continuous-region (Hàm liên tục trên các miền)
Cho $D$ đo được Jordan và $f$ bị chặn trên $D$ và liên tục tại mỗi điểm trong của $D$. Khi đó $f$ khả tích trên $D$. Đặc biệt, $v(D)$ được xác định.
:::

::: proof
Cho $\mathbf{a}$ là một điểm của $Q$. Nếu $\mathbf{a}$ là một điểm trong của $D$, thì $f_D = f$ trên một hình cầu quanh $\mathbf{a}$, nên $f_D$ liên tục tại $\mathbf{a}$. Nếu $\mathbf{a}$ không thuộc bao đóng của $D$, thì $f_D = 0$ trên một hình cầu quanh $\mathbf{a}$, nên $f_D$ cũng liên tục tại đó. Các điểm còn lại của $Q$ nằm trong $\partial D$, tập có thể tích không. Bây giờ áp dụng @thm:mult-integrable-content-zero.
:::

::: lean prop:mult-continuous-region
:::

::: proposition prop:volume-additive (Tính cộng tính trên các miền)
Cho $D_1$ và $D_2$ đo được Jordan, và giả sử $D_1 \cap D_2$ có thể tích không. Khi đó $D_1 \cup D_2$ đo được Jordan. Nếu $f$ bị chặn trên $D_1 \cup D_2$ và khả tích trên $D_1$ và trên $D_2$, thì
$$ \int_{D_1 \cup D_2} f = \int_{D_1} f + \int_{D_2} f . $$
Đặc biệt, $v(D_1 \cup D_2) = v(D_1) + v(D_2)$.
:::

::: proof
Mỗi điểm biên của $D_1 \cup D_2$ là một điểm biên của $D_1$ hoặc của $D_2$, nên $\partial(D_1 \cup D_2)$ nằm trong $\partial D_1 \cup \partial D_2$, tập có thể tích không. Đặt $D = D_1 \cup D_2$. Trên một hộp $Q$ chứa $D$,
$$ f_D = f_{D_1} + f_{D_2} - f_{D_1 \cap D_2} . $$
Hàm cuối cùng bị chặn và bằng không bên ngoài $D_1 \cap D_2$, một tập có thể tích không. Theo nhận xét sau @thm:mult-integrable-content-zero, nó khả tích với tích phân bằng 0. Quy tắc suy ra từ phần 1 của @thm:mult-integral-properties.
:::

::: lean prop:volume-additive
:::

Vậy hai miền chỉ gặp nhau dọc theo một đường cong có diện tích cộng lại, như ta mong đợi. Một hình vuông bị đường chéo cắt ra là hai tam giác, và mỗi tam giác có diện tích bằng nửa diện tích hình vuông.

::: pitfall pit:mult-not-jordan
Không phải mọi tập bị chặn đều đo được Jordan. Cho $D$ là tập các điểm của $[0, 1]^2$ có cả hai tọa độ hữu tỉ. Mỗi điểm của $[0, 1]^2$ là một điểm biên của $D$, nên $\partial D = [0, 1]^2$, tập có diện tích 1, không có thể tích không. Hàm $1_D$ là hàm của @pit:mult-bounded-needed, và nó không khả tích, nên $D$ không có diện tích theo nghĩa của chương này.
:::

::: remark rem:mult-measure-zero (Độ đo không)
Một tập $Z$ có độ đo không nếu với mỗi $\varepsilon > 0$ có đếm được các hộp $B_1, B_2, \dots$ phủ $Z$ với $\sum_j v(B_j) < \varepsilon$. Tập các số hữu tỉ trong $[0, 1]$ có độ đo không: liệt kê chúng thành $q_1, q_2, \dots$ và phủ $q_j$ bằng một khoảng độ dài $\varepsilon / 2^{j+1}$. Tập này không có thể tích không. Hợp của hữu hạn khoảng đóng là tập đóng, nên nếu nó chứa các số hữu tỉ của $[0, 1]$, nó chứa toàn bộ $[0, 1]$, và tổng các độ dài ít nhất bằng 1. Một tập compact có độ đo không thì có thể tích không, theo @thm:heine-borel và @rem:top-open-covers. Lebesgue đã chứng minh rằng một hàm bị chặn trên một hộp khả tích khi và chỉ khi các điểm gián đoạn của nó lập thành một tập có độ đo không. @thm:mult-integrable-content-zero là nửa tiêu chuẩn này mà ta cần.
:::

::: check chk:mult-content
1. Chứng minh rằng biên của tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ có thể tích không.
2. Cho $D = \{(x, y) : x^2 + y^2 \le 1\}$, và cho $f(x, y) = 1$ nếu $x^2 + y^2 < 1$ và $f(x, y) = 5$ trên đường tròn. Hàm $f$ có khả tích trên $D$ không? Giá trị 5 có làm thay đổi $\int_D f$ không?
:::
