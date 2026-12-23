---
title: Đường cong phẳng afin trơn
source: content/G6-riemann-surfaces/01-riemann-surfaces/06-rsurf-affine-curves.md
source_hash: "87d518c5"
translator: agent
reviewed_by: ""
---

Mặt của $\sqrt{z}$ là tập $w^2 = z$ trong $\mathbb{C}^2$. Còn nhiều mặt khác nảy sinh theo cùng cách đó, như các tập không điểm của đa thức hai biến. Mục này chứng tỏ rằng khi không có điểm kỳ dị, mỗi thành phần liên thông của một tập không điểm như vậy là một mặt Riemann, và nghiên cứu các đường cong $y^2 = h(x)$.

## Đường cong không có điểm kỳ dị

::: definition def:rsurf-affine-curve (Đường cong phẳng afin trơn)
Cho $F \in \mathbb{C}[x, y]$ là một đa thức khác hằng, và cho $C = \{ (x, y) \in \mathbb{C}^2 : F(x, y) = 0 \}$. Một điểm của $C$ là điểm kỳ dị nếu cả $F_x$ và $F_y$ đều triệt tiêu tại đó. Tập $C$ là một **đường cong phẳng afin trơn** nếu nó không có điểm kỳ dị, nghĩa là nếu $F$, $F_x$ và $F_y$ không có không điểm chung trong $\mathbb{C}^2$.
:::

::: lean def:rsurf-affine-curve
:::

Parabol $y = x^2$ và đường tròn $x^2 + y^2 = 1$ là trơn. Đường cong $y^2 = x^3$ có một điểm kỳ dị tại $(0, 0)$, một điểm lùi, và $y^2 = x^2 (x + 1)$ có một điểm kỳ dị tại $(0, 0)$, một điểm nút. Một đường cong không rỗng: nếu $F$ có bậc $m \ge 1$ theo $y$ thì với hầu hết các giá trị của $x$, đa thức $F(x, y)$ có một nghiệm $y$. Nếu $m = 0$, hãy đổi chỗ $x$ và $y$.

::: theorem thm:rsurf-affine-curve (Các thành phần của đường cong afin trơn là mặt Riemann) {lean="none: Mathlib không có cấu trúc đa tạp phức trên một đường cong phẳng afin trơn, và các bản đồ của nó theo định lý hàm ẩn là một cách dựng dài"}
Cho $C$ là một đường cong phẳng afin trơn, cho bởi $F$, và cho $(a, b) \in C$.

1. Nếu $F_y(a, b) \neq 0$ thì có một đĩa $D$ quanh $a$, một lân cận $W$ của $(a, b)$ trong $\mathbb{C}^2$ và một hàm chỉnh hình $g \colon D \to \mathbb{C}$ sao cho $C \cap W$ là đồ thị của $g$. Hơn nữa, $g' = -F_x / F_y$ trên đồ thị. Ánh xạ $(x, y) \mapsto x$ là một bản đồ phức trên $C \cap W$.
2. Nếu $F_x(a, b) \neq 0$ thì điều tương tự đúng khi đổi chỗ $x$ và $y$.
3. Các bản đồ của phần 1 và 2 tạo thành một tập bản đồ chỉnh hình trên $C$. Với tập bản đồ đó, mỗi thành phần liên thông của $C$ là một mặt Riemann, trên đó $x$ và $y$ là các hàm chỉnh hình.
:::

::: proof
Phần 1. Viết $x = x_1 + i x_2$, $y = y_1 + i y_2$ và $F = u + i v$, để $F$ trở thành một ánh xạ trơn $\mathbb{R}^4 \to \mathbb{R}^2$. Theo các phương trình Cauchy-Riemann theo từng biến, đạo hàm của $F$ theo các biến $(y_1, y_2)$ là ma trận của phép nhân với số phức $F_y = \alpha + i \beta$,
$$ B = \begin{pmatrix} \alpha & -\beta \\ \beta & \alpha \end{pmatrix} , \qquad \det B = \alpha^2 + \beta^2 = |F_y|^2 . $$
Tương tự, đạo hàm $A$ theo $(x_1, x_2)$ là phép nhân với $F_x$. Tại $(a, b)$ ma trận $B$ khả nghịch. Theo @thm:implicit-function, có các tập mở $D \ni a$ và $W \ni (a, b)$ cùng một hàm trơn $g$ trên $D$ sao cho $C \cap W$ là đồ thị của $g$, và $Dg = -B^{-1} A$. Đây là phép nhân với $-F_x/F_y$, một ánh xạ tuyến tính phức. Một ánh xạ trơn có đạo hàm tuyến tính phức tại mỗi điểm thì thỏa các phương trình Cauchy-Riemann, nên $g$ chỉnh hình với $g' = -F_x/F_y$. Thu nhỏ $D$ thành một đĩa, và $W$ thành phần của nó nằm trên đĩa đó. Phép chiếu xuống $x$ biến $C \cap W$ đồng phôi lên $D$, với ánh xạ ngược $x \mapsto (x, g(x))$.

