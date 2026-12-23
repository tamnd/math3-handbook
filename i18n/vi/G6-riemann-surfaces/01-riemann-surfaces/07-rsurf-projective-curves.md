---
title: Đường cong phẳng xạ ảnh trơn
source: content/G6-riemann-surfaces/01-riemann-surfaces/07-rsurf-projective-curves.md
source_hash: "b50d6786"
translator: agent
reviewed_by: ""
---

Một đường cong afin không bao giờ compact, vì nó chạy ra vô cùng. Mặt phẳng xạ ảnh thêm vào $\mathbb{C}^2$ một đường thẳng ở vô cực, và bao đóng của một đường cong trong đó thêm vào hữu hạn điểm. Mục này chứng tỏ rằng kết quả là compact khi nó không có điểm kỳ dị, và các thành phần của nó là các mặt Riemann compact. Chương 2 chứng tỏ rằng nó liên thông. Theo cách này ta tìm được hai trong các mặt xuyên suốt, và đóng $y^2 = x^5 - 1$ lại bằng một bản đồ thứ hai.

## Mặt phẳng xạ ảnh

Mặt phẳng xạ ảnh $\mathbb{P}^2$ là [[complex-projective-space|không gian xạ ảnh phức]] $\mathbb{C}P^2$ của G5, không gian các đường thẳng phức qua $0$ trong $\mathbb{C}^3$. Đường thẳng qua $(x, y, z) \neq 0$ được viết là $(x : y : z)$, nên $(x : y : z) = (\lambda x : \lambda y : \lambda z)$ với $\lambda \neq 0$. Đó là các [[homogeneous-coordinates|tọa độ thuần nhất]] của điểm. Đây là một không gian Hausdorff compact có cơ sở đếm được, một thương của mặt cầu đơn vị $S^5$. Nó được phủ bởi ba tập mở $U_x$, $U_y$ và $U_z$, trên đó một tọa độ khác $0$. Trên $U_z$, ánh xạ $(x : y : z) \mapsto (x/z, y/z)$ là một phép đồng phôi lên $\mathbb{C}^2$, phần afin, và đường thẳng $z = 0$ là đường thẳng ở vô cực. Tương tự, $\mathbb{P}^1$ là không gian các đường thẳng trong $\mathbb{C}^2$. Điểm $(t : 1)$ của nó là số $t$ của @ex:rsurf-sphere, và $(1 : 0)$ là $\infty$.

