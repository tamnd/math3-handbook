---
title: "Quy hoạch nón"
source: content/C4-optimization/09-interior-point/07-ipm-conic.md
source_hash: "5edff930"
translator: agent
reviewed_by: ""
---

Một quy hoạch tuyến tính đòi hỏi $x \ge 0$, tức là $x \in \mathbb{R}^n_+$. Thay góc tọa độ không âm này bằng một nón lồi đóng $K$. Bài toán "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax = b$ và $x \in K$" có bài toán đối ngẫu "cực đại hóa $\langle b, y \rangle$ với ràng buộc $c - A^{\mathsf T} y \in K^*$", với nón đối ngẫu của @def:cvxs-dual-cone. Đối ngẫu yếu đúng theo cùng một dòng lập luận như với quy hoạch tuyến tính: $\langle c, x \rangle - \langle b, y \rangle = \langle x, c - A^{\mathsf T} y \rangle \ge 0$. Nón bậc hai $\mathcal{Q}_n$ của @eq:cvxs-soc và nón $\mathbb{S}^n_+$ là tự đối ngẫu (@prop:cvxs-self-dual), và @fig:ipm-cones vẽ cả hai.

::: figure fig:ipm-cones {fig=c4-ipm-cones width=1}
(a) Nón bậc hai $\mathcal{Q}_2$, cắt tại $t = 1$. (b) Nón các ma trận nửa xác định dương $\left[\begin{smallmatrix} x & y \\ y & z \end{smallmatrix}\right]$, vẽ trong các tọa độ $(x, y, z)$ và cắt tại $x + z = 2$. Với $u = \frac12 (x + z)$ và $v = \frac12 (x - z)$, các điều kiện $x, z \ge 0$ và $xz \ge y^2$ trở thành $v^2 + y^2 \le u^2$ với $u \ge 0$, nên nón (b) là nón (a) xoay đi $45$ độ.
:::

## Quy hoạch nửa xác định

