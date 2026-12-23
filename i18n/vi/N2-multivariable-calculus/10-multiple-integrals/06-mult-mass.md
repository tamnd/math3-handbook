---
title: Diện tích, thể tích và khối lượng
source: content/N2-multivariable-calculus/10-multiple-integrals/06-mult-mass.md
source_hash: "fab94364"
translator: agent
reviewed_by: ""
---

Tích phân trên một miền cộng lại các đóng góp nhỏ $f(\mathbf{x}) \, v(R)$, mỗi đóng góp ứng với một hộp nhỏ $R$. Mỗi đại lượng được xây dựng theo cách này từ các mảnh nhỏ là một tích phân. Với $f = 1$ ta được diện tích của một miền phẳng hay thể tích của một vật thể. Với $f$ là một mật độ ta được một khối lượng.

Cho một tấm mỏng lấp đầy một miền $D$ của mặt phẳng, và cho $\rho(x, y) > 0$ là mật độ của nó, tức là khối lượng trên một đơn vị diện tích. Một hình chữ nhật nhỏ $R$ quanh điểm $(x, y)$ có khối lượng gần bằng $\rho(x, y) \, v(R)$. Tổng các khối lượng này là một tổng Riemann của $\rho$, nên khối lượng của tấm là $m = \iint_D \rho \, dA$. Điều tương tự đúng với một vật thể trong $\mathbb{R}^3$, với khối lượng trên một đơn vị thể tích.

## Khối tâm

Một tấm đặt trên đầu một cây kim mà không rơi khi cây kim nằm dưới khối tâm của nó. Với hai khối lượng $m_1$ và $m_2$ tại các điểm $x_1$ và $x_2$ của một thanh, điểm cân bằng $\bar x$ thỏa mãn $m_1 (x_1 - \bar x) + m_2 (x_2 - \bar x) = 0$, nên $\bar x = (m_1 x_1 + m_2 x_2)/(m_1 + m_2)$. Với một tấm, tổng trở thành một tích phân.

::: definition def:centre-of-mass (Khối tâm)
Cho $D \subseteq \mathbb{R}^n$ đo được Jordan với $v(D) > 0$, và cho $\rho$ liên tục và dương trên bao đóng của $D$. Khối lượng của $D$ với mật độ $\rho$ là $m = \int_D \rho$. **Khối tâm** của $D$ là điểm $\bar{\mathbf{x}}$ có các tọa độ
$$ \bar x_i = \frac{1}{m} \int_D x_i \, \rho(\mathbf{x}) \, d\mathbf{x} , \qquad i = 1, \dots, n . $$
Khi $\rho$ là hằng số, $\bar{\mathbf{x}}$ không phụ thuộc vào $\rho$, và nó là trọng tâm của $D$.
:::

::: lean def:centre-of-mass
:::

Định nghĩa nói rằng $\int_D (x_i - \bar x_i) \rho(\mathbf{x}) \, d\mathbf{x} = 0$ với mỗi $i$: tấm cân bằng trên mỗi đường thẳng qua $\bar{\mathbf{x}}$ song song với một trục. Tích phân $\int_D x_i \rho$ là mômen của tấm đối với mặt phẳng $x_i = 0$. Trọng tâm là một giá trị trung bình: $\bar x_i$ là giá trị trung bình $\frac{1}{v(D)} \int_D x_i$ của tọa độ $x_i$ trên $D$.

Tính đối xứng giúp tiết kiệm công sức. Giả sử $D$ và $\rho$ không thay đổi qua phép đối xứng $x_1 \mapsto -x_1$. Khi đó các đóng góp của $\mathbf{x}$ và của điểm đối xứng với nó vào $\int_D x_1 \rho$ triệt tiêu nhau, nên $\bar x_1 = 0$. Với một miền loại 2, đây là sự kiện tích phân của một hàm lẻ trên $[-q, q]$ bằng 0, áp dụng cho tích phân trong.

::: example ex:mult-half-disc (Khối tâm của nửa hình tròn)
Cho $D = \{(x, y) : x^2 + y^2 \le 1, \ y \ge 0\}$ với mật độ hằng 1. Diện tích của nó là $\pi/2$, một nửa diện tích của hình tròn đơn vị. Nó đối xứng qua $x \mapsto -x$, nên $\bar x = 0$. Nó là miền loại 1 với $g = 0$ và $h(x) = \sqrt{1 - x^2}$, nên
$$ \iint_D y \, dA = \int_{-1}^1 \Big( \int_0^{\sqrt{1 - x^2}} y \, dy \Big) dx = \int_{-1}^1 \frac{1 - x^2}{2} \, dx = \frac23 . $$
Do đó $\bar y = \frac{2/3}{\pi/2} = \frac{4}{3\pi} \approx 0.424$. Trọng tâm nằm thấp hơn độ cao giữa $\frac12$ của nửa hình tròn, vì nửa hình tròn rộng hơn ở gần đáy, như @fig:mult-centre-of-mass cho thấy.
:::

::: figure fig:mult-centre-of-mass {fig=n2-centre-of-mass width=0.5}
Nửa hình tròn $x^2 + y^2 \le 1$, $y \ge 0$, và trọng tâm $(0, 4/(3\pi)) \approx (0, 0.424)$ của nó. Một tấm có hình dạng này cân bằng trên một lưỡi dao đặt dọc theo đường nét đứt.
:::

## Mômen quán tính

Một vật quay quanh một trục chống lại sự thay đổi tốc độ quay của nó. Một mảnh nhỏ khối lượng $\rho \, v(R)$ ở khoảng cách $r$ tới trục chuyển động với tốc độ $r\omega$ khi vật quay với tốc độ góc $\omega$, nên động năng của nó là $\frac12 \rho \, v(R) \, r^2 \omega^2$. Cộng theo các mảnh ta được $\frac12 I \omega^2$, trong đó $I$ là tích phân sau.

::: definition def:moment-of-inertia (Mômen quán tính)
Cho $D$ và $\rho$ như trong @def:centre-of-mass, và cho $r(\mathbf{x})$ là khoảng cách từ $\mathbf{x}$ tới một đường thẳng cố định, gọi là trục. **Mômen quán tính** của $D$ đối với trục là
$$ I = \int_D r(\mathbf{x})^2 \, \rho(\mathbf{x}) \, d\mathbf{x} . $$
:::

::: lean def:moment-of-inertia
:::

Với một tấm trong mặt phẳng $xy$ và trục đi qua gốc tọa độ vuông góc với tấm, $r^2 = x^2 + y^2$.

::: example ex:mult-rectangle-inertia (Một tấm hình chữ nhật)
Cho $D = [-a, a] \times [-b, b]$ với mật độ 1, nên khối lượng là $m = 4ab$. Đối với trục đi qua tâm và vuông góc với tấm,
$$ I = \iint_D (x^2 + y^2) \, dA = 2b \int_{-a}^a x^2 \, dx + 2a \int_{-b}^b y^2 \, dy = \frac{4ab}{3} (a^2 + b^2) = \frac{m}{3} (a^2 + b^2) . $$
Với một tấm hình vuông có $a = b$, $I = \frac23 m a^2$.
:::

::: check chk:mult-mass
1. Tìm trọng tâm của tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$.
2. Một tấm hình vuông $[0, 1]^2$ có mật độ $\rho(x, y) = x + y$. Tìm khối lượng và khối tâm của nó.
:::
