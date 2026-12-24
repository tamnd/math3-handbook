---
title: Điều mà dữ kiện giải tích che giấu
source: content/N9-partial-differential-equations/01-examples-classification/07-pcl-limits.md
source_hash: "14dc185f"
translator: agent
reviewed_by: ""
---

Định lý Cauchy-Kovalevskaya cần một mặt không đặc trưng, cùng với dữ kiện và nghiệm giải tích. Mục này xem xét từng điều kiện đó.

## Một mặt đặc trưng

Đường thẳng $t = 0$ là đặc trưng đối với phương trình truyền nhiệt. Phương trình $u_t = u_{xx}$ cho mọi đạo hàm của $u$ theo $t$ tại $t = 0$, vì $\partial_t^k u = \partial_x^{2k} u$. Vậy có đúng một chuỗi lũy thừa hình thức theo $t$. Kovalevskaya đã chỉ ra rằng chuỗi này có thể phân kỳ [@kovalevskaya1875].

::: proposition prop:pcl-heat-diverges (Một chuỗi phân kỳ cho phương trình truyền nhiệt) {lean="none: needs the radius of convergence of a power series in two variables built from the heat equation; Mathlib has no such formal solution"}
Cho $u_0(x) = \frac{1}{1 + x^2}$. Chuỗi
$$ \sum_{k=0}^{\infty} \frac{t^k}{k!} u_0^{(2k)}(x) $$ {#eq:pcl-heat-series}
phân kỳ với mỗi $x$ thực và mỗi $t \ne 0$. Vậy không có hàm $u$ nào giải tích thực gần một điểm $(x, 0)$ mà thỏa mãn $u_t = u_{xx}$ ở đó với $u(x, 0) = u_0(x)$.
:::

::: proof
Ta chứng minh sự phân kỳ tại $x = 0$; @exr:pcl-heat-diverges xét các điểm còn lại. Với $|x| < 1$ ta có $u_0(x) = \sum_k (-1)^k x^{2k}$, nên $u_0^{(2k)}(0) = (-1)^k (2k)!$. Các số hạng của @eq:pcl-heat-series tại $x = 0$ là $c_k = (-1)^k t^k \frac{(2k)!}{k!}$. Thương của hai số hạng liên tiếp có giá trị tuyệt đối
$$ \Big| \frac{c_{k+1}}{c_k} \Big| = |t| \frac{(2k + 2)(2k + 1)}{k + 1} = |t| (4k + 2) , $$
và nó dần tới $\infty$. Vậy $|c_k| \to \infty$, và chuỗi phân kỳ.

Với khẳng định cuối, giả sử $u$ giải tích thực gần $(x, 0)$ và giải bài toán. Lấy đạo hàm phương trình $k$ lần. Khi đó $\partial_t^k u = \partial_x^{2k} u$, nên chuỗi Taylor của $t \mapsto u(x, t)$ tại $0$ là @eq:pcl-heat-series, và nó hội tụ với $t$ nhỏ. Đây là một mâu thuẫn.
:::

Chứng minh của @thm:pcl-kovalevskaya cho thấy chỗ hỏng. Toán tử $L = \partial_x^2$ lấy hai đạo hàm, nên $k$ lần dùng nó tốn tới $(2k)!$, và phép chia cho $k!$ không bù lại được. Chương 5 giải phương trình truyền nhiệt với dữ kiện này cho mọi $t > 0$.

## Dữ kiện không giải tích

Theo định lý Weierstrass, mỗi hàm liên tục $g$ trên một đoạn compact là giới hạn đều của các đa thức $g_n$, và bài toán Hadamard có nghiệm với mỗi $g_n$. Nhưng @prop:pcl-hadamard cho thấy các nghiệm này không nhất thiết hội tụ. Vậy định lý cho dữ kiện giải tích không cho ra một định lý cho dữ kiện trơn.

Một phương trình vi phân thường tuyến tính $u' + b(x) u = f(x)$ có nghiệm với mỗi $f$ liên tục. Năm 1957, Hans Lewy phát hiện rằng một phương trình tuyến tính với hệ số đa thức có thể không có nghiệm nào.

::: remark rem:pcl-lewy (Phương trình Lewy, chỉ phát biểu)
Có một hàm $f \in C^\infty(\mathbb{R}^3)$ sao cho phương trình
$$ -u_x - i u_y + 2i (x + iy) u_t = f(x, y, t) $$
không có nghiệm lớp $C^2$ trên bất kỳ tập con mở khác rỗng nào của $\mathbb{R}^3$ [@lewy1957]. Nếu $f$ giải tích thực thì có nghiệm gần mỗi điểm, theo định lý Cauchy-Kovalevskaya: hệ số của $u_x$ là $-1$, nên các mặt $x = \text{hằng số}$ không đặc trưng.
:::

## Nghiệm không giải tích

Liệu có thể có một nghiệm thứ hai với cùng dữ kiện mà chỉ trơn không? Với một mặt không đặc trưng, câu trả lời là không.

::: remark rem:pcl-holmgren (Định lý duy nhất Holmgren, chỉ phát biểu)
Cho $L$ là một toán tử tuyến tính cấp $m$ với hệ số giải tích thực trên một tập mở $U \subseteq \mathbb{R}^n$. Cho $S \subset U$ là một mặt lớp $C^\infty$ không đặc trưng tại một điểm $P$. Cho $u$ thuộc lớp $C^m$ gần $P$ với $Lu = 0$, và cho $u$ cùng mọi đạo hàm cấp nhỏ hơn $m$ của nó bằng $0$ trên $S$. Khi đó $u = 0$ gần $P$. Holmgren đã chứng minh điều này năm 1901 [@holmgren1901]. Các chứng minh có trong [@john1982, Chapter 3] và [@hormander1983, Chapter VIII].
:::

Vậy bài toán Hadamard có nhiều nhất một nghiệm lớp $C^2$. Nó có tính chất thứ hai của @def:pcl-well-posed, nhưng không có tính chất thứ nhất và thứ ba. Với phương trình truyền nhiệt, định lý Holmgren không nói gì về đường thẳng $t = 0$, vì đường này là đặc trưng. Chương 5 dựng một nghiệm trơn của phương trình truyền nhiệt trên $\mathbb{R} \times \mathbb{R}$ bằng $0$ với $t \le 0$ và không đồng nhất bằng $0$ với $t > 0$.

| Bài toán | Tồn tại | Duy nhất | Phụ thuộc liên tục |
| --- | --- | --- | --- |
| không đặc trưng, hệ số và dữ kiện giải tích | gần mặt | có | định lý không cho |
| Laplace, dữ kiện Cauchy trong $C^\infty$ | có thể không | có, theo Holmgren | không |
| truyền nhiệt, dữ kiện liên tục bị chặn tại $t = 0$ | với $t > 0$ | với nghiệm bị chặn | có |

Hàng cuối được chứng minh ở Chương 5. Dữ kiện đo được không được biết là giải tích, nên các chương sau xử lý mỗi loại bằng phương pháp riêng của nó.

::: check chk:pcl-limits
1. Với $u_t = u_{xx}$ và $u_0(x) = e^{-x}$, chuỗi @eq:pcl-heat-series có hội tụ không? Tổng của nó là gì?
2. Giả thiết nào của định lý Cauchy-Kovalevskaya không thỏa mãn với $u_t = u_{xx}$ trên đường thẳng $t = 0$?
3. Giả thiết nào không thỏa mãn trong phương trình Lewy khi nó không có nghiệm?
:::
