---
title: Bổ đề Farkas và các định lý luân phiên
source: content/C4-optimization/01-convex-sets/06-cvxs-farkas.md
source_hash: "f06331b2"
translator: agent
reviewed_by: ""
---

Một hệ phương trình tuyến tính $Ax = b$ hoặc có nghiệm, hoặc có một vectơ $y$ với $A^{\mathsf T} y = 0$ và $b^{\mathsf T} y \ne 0$: một tổ hợp của các phương trình có dạng $0 = c$ với một số $c \ne 0$. Đây là phát biểu của A1 rằng $b$ thuộc không gian cột khi và chỉ khi nó trực giao với không gian không của $A^{\mathsf T}$. Bổ đề Farkas là cùng phát biểu đó cho các phương trình với điều kiện $x \ge 0$. Chứng minh là sự tách của @thm:cvxs-separation, áp dụng cho nón của các cột.

## Bổ đề Farkas

::: theorem thm:cvxs-farkas (Bổ đề Farkas) {lean="none: Mathlib không có dạng ma trận của bổ đề Farkas và không có chứng minh rằng một nón sinh hữu hạn là đóng"}
Cho $A$ là một ma trận $m \times k$ và $b \in \mathbb{R}^m$. Đúng một trong hai hệ sau có nghiệm.

1. $Ax = b$ và $x \ge 0$, với $x \in \mathbb{R}^k$.
2. $A^{\mathsf T} y \ge 0$ và $b^{\mathsf T} y < 0$, với $y \in \mathbb{R}^m$.
:::

::: proof
Hai hệ không thể cùng có nghiệm: nếu $x$ là nghiệm của hệ thứ nhất và $y$ là nghiệm của hệ thứ hai, thì
$$ 0 \le (A^{\mathsf T} y)^{\mathsf T} x = y^{\mathsf T} A x = y^{\mathsf T} b < 0 , $$
vì $A^{\mathsf T} y \ge 0$ và $x \ge 0$. Bây giờ cho hệ thứ nhất vô nghiệm. Khi đó $b$ không thuộc nón $K = \{ Ax : x \ge 0 \}$ của các cột của $A$. Nón này lồi, và nó đóng theo @prop:cvxs-cone-closed. Cho $p = P_K(b)$ và $y = p - b \ne 0$. Theo @lem:cvxs-cone-projection, $\langle y, z \rangle \ge 0$ với mọi $z \in K$, và $\langle y, p \rangle = 0$. Với $z = a_i$, các cột của $A$, điều này cho $A^{\mathsf T} y \ge 0$. Và $b^{\mathsf T} y = \langle p - y, y \rangle = 0 - \lVert y \rVert^2 < 0$.
:::

Đây là **bổ đề Farkas về nón** [@farkas1902]. Một phát biểu kiểu này, trong đó đúng một trong hai hệ có nghiệm, là một **định lý luân phiên**. Giá trị của nó nằm ở bằng chứng. Để chứng minh $Ax = b$, $x \ge 0$ có nghiệm, ta chỉ ra một nghiệm $x$. Để chứng minh nó vô nghiệm, ta chỉ ra một vectơ $y$ của hệ thứ hai, và bất kỳ ai cũng có thể kiểm tra hai điều kiện $A^{\mathsf T} y \ge 0$ và $b^{\mathsf T} y < 0$ bằng vài phép nhân. Không bao giờ cần tìm kiếm trên mọi $x$.

Trong ngôn ngữ của nón, @eq:cvxs-dual-finite nói rằng $A^{\mathsf T} y \ge 0$ nghĩa là $y \in K^*$. Vậy bổ đề nói: hoặc $b \in K$, hoặc có một $y \in K^*$ với $\langle y, b \rangle < 0$. Siêu phẳng $\{ z : \langle y, z \rangle = 0 \}$ qua 0 có nón ở một phía và $b$ nằm hẳn ở phía kia. @fig:cvxs-farkas vẽ cả hai trường hợp.

::: figure fig:cvxs-farkas {fig=c4-cvxs-farkas width=0.95}
Hai trường hợp của @thm:cvxs-farkas cho các cột $a_1 = (1, 0)$, $a_2 = (1, 1)$ và $a_3 = (0, 1)$, có nón là góc phần tư. (a) $b = (2, 3)$ nằm trong nón, và $Ax = b$ có nghiệm $x = (0, 2, 1) \ge 0$. (b) $b = (1, -1)$ nằm ngoài nón. Hình chiếu của nó lên nón là $p = (1, 0)$, và $y = p - b = (0, 1)$ là một bằng chứng: $A^{\mathsf T} y = (0, 1, 1) \ge 0$ và $\langle b, y \rangle = -1 < 0$. Đường thẳng $\langle y, z \rangle = 0$ tách $b$ khỏi nón.
:::