::: definition def:ipm-sdp (Quy hoạch nửa xác định)
Cho $C, A_1, \dots, A_m \in \mathbb{S}^n$ và $b \in \mathbb{R}^m$, với $\langle X, Y \rangle = \operatorname{tr}(XY)$. Một **quy hoạch nửa xác định** là bài toán
$$ \text{minimize } \langle C, X \rangle \quad \text{subject to} \quad \langle A_i, X \rangle = b_i \ (i = 1, \dots, m) , \quad X \succeq 0 , $$ {#eq:ipm-sdp}
và bài toán đối ngẫu của nó là
$$ \text{maximize } \langle b, y \rangle \quad \text{subject to} \quad S = C - \sum_{i=1}^m y_i A_i \succeq 0 . $$ {#eq:ipm-sdp-dual}
:::

::: lean def:ipm-sdp
:::

Quy hoạch tuyến tính là trường hợp các ma trận đường chéo. Dạng đối ngẫu nói rằng một hàm afin của $y$ nhận giá trị trong $\mathbb{S}^n_+$, một bất đẳng thức ma trận tuyến tính.

::: theorem thm:ipm-sdp-duality (Đối ngẫu cho quy hoạch nửa xác định) {lean="none: phần thứ hai cần đối ngẫu mạnh cho quy hoạch nửa xác định, mà Mathlib không có"}
1. Nếu $X$ chấp nhận được cho @eq:ipm-sdp và $y$ chấp nhận được cho @eq:ipm-sdp-dual, thì $\langle C, X \rangle - \langle b, y \rangle = \langle X, S \rangle \ge 0$.
2. Nếu cả hai bài toán có điểm chấp nhận được ngặt, với $X \succ 0$ và $S \succ 0$, thì cả hai có nghiệm và giá trị của chúng bằng nhau.
:::

::: proof
1. $\langle b, y \rangle = \sum_i y_i \langle A_i, X \rangle$, nên hiệu bằng $\langle C - \sum_i y_i A_i, X \rangle = \operatorname{tr}(SX)$. Với căn bậc hai của @thm:spec-square-root, $\operatorname{tr}(SX) = \operatorname{tr}(S^{1/2} X S^{1/2}) \ge 0$, vì $S^{1/2} X S^{1/2}$ nửa xác định dương. 2. Đây là một trường hợp của đối ngẫu mạnh cho quy hoạch nón dưới một điều kiện kiểu Slater [@boyd2004, Section 5.9]; xem thêm [@vandenberghe1996].
:::

Khi không có tính chấp nhận được ngặt, các giá trị có thể khác nhau, hoặc một giá trị có thể không đạt được, điều không bao giờ xảy ra với quy hoạch tuyến tính. Hai ví dụ cho thấy phạm vi của lớp bài toán này. Trị riêng lớn nhất của $A \in \mathbb{S}^n$ là giá trị của "cực tiểu hóa $t$ với ràng buộc $tI - A \succeq 0$", có bài toán đối ngẫu là "cực đại hóa $\operatorname{tr}(AX)$ với ràng buộc $\operatorname{tr} X = 1$, $X \succeq 0$" (@exr:ipm-lambda-max-dual). Bài toán đối ngẫu @eq:ldual-partition-dual của bài toán phân hoạch ở Chương 4 là "cực đại hóa $-\sum_i \nu_i$ với ràng buộc $W + \operatorname{diag} \nu \succeq 0$". Đây là @eq:ipm-sdp-dual với $y = \nu$, $b = -e$, $C = W$ và $A_i = -e_i e_i^{\mathsf T}$, nên bài toán đối ngẫu của nó là
$$ \text{minimize } \langle W, X \rangle \quad \text{subject to} \quad X_{ii} = 1 \ (i = 1, \dots, n) , \quad X \succeq 0 . $$
Với mỗi $x \in \{ -1, 1 \}^n$, ma trận $X = x x^{\mathsf T}$ chấp nhận được với $\langle W, X \rangle = \langle x, Wx \rangle$. Vậy quy hoạch này là bài toán phân hoạch bỏ đi điều kiện $X$ có hạng $1$. Cả hai quy hoạch đều chấp nhận được ngặt, với $X = I$ và với một $\nu$ lớn, nên giá trị của mỗi bài toán là $d^* \approx -95.45$ của Chương 4. Số theta của L. Lovász, một cận của dung lượng Shannon của một đồ thị, cũng là giá trị của một quy hoạch nửa xác định [@lovasz1979a].

## Quy hoạch nón bậc hai

Một **quy hoạch nón bậc hai** cực tiểu hóa một hàm tuyến tính với các ràng buộc là phương trình tuyến tính và các ràng buộc $\lVert A_i x + b_i \rVert \le \langle c_i, x \rangle + d_i$. Mỗi ràng buộc như vậy đặt một ảnh afin của $x$ vào một nón $\mathcal{Q}_{k}$. Quy hoạch tuyến tính là trường hợp $A_i = 0$, và một ràng buộc bậc hai lồi có thể được viết dưới dạng này. Bình phương tối thiểu với một ma trận không chắc chắn là một ví dụ. Giả sử ma trận $A$ chỉ được biết sai khác một sai số $\Delta$ với $\lVert \Delta \rVert \le \rho$ theo chuẩn phổ, và ta cực tiểu hóa phần dư xấu nhất. Với $Ax \ne b$ và $x \ne 0$,
$$ \max_{\lVert \Delta \rVert \le \rho} \lVert (A + \Delta) x - b \rVert = \lVert Ax - b \rVert + \rho \lVert x \rVert . $$
Bất đẳng thức tam giác cho "$\le$", và $\Delta = \rho \, u x^{\mathsf T} / \lVert x \rVert$ với $u = (Ax - b)/\lVert Ax - b \rVert$ cho dấu bằng. Khi đó bài toán là "cực tiểu hóa $t_1 + \rho t_2$ với ràng buộc $\lVert Ax - b \rVert \le t_1$ và $\lVert x \rVert \le t_2$", một quy hoạch nón bậc hai.

## Hàm chắn cho các nón

Hàm chắn của $\mathbb{R}^n_+$ là $-\sum_j \log x_j$. Hai nón còn lại có các hàm chắn cùng loại.

::: proposition prop:ipm-socp-barrier (Hàm chắn của hai nón) {lean="none: Mathlib không có kết quả về tính lồi của lôgarit của định thức"}
1. Hàm $\varphi(x, t) = -\log (t^2 - \lVert x \rVert^2)$ lồi trên phần trong của $\mathcal{Q}_n$, và $\varphi(sx, st) = \varphi(x, t) - 2 \log s$ với $s > 0$.
2. Hàm $\varphi(X) = -\log \det X$ lồi trên các ma trận xác định dương, và $\varphi(sX) = \varphi(X) - n \log s$.
:::

::: proof
1. Viết $t^2 - \lVert x \rVert^2 = t \, (t - \lVert x \rVert^2/t)$. Hàm $\lVert x \rVert^2/t$ là phối cảnh của $\lVert x \rVert^2$, nên lồi theo @prop:cvxf-perspective. Vậy $t - \lVert x \rVert^2/t$ lõm và dương, và $-\log$ của nó lồi theo @prop:cvxf-composition, vì $-\log$ lồi và giảm. Cộng thêm hàm lồi $-\log t$. 2. Tính lồi là @exr:ipm-logdet-self-concordant. Trong cả hai phần, quy tắc co giãn suy ra từ $\det(sX) = s^n \det X$ và $(st)^2 - \lVert sx \rVert^2 = s^2 (t^2 - \lVert x \rVert^2)$.
:::

Một hàm chắn với $\varphi(s x) = \varphi(x) - \vartheta \log s$ có tham số $\vartheta$: tham số này bằng $n$ với $\mathbb{R}^n_+$, bằng $2$ với $\mathcal{Q}_n$ và bằng $n$ với $\mathbb{S}^n_+$. Lấy đạo hàm tại $s = 1$ cho $\langle \nabla \varphi(x), x \rangle = -\vartheta$. Tại một điểm $x^*(t)$ của đường trung tâm của một quy hoạch nón, điều kiện tối ưu có dạng $t(c - A^{\mathsf T} y) = -\nabla \varphi(x)$ với một $y$ nào đó. Với ba nón này, $-\nabla \varphi(x)$ nằm trong $K^*$: nó là $X^{-1} e$, $X^{-1}$, hoặc $2(-x, t)/(t^2 - \lVert x \rVert^2)$. Vậy $y$ chấp nhận được đối ngẫu, và khe đối ngẫu là
$$ \langle x, c - A^{\mathsf T} y \rangle = -\frac{\langle x, \nabla \varphi(x) \rangle}{t} = \frac{\vartheta}{t} . $$
Với một tích các nón, các tham số cộng lại, và $\vartheta$ đóng vai trò của $m$ trong @thm:ipm-central-path-gap. Ba hàm chắn này là tự tương hợp, và các phương pháp bám đường chuyển sang được với cận $O(\sqrt \vartheta \log(1/\varepsilon))$ cho số bước Newton [@nesterov1994].

::: check chk:ipm-conic
Chứng minh rằng $\left[\begin{smallmatrix} t & -1 \\ -1 & t \end{smallmatrix}\right] \succeq 0$ khi và chỉ khi $t \ge 1$, và do đó trị riêng lớn nhất của $A = \left[\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\right]$ là $1$. Tìm một ma trận $X \succeq 0$ với $\operatorname{tr} X = 1$ và $\operatorname{tr}(AX) = 1$, và như vậy là một chứng chỉ cho giá trị này.
:::
