---
title: Mặt Riemann của một hàm đại số
source: content/G6-riemann-surfaces/02-branched-coverings/05-brc-algebraic-functions.md
source_hash: "cf4f4068"
translator: agent
reviewed_by: ""
---

Một phương trình $F(x, y) = 0$ biến $y$ thành một hàm đa trị của $x$. N5 đã thác triển các phần tử hàm dọc các đường đi và hình dung kết quả như một mặt nằm trên mặt phẳng (@sec:gz-monodromy). Mục này dựng mặt đó cho một hàm đại số, rồi đóng nó lại thành một mặt Riemann compact trên đó $x$ và $y$ là các hàm phân hình. Sau đó mục này chứng tỏ rằng một đường cong phẳng trơn là liên thông, và tìm giống của nó.

## Phép phủ phía trên các điểm tốt

Cho
$$ F(x, y) = a_0(x) y^n + a_1(x) y^{n-1} + \dots + a_n(x) $$ {#eq:brc-algebraic}
là bất khả quy trong $\mathbb{C}[x, y]$, với $n \ge 1$ và $a_0 \ne 0$. Khi đó $F$ là nguyên bản khi xem như một đa thức theo $y$ trên $\mathbb{C}[x]$, nên nó bất khả quy trong $\mathbb{C}(x)[y]$ (@prop:pring-irreducible-over-fraction-field). Đạo hàm $F_y$ khác $0$ và có bậc theo $y$ nhỏ hơn, nên $F$ và $F_y$ không có nhân tử chung trong $\mathbb{C}(x)[y]$. Theo thuật toán Euclid trong $\mathbb{C}(x)[y]$ (@prop:ufd-pid-bezout), sau khi khử mẫu, ta có
$$ A F + B F_y = D(x) $$ {#eq:brc-discriminant}
với $A, B \in \mathbb{C}[x, y]$ nào đó và một $D \in \mathbb{C}[x]$ khác không, đóng vai trò của biệt thức. Cho $S$ là tập gồm các không điểm của $a_0$ và các điểm $x_0$ tại đó $F(x_0, y)$ và $F_y(x_0, y)$ có nghiệm chung. Theo @eq:brc-discriminant, một $x_0$ như vậy là một không điểm của $D$, nên $S$ hữu hạn. Với $x_0 \notin S$, đa thức $F(x_0, y)$ có bậc $n$ và $n$ nghiệm đơn.

Cho $X_0$ là tập các điểm $(x, y) \in \mathbb{C}^2$ với $F(x, y) = 0$ và $x \notin S$. Vì $F_y \ne 0$ trên $X_0$, nó là một mặt Riemann với bản đồ $x$ gần mỗi điểm, như trong @thm:rsurf-affine-curve. Gần mỗi nghiệm $y_j$ của $F(x_0, y)$, định lý hàm ẩn cho một hàm chỉnh hình $y_j(x)$ trên một đĩa $\Delta$ quanh $x_0$, với $y_j(x_0) = y_j$. Với $\Delta$ nhỏ, $n$ giá trị $y_j(x)$ là các nghiệm phân biệt của $F(x, y)$ với mỗi $x \in \Delta$, nên chúng là tất cả các nghiệm của nó. Do đó $x^{-1}(\Delta)$ là hợp rời của $n$ đồ thị của các $y_j$, và $x \colon X_0 \to \mathbb{C} \setminus S$ là một ánh xạ phủ có $n$ lá.

Mỗi cặp $(y_j, \Delta)$ là một phần tử hàm (@def:gz-function-element). Một đường đi trong $X_0$ nằm phía trên một đường đi trong $\mathbb{C} \setminus S$, và các phần tử dọc theo nó tạo thành một thác triển giải tích dọc đường đi đó (@def:gz-continuation-path). Vậy các phép nâng đường đi của @cor:covr-path-lifting chính là các thác triển của nghiệm $y$, và định lý đơn đạo (@thm:gz-monodromy) chính là khẳng định rằng các đường đi đồng luân có cùng phép nâng.

## Lấp các lỗ thủng

Phía trên một đĩa thủng nhỏ quanh một điểm của $S$ hoặc quanh $\infty$, phép phủ là hợp của các phép phủ $t \mapsto t^k$, nhờ một sự kiện về các phép phủ của một đĩa thủng.

Đĩa thủng $D^\ast = \{ 0 < |w| < \delta \}$ có nhóm cơ bản $\mathbb{Z}$, và $\mathbb{Z}$ có đúng một nhóm con chỉ số $k$, cụ thể là $k \mathbb{Z}$. Ánh xạ $t \mapsto t^k$ từ $\{ 0 < |t| < \delta^{1/k} \}$ vào $D^\ast$ là một phép phủ liên thông có $k$ lá, như trong @ex:covr-sheets-examples. Theo @thm:covr-classification, mỗi phép phủ liên thông của $D^\ast$ có $k$ lá đều đẳng cấu với nó. Nếu phép phủ là một đồng phôi địa phương chỉnh hình thì phép đẳng cấu $t$ là chỉnh hình, vì về mặt địa phương $t$ là một nhánh của $w^{1/k}$ hợp với ánh xạ phủ.

::: theorem thm:brc-algebraic-function (Mặt của một hàm đại số) {lean="none: Mathlib không dựng một mặt Riemann compact bằng cách dán các đĩa trên các điểm rẽ nhánh và trên điểm ở vô cực"}
Cho $F$ như trong @eq:brc-algebraic, bất khả quy. Tồn tại một mặt Riemann compact $X$ chứa $X_0$ như một tập mở có phần bù hữu hạn, sao cho $x$ và $y$ mở rộng thành các hàm phân hình trên $X$ với $F(x, y) = 0$. Hàm $x \colon X \to \mathbb{P}^1$ có bậc $n$, và các điểm rẽ nhánh của nó nằm trong $S \cup \{ \infty \}$.
:::

::: proof
*Tính liên thông.* Cho $X_1$ là một thành phần của $X_0$. Nó vừa mở vừa đóng, nên thu hẹp của $x$ là một phép phủ $X_1 \to \mathbb{C} \setminus S$, với một số lá $k$ nào đó (@lem:covr-sheets-constant). Cho $c_1, \dots, c_k$ là các hàm đối xứng sơ cấp của $k$ giá trị của $y$ phía trên $x$ trong $X_1$. Chúng chỉnh hình trên $\mathbb{C} \setminus S$, vì về mặt địa phương chúng là các đa thức theo $k$ hàm trong số các hàm $y_j$. Một nghiệm của $F(x, y)$ với $|y| \ge 1$ thỏa mãn $|y| \le \sum_{i \ge 1} |a_i(x) / a_0(x)|$, có được khi chia @eq:brc-algebraic cho $a_0 y^{n-1}$. Vậy mỗi nghiệm tăng nhiều nhất như một lũy thừa của $|x - s|^{-1}$ gần $s \in S$, và như một lũy thừa của $|x|$ gần $\infty$, và các $c_j$ cũng vậy. Theo @thm:laur-riemann-removable, áp dụng cho $(x - s)^N c_j$, các $c_j$ là phân hình trên $\mathbb{P}^1$, nên chúng là các hàm hữu tỉ (@thm:laur-rational). Đa thức $P = y^k - c_1 y^{k-1} + \dots \pm c_k$ trong $\mathbb{C}(x)[y]$ có $k$ nghiệm phân biệt với mỗi $x \notin S$, và tất cả đều là nghiệm của $F$. Vậy phần dư khi chia $F$ cho $P$ bằng không, và $P$ chia hết $F$ trong $\mathbb{C}(x)[y]$. Vì $F$ bất khả quy ở đó, $k = n$ và $X_1 = X_0$.

*Các bản đồ tại các điểm mới.* Cho $s \in S \cup \{ \infty \}$, cho $w = x - s$, hoặc $w = 1/x$ nếu $s = \infty$, và cho $D^\ast$ là một đĩa thủng $0 < |w| < \delta$ không chứa điểm nào của $S$. Nghịch ảnh của $D^\ast$ trong $X_0$ là một phép phủ có $n$ lá, nên nó có hữu hạn thành phần, với $k_1, \dots, k_r$ lá và $k_1 + \dots + k_r = n$. Theo sự kiện nói trên, mỗi thành phần có một tọa độ chỉnh hình $t$ với $w = t^{k_i}$ và $0 < |t| < \delta^{1/k_i}$. Thêm một điểm vào mỗi thành phần, tại $t = 0$, với bản đồ $t$. Làm như vậy với mỗi $s$. Kết quả $X$ có một tập bản đồ chỉnh hình, vì các bản đồ mới khớp với các bản đồ cũ bên ngoài $t = 0$. Nó là không gian Hausdorff: ánh xạ liên tục $x$ tách các điểm có giá trị $x$ khác nhau, và hai điểm mới phía trên cùng một $s$ nằm trong các thành phần rời nhau.

*Tính compact.* Bỏ khỏi $\mathbb{P}^1$ các đĩa mở quanh các điểm của $S \cup \{ \infty \}$, và gọi phần còn lại là $K$. Khi đó $K$ được phủ bởi hữu hạn đĩa đóng, mỗi đĩa nằm trong một đĩa được phủ đều, nên $x^{-1}(K)$ là một hợp hữu hạn các đĩa đóng và là tập compact. Phần còn lại của $X$ nằm trong hữu hạn đĩa đóng $|t| \le r$. Vậy $X$ compact, và nó liên thông vì $X_0$ trù mật trong nó.

*Các hàm.* Trong bản đồ $t$ tại một điểm mới, $x = s + t^{k_i}$, hoặc $x = t^{-k_i}$ nếu $s = \infty$, nên $x$ là phân hình với $e = k_i$. Cận trên của các nghiệm cho $|y| \le C |t|^{-M}$ gần $t = 0$ với $C$ và $M$ nào đó, nên $t^M y$ bị chặn và $y$ có nhiều nhất là một cực điểm tại $t = 0$ (@thm:laur-riemann-removable). Hàm phân hình $F(x, y)$ triệt tiêu trên tập trù mật $X_0$, nên nó bằng $0$. Phía trên $\mathbb{C} \setminus S$, các thớ của $x$ có $n$ điểm với $e = 1$, nên $\deg x = n$.
:::

::: definition def:brc-algebraic-function (Mặt Riemann của một hàm đại số) {lean="none: định nghĩa dùng mặt mà định lý về hàm đại số dựng nên, mà Mathlib không có"}
Mặt $X$ của @thm:brc-algebraic-function, cùng với các hàm $x$ và $y$, là **mặt Riemann của một hàm đại số** $y$ của $x$ xác định bởi $F(x, y) = 0$.
:::

Mặt này là duy nhất sai khác một ánh xạ song chỉnh hình bảo toàn $x$ và $y$. Điều này thực hiện lời hứa của N5, Chương 12. Mặt của $y^2 = x^5 - 1$ là mặt của Mục 2.1, với $S$ là năm căn bậc năm của đơn vị và một điểm phía trên $\infty$.

## Chuỗi Puiseux

Gần một điểm mới, bản đồ $t$ thỏa mãn $t^{k} = x - s$, và $y$ là một chuỗi Laurent theo $t$ với hữu hạn số hạng mũ âm. Viết $t = (x - s)^{1/k}$, ta được
$$ y = \sum_{j \ge -M} c_j \, (x - s)^{j/k} , $$ {#eq:brc-puiseux}
một chuỗi Puiseux. Có $k$ cách chọn căn $(x - s)^{1/k}$, và chúng cho $k$ giá trị của $y$ gần $s$ trên thành phần này. Một đường đóng quanh $s$ hoán vị chúng theo một chu trình độ dài $k$, như phần 1 của @prop:brc-monodromy-product khẳng định.

::: example ex:brc-cusp (Đường cong $y^3 = x^2$)
Với $F = y^3 - x^2$, hệ số $a_0$ bằng $1$, và $F = F_y = 0$ chỉ tại $(0, 0)$, nên $S = \{ 0 \}$. Một đường đóng quanh $x = 0$ nhân $x^{2/3}$ với $e^{4 \pi i / 3}$, nên nó hoán vị ba giá trị của $y$ theo một chu trình độ dài $3$ (@fig:brc-puiseux), và nghịch ảnh của một đĩa thủng là liên thông. Vậy $X$ có một điểm phía trên $0$, với bản đồ $t = x^{1/3}$, và tại đó $y = t^2$. Tương tự, $X$ có một điểm phía trên $\infty$, với $e = 3$. Theo @eq:brc-riemann-hurwitz, $2g - 2 = 3(-2) + 2 + 2$, nên $g = 0$. Thật vậy, $t \mapsto (t^3, t^2)$ ánh xạ $\mathbb{P}^1$ lên $X$ và là song chỉnh hình. Đường cong afin kỳ dị tại gốc tọa độ, và điểm mới giải kỳ dị điểm lùi đó.
:::

::: figure fig:brc-puiseux {fig=g6-brc-puiseux width=0.7}
Ba nhánh của $y = x^{2/3}$ phía trên đường tròn $|x| = 1$: phần ảo của ba giá trị, vẽ theo góc $\theta$ của $x$ từ $0$ đến $2 \pi$. Mỗi nhánh kết thúc ở chỗ nhánh tiếp theo bắt đầu, nên một vòng quay của $x$ hoán vị chúng một cách xoay vòng.
:::

## Đường cong phẳng

::: proposition prop:brc-plane-curve-genus (Giống của một đường cong phẳng) {lean="none: chứng minh cần công thức Riemann-Hurwitz và giống của một mặt compact, mà Mathlib không có"}
Một đường cong phẳng trơn $C \subset \mathbb{P}^2$ bậc $d \ge 1$ là liên thông, và nó có giống $(d - 1)(d - 2)/2$.
:::

::: proof
Cho $F$ là đa thức thuần nhất của $C$. Một phép đổi tọa độ tuyến tính là một tự đẳng cấu của $\mathbb{P}^2$, và nó biến $C$ song chỉnh hình lên một đường cong phẳng trơn cùng bậc. Vậy ta có thể lấy một điểm $O \notin C$ là $(0 : 1 : 0)$, và khi đó hệ số $F(0, 1, 0)$ của $y^d$ khác $0$. Ánh xạ $\pi(x : y : z) = (x : z)$ xác định trên $C$, vì $O \notin C$, và nó chỉnh hình như trong Mục 2.1.

*Tính liên thông.* Theo @exr:rsurf-irreducible, $F$ bất khả quy. Vì $F(0, 1, 0) \ne 0$, $z$ không chia hết $F$, nên $f(x, y) = F(x, y, 1)$ bất khả quy, có bậc $d$ theo $y$ với hệ số cao nhất là hằng số. Theo bước chứng minh tính liên thông trong chứng minh của @thm:brc-algebraic-function, các điểm của $C$ phía trên $\mathbb{C} \setminus S$ tạo thành một tập liên thông $X_0$. Phần còn lại của $C$ gồm hữu hạn thớ hữu hạn của $\pi$, và $C$ không có điểm cô lập. Vậy $X_0$ trù mật, và $C$ liên thông.

*Dạng địa phương.* Trong bản đồ $z = 1$, cho $p = (x_0, y_0)$ nằm trên $C$. Tại chỗ $f_y(p) \ne 0$, $x$ là một bản đồ và $e_p = 1$. Tại chỗ $f_y(p) = 0$, tính trơn cho $f_x(p) \ne 0$, nên $y$ là một bản đồ, và $x = x_0 + \varphi(y)$ với $e_p = \operatorname{ord}_{y_0} \varphi$. Lấy đạo hàm $f(x_0 + \varphi(y), y) = 0$, ta được
$$ f_y = -f_x \, \varphi'(y) \quad \text{trên } C \text{ gần } p . $$ {#eq:brc-polar}
Vậy trong cả hai trường hợp, $f_y$, xem như một hàm trên $C$, có một không điểm cấp $e_p - 1$ tại $p$. Đặc biệt, $p$ không phải là điểm phân nhánh khi và chỉ khi $y_0$ là một nghiệm đơn của $f(x_0, t)$. Bản đồ $x = 1$ cho kết quả tương tự, với $z$ thay cho $x$.

*Đếm.* Vì $\pi$ có hữu hạn điểm rẽ nhánh, ta có thể đổi các tọa độ $x, z$ sao cho $(1 : 0)$ không phải là điểm rẽ nhánh. Khi đó $F(1, t, 0)$, một đa thức bậc $d$ theo $t$, có $d$ nghiệm đơn, nên thớ phía trên $(1 : 0)$ có $d$ điểm và $\deg \pi = d$. Tại mỗi điểm đó $F_y \ne 0$, và $z$ là một bản đồ có không điểm đơn. Hàm $G = F_y(x, y, z) / z^{d - 1}$ là phân hình trên $C$. Nó bằng $f_y$ tại chỗ $z \ne 0$, và nó có một cực điểm cấp $d - 1$ tại mỗi điểm trong $d$ điểm phía trên $(1 : 0)$. Vậy $G$ có $d(d - 1)$ cực điểm. Với $d \ge 2$, nó khác hằng, nên theo Mục 2.2 nó có cùng số không điểm; với $d = 1$, nó là một hằng số khác không, không có không điểm hay cực điểm nào. Vì mọi điểm phân nhánh đều nằm ở chỗ $z \ne 0$, chúng cho $\sum_p (e_p - 1) = d(d - 1)$. Bây giờ @eq:brc-riemann-hurwitz cho $2g - 2 = -2d + d(d - 1)$. @exr:brc-plane-curve yêu cầu bạn điền các chi tiết.
:::

Với đường cong Fermat $C_d$, Mục 2.1 đã tìm được $n = d$ và $d$ điểm phân nhánh với $e = d$, nên $2g - 2 = d(-2) + d(d - 1)$, đúng như mệnh đề khẳng định. Đường bậc ba có giống $1$ và đường bậc bốn có giống $3$, và đường bậc bốn Klein $x^3 y + y^3 z + z^3 x = 0$ cũng vậy; đường cong này được xét ở @prop:rsurf-fermat-klein-smooth. Vì không có bậc nào của đường cong phẳng cho giống $2$, mặt của $y^2 = x^5 - 1$ không phải là một đường cong phẳng trơn.

::: check chk:brc-algebraic-functions
1. Tìm $S$ cho $F = y^2 - x(x - 1)$, và các điểm của mặt phía trên $\infty$.
2. Vì sao $F = y^2 - x^2$ bị loại trừ? Cách dựng cho kết quả gì đối với nó?
3. Viết các chuỗi Puiseux của các nghiệm của $y^2 = x^3$ gần $x = 0$, và hai số hạng đầu của chuỗi của một nghiệm của $y^2 = x^5 - 1$ gần $x = 1$.
:::