Ví dụ: cho các cột của $A$ là $(1, 0)$, $(1, 1)$ và $(0, 1)$, sinh ra góc phần tư $\mathbb{R}^2_+$. Với $b = (2, 3)$ hệ thứ nhất có nghiệm $x = (0, 2, 1)$, và nhiều nghiệm khác. Với $b = (1, -1)$ nó vô nghiệm, vì mọi điểm của nón có tọa độ thứ hai không âm. Bằng chứng là $y = (0, 1)$: $A^{\mathsf T} y = (0, 1, 1) \ge 0$ và $b^{\mathsf T} y = -1 < 0$.

Chứng minh tìm bằng chứng bằng cách chiếu $b$ lên nón của các cột. Phép chiếu là một bài toán bình phương tối thiểu với điều kiện $x \ge 0$:
$$ \text{cực tiểu hóa } \lVert Ax - b \rVert \quad \text{với điều kiện } x \ge 0 . $$ {#eq:cvxs-nnls}
Theo @lem:cvxs-cone-projection, với $z = Aw$ cho $w \ge 0$, một điểm $x \ge 0$ là nghiệm của @eq:cvxs-nnls khi và chỉ khi phần dư $r = b - Ax$ thỏa mãn $A^{\mathsf T} r \le 0$ và $x^{\mathsf T} A^{\mathsf T} r = 0$. Mỗi số hạng $x_j (A^{\mathsf T} r)_j$ của tổng cuối là $\le 0$, nên mỗi số hạng bằng 0: một cột với $x_j > 0$ có $(A^{\mathsf T} r)_j = 0$. Phương pháp của C. Lawson và R. Hanson giữ một tập $P$ các cột đang dùng. Nó thêm cột $j$ có $(A^{\mathsf T} r)_j > 0$ lớn nhất, hướng mà $\lVert Ax - b \rVert$ giảm nhanh nhất [@lawson1974]. Sau đó nó giải một bài toán bình phương tối thiểu trên các cột của $P$, và lùi về biên của $x \ge 0$ khi một trọng số sắp trở thành âm.

::: algorithm alg:cvxs-nnls-cone (Phép chiếu lên một nón hữu hạn sinh bằng bình phương tối thiểu không âm) {lean="none: thủ tục là một phương pháp lặp trên các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
1. $x \leftarrow 0$, $P \leftarrow \emptyset$
2. lặp
3. | $r \leftarrow b - Ax$, $w \leftarrow A^{\mathsf T} r$
4. | nếu $w_j \le \text{tol}$ với mọi $j \notin P$: dừng
5. | thêm vào $P$ chỉ số $j \notin P$ có $w_j$ lớn nhất
6. | lặp
7. | | $z \leftarrow$ nghiệm bình phương tối thiểu trên các cột của $P$, với $z_j = 0$ khi $j \notin P$
8. | | nếu $z_j > \text{tol}$ với mọi $j \in P$: $x \leftarrow z$, và thoát vòng lặp này
9. | | $\alpha \leftarrow \min \{ x_j / (x_j - z_j) : j \in P , \ z_j \le \text{tol} \}$, $x \leftarrow x + \alpha (z - x)$
10. | | bỏ khỏi $P$ mỗi $j$ có $x_j \le \text{tol}$, và đặt $x_j \leftarrow 0$
11. trả về $x$ và $r = b - Ax$; nếu $r \ne 0$, thì $y = -r$ là một bằng chứng của @thm:cvxs-farkas
:::

Hàm `NNLS` của gói `convex` chạy thuật toán, và `Farkas` trả về hoặc một nghiệm $x$ hoặc bằng chứng $y = -r = p - b$. Bước bình phương tối thiểu dùng hệ phương trình chuẩn, an toàn cho các ví dụ nhỏ của chương này; C3, Chương 4, trình bày các phương pháp ổn định với phân tích QR. Phép kiểm thử `TestNNLSConditions` kiểm tra $x \ge 0$, $A^{\mathsf T} r \le 0$ và $x_j (A^{\mathsf T} r)_j = 0$ trên 200 bài toán ngẫu nhiên, và phép kiểm thử `TestFarkasCertificate` tìm bằng chứng $y = (0, 1)$ của ví dụ ở trên.

## Bất đẳng thức

Phần lớn các hệ trong cuốn sách này là các bất đẳng thức $Ax \le b$ với $x$ tự do. Chúng quy về bổ đề.

::: corollary cor:cvxs-farkas-inequalities (Bổ đề Farkas cho bất đẳng thức) {lean="none: chứng minh cần bổ đề Farkas, mà Mathlib không có ở dạng này"}
Cho $A$ là một ma trận $m \times n$ và $b \in \mathbb{R}^m$. Đúng một trong hai hệ sau có nghiệm.

1. $Ax \le b$, với $x \in \mathbb{R}^n$.
2. $u \ge 0$, $A^{\mathsf T} u = 0$ và $b^{\mathsf T} u < 0$, với $u \in \mathbb{R}^m$.
:::

::: proof
Viết $x = x^+ - x^-$ với $x^+, x^- \ge 0$, và thêm một biến bù $s = b - Ax \ge 0$. Khi đó hệ thứ nhất có nghiệm khi và chỉ khi $A x^+ - A x^- + s = b$ có nghiệm với $x^+, x^-, s \ge 0$. Đây là hệ thứ nhất của @thm:cvxs-farkas cho ma trận $[A, \ -A, \ I]$. Hệ thứ hai của nó đòi $u$ với $A^{\mathsf T} u \ge 0$, $-A^{\mathsf T} u \ge 0$, $u \ge 0$ và $b^{\mathsf T} u < 0$, chính là hệ thứ hai ở đây.
:::

Vectơ $u$ cho biết cách cộng các bất đẳng thức: $u^{\mathsf T} A x \le u^{\mathsf T} b$ đúng với mọi nghiệm $x$, vì $u \ge 0$. Với $A^{\mathsf T} u = 0$ và $b^{\mathsf T} u < 0$ nó thành $0 \le$ một số âm. Vậy không có nghiệm. Hệ quả nói rằng mọi hệ vô nghiệm đều có thể bị bác bỏ theo chính cách này.

Ví dụ: thêm một ngân sách vào bài toán khẩu phần của @eq:cvxs-diet. Trang trại có thể chi nhiều nhất 6 mỗi ngày, nên $3x + 2y \le 6$. Ở dạng $Ax \le b$ sáu hàng là
$$ -2x - y \le -4 , \quad -x - y \le -3 , \quad -x - 3y \le -6 , \quad 3x + 2y \le 6 , \quad -x \le 0 , \quad -y \le 0 . $$
Vectơ $u = (1, 1, 0, 1, 0, 0)$ là $\ge 0$, và $A^{\mathsf T} u = (-2 - 1 + 3, \ -1 - 1 + 2) = (0, 0)$ và $b^{\mathsf T} u = -4 - 3 + 6 = -1 < 0$. Nói bằng lời: hai nhu cầu đầu cộng lại cho $3x + 2y \ge 7$, còn ngân sách nói $3x + 2y \le 6$. Đây là cận ở phần mở đầu đọc theo chiều ngược lại. Phép kiểm thử `TestDietBudgetCertificate` kiểm tra $u$, và tìm một bằng chứng bằng `Farkas` từ hệ $A^{\mathsf T} u = 0$, $b^{\mathsf T} u = -1$, $u \ge 0$.

## Định lý Gordan

Các bất đẳng thức ngặt cần thêm một bước: $Ax < 0$ có nghiệm khi và chỉ khi $Ax \le -\mathbf{1}$ có nghiệm, trong đó $\mathbf{1}$ là vectơ toàn số một. Thật vậy, nếu $Ax < 0$, thì $tx$ thỏa mãn $A(tx) \le -\mathbf{1}$ với một $t > 0$ đủ lớn.

::: corollary cor:cvxs-gordan (Định lý Gordan) {lean="none: chứng minh cần bổ đề Farkas, mà Mathlib không có ở dạng này"}
Cho $A$ là một ma trận $m \times n$. Đúng một trong hai hệ sau có nghiệm.

1. $Ax < 0$, với $x \in \mathbb{R}^n$.
2. $y \ge 0$, $y \ne 0$ và $A^{\mathsf T} y = 0$, với $y \in \mathbb{R}^m$.
:::

::: proof
Hệ thứ nhất có nghiệm khi và chỉ khi $Ax \le -\mathbf{1}$ có nghiệm. Theo @cor:cvxs-farkas-inequalities với $b = -\mathbf{1}$, điều này không xảy ra khi và chỉ khi có $y \ge 0$ với $A^{\mathsf T} y = 0$ và $-\mathbf{1}^{\mathsf T} y < 0$. Với $y \ge 0$ điều kiện cuối nói rằng $y \ne 0$.
:::

P. Gordan chứng minh điều này năm 1873, trước Farkas [@gordan1873]. Ở Chương 3 nó cho điều kiện Fritz John. Tại một cực tiểu địa phương với các ràng buộc bất đẳng thức, có một tổ hợp không âm của các gradient của hàm mục tiêu và của các ràng buộc tích cực, với các trọng số không đồng thời bằng 0, bằng không. T. Motzkin gộp các bất đẳng thức ngặt và không ngặt vào một định lý cùng loại [@motzkin1936].

::: check chk:cvxs-farkas
1. Chứng minh rằng $x_1 + 2x_2 = -1$, $x \ge 0$ vô nghiệm, và cho một bằng chứng $y$.
2. Tìm một bằng chứng rằng $x \le 1$ và $-x \le -2$ không có nghiệm chung, và giải thích nó bằng lời.
3. Dùng định lý Gordan để quyết định hệ $x_1 - x_2 < 0$, $x_2 - x_1 < 0$ có nghiệm hay không.
:::
