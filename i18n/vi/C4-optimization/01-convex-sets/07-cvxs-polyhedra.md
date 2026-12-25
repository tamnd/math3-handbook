---
title: Tập đa diện và các điểm cực biên của chúng
source: content/C4-optimization/01-convex-sets/07-cvxs-polyhedra.md
source_hash: "46471a35"
translator: agent
reviewed_by: ""
---

Miền khẩu phần của @fig:cvxs-opening được cắt ra bởi năm bất đẳng thức, và khẩu phần rẻ nhất nằm ở một trong bốn góc của nó. Mục này nghiên cứu các tập như vậy trong $\mathbb{R}^n$ và chứng minh rằng các góc có thể tìm được từ các bất đẳng thức, không cần cho trước danh sách điểm nào.

::: definition def:cvxs-polyhedron (Tập đa diện và đa diện lồi)
Một **tập đa diện** là một tập $P = \{ x \in \mathbb{R}^n : Ax \le b \}$, với một ma trận $A$ cỡ $m \times n$ và $b \in \mathbb{R}^m$, tức là giao của hữu hạn nửa không gian đóng. Một **đa diện lồi** là bao lồi của hữu hạn điểm.
:::

::: lean def:cvxs-polyhedron
:::

Một tập đa diện là đóng và lồi. Nó có thể rỗng, và có thể không bị chặn, như miền khẩu phần. Một đa diện lồi là compact theo @prop:cvxs-hull-compact. Hình lập phương $[0, 1]^3$ là cả hai: nó được cắt ra bởi sáu bất đẳng thức $0 \le x_i \le 1$, và nó là bao của tám góc của nó. Định lý Minkowski và Weyl ở cuối mục nói rằng điều này luôn đúng với các tập bị chặn. Trong mặt phẳng, một tập đa diện bị chặn có phần trong khác rỗng là một đa giác lồi. Ta viết các hàng của $A$ là $a_1^{\mathsf T}, \dots, a_m^{\mathsf T}$, để $P = \{ x : a_i^{\mathsf T} x \le b_i , \ i = 1, \dots, m \}$.

## Điểm cực biên

::: definition def:cvxs-extreme-point (Điểm cực biên)
Cho $C$ lồi. Một điểm $x \in C$ là một **điểm cực biên** của $C$ khi nó không là một điểm ở giữa của một đoạn thẳng trong $C$: nếu $x = (1 - t) y + t z$ với $y, z \in C$ và $0 < t < 1$, thì $y = z = x$. Ta viết $\operatorname{ext} C$ cho tập các điểm cực biên.
:::

::: lean def:cvxs-extreme-point
:::

Các điểm cực biên của một đa giác là các góc của nó, và các điểm cực biên của một hình tròn là các điểm của đường tròn biên. Một nửa mặt phẳng, một đường thẳng và một hình tròn mở không có điểm cực biên. Các điểm cực biên của một tập đa diện còn được gọi là các đỉnh của nó. Để tìm chúng, gọi ràng buộc $i$ là tích cực tại $x \in P$ khi $a_i^{\mathsf T} x = b_i$, và cho $I(x)$ là tập các ràng buộc tích cực.

::: proposition prop:cvxs-extreme-active (Điểm cực biên của một tập đa diện) {lean="none: điều kiện hạng trên các ràng buộc tích cực cần đại số tuyến tính trên đa diện mà Mathlib không có"}
Cho $P = \{ x \in \mathbb{R}^n : Ax \le b \}$ và $x \in P$. Khi đó $x$ là một điểm cực biên của $P$ khi và chỉ khi trong số các hàng $a_i$ với $i \in I(x)$ có $n$ hàng độc lập tuyến tính. Nói riêng $P$ có không quá $\binom{m}{n}$ điểm cực biên.
:::