Phần 2 là phần 1 với các biến đổi chỗ. Phần 3. Vì $C$ không có điểm kỳ dị nên các bản đồ phủ $C$. Hai bản đồ theo $x$ trùng nhau trên phần chung, nên ánh xạ chuyển của chúng là ánh xạ đồng nhất. Trên phần chung của một bản đồ theo $x$ và một bản đồ theo $y$, ánh xạ chuyển là $x \mapsto g(x)$, một ánh xạ chỉnh hình. Tập $C$ là một không gian con của $\mathbb{C}^2$, nên nó Hausdorff và có cơ sở đếm được. Nó đồng phôi địa phương với các đĩa, nên các thành phần liên thông của nó mở trong $C$, và mỗi thành phần là một mặt Riemann. Trong một bản đồ theo $x$, hàm $x$ là ánh xạ đồng nhất và $y$ là $g$, nên cả hai đều chỉnh hình.
:::

Một đường cong phẳng afin trơn không nhất thiết liên thông. Ví dụ, $x (x - 1) = 0$ gồm hai đường thẳng rời nhau.

Không có đường cong phẳng afin trơn nào compact. Thật vậy, một thành phần compact $K$ sẽ mang các hàm chỉnh hình $x$ và $y$, cả hai đều là hằng theo @thm:rsurf-compact-constant. Khi đó $K$ sẽ là một điểm, nhưng $K$ mở trong $C$ và gần mỗi điểm thì đồng phôi với các đĩa. Mục 1.7 thêm các điểm ở vô cực để làm cho đường cong trở thành compact.

## Các đường cong y² = h(x)

Cho $h$ là một đa thức bậc $n \ge 1$ có các nghiệm phân biệt $a_1, \dots, a_n$, và cho $C$ là đường cong $y^2 = h(x)$. Phía trên một điểm $x$ không phải là nghiệm, $C$ có hai điểm $(x, \pm y)$, ứng với hai giá trị của $\sqrt{h(x)}$. Phía trên một nghiệm $a_j$, nó có một điểm duy nhất $(a_j, 0)$.

