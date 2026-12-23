---
title: Tính ổn định
source: content/N5-complex-analysis/07-argument-principle/07-argp-stability.md
source_hash: "87661906"
translator: agent
reviewed_by: ""
---

Phương trình vi phân tuyến tính $y''' + a y'' + b y' + c y = 0$ có các nghiệm $e^{\lambda t}$ với mỗi nghiệm $\lambda$ của $p(z) = z^3 + a z^2 + b z + c$. Mọi nghiệm của phương trình tiến tới $0$ khi $t \to \infty$ đúng khi mọi nghiệm của đa thức có phần thực âm. Các kỹ sư gọi một đa thức như vậy là ổn định. Nguyên lý acgumen quyết định tính ổn định từ các giá trị của $p$ trên trục ảo, mà không cần tính các nghiệm.

## Độ biến thiên của acgumen dọc trục ảo

::: proposition prop:argp-imaginary-axis (Acgumen dọc trục ảo) {lean="none: needs a continuous argument along the axis and a sum over the zeros; the proof is long"}
Cho $p$ là một đa thức bậc $n$ không có không điểm trên trục ảo, với $L$ không điểm trong nửa mặt phẳng trái và $R$ không điểm trong nửa mặt phẳng phải, đếm theo cấp của chúng. Khi $y$ chạy từ $-\infty$ đến $\infty$, một acgumen liên tục của $p(iy)$ tăng thêm $\pi (L - R)$.
:::

::: proof
Viết $p(z) = c \prod_j (z - z_j)$. Acgumen của một tích là tổng các acgumen, nên chỉ cần xét một nhân tử $iy - z_j$ với $z_j = x_j + i y_j$. Phần thực của nó là $-x_j$, có dấu cố định. Nếu $x_j < 0$, điểm $iy - z_j$ di chuyển lên trên dọc đường thẳng đứng $\operatorname{Re} = -x_j > 0$, từ hướng $-i$ đến hướng $i$, và acgumen của nó tăng thêm $\pi$. Nếu $x_j > 0$, đường thẳng nằm bên trái $0$, và acgumen giảm đi $\pi$.
:::

Mệnh đề này là nguyên lý acgumen trên nửa đĩa $\{ |z| < \rho, \operatorname{Re} z < 0 \}$ trong giới hạn $\rho \to \infty$: trên nửa đường tròn lớn acgumen của $p$ thay đổi khoảng $n\pi$. Vậy một đa thức bậc $n$ là ổn định khi acgumen của $p(iy)$ tăng thêm $n \pi$, giá trị lớn nhất có thể. Khi đó ảnh của trục ảo phải quay ngược chiều kim đồng hồ quanh $0$ nhanh nhất có thể.

::: example ex:argp-two-cubics (Một đa thức bậc ba ổn định và một đa thức không ổn định)
Đa thức bậc ba $p(z) = z^3 + 2z^2 + 2z + 1 = (z + 1)(z^2 + z + 1)$ có các không điểm $-1$ và $(-1 \pm i\sqrt 3)/2$, tất cả đều nằm trong nửa mặt phẳng trái. Trên trục, $p(iy) = (1 - 2y^2) + i (2y - y^3)$. Đa thức bậc ba $q(z) = z^3 + z^2 + z + 2$ có một không điểm gần $-1.35$ và hai không điểm có phần thực $0.18$. Trên trục, $q(iy) = (2 - y^2) + i (y - y^3)$. @fig:argp-nyquist cho thấy hai đường cong ảnh. Acgumen của $p(iy)$ tăng thêm $3\pi$ còn acgumen của $q(iy)$ tăng thêm $\pi (1 - 2) = -\pi$.
:::

::: figure fig:argp-nyquist {fig=n5-argp-nyquist width=1}
(a) Đường cong $p(iy)$, $-1.6 \le y \le 1.6$, của đa thức bậc ba ổn định $p(z) = z^3 + 2z^2 + 2z + 1$. Nó đi qua $0$ theo chiều ngược chiều kim đồng hồ. (b) Đường cong $q(iy)$ của $q(z) = z^3 + z^2 + z + 2$, đa thức có hai không điểm trong nửa mặt phẳng phải. Nó đi qua $0$ theo chiều kim đồng hồ.
:::

Với đa thức bậc ba ổn định, các không điểm của phần thực $1 - 2y^2$ và của phần ảo $2y - y^3$ xen kẽ nhau dọc trục: $y = 0$, $y^2 = 1/2$, $y^2 = 2$. Mỗi lần đường cong cắt một trục, nó đi sang góc phần tư tiếp theo theo thứ tự ngược chiều kim đồng hồ. Với $q$, các không điểm $y^2 = 2$ của phần thực và $y^2 = 1$ của phần ảo đến theo thứ tự sai. Với đa thức bậc ba $z^3 + a z^2 + b z + c$ có hệ số thực, phần thực $c - a y^2$ triệt tiêu tại $y^2 = c/a$ và phần ảo $by - y^3$ triệt tiêu tại $y = 0$ và $y^2 = b$. Thứ tự đúng cần $0 < c/a < b$, điều này cho quy tắc cổ điển: đa thức bậc ba ổn định đúng khi $a$, $b$ và $c$ dương và $ab > c$.

## Tiêu chuẩn Routh và Hurwitz

Với một đa thức thực $p(z) = a_0 z^n + a_1 z^{n - 1} + \dots + a_n$ với $a_0 > 0$, ma trận Hurwitz là ma trận $n \times n$ $H$ với các phần tử $h_{ij} = a_{2j - i}$, trong đó $a_k = 0$ khi $k < 0$ và khi $k > n$. Với $n = 3$,
$$ H = \begin{pmatrix} a_1 & a_3 & 0 \\ a_0 & a_2 & 0 \\ 0 & a_1 & a_3 \end{pmatrix} . $$

::: theorem thm:argp-routh-hurwitz (Tiêu chuẩn Routh-Hurwitz, chỉ phát biểu) {lean="none: the criterion of Routh and Hurwitz is not in Mathlib; the book gives no proof"}
Một đa thức thực $p(z) = a_0 z^n + \dots + a_n$ với $a_0 > 0$ có mọi không điểm nằm trong nửa mặt phẳng trái khi và chỉ khi các định thức con chính góc $\Delta_1, \dots, \Delta_n$ của ma trận Hurwitz của nó đều dương.
:::

Với đa thức bậc ba, $\Delta_1 = a_1$, $\Delta_2 = a_1 a_2 - a_0 a_3$ và $\Delta_3 = a_3 \Delta_2$. Với $a_0 = 1$ ba điều kiện nói rằng $a_1 > 0$, $a_1 a_2 > a_3$ và $a_3 > 0$, chính là quy tắc ở trên. Với $p$ trong @ex:argp-two-cubics, $\Delta = (2, 3, 3)$; với $q$, $\Delta_2 = 1 - 2 < 0$. Chứng minh đếm độ biến thiên của acgumen của $p(iy)$ qua các không điểm của phần thực và phần ảo của nó, bằng một dãy Sturm. Phần ghi chú trình bày lịch sử.

## Tiêu chuẩn Nyquist

Trong một vòng phản hồi, một bộ khuếch đại với hệ số khuếch đại $G(s)$, một hàm hữu tỉ, đưa đầu ra của nó trở lại đầu vào. Vòng này ổn định khi $1 + G$ không có không điểm trong nửa mặt phẳng phải đóng. Nguyên lý acgumen trên các nửa đĩa lớn đưa điều này về một hình vẽ.

::: theorem thm:argp-nyquist (Tiêu chuẩn Nyquist, chỉ phát biểu) {lean="none: the criterion of Nyquist is not in Mathlib; the book gives no proof"}
Cho $G$ là một hàm hữu tỉ không có cực điểm trong $\operatorname{Re} s \ge 0$, có giới hạn hữu hạn tại $\infty$ khác $-1$. Khi đó $1 + G$ không có không điểm trong $\operatorname{Re} s \ge 0$ khi và chỉ khi đường cong đóng $G(iy)$, $-\infty \le y \le \infty$, không đi qua $-1$ và không quấn quanh $-1$.
:::

Đường cong $G(iy)$ là đáp ứng tần số của vòng hở, đại lượng mà một kỹ sư có thể đo được mà không cần công thức cho $G$.

::: check chk:argp-stability
1. $z^3 + 3z^2 + 3z + 1$ có ổn định không? Còn $z^3 + z^2 + 2z + 3$ thì sao?
2. Dùng @prop:argp-imaginary-axis để chứng tỏ rằng $z^2 + bz + c$ với $b$ và $c$ thực là ổn định đúng khi $b > 0$ và $c > 0$.
3. Với những giá trị thực nào của $k$ thì $z^3 + 2z^2 + 3z + k$ ổn định?
:::