Một đa thức thuần nhất $F(x, y, z)$ bậc $d$ thỏa $F(\lambda x, \lambda y, \lambda z) = \lambda^d F(x, y, z)$. Vậy tập không điểm $C = \{ F = 0 \}$ trong $\mathbb{P}^2$ được xác định tốt. Lấy đạo hàm đồng nhất thức này theo $\lambda$ tại $\lambda = 1$ cho đồng nhất thức Euler [@euler1755],
$$ x F_x + y F_y + z F_z = d \, F . $$ {#eq:rsurf-euler}

::: definition def:rsurf-projective-curve (Đường cong phẳng xạ ảnh trơn)
Cho $F(x, y, z)$ là một đa thức thuần nhất bậc $d \ge 1$, và cho $C$ là tập không điểm của nó trong $\mathbb{P}^2$. Tập $C$ là một **đường cong phẳng xạ ảnh trơn** nếu $F_x$, $F_y$ và $F_z$ không có không điểm chung trong $\mathbb{C}^3 \setminus \{ 0 \}$.
:::

::: lean def:rsurf-projective-curve
:::

Theo @eq:rsurf-euler, một không điểm chung của ba đạo hàm riêng là một không điểm của $F$. Vậy điều kiện nói rằng $C$ không có điểm kỳ dị.

::: theorem thm:rsurf-projective-curve (Các thành phần của đường cong xạ ảnh trơn là mặt Riemann compact) {lean="none: Mathlib không có cấu trúc đa tạp phức trên không gian xạ ảnh hay trên một đường cong trơn trong đó"}
Cho $C$ là một đường cong phẳng xạ ảnh trơn cho bởi $F$ bậc $d$.

1. Trong các tọa độ afin $(x, y)$ của $U_z$, tập $C \cap U_z$ là tập không điểm của $f(x, y) = F(x, y, 1)$. Đó là một đường cong phẳng afin trơn, hoặc là tập rỗng nếu $f$ là hằng. Điều tương tự đúng với $U_x$ và $U_y$.
2. Các bản đồ của ba đường cong afin này tạo thành một tập bản đồ chỉnh hình trên $C$, và $C$ compact. Với tập bản đồ đó, mỗi thành phần liên thông của $C$ là một mặt Riemann compact.
:::

::: proof
Phần 1. Ta có $f_x(a, b) = F_x(a, b, 1)$ và $f_y(a, b) = F_y(a, b, 1)$. Nếu $(a, b)$ là một không điểm chung của $f$, $f_x$ và $f_y$, thì @eq:rsurf-euler tại $(a, b, 1)$ sẽ cho $F_z(a, b, 1) = d F(a, b, 1) - a F_x - b F_y = 0$. Khi đó $(a : b : 1)$ sẽ là một không điểm chung của ba đạo hàm riêng, điều đã bị loại trừ. Vậy $f$ xác định một đường cong phẳng afin trơn, trừ khi nó là hằng.

Phần 2. Theo @thm:rsurf-affine-curve, mỗi bản đồ của tập bản đồ là thu hẹp của một trong sáu tỉ số $x/z$, $y/z$, $y/x$, $z/x$, $x/y$ và $z/y$ lên một tập mở của $C$. Mỗi tỉ số $u/v$ chỉnh hình trên $C \cap \{ v \neq 0 \}$. Ví dụ, trong một bản đồ của $C \cap U_z$, tỉ số $y/x$ là thương của các hàm chỉnh hình $y/z$ và $x/z$, với hàm thứ hai khác $0$. Điều tương tự đúng trong các bản đồ của hai phần afin còn lại. Vậy các ánh xạ chuyển, mỗi ánh xạ biểu diễn một tỉ số theo một tỉ số khác, là chỉnh hình. Tập $C$ đóng trong $\mathbb{P}^2$, vì nghịch ảnh của nó trong $\mathbb{C}^3 \setminus \{ 0 \}$ là tập đóng. Vậy nó compact, Hausdorff và có cơ sở đếm được, và các thành phần của nó là các mặt Riemann compact.
:::

Thật ra một đường cong phẳng xạ ảnh trơn luôn liên thông, nên nó là một mặt Riemann compact. Chứng minh điều này cần nhiều hơn những gì ta đang có. @exr:rsurf-irreducible chứng tỏ rằng $F$ bất khả quy, và Chương 2 dựng mặt của một đa thức bất khả quy và chứng tỏ rằng nó liên thông. Với các đường cong Fermat, @exr:rsurf-fermat cho một chứng minh trực tiếp.

## Các đường cong Fermat và đường bậc bốn Klein

**Đường cong Fermat** bậc $d \ge 1$ là $x^d + y^d = z^d$, và **đường bậc bốn Klein** là $x^3 y + y^3 z + z^3 x = 0$, đường cong mà Klein nghiên cứu năm 1879 vì nhóm đối xứng lớn của nó [@klein1879].

::: proposition prop:rsurf-fermat-klein-smooth (Các đường cong Fermat và đường bậc bốn Klein là trơn)
Các đường cong Fermat và đường bậc bốn Klein là các đường cong phẳng xạ ảnh trơn.
:::

::: proof
Với đường cong Fermat, các đạo hàm riêng là $d x^{d-1}$, $d y^{d-1}$ và $-d z^{d-1}$, có không điểm chung duy nhất là $0$. Với đường bậc bốn Klein $F$, các đạo hàm riêng là
$$ F_x = 3 x^2 y + z^3 , \qquad F_y = x^3 + 3 y^2 z , \qquad F_z = y^3 + 3 z^2 x . $$
Cho $(x, y, z)$ là một không điểm chung. Nếu $x = 0$ thì $F_x = z^3$ cho $z = 0$, rồi $F_z = y^3$ cho $y = 0$. Các phương trình bất biến qua phép dịch vòng $x \mapsto y \mapsto z \mapsto x$, nên $y = 0$ hoặc $z = 0$ cũng dẫn tới $0$ theo cùng cách. Nếu $xyz \neq 0$ thì $z^3 = -3 x^2 y$, $x^3 = -3 y^2 z$ và $y^3 = -3 z^2 x$. Nhân lại cho $(xyz)^3 = -27 (xyz)^3$, nên $28 (xyz)^3 = 0$, mâu thuẫn.
:::

::: lean prop:rsurf-fermat-klein-smooth
:::

Trên trường $\mathbb{F}_p$ có $p$ phần tử, cùng chứng minh đó đúng khi $28 \neq 0$, nghĩa là khi $p \neq 2, 7$. Với $p = 7$ chứng minh không còn đúng, và đường bậc bốn Klein có điểm kỳ dị $(1 : 2 : 4)$ trên $\mathbb{F}_7$: tại đó $F = 98$, $F_x = 70$, $F_y = 49$ và $F_z = 56$, tất cả đều chia hết cho $7$. Vì $\mathbb{P}^2(\mathbb{F}_p)$ có $p^2 + p + 1$ điểm, máy tính tìm được những điểm như vậy bằng cách duyệt.

::: algorithm alg:rsurf-singular (Điểm và điểm kỳ dị trên một trường hữu hạn)
1. đầu vào: một đa thức thuần nhất $F(x, y, z)$ có hệ số nguyên và một số nguyên tố $p$.
2. Liệt kê mỗi điểm của $\mathbb{P}^2(\mathbb{F}_p)$ đúng một lần, dưới dạng $(a : b : 1)$, $(a : 1 : 0)$ và $(1 : 0 : 0)$ với $a, b \in \mathbb{F}_p$.
3. Với mỗi điểm, tính $F$, $F_x$, $F_y$ và $F_z$ modulo $p$.
4. Giữ lại các điểm có $F = 0$, và trong số đó các điểm mà tại đó ba đạo hàm riêng triệt tiêu.
5. trả về số điểm của $C$ trên $\mathbb{F}_p$ và danh sách các điểm kỳ dị.
:::

::: lean alg:rsurf-singular
:::

Gói Go `continuation` thực hiện @alg:rsurf-singular. Với đường bậc bốn Klein, nó tìm được $3$, $4$, $6$ và $8$ điểm trên $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ và $\mathbb{F}_7$. Nó không tìm thấy điểm kỳ dị nào trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, và tìm được một điểm kỳ dị duy nhất $(1 : 2 : 4)$ trên $\mathbb{F}_7$. @fig:rsurf-fermat và @fig:rsurf-klein vẽ các điểm thực của các đường cong trong bản đồ $z = 1$.

::: figure fig:rsurf-fermat {fig=g6-rsurf-fermat width=0.95}
Các điểm thực của các đường cong Fermat trong bản đồ $z = 1$. (a) Đường bậc ba $x^3 + y^3 = 1$, tiến gần đường thẳng $x + y = 0$ ở cả hai đầu, theo hướng của điểm thực duy nhất $(1 : -1 : 0)$ của nó ở vô cực. (b) Đường bậc bốn $x^4 + y^4 = 1$, một ôvan khép kín không có điểm thực nào ở vô cực.
:::

::: figure fig:rsurf-klein {fig=g6-rsurf-klein width=0.6}
Các điểm thực của đường bậc bốn Klein trong bản đồ $z = 1$, tức đường cong $x^3 y + y^3 + x = 0$. Nó có hai nhánh, một nhánh đi qua $(0, 0)$. Các đầu với $y \to 0$ đi tới điểm $(1 : 0 : 0)$ của nó ở vô cực, và các đầu với $|y| \to \infty$ đi tới $(0 : 1 : 0)$.
:::

## Đóng y² = x⁵ − 1 lại

Bao đóng của $y^2 = x^5 - 1$ trong $\mathbb{P}^2$ là $y^2 z^3 = x^5 - z^5$, với một điểm duy nhất $(0 : 1 : 0)$ ở vô cực. Trong bản đồ $y = 1$ gần điểm đó, phương trình là $z^3 = x^5 - z^5$, có mọi đạo hàm riêng triệt tiêu tại $(0, 0)$. Vậy bao đóng kỳ dị tại đó, và Chương 8 đo mức độ kỳ dị của nó. Một bản đồ thứ hai tránh được vấn đề này. Đặt
$$ u = \frac{1}{x} , \qquad v = \frac{y}{x^3} , \qquad v^2 = \frac{x^5 - 1}{x^6} = u - u^6 . $$ {#eq:rsurf-second-chart}
Đường cong $v^2 = u - u^6$ lại có dạng của @prop:rsurf-hyperelliptic-chart, vì $u - u^6$ có sáu nghiệm phân biệt là $0$ và các căn bậc năm của đơn vị. Dán $y^2 = x^5 - 1$ bỏ đi các điểm với $x = 0$ với $v^2 = u - u^6$ bỏ đi các điểm với $u = 0$, bằng ánh xạ song chỉnh hình $(x, y) \mapsto (1/x, y/x^3)$. Ánh xạ ngược của nó là $(u, v) \mapsto (1/u, v/u^3)$. Kết quả là $y^2 = x^5 - 1$ cùng với một điểm $(u, v) = (0, 0)$ thêm vào phía trên $x = \infty$, khớp với việc hai giá trị của $y$ đổi chỗ dọc một đường đóng lớn ở Mục 1.6. Kết quả này compact, vì là hợp của các phần $|x| \le 1$ và $|u| \le 1$, đều đóng và bị chặn. Nó Hausdorff theo @exr:rsurf-infinity. Theo @prop:rsurf-hyperelliptic-chart cả hai đường cong đều liên thông, và một mặt liên thông bỏ đi hữu hạn điểm vẫn liên thông. Hai mảnh chồng lên nhau, nên kết quả liên thông. Nó có cơ sở đếm được, vì là hợp của hai tập mở có cơ sở đếm được. Vậy nó là một mặt Riemann compact, mà ta tiếp tục gọi là $y^2 = x^5 - 1$.

::: check chk:rsurf-projective-curves
1. Tìm các điểm ở vô cực của đường cong Fermat bậc $d$, và của đường bậc bốn Klein.
2. Chứng tỏ rằng đường cônic $xy = z^2$ trơn, và $t \mapsto (t^2 : 1 : t)$, với $\infty \mapsto (1 : 0 : 0)$, là một song ánh từ $\mathbb{P}^1$ lên đường cônic đó.
3. Đếm các điểm của đường bậc ba Fermat $x^3 + y^3 = z^3$ trên $\mathbb{F}_2$.
:::