::: proposition prop:rsurf-hyperelliptic-chart (Các bản đồ của y² = h(x)) {lean="none: các bản đồ là các bản đồ của một đường cong phẳng afin trơn, và Mathlib không có cấu trúc đa tạp phức trên một đường cong như vậy"}
Đường cong $C$ là một đường cong phẳng afin trơn và là một mặt Riemann. Gần một điểm với $y \neq 0$, hàm $x$ là một bản đồ. Gần $(a_j, 0)$, hàm $y$ là một bản đồ, trong đó
$$ x = a_j + \frac{y^2}{h'(a_j)} + O(y^4) . $$ {#eq:rsurf-branch-chart}
Vậy ánh xạ $(x, y) \mapsto x$ có bội $2$ tại $(a_j, 0)$ và bội $1$ tại các điểm khác.
:::

::: proof
Với $F = y^2 - h(x)$ ta có $F_y = 2y$ và $F_x = -h'(x)$. Một không điểm chung của $F$, $F_x$ và $F_y$ có $y = 0$, nên $h(x) = 0$ và $h'(x) = 0$, điều mà một nghiệm của một đa thức có các nghiệm phân biệt không thể thỏa. Vậy $C$ trơn. Tại một điểm với $y \neq 0$ thì $F_y \neq 0$, và @thm:rsurf-affine-curve cho $x$ là một bản đồ. Tại $(a_j, 0)$ thì $F_x = -h'(a_j) \neq 0$, nên $y$ là một bản đồ và $x = g(y)$ chỉnh hình gần $0$. Phương trình $h(g(y)) = y^2$ chẵn theo $y$, và $h$ đơn ánh gần $a_j$, nên $g$ là hàm chẵn. So sánh các số hạng bậc $2$ cho @eq:rsurf-branch-chart. Bội của $x$ là cấp của $g - a_j$ tại $0$, tức là $2$.

Còn phải chứng tỏ $C$ liên thông. Đặt $B = \{ a_1, \dots, a_n \}$ và $C' = C \setminus \{ y = 0 \}$. Theo phần 1 của @thm:rsurf-affine-curve, mỗi $x_0 \notin B$ có một đĩa mà trên đó $C'$ gồm hai đồ thị $\pm g$, nên $x \colon C' \to \mathbb{C} \setminus B$ là một phép phủ hai lá. Mỗi thành phần của $C'$ vừa mở vừa đóng trong $C'$, nên nó là một phép phủ một lá hoặc hai lá của $\mathbb{C} \setminus B$. Trong bản đồ $y$ tại $(a_1, 0)$, đĩa thủng $0 < |y| < r$ liên thông và nằm trong $C'$. Nó chứa hai điểm $y$ và $-y$, có cùng $x$, nên một thành phần của $C'$ gặp cả hai điểm của một thớ. Thành phần đó có hai lá, nên nó là toàn bộ $C'$. Mỗi điểm $(a_j, 0)$ là giới hạn của các điểm của $C'$, nên $C$ là bao đóng của tập liên thông $C'$, và nó liên thông.
:::

Ví dụ xuyên suốt là $y^2 = x^5 - 1$, với các nghiệm là năm căn bậc năm của đơn vị. @fig:rsurf-real-hyperelliptic vẽ các điểm thực của nó và các đường đóng trong mặt phẳng $x$ mà Mục 1.1 đã dạy ta theo dõi. Theo @eq:rsurf-branch-chart, một đường đóng quanh một nghiệm đổi dấu của $y$, vì $y$ là một bản đồ ở đó và $x - a_j$ xấp xỉ $y^2/h'(a_j)$. Một đường tròn lớn $|x| = R$ đi quanh cả năm nghiệm. Trên đường tròn đó $y$ xấp xỉ $\pm x^{5/2}$, đổi dấu sau một vòng. Vậy hai lá cũng được đổi chỗ ở vô cực, và Mục 1.7 thêm một điểm ở đó.

::: figure fig:rsurf-real-hyperelliptic {fig=g6-rsurf-real-hyperelliptic width=0.95}
(a) Các điểm thực của $y^2 = x^5 - 1$, với $x \ge 1$, đối xứng qua $y \mapsto -y$. Đường cong cắt trục $x$ tại $(1, 0)$, nơi tiếp tuyến của nó thẳng đứng và $y$ là một bản đồ. (b) Mặt phẳng $x$ với năm nghiệm của $x^5 = 1$, một đường đóng nhỏ quanh $x = 1$ và một đường đóng lớn quanh cả năm nghiệm. Dọc mỗi đường đóng, hai giá trị của $y$ đổi chỗ cho nhau.
:::

## Theo dõi các nghiệm bằng máy tính

Các giá trị của $y$ trên một đường trong mặt phẳng $x$ có thể được theo dõi bằng số. Ý tưởng là di chuyển $x$ theo các bước nhỏ và hiệu chỉnh $y$ ở mỗi bước bằng phương pháp Newton theo $y$, xuất phát từ một dự đoán lập bằng đạo hàm $g' = -F_x/F_y$. Bước phải nhỏ so với khoảng cách từ $y$ tới các nghiệm khác của $F(x, \cdot)$. Vậy đường phải tránh xa các điểm mà tại đó hai nghiệm gặp nhau, tức các không điểm của $F_y$ trên $C$.

::: algorithm alg:rsurf-continue (Thác triển một nghiệm dọc một đường) {lean="none: chứng minh rằng phương pháp đúng cần các cận sai số cho các bước Newton dọc một đường, mà Mathlib không có"}
1. đầu vào: một đa thức $F(x, y)$, một đường $x(t)$ với $0 \le t \le 1$, một nghiệm $y_0$ của $F(x(0), y)$ với $F_y(x(0), y_0) \ne 0$, một bước đầu $h$ và một dung sai $\tau$.
2. Đặt $t = 0$ và $y = y_0$.
3. Khi $t < 1$, đặt $s = \min(t + h, 1)$. Một bước từ $(t, y)$ tới $s$ dự đoán $Y = y - (F_x/F_y)(x(t), y) \, (x(s) - x(t))$, rồi thay $Y$ bằng $Y - F(x(s), Y)/F_y(x(s), Y)$ nhiều nhất $20$ lần, cho tới khi $|F(x(s), Y)| < \tau$.
4. Tính $Y_1$ bằng một bước từ $t$ tới $s$, và $Y_2$ bằng hai bước qua $(t + s)/2$.
5. Nếu một bước gặp $F_y = 0$ hoặc không đạt được $|F| < \tau$, hoặc nếu $|Y_1 - Y_2| > \sqrt{\tau}$, thì chia đôi $h$. Khi đó dừng với một lỗi nếu $h < 10^{-9}$, vì đường quá gần một điểm mà tại đó $F_y = 0$, còn nếu không thì quay lại bước 3. Ngược lại, đặt $t = s$ và $y = Y_2$, và nhân đôi $h$ nếu nó nhỏ hơn bước đầu.
6. trả về $y$, điểm cuối của thác triển của $y_0$ dọc $x(t)$.
:::

Gói Go `continuation` thực hiện @alg:rsurf-continue. Với $F = y^2 - x$ và đường tròn đơn vị xuất phát từ $x = 1$, nó trả về $-1$ khi xuất phát từ $y_0 = 1$, như trong @ex:rsurf-sqrt-loop. Với $y^3 = x$ nó trả về $e^{2 \pi i/3}$ sau một vòng và $1$ sau ba vòng. Với $y^2 = x^5 - 1$ nó đổi chỗ hai nghiệm dọc cả hai đường đóng của @fig:rsurf-real-hyperelliptic.

::: check chk:rsurf-affine-curves
1. Chứng tỏ rằng đường cong $xy = 1$ trơn, và $x$ là một bản đồ trên toàn bộ đường cong. Đó là mặt Riemann nào?
2. Tìm các điểm kỳ dị của $y^2 = x^3 - 3x + 2$.
3. Trên $y^2 = x^5 - 1$, tính $dy/dx$ tại $(2, \sqrt{31})$, và viết các số hạng đầu của $x$ trong bản đồ $y$ tại $(1, 0)$.
:::