::: proof
Cho các hàng tích cực chứa $n$ hàng độc lập tuyến tính, và cho $x = (1 - t) y + t z$ với $y, z \in P$ và $0 < t < 1$. Với $i \in I(x)$,
$$ b_i = a_i^{\mathsf T} x = (1 - t) \, a_i^{\mathsf T} y + t \, a_i^{\mathsf T} z , $$
và cả $a_i^{\mathsf T} y$ lẫn $a_i^{\mathsf T} z$ đều không quá $b_i$. Vậy cả hai đều bằng $b_i$. Khi đó $x$, $y$ và $z$ là nghiệm của cùng một hệ $a_i^{\mathsf T} w = b_i$, $i \in I(x)$, có ma trận hạng $n$. Hệ này chỉ có một nghiệm, nên $y = z = x$.

Ngược lại, cho các hàng tích cực sinh ra một không gian con có số chiều nhỏ hơn $n$. Khi đó có $d \ne 0$ với $a_i^{\mathsf T} d = 0$ với mọi $i \in I(x)$. Với $i \notin I(x)$ độ dư $b_i - a_i^{\mathsf T} x$ dương, nên có $\varepsilon > 0$ với $\varepsilon \, |a_i^{\mathsf T} d| \le b_i - a_i^{\mathsf T} x$ với mọi $i$ này. Khi đó $x + \varepsilon d$ và $x - \varepsilon d$ thuộc $P$, và $x$ là trung điểm của chúng, nên $x$ không là điểm cực biên.

Về cận: một điểm cực biên là nghiệm duy nhất của $n$ phương trình ứng với $n$ hàng tích cực độc lập tuyến tính. Vậy mỗi điểm cực biên được xác định bởi một tập $n$ hàng, và có $\binom{m}{n}$ tập như vậy.
:::

Vậy các điểm cực biên của một tập đa diện có thể tìm được bằng cách liệt kê. Với mỗi tập $n$ hàng, giải $n$ phương trình. Nếu các hàng độc lập tuyến tính và nghiệm thỏa mãn cả $m$ bất đẳng thức, nó là một đỉnh.

