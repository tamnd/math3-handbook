---
title: Bổ đề Poincaré
source: content/N2-multivariable-calculus/16-differential-forms/07-df-poincare.md
source_hash: "43d33c31"
translator: agent
reviewed_by: ""
---

Mỗi dạng khớp đều đóng. Mục này hỏi về chiều ngược lại. Câu trả lời phụ thuộc vào hình dạng của tập $U$, như với các trường đóng trong Chương 12.

## Một dạng đóng không khớp

Trên $U = \mathbb{R}^2 \setminus \{\mathbf{0}\}$, cho $d\theta$ là 1-dạng của trường góc của @def:angle-field:
$$ d\theta = \frac{-y \, dx + x \, dy}{x^2 + y^2} . $$ {#eq:df-angle-form}
Tên gọi nói rằng gần mỗi điểm, nó là vi phân của một góc cực $\theta$. Nó đóng: $d(d\theta) = \big( \partial_x \frac{x}{x^2 + y^2} + \partial_y \frac{y}{x^2 + y^2} \big) \, dx \wedge dy = 0$. Nó không khớp. Cho $c(t) = (\cos 2\pi t, \sin 2\pi t)$ là đường tròn đơn vị xem như một 1-lập phương kỳ dị. Khi đó $\int_c d\theta = \int_0^1 2\pi \, dt = 2\pi$. Nếu $d\theta = df$ với một hàm $f$ trên $U$, thì @thm:stokes-cube sẽ cho $\int_c df = f(c(1)) - f(c(0)) = 0$, vì $c(1) = c(0)$. Đây là @prop:angle-form-not-exact trong ngôn ngữ của các dạng. @fig:df-closed-not-exact vẽ $d\theta$ thành một chồng đường mức, như trong @fig:df-one-form-levels. Các đường mức là các tia xuất phát từ gốc tọa độ, và chúng không khớp lại với nhau thành các đường mức của một hàm duy nhất trên $U$.

::: figure fig:df-closed-not-exact {fig=n2-closed-not-exact width=0.55}
Dạng góc $d\theta$ trên mặt phẳng bỏ đi gốc tọa độ, được vẽ thành các tia $\theta = 2\pi j / 16$. Gần mỗi điểm, các tia là các đường mức của một góc cực. Đường tròn đơn vị cắt qua cả 16 tia, và $\int d\theta = 2\pi$ quanh nó. Một hàm $\theta$ nhận $d\theta$ làm vi phân sẽ tăng thêm $2\pi$ dọc theo đường tròn, nên nó sẽ nhảy ở đâu đó, chẳng hạn dọc theo tia nét đứt.
:::

## Tập hình sao

Nhắc lại từ @def:star-shaped rằng $U$ là hình sao đối với $\mathbf{c}$ nếu đoạn thẳng từ $\mathbf{c}$ đến mỗi điểm của $U$ nằm trong $U$. Dời $\mathbf{c}$ về gốc tọa độ. Với một $k$-dạng $\omega$ trên $U$ với $k \ge 1$, định nghĩa $(k - 1)$-dạng $K\omega$ bởi
$$ (K\omega)(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_{k-1}) = \int_0^1 t^{k-1} \, \omega(t\mathbf{x})(\mathbf{x}, \mathbf{v}_1, \dots, \mathbf{v}_{k-1}) \, dt . $$ {#eq:df-cone}
Với $k = 1$, $K\omega(\mathbf{x}) = \int_0^1 \omega(t\mathbf{x})(\mathbf{x}) \, dt$ là tích phân của $\omega$ dọc theo đoạn thẳng từ $\mathbf{0}$ đến $\mathbf{x}$, tức hàm thế của @eq:li-poincare. Với $k$ lớn hơn, có một hình ảnh, đó là phép dựng nón của @fig:df-star-shaped-homotopy. Cho $s$ là một $(k - 1)$-lập phương kỳ dị trong $U$, và cho $C(t, \mathbf{u}) = t \, s(\mathbf{u})$ là nón trên $s$ với đỉnh tại gốc tọa độ, một $k$-lập phương kỳ dị. Đạo hàm của $C$ biến $\mathbf{e}_1$ thành $s(\mathbf{u})$ và các vectơ cơ sở còn lại thành $t$ nhân với các đạo hàm riêng của $s$. Theo @eq:df-pullback-value, điều này cho $\int_s K\omega = \int_C \omega$. Vậy $K\omega$ đo một mảnh có số chiều $k - 1$ bằng tích phân của $\omega$ trên nón dựng trên mảnh đó.

::: figure fig:df-star-shaped-homotopy {fig=n2-star-shaped-homotopy width=0.6}
Một tập hình sao đối với gốc tọa độ, một đường cong $s$ bên trong nó, và nón $C(t, u) = t \, s(u)$ trên $s$, được lấp đầy bởi các đoạn thẳng từ gốc tọa độ đến các điểm của $s$. Toán tử $K$ của @eq:df-cone biến một 2-dạng $\omega$ thành 1-dạng có tích phân dọc theo $s$ bằng tích phân của $\omega$ trên nón.
:::

::: theorem thm:poincare-lemma-forms (Bổ đề Poincaré) {lean="none: chứng minh cần lấy đạo hàm dưới dấu tích phân cho toán tử K, và chứng minh này dài"}
Cho $U \subseteq \mathbb{R}^n$ là tập mở và hình sao đối với $\mathbf{0}$, và cho $\omega$ là một $k$-dạng trên $U$ với $k \ge 1$. Khi đó
$$ \omega = d(K\omega) + K(d\omega) . $$ {#eq:df-homotopy-formula}
Đặc biệt, mỗi $k$-dạng đóng trên $U$ là khớp: $\omega = d(K\omega)$.
:::

Ta không chứng minh công thức này ở đây. Với $k = 1$, nó là @thm:poincare-lemma của Chương 12, và @exr:df-poincare-one viết lại chứng minh đó bằng các dạng. Trường hợp $k$ tổng quát là @exr:df-poincare-k. Chứng minh lấy đạo hàm dưới dấu tích phân trong @eq:df-cone, như trong Chương 12, và việc mới duy nhất là theo dõi các dấu.

Trong $\mathbb{R}^3$, với bảng đối chiếu của @fig:df-forms-table, bổ đề cho ba phát biểu trên một tập mở hình sao. Một trường có rot bằng $\mathbf{0}$ là một gradient. Một trường có độ phân kỳ bằng 0 là rot của một trường, tức thế vectơ của nó, điều này mở rộng @prop:sg-vector-potential từ các hình hộp sang các tập hình sao. Mỗi hàm là độ phân kỳ của một trường, vì mỗi 3-dạng trên $\mathbb{R}^3$ đều đóng.

## Các lỗ nằm ở đâu

Trên một tập không phải hình sao, một dạng đóng không nhất thiết là khớp. Dạng góc cho thấy điều này với mặt phẳng bỏ đi một điểm. Trong $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, dạng thông lượng của trường nghịch đảo bình phương $\mathbf{x} / \lVert \mathbf{x} \rVert^3$ là đóng, vì trường có độ phân kỳ bằng 0. Nhưng thông lượng của nó qua mặt cầu đơn vị là $4\pi$ (@ex:surf-inverse-square), và @exr:df-sphere-not-exact chỉ ra rằng nó không khớp. Các $k$-dạng đóng modulo các $k$-dạng khớp trên một tập đo các lỗ có số chiều $k$ của tập đó. Tập G4 Đa tạp xây dựng trên ý tưởng này: nó định nghĩa các dạng trên các không gian cong, chứng minh định lý Stokes cho các đa tạp có biên, và tính các không gian dạng này cho các mặt cầu và các mặt xuyến.

::: check chk:df-poincare
1. Cho $\omega = dx \wedge dy$ trên $\mathbb{R}^2$. Dùng @eq:df-cone để tính $K\omega$, và kiểm tra rằng $d(K\omega) = \omega$.
2. Cho $U$ là mặt phẳng bỏ đi nửa đường thẳng đóng $\{(x, 0) : x \le 0\}$. $d\theta$ có khớp trên $U$ không? Hãy cho một hàm $f$ với $df = d\theta$ trên $U$, hoặc một lý do.
:::
