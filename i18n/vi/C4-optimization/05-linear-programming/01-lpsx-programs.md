---
title: "Các bài toán quy hoạch tuyến tính"
source: content/C4-optimization/05-linear-programming/01-lpsx-programs.md
source_hash: "b690523d"
translator: agent
reviewed_by: ""
---

Một bài toán quy hoạch tuyến tính tìm giá trị tốt nhất của một hàm tuyến tính trên một tập được cắt ra bởi các phương trình và bất phương trình tuyến tính. Mục này đưa ra ba ví dụ rồi viết mọi bài toán quy hoạch tuyến tính dưới một dạng, dạng mà phần còn lại của chương sử dụng.

::: definition def:lpsx-linear-program (Bài toán quy hoạch tuyến tính)
Một **bài toán quy hoạch tuyến tính** là một bài toán có dạng
$$ \begin{gathered} \text{cực tiểu hóa (hoặc cực đại hóa) } \langle c, x \rangle \quad \text{với ràng buộc} \\ \langle a_i, x \rangle \le b_i \ (i \in I) , \quad \langle a_i, x \rangle \ge b_i \ (i \in J) , \quad \langle a_i, x \rangle = b_i \ (i \in E) , \end{gathered} $$
với $x \in \mathbb{R}^n$ và một vectơ chi phí $c \in \mathbb{R}^n$. Hữu hạn ràng buộc được cho bởi các vectơ $a_i \in \mathbb{R}^n$, các số $b_i$ và ba tập chỉ số hữu hạn rời nhau $I$, $J$, $E$. **Quy hoạch tuyến tính** là ngành nghiên cứu các bài toán như vậy và các phương pháp giải chúng.
:::

::: lean def:lpsx-linear-program
:::

Tập chấp nhận được của một bài toán quy hoạch tuyến tính là một tập đa diện theo nghĩa của @def:cvxs-polyhedron, vì mỗi phương trình là một cặp bất phương trình. Nó có thể rỗng hoặc không bị chặn. Giá trị tối ưu $p^*$ được định nghĩa như trong Chương 3. Nó bằng $+\infty$ nếu tập chấp nhận được rỗng, và bằng $-\infty$ với một bài toán cực tiểu hóa nếu chi phí không bị chặn dưới trên tập chấp nhận được. Trong hai trường hợp này bài toán lần lượt được gọi là không chấp nhận được và không bị chặn.

## Ba ví dụ

Bài toán khẩu phần @eq:lpsx-diet là một bài toán quy hoạch tuyến tính với $n = 2$ biến và năm bất phương trình. Từ nay ta viết các biến của nó là $x_1$, $x_2$. Với $m$ chất dinh dưỡng và $n$ loại thức ăn, cho $a_{ij}$ là lượng chất dinh dưỡng $i$ trong một đơn vị thức ăn $j$. Cho $r_i$ là nhu cầu về chất dinh dưỡng $i$, và cho $c_j$ là giá của thức ăn $j$. Khẩu phần rẻ nhất là nghiệm của
$$ \text{cực tiểu hóa } \langle c, x \rangle \quad \text{với ràng buộc} \quad Ax \ge r , \quad x \ge 0 . $$
Các bất đẳng thức giữa các vectơ đúng theo từng thành phần.

*Vận tải.* Một công ty sản xuất một sản phẩm ở hai nhà máy, với lượng cung $30$ và $40$ đơn vị mỗi tuần, và bán nó ở ba thị trường, với nhu cầu $20$, $25$ và $25$. Một đơn vị gửi từ nhà máy $i$ đến thị trường $j$ tốn $c_{ij}$, với
$$ (c_{ij}) = \begin{pmatrix} 4 & 6 & 9 \\ 5 & 3 & 7 \end{pmatrix} . $$
Cho $x_{ij} \ge 0$ là lượng gửi từ nhà máy $i$ đến thị trường $j$. Mỗi nhà máy chuyển hết lượng cung của nó và mỗi thị trường nhận đủ nhu cầu của nó, vì cả hai đều có tổng là $70$.

