---
title: "Số chiều thấp"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/07-mnsr-low.md
source_hash: "6a2c68ef"
translator: agent
reviewed_by: ""
---

Với những $k$ nào thì $\mathbb{R}^k$ chứa một nón cực tiểu hóa kỳ dị? Ở đây ta loại trừ $k = 2$ và $k = 3$. Công cụ đầu tiên là sự so sánh hai tập cực tiểu hóa chạm nhau.

## Hai tập cực tiểu hóa chạm nhau

::: proposition prop:mnsr-maximum-principle (Nguyên lý cực đại mạnh) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E \subset F$ là các tập cực tiểu hóa trong $U$, và cho $x \in U \cap \partial E \cap \partial F$ là một điểm chính quy của cả hai tập. Khi đó có một $r > 0$ với $\partial E \cap B(x, r) = \partial F \cap B(x, r)$.
:::

::: proof
Các nón phóng to của $E$ và $F$ tại $x$ là các nửa không gian $\{ y \cdot \nu_E(x) < 0 \} \subset \{ y \cdot \nu_F(x) < 0 \}$. Vậy hai pháp tuyến là cùng một vectơ $\nu$. Độ dôi của cả hai tập trong $B(x, r)$ đối với $\nu$ tiến tới $0$ khi $r \to 0$. Theo @thm:mnsr-epsilon, có một hình trụ $Z$ mà trong đó $E$ và $F$ là các phần ở dưới đồ thị của hai hàm trơn $u$ và $v$ trên cùng một hình tròn $D$. Cả hai thỏa mãn phương trình mặt cực tiểu, $u \le v$ do $E \subset F$, và $u = v$ tại tâm (@fig:mnsr-touching). Với $n \ge 3$, phần 2 của @thm:eql-comparison cho $u = v$ trong $D$. Với $n = 2$, các hàm là affine trên một khoảng, và $v - u \ge 0$ bằng $0$ tại một điểm trong, nên ta lại có $u = v$.
:::

::: figure fig:mnsr-touching {fig=n20-mnsr-touching width=0.95}
(a) Hai biên chạm nhau tại $x$, với $E \subset F$. (b) Hiệu $v - u$ của hai hàm. Nó không âm và bằng không tại một điểm trong. Với hai nghiệm của phương trình mặt cực tiểu, điều này buộc $v = u$. Vậy ít nhất một trong hai tập ở (a) không phải là một tập cực tiểu hóa.
:::

Chứng minh của @thm:eql-comparison cho thấy $w = v - u$ thỏa mãn một phương trình elliptic tuyến tính không có số hạng bậc $0$, rồi dùng @thm:emx-strong. Ta cần tính chính quy của *cả hai* tập tại $x$. Nếu $x$ là kỳ dị đối với một trong hai tập thì chứng minh không nói gì. Miranda nghiên cứu nguyên lý này cho các biên cực tiểu trong [@miranda1971].

Từ đó suy ra điều gì cho cả một mảnh của biên? Cho $M$ là một thành phần liên thông của $\operatorname{reg}(E)$ chứa $x$. Tập các điểm của $M$ nằm trong $\operatorname{reg}(F)$ và có $\partial E = \partial F$ ở gần chúng là mở trong $M$. Nếu $\operatorname{sing}(F) \cap M = \emptyset$ thì tập này cũng đóng trong $M$, vì một giới hạn của các điểm như vậy nằm trong $\partial E \cap \partial F$. Vậy khi đó $M \subset \partial F$. Với $n \le 3$, điều kiện này luôn đúng, theo @cor:mnsr-low.

## Nón trong mặt phẳng và trong không gian

::: proposition prop:mnsr-cones-low (Nón cực tiểu hóa trong số chiều thấp) {lean="none: Mathlib has no sets of finite perimeter"}
Mỗi nón cực tiểu hóa trong $\mathbb{R}^2$ và trong $\mathbb{R}^3$ là một nửa không gian.
:::

::: proof
Cho $C$ là một nón cực tiểu hóa trong $\mathbb{R}^n$. Khi đó $\partial C \ne \{ 0 \}$. Nếu không, tập liên thông $\mathbb{R}^n \setminus \{ 0 \}$ không chứa điểm biên nào, và $C$ hoặc phần bù của nó là một tập có độ đo không, trái với $0 \in \partial C$.

*Mặt phẳng.* Theo @lem:mnsr-split, mỗi điểm $p \in \partial C$ với $p \ne 0$ là chính quy. Vậy $\partial C$ là một đường cong trơn ở gần $p$. Nó chứa tia qua $p$, nên ở gần $p$ nó là tia này. Do đó tập $\partial C \cap \partial B(0, 1)$ không có điểm giới hạn nào. Nó là compact, nên nó hữu hạn. Biên gồm $k \ge 1$ tia, và $C$ nằm ở một phía của mỗi tia. Vậy các hình quạt giữa các tia lần lượt nằm trong $C$ và trong phần bù, và $k$ là chẵn. Nếu $k = 2$ và hai tia ngược nhau thì $C$ là một nửa mặt phẳng. Trong mọi trường hợp khác, một trong các hình quạt có góc $\theta < 180°$. Ta có thể giả sử nó nằm trong $C$, vì phần bù cũng là một tập cực tiểu hóa. Nhát cắt của Mục 11.1 tại góc của hình quạt này là một tập so sánh, và theo @eq:mnsr-saved nó làm chu vi giảm một lượng $s(\theta) \, t > 0$. Vậy $C$ không phải là một tập cực tiểu hóa.