::: algorithm alg:cvxs-vertices (Các đỉnh của một tập đa diện bằng cách liệt kê các tập tích cực) {lean="none: thủ tục liệt kê các đỉnh bằng các phép giải hệ tuyến tính với số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
1. $V \leftarrow$ danh sách rỗng
2. với mỗi tập $J$ gồm $n$ hàng của $A$:
3. | nếu các hàng $a_i$, $i \in J$, độc lập tuyến tính:
4. | | giải $a_i^{\mathsf T} x = b_i$ với $i \in J$
5. | | nếu $Ax \le b$ và $x \notin V$: thêm $x$ vào $V$
6. trả về $V$
:::

Hàm `Vertices` của gói `convex` chạy thuật toán trên dữ liệu nguyên bằng số học hữu tỉ chính xác, với phép khử Gauss-Jordan cho mỗi hệ. Khối lượng công việc là $\binom{m}{n}$ lần giải nhỏ, nên phương pháp chỉ hợp với các tập đa diện nhỏ. Chương 5 thay vào đó đi từ đỉnh này sang đỉnh khác, và chỉ ghé qua một ít đỉnh. Với miền khẩu phần, $m = 5$ và $n = 2$, phép kiểm thử `TestVerticesDiet` tìm bốn đỉnh $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ và $(6, 0)$ trong số $\binom52 = 10$ cặp hàng. Với hình lập phương $[-1, 1]^3$ phép kiểm thử `TestVerticesCube` tìm 8 đỉnh trong số $\binom63 = 20$ bộ ba, mỗi đỉnh có 3 ràng buộc tích cực.

Một tập đa diện có thể không có điểm cực biên nào. Một nửa mặt phẳng là một ví dụ, và lý do là nó chứa một đường thẳng. Đó là trở ngại duy nhất.

::: proposition prop:cvxs-pointed (Tập đa diện không chứa đường thẳng có điểm cực biên) {lean="none: mối liên hệ giữa các đường thẳng trong một đa diện và các đỉnh của nó cần lý thuyết đa diện mà Mathlib không có"}
Cho $P = \{ x : Ax \le b \}$ khác rỗng, và giả sử $P$ không chứa đường thẳng $\{ x + t d : t \in \mathbb{R} \}$ nào với $d \ne 0$. Khi đó $P$ có một điểm cực biên.
:::

::: proof
Chọn $x \in P$ sao cho các hàng tích cực sinh ra một không gian con có số chiều $r$ lớn nhất. Giả sử $r < n$, và chọn $d \ne 0$ với $a_i^{\mathsf T} d = 0$ với mọi $i \in I(x)$. Nếu cũng có $a_i^{\mathsf T} d = 0$ với mọi $i$ khác, thì mọi điểm $x + td$ thỏa mãn $Ax \le b$, và $P$ chứa một đường thẳng. Vậy có một $i \notin I(x)$ với $a_i^{\mathsf T} d \ne 0$. Thay $d$ bởi $-d$ nếu cần, để $a_i^{\mathsf T} d > 0$ với một $i$ như vậy, và cho $t > 0$ là số lớn nhất với $x + td \in P$. Nó là số nhỏ nhất trong các số $(b_i - a_i^{\mathsf T} x)/(a_i^{\mathsf T} d)$ với các $i$ có $a_i^{\mathsf T} d > 0$. Tại $x + td$ các ràng buộc của $I(x)$ vẫn tích cực, vì $a_i^{\mathsf T} d = 0$ với chúng, và thêm một ràng buộc $k$ nữa tích cực. Hàng $a_k$ của nó không nằm trong không gian sinh bởi các hàng của $I(x)$, vì $a_k^{\mathsf T} d > 0$ trong khi các hàng đó trực giao với $d$. Vậy các hàng tích cực tại $x + td$ sinh ra một không gian con số chiều $r + 1$, trái với cách chọn $x$. Do đó $r = n$, và $x$ là điểm cực biên theo @prop:cvxs-extreme-active.
:::

Nếu các cột của $A$ độc lập tuyến tính, thì $Ad = 0$ chỉ khi $d = 0$, nên $P$ không chứa đường thẳng nào. Điều này đúng với mọi tập đa diện có các ràng buộc $x \ge 0$, như các ràng buộc $Ax = b$, $x \ge 0$ của Chương 5. Vậy một tập đa diện khác rỗng loại này có một đỉnh.

## Định lý Minkowski

::: theorem thm:cvxs-minkowski (Định lý Minkowski) {lean="none: Mathlib chỉ có định lý Krein Milman với một bao đóng, chứ không có dạng hữu hạn chiều chính xác"}
Mọi tập lồi compact $K \subseteq \mathbb{R}^n$ là bao lồi của các điểm cực biên của nó.
:::

::: proof
Vì $K$ lồi, $\operatorname{conv}(\operatorname{ext} K) \subseteq K$. Ta chứng minh bao hàm ngược lại bằng quy nạp theo số chiều $d$ của $K$, số chiều của $\operatorname{aff} K$. Nếu $K$ rỗng hoặc là một điểm, không có gì phải chứng minh. Cho $d \ge 1$, và cho $x \in K$.

Trước hết cho $x$ là một điểm của $K$ không nằm trong phần trong tương đối. Bên trong tập afin $\operatorname{aff} K$, một bản sao của $\mathbb{R}^d$, điểm $x$ không là điểm trong của $K$. Theo @thm:cvxs-supporting, dùng bên trong $\operatorname{aff} K$, có một vectơ $a$, song song với $\operatorname{aff} K$ và khác 0, với $\langle a, z \rangle \le \langle a, x \rangle$ với mọi $z \in K$. Cho $H = \{ z : \langle a, z \rangle = \langle a, x \rangle \}$. Tập $F = K \cap H$ compact và lồi, nó chứa $x$, và bao afin của nó nằm trong $H \cap \operatorname{aff} K$, có số chiều $d - 1$. Theo giả thiết quy nạp, $x \in \operatorname{conv}(\operatorname{ext} F)$. Mỗi điểm cực biên $w$ của $F$ là một điểm cực biên của $K$: cho $w = (1 - t) y + t z$ với $y, z \in K$ và $0 < t < 1$. Khi đó $\langle a, y \rangle$ và $\langle a, z \rangle$ không quá $\langle a, x \rangle$, và trung bình có trọng số của chúng là $\langle a, w \rangle = \langle a, x \rangle$, nên cả hai đều bằng giá trị đó. Vậy $y, z \in F$, và $y = z = w$ vì $w$ là điểm cực biên của $F$. Do đó $x \in \operatorname{conv}(\operatorname{ext} K)$.

Bây giờ cho $x \in \operatorname{ri} K$. Chọn một đường thẳng qua $x$ bên trong $\operatorname{aff} K$. Vì $K$ compact và lồi, đường thẳng cắt $K$ theo một đoạn $[y, z]$ chứa $x$. Các đầu mút $y$ và $z$ không nằm trong phần trong tương đối, vì các điểm của đường thẳng nằm quá chúng không thuộc $K$. Theo trường hợp thứ nhất $y, z \in \operatorname{conv}(\operatorname{ext} K)$, và $x$ cũng vậy.
:::

Định lý này là của H. Minkowski [@minkowski1896]. Tính compact là cần thiết: một nửa mặt phẳng đóng không có điểm cực biên, và một hình tròn mở cũng vậy. Cùng với @thm:cvxs-caratheodory, định lý nói rằng mỗi điểm của một tập lồi compact trong $\mathbb{R}^n$ là một tổ hợp lồi của không quá $n + 1$ điểm cực biên.

::: proposition prop:cvxs-minkowski-weyl-bounded (Minkowski và Weyl cho các tập bị chặn) {lean="none: Mathlib không có chứng minh rằng một đa diện bị chặn là bao lồi của hữu hạn điểm"}
Một tập đa diện bị chặn là một đa diện lồi, và một đa diện lồi là một tập đa diện bị chặn.
:::

::: proof
Cho $P$ là một tập đa diện bị chặn. Nó đóng và bị chặn, nên compact, và theo @thm:cvxs-minkowski nó là bao của các điểm cực biên của nó. Theo @prop:cvxs-extreme-active có hữu hạn điểm như vậy. Vậy $P$ là một đa diện lồi.

Ngược lại, cho $Q = \operatorname{conv} \{ v_1, \dots, v_N \}$. Ta phác thảo chứng minh [@rockafellar1970, Section 19]. Với $x \notin Q$ hệ $\sum_j \lambda_j v_j = x$, $\sum_j \lambda_j = 1$, $\lambda \ge 0$ vô nghiệm, và @thm:cvxs-farkas cho $(a, \beta)$ với $\langle a, v_j \rangle \le \beta$ với mọi $j$ và $\langle a, x \rangle > \beta$. Các cặp $(a, \beta)$ với $\langle a, v_j \rangle \le \beta$ với mọi $j$, $\max_i \lvert a_i \rvert \le 1$ và $\beta \le \max_j \lVert v_j \rVert_1$ tạo thành một tập đa diện bị chặn trong $\mathbb{R}^{n+1}$, và cặp ứng với mỗi $x \notin Q$, sau khi co giãn và hạ $\beta$ nếu cần, nằm trong đó. Theo phần đầu nó là bao của hữu hạn điểm, và các bất đẳng thức của chúng cắt ra $Q$.
:::

Nửa đầu của phát biểu bắt nguồn từ Minkowski, và nửa sau từ H. Weyl [@weyl1935]. Với các tập không bị chặn phát biểu trở thành: một tập đa diện là tổng của một đa diện lồi và một nón hữu hạn sinh. Chương 5 dùng trường hợp bị chặn và các đỉnh của @prop:cvxs-extreme-active.

## Ba đa diện lồi

Định lý cho mỗi đa diện lồi hai cách mô tả: bằng các đỉnh và bằng các mặt. Với một đa diện lồi số chiều $n$, một mặt là một tập $P \cap \{ x : a_i^{\mathsf T} x = b_i \}$ có số chiều $n - 1$, và các mặt ứng với các bất đẳng thức không thể bỏ đi. Số lượng của hai loại khác nhau rất nhiều.

1. Hình lập phương $[-1, 1]^n$ có $2n$ mặt $x_i = \pm 1$ và $2^n$ đỉnh $(\pm 1, \dots, \pm 1)$. Mỗi đỉnh có $n$ ràng buộc tích cực, một ràng buộc cho mỗi tọa độ.
2. Đa diện chéo $\{ x : \lVert x \rVert_1 \le 1 \} = \operatorname{conv} \{ \pm e_1, \dots, \pm e_n \}$ có $2n$ đỉnh $\pm e_i$ và $2^n$ mặt $s_1 x_1 + \dots + s_n x_n \le 1$, một mặt cho mỗi cách chọn dấu $s_i = \pm 1$. Với $n = 3$ nó là hình bát diện, với 6 đỉnh và 8 tam giác.
3. Đơn hình $\operatorname{conv} \{ 0, e_1, \dots, e_n \} = \{ x : x \ge 0 , \ x_1 + \dots + x_n \le 1 \}$ có $n + 1$ đỉnh và $n + 1$ mặt.

Hình lập phương và đa diện chéo đối ngẫu với nhau: các đỉnh của hình này ứng với các mặt của hình kia. Trong $\mathbb{R}^3$, công thức Euler $V - E + F = 2$ liên hệ số đỉnh, số cạnh và số mặt. Cắt hình lập phương $[0, 1]^3$ bởi mặt phẳng $x + y + z = \frac52$, và giữ phần có $x + y + z \le \frac52$. Góc $(1, 1, 1)$ mất đi, và một tam giác với các đỉnh $(1, 1, \frac12)$, $(1, \frac12, 1)$ và $(\frac12, 1, 1)$ thế chỗ nó. Vậy hình lập phương bị cắt có 7 mặt và $7 + 3 = 10$ đỉnh. Phép kiểm thử `TestVerticesCutCube` tìm 10 đỉnh trong số $\binom73 = 35$ bộ ba hàng. Nó có 15 cạnh, và $10 - 15 + 7 = 2$. @fig:cvxs-polytope vẽ hình lập phương bị cắt với cả hai cách mô tả.

::: figure fig:cvxs-polytope {fig=c4-cvxs-polytope width=0.95}
Hình lập phương đơn vị bị cắt bởi $x + y + z \le \frac52$, cho bởi 7 bất đẳng thức. (a) 10 đỉnh của nó, tìm được bằng cách giải cả 35 hệ ba hàng, và 15 cạnh của nó. Nhát cắt cho các đỉnh $(1, 1, \frac12)$, $(1, \frac12, 1)$ và $(\frac12, 1, 1)$. (b) 7 mặt của nó: ba hình vuông, ba ngũ giác và tam giác của nhát cắt. Ở đây $V - E + F = 10 - 15 + 7 = 2$.
:::

::: check chk:cvxs-polyhedra
1. Điểm nào trong các điểm $(0, 0)$, $(1, 0)$ và $(\frac12, \frac12)$ là điểm cực biên của tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$? Đếm các ràng buộc tích cực tại mỗi điểm.
2. Tập đa diện $\{ (x, y) : x + y \le 1 , \ x - y \le 1 \}$ có điểm cực biên không? Tập $\{ (x, y) : x + y \le 1 \}$ thì sao?
3. Hình lập phương $[-1, 1]^4$ có bao nhiêu đỉnh và bao nhiêu mặt, và đa diện chéo trong $\mathbb{R}^4$ có bao nhiêu?
:::