::: definition def:lpsx-transportation (Bài toán vận tải)
Cho $s_1, \dots, s_p \ge 0$ là các lượng cung và $d_1, \dots, d_q \ge 0$ là các nhu cầu, với $\sum_i s_i = \sum_j d_j$, và cho $c_{ij}$ là các chi phí đơn vị. **Bài toán vận tải** là
$$ \begin{gathered} \text{cực tiểu hóa } \sum_{i, j} c_{ij} x_{ij} \quad \text{với ràng buộc} \\ \sum_j x_{ij} = s_i \ (i = 1, \dots, p) , \quad \sum_i x_{ij} = d_j \ (j = 1, \dots, q) , \quad x \ge 0 . \end{gathered} $$ {#eq:lpsx-transport}
:::

::: lean def:lpsx-transportation
:::

Ví dụ có $6$ biến và $5$ phương trình. Các phương trình không độc lập: tổng của hai phương trình cung bằng tổng của ba phương trình cầu. @sec:lpsx-applications giải bài toán này. Phương án tốt nhất tốn $350$, và @fig:lpsx-transport cho thấy phương án đó.

::: figure fig:lpsx-transport {fig=c4-lpsx-transport width=0.75}
Hai nhà máy với lượng cung $30$ và $40$ và ba thị trường với nhu cầu $20$, $25$ và $25$. Chi phí đơn vị của mỗi tuyến được ghi gần nhà máy. Bốn tuyến của phương án tối ưu được vẽ đậm, với các lượng $20$, $10$, $25$ và $15$ gần các thị trường. Hai tuyến còn lại không chở gì. Tổng chi phí là $350$.
:::

*Luồng trong một mạng.* Trong @sec:networks, giao thông quanh một khu phố có bốn đường một chiều (@fig:traffic-network) cho bốn phương trình với nghiệm tổng quát
$$ (x_1, x_2, x_3, x_4) = (200 + t, \ t - 200, \ t - 100, \ t) . $$
Các luồng không thể âm, nên $t \ge 200$. Giả sử thành phố muốn tổng lưu lượng trong khu phố là nhỏ nhất, $x_1 + x_2 + x_3 + x_4 = 4t - 100$. Đây là một bài toán quy hoạch tuyến tính theo $x$: cực tiểu hóa tổng với ràng buộc là bốn phương trình cân bằng và $x \ge 0$. Nghiệm của nó là $t = 200$, các luồng $(400, 0, 100, 200)$ và tổng $700$. Tổng quát, sự cân bằng tại các nút của một mạng là một hệ $Ex = b$, trong đó $E$ là [[incidence-matrix|ma trận liên thuộc]] của đồ thị có hướng và $b$ cho lượng đi vào hoặc đi ra tại mỗi nút. Một luồng có chi phí nhỏ nhất cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ex = b$ và $x \ge 0$. Bài toán vận tải là trường hợp một mạng có một cung từ mỗi nhà máy đến mỗi thị trường.

## Dạng chuẩn

Các thuật toán của chương này chỉ nhận một dạng.

::: definition def:lpsx-standard-form (Dạng chuẩn)
**Dạng chuẩn của quy hoạch tuyến tính** là bài toán
$$ \text{cực tiểu hóa } \langle c, x \rangle \quad \text{với ràng buộc} \quad Ax = b , \quad x \ge 0 , $$ {#eq:lpsx-standard}
với một ma trận $A$ cỡ $m \times n$, $b \in \mathbb{R}^m$ và $c \in \mathbb{R}^n$. Tập chấp nhận được của nó là $P = \{ x \in \mathbb{R}^n : Ax = b , \ x \ge 0 \}$.
:::

::: lean def:lpsx-standard-form
:::

Mọi bài toán quy hoạch tuyến tính đều có thể đưa về dạng này bằng bốn phép biến đổi, các phép này không làm thay đổi nghiệm về bản chất.

1. Cực đại hóa $\langle c, x \rangle$ là cực tiểu hóa $\langle -c, x \rangle$.
2. Một bất phương trình $\langle a_i, x \rangle \le b_i$ trở thành phương trình $\langle a_i, x \rangle + s_i = b_i$ với một biến mới $s_i \ge 0$.
3. Một bất phương trình $\langle a_i, x \rangle \ge b_i$ trở thành $\langle a_i, x \rangle - s_i = b_i$ với $s_i \ge 0$.
4. Một biến $x_j$ không có ràng buộc về dấu được viết là $x_j = x_j^+ - x_j^-$ với $x_j^+, x_j^- \ge 0$.

Biến mới $s_i$ ở các bước 2 và 3 là một **biến bù**. Nó đo ràng buộc còn cách bao xa để trở thành tích cực, và nó có chi phí $0$. Một điểm chấp nhận được của bài toán cũ cho một điểm chấp nhận được của bài toán mới với cùng chi phí, và ngược lại. Ở bước 4 một điểm của bài toán mới cho $x_j = x_j^+ - x_j^-$, và một điểm của bài toán cũ cho $x_j^+ = \max(x_j, 0)$ và $x_j^- = \max(-x_j, 0)$.

Với bài toán khẩu phần, ba nhu cầu nhận các biến bù $s_1, s_2, s_3$, và dạng chuẩn có $n = 5$ biến $(x_1, x_2, s_1, s_2, s_3)$, với
$$ A = \begin{pmatrix} 2 & 1 & -1 & 0 & 0 \\ 1 & 1 & 0 & -1 & 0 \\ 1 & 3 & 0 & 0 & -1 \end{pmatrix} , \qquad b = \begin{pmatrix} 4 \\ 3 \\ 6 \end{pmatrix} , \qquad c = (3, 2, 0, 0, 0) . $$ {#eq:lpsx-diet-standard}
Khẩu phần tối ưu $(1, 2)$ trở thành $(1, 2, 0, 0, 1)$: hai nhu cầu đầu được đáp ứng vừa đủ, và nhu cầu thứ ba dư $1$ đơn vị.

Từ nay ta giả sử các hàng của $A$ độc lập tuyến tính, để $A$ có hạng $m$ và $m \le n$. Điều này không làm mất tính tổng quát. Nếu $Ax = b$ có nghiệm, một hàng là tổ hợp của các hàng khác có thể bị xóa, và tập nghiệm không đổi. Nếu $Ax = b$ vô nghiệm, bài toán không chấp nhận được. @sec:lpsx-start tìm và xóa những hàng như vậy, như với bài toán vận tải.

## Một bài toán lồi

Một bài toán quy hoạch tuyến tính là một bài toán lồi theo nghĩa của @def:kkt-convex-problem, vì một hàm tuyến tính là lồi và tập chấp nhận được là một tập đa diện. Vậy mọi điểm cực tiểu địa phương đều là toàn cục (@prop:kkt-local-global). Các ràng buộc là tuyến tính, nên các điều kiện KKT đúng tại mỗi điểm cực tiểu mà không cần điều kiện chính quy nào, theo lập luận của @sec:kkt-worked. Với dạng chuẩn, chúng nói rằng có một $y \in \mathbb{R}^m$ với
$$ c - A^{\mathsf T} y \ge 0 \quad \text{và} \quad x_j (c - A^{\mathsf T} y)_j = 0 \ \text{với mọi } j . $$
Ở đây $y = -\nu$ với các nhân tử $\nu$ của các phương trình $Ax - b = 0$, và $c - A^{\mathsf T} y$ là vectơ $\lambda$ các nhân tử của $x \ge 0$. Vectơ $y$ là một điểm chấp nhận được của bài toán đối ngẫu @eq:ldual-lp-dual của Chương 4. @sec:lpsx-duality chứng minh lại các sự kiện này bằng ngôn ngữ của quy hoạch tuyến tính, và phương pháp đơn hình tính $x$ và $y$ cùng lúc.

Có hai điều đặc biệt ở các bài toán quy hoạch tuyến tính. Thứ nhất, giá trị tối ưu luôn đạt được mỗi khi nó hữu hạn (@thm:lpsx-fundamental), trong khi $\inf_{x > 0} 1/x = 0$ không đạt được. Thứ hai, luôn có thể tìm một điểm tối ưu trong hữu hạn điểm, các góc của $P$. Mục tiếp theo chứng minh cả hai điều.

::: check chk:lpsx-programs
Viết bài toán "cực đại hóa $x_1 - x_2$ với ràng buộc $x_1 + x_2 \le 2$ và $x_1 - x_2 \ge -1$, với $x_2 \ge 0$ và $x_1$ tự do" dưới dạng chuẩn. $A$, $b$ và $c$ là gì?
:::