*Không gian.* Cho $p \in \partial C$ và $p \ne 0$. Một nón phóng to tại $p$ là $C' \times \mathbb{R}$ với một nón cực tiểu hóa $C'$ trong $\mathbb{R}^2$. Đây là một nửa mặt phẳng, nên $p$ là chính quy theo @lem:mnsr-split. Chọn các tọa độ với $p = (|p|, 0, 0)$ và với mặt phẳng tiếp xúc $\{ t = 0 \}$ tại $p$. Ở gần $p$, biên là đồ thị $t = u(z_1, z_2)$ của một nghiệm trơn của phương trình mặt cực tiểu. Tại $z = (|p|, 0)$, ta có $\nabla u = 0$, và phương trình cho $u_{11} + u_{22} = 0$. Tập $\partial C$ bất biến dưới các phép vị tự, nên $u$ là thuần nhất bậc $1$ ở gần điểm này, và $\nabla u$ là thuần nhất bậc $0$. Do đó $\partial_1 \nabla u = 0$ trên tia qua $p$, tức là
$$ u_{11} = u_{12} = 0 , \qquad u_{22} = -u_{11} = 0 . $$ {#eq:mnsr-flat}
Vậy mọi đạo hàm bậc hai của $u$ bằng không tại điểm này, và đạo hàm của $\nu_C$ dọc theo $\partial C$ bằng không tại $p$.

Điểm $p$ là tùy ý. Vậy $\nu_C$ là hằng trên mỗi thành phần liên thông $M$ của mặt $\partial C \setminus \{ 0 \}$. Mặt này chứa tia qua mỗi điểm $y$ của nó, nên $y \cdot \nu_C(y) = 0$. Do đó $M$ nằm trong mặt phẳng $\nu^\perp$ với $\nu$ là pháp tuyến hằng của $M$. Trong $\nu^\perp \setminus \{ 0 \}$, tập $M$ là mở, và nó là đóng, vì $\partial C$ là đóng. Một mặt phẳng bỏ đi một điểm là liên thông, nên $M = \nu^\perp \setminus \{ 0 \}$. Hai mặt phẳng khác nhau qua $0$ cắt nhau theo một đường thẳng, nhưng hai thành phần thì rời nhau. Vậy chỉ có một thành phần, $\partial C$ là một mặt phẳng, và $C$ là một nửa không gian.
:::

Trong $\mathbb{R}^3$, phương trình loại trừ các nón cong. Trong số chiều cao hơn, có những nón cực tiểu cong. Nón nào trong chúng là tập cực tiểu hóa là câu hỏi của Chương 12.

::: corollary cor:mnsr-low (Tập cực tiểu hóa trong số chiều thấp) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong một tập mở $U \subset \mathbb{R}^n$.

1. Nếu $n = 2$ hoặc $n = 3$ thì $\operatorname{sing}(E) = \emptyset$. Nếu $n = 4$ thì $\operatorname{sing}(E)$ không có điểm giới hạn nào trong $U$. Nếu $n \ge 5$ thì số chiều của nó không quá $n - 4$.
2. Nếu $U = \mathbb{R}^2$ hoặc $U = \mathbb{R}^3$ thì $E$ là một nửa không gian, hoặc $E$ hay phần bù của nó là một tập có độ đo không.
3. Một hàm $u \in C^2(\mathbb{R}^2)$ thỏa mãn phương trình mặt cực tiểu là affine.
:::

::: proof
Theo @prop:mnsr-cones-low, @thm:mnsr-dimension-reduction đúng với $N = 4$. Đây là phần 1. Trong phần 2, cho $\partial E \ne \emptyset$. Một nón thu nhỏ của $E$ là một nón cực tiểu hóa theo phần 3 của @thm:mnsr-cones, với $0$ trên biên của nó. Vậy nó là một nửa không gian, và $E$ là một nửa không gian theo @cor:mnsr-regular-cone. Trong phần 3, miền ở dưới đồ thị của $u$ là một tập cực tiểu hóa trong $\mathbb{R}^3$ theo @thm:mnsr-graph-minimizes. Theo phần 2, biên của nó, tức đồ thị, là một mặt phẳng.
:::

Phần 3 là định lý Bernstein [@bernstein1915]. Con đường từ tính chính quy tới định lý này là của Fleming [@fleming1962]: *một mặt toàn cục có diện tích nhỏ nhất, nhìn từ rất xa, là một nón*. Sơ đồ này áp dụng được trong mỗi $\mathbb{R}^n$ mà trong đó mọi nón cực tiểu hóa là một nửa không gian. Với $\mathbb{R}^4$ tới $\mathbb{R}^7$, ta chưa có câu trả lời. Chương 12 tìm ra nó bằng biến phân bậc hai của diện tích.

::: check chk:mnsr-low
1. Dải $\{ 0 < x_2 < 1 \}$ nằm trong nửa mặt phẳng $\{ x_2 < 1 \}$, và hai biên trùng nhau trên một đường thẳng. Điều này có mâu thuẫn với @prop:mnsr-maximum-principle không?
2. Trong chứng minh cho $\mathbb{R}^2$, vì sao số tia là chẵn?
3. Với những $n$ nào thì @cor:mnsr-low để ngỏ khả năng có một tập cực tiểu hóa với đúng một điểm kỳ dị?
:::
