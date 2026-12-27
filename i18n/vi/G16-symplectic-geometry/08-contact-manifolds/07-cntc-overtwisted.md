---
title: "Hai loại cấu trúc tiếp xúc"
source: content/G16-symplectic-geometry/08-contact-manifolds/07-cntc-overtwisted.md
source_hash: "a936e65d"
translator: agent
reviewed_by: ""
---

Theo định lý Darboux, mọi cấu trúc tiếp xúc trông giống nhau ở gần một điểm. Chúng có trông giống nhau trên toàn bộ $\mathbb{R}^3$ không? Bất đẳng thức Bennequin, được phát biểu mà không chứng minh, cho câu trả lời là không. Ta cần một cấu trúc thứ hai mà bất đẳng thức đó không đúng.

Trong tọa độ trụ, cấu trúc chuẩn có thể được viết như hạt nhân của $dz + r^2 \, d\theta$, nhờ tọa độ $v$ trong chứng minh của @prop:cntc-legendrian-approximation và một phép co giãn. Trên trục, mặt phẳng nằm ngang. Dọc theo một tia đi từ trục, nó xoay quanh tia này, và tại khoảng cách $r$ nó đã xoay một góc $\arctan r$. Vậy nó không bao giờ đạt đến một phần tư vòng. Cấu trúc mới xoay mãi không dừng. Nó là hạt nhân của
$$ \eta = \cos r \, dz + r\sin r \, d\theta , $$ {#eq:cntc-overtwisted}
và tại khoảng cách $r$, mặt phẳng của nó đã xoay một góc $r$. @fig:cntc-overtwisted cho thấy các mặt phẳng dọc theo một tia. Tại $r = \pi$, mặt phẳng lại nằm ngang, nhưng lộn ngược.

::: definition def:cntc-overtwisted (Cấu trúc tiếp xúc xoắn quá mức) {lean="none: Mathlib has no contact manifolds"}
Cho $\xi$ là một cấu trúc tiếp xúc trên một đa tạp $N$ có số chiều $3$. Một **đĩa xoắn quá mức** (overtwisted disc) là một đĩa đóng được nhúng $D \subset N$ với $T_xD = \xi_x$ tại mỗi điểm $x$ của đường tròn biên của nó. Nếu có một đĩa như vậy thì $\xi$ được gọi là *xoắn quá mức*, và nếu không thì được gọi là *chặt* (tight).
:::

Biên của một đĩa xoắn quá mức là một nút Legendre. Dọc theo nút này, các mặt phẳng hoàn toàn không xoay so với đĩa.

::: proposition prop:cntc-overtwisted-disc (Một đĩa xoắn quá mức) {lean="none: Mathlib has no contact manifolds"}
1. Dạng $\eta$ là một dạng tiếp xúc trên $\mathbb{R}^3$, và $D = \{z = 0, \, r \le \pi\}$ là một đĩa xoắn quá mức của $\ker\eta$.
2. Nếu thừa nhận bất đẳng thức Bennequin @eq:cntc-bennequin thì cấu trúc chuẩn $\ker\alpha_0$ không có đĩa xoắn quá mức nào.

Vậy, nếu thừa nhận bất đẳng thức này, không có vi phôi tiếp xúc nào giữa hai cấu trúc.
:::

::: proof
*Phần 1.* Ta có $r\sin r \, d\theta = \frac{\sin r}{r}(x \, dy - y \, dx)$, và $\cos r$ và $\frac{\sin r}{r}$ là các hàm trơn của $r^2$. Vậy $\eta$ trơn trên $\mathbb{R}^3$. Với $r > 0$
$$ \eta \wedge d\eta = (r + \sin r\cos r) \, dr \wedge d\theta \wedge dz = \Big(1 + \frac{\sin r\cos r}{r}\Big) \, dx \wedge dy \wedge dz . $$
Vì $|\sin r\cos r| < r$, thừa số này là dương. Tại $r = 0$ giới hạn của nó là $2$. Vậy $\eta$ là một dạng tiếp xúc. Tại $r = \pi$ ta có $\eta = -dz$. Vậy mặt phẳng ở đó nằm ngang, và nó là mặt phẳng tiếp xúc của $D$.

*Phần 2.* Cho $D$ là một đĩa xoắn quá mức của $\ker\alpha_0$ với biên $L$. Khi đó $L$ là một nút Legendre, và nó là biên của một đĩa, nên $g = 0$. Theo @eq:cntc-bennequin, $\operatorname{tb}(L) \le -1$. Ta chứng tỏ rằng $\operatorname{tb}(L) = 0$, một mâu thuẫn.

Dọc theo $L$, các mặt phẳng tiếp xúc của $D$ là các mặt phẳng $\xi_x$, và $\partial_z$ hoành với chúng. Vậy ta có thể kéo dài $D$ một chút ra ngoài $L$, và ở gần $L$ mặt này và các bản sao của nó được dời đi các bội nhỏ của $\partial_z$ là rời nhau. Phần còn lại của $D$ có khoảng cách dương đến $L$. Vậy với $\varepsilon > 0$ nhỏ, nút $L' = L + \varepsilon\partial_z$ không gặp $D$. Cho $j$ là một phép nhúng của đĩa đơn vị lên $D$. Các ánh xạ $\Gamma$ của @eq:cntc-linking cho các đường cong $s \mapsto j(\tau e^{2\pi is})$ và $L'$ được xác định với mọi $\tau \in [0, 1]$, vì $L'$ không gặp $D$. Đây là một đồng luân. Tại $\tau = 0$, ánh xạ không phụ thuộc vào $s$. Vậy nó không có giá trị chính quy nào trong ảnh của nó, và bậc của nó là $0$ (@prop:drc-degree-count). Vậy $\operatorname{tb}(L) = \operatorname{lk}(L, L') = 0$.
:::

::: figure fig:cntc-overtwisted {fig=g16-cntc-overtwisted width=0.95}
Cấu trúc $\ker\eta$. (a) Các mặt phẳng dọc theo một tia, nhìn từ xa trên tia về phía trục, như các đường thẳng tại $r = 0, \frac\pi4, \dots, \pi$. Mỗi mũi tên chỉ về phía mà $\eta$ là dương. (b) Đĩa $r \le \pi$ trong mặt phẳng $z = 0$. Dọc theo biên của nó, các mặt phẳng của $\xi$ tiếp xúc với đĩa.
:::

Cả hai loại đều tồn tại rất nhiều trên các đa tạp đóng. Các sự kiện sau đây được phát biểu mà không chứng minh.

- *Sự tồn tại.* Martinet chứng minh năm 1971 rằng mỗi đa tạp đóng định hướng được có số chiều $3$ có một cấu trúc tiếp xúc [@martinet1971]. Với một phương pháp của Lutz, người ta tìm được một cấu trúc tiếp xúc trong mỗi lớp đồng luân của các trường mặt phẳng [@geiges2006].
- *Các cấu trúc xoắn quá mức.* Năm 1989 Eliashberg phân loại chúng trên các đa tạp đóng có số chiều $3$ [@eliashberg1989]. Lấy một đa tạp đóng liên thông với một định hướng. Mỗi lớp đồng luân của các trường mặt phẳng có định hướng chứa đúng một cấu trúc xoắn quá mức với $\alpha \wedge d\alpha > 0$, sai khác một phép đẳng luân. Vậy các cấu trúc này không mang thông tin nào nhiều hơn tôpô của các trường mặt phẳng.
- *Các số chiều cao hơn.* Borman, Eliashberg và Murphy định nghĩa các cấu trúc xoắn quá mức trong mọi số chiều lẻ và chứng minh một định lý cùng loại [@bormaneliashbergmurphy2015]. Kết quả là một đa tạp đóng có số chiều lẻ có một cấu trúc tiếp xúc ngay khi nó thỏa mãn một điều kiện tôpô. Phân thớ tiếp xúc của nó phải tách thành một phân thớ đường thẳng tầm thường và một phân thớ vectơ symplectic.
- *Các đa tạp con Legendre lỏng.* Trong số chiều ít nhất là $5$, Murphy tìm ra một lớp các đa tạp con Legendre, gọi là lỏng (loose), mà các lớp đẳng luân của chúng cũng chỉ do tôpô xác định [@murphy2012].

Phương pháp chung là nguyên lý h, mà cuốn sách về các nguyên lý đồng luân bàn đến: một điều kiện trên các đạo hàm trước hết được giải một cách hình thức, rồi nghiệm hình thức được biến dạng thành một nghiệm thật. Đây là phía mềm dẻo của chủ đề. Các cấu trúc chặt là phía cứng. Để thấy rằng một cấu trúc là chặt, ta cần một cận như cận của Bennequin, và các chứng minh sau này dùng các đường cong chỉnh hình.

::: check chk:cntc-overtwisted
1. Tính $d\eta$ và kiểm tra công thức của $\eta \wedge d\eta$.
2. Các đường tròn $z = 0$, $r = 2\pi$ và $z = 0$, $r = \frac\pi2$ có là Legendre đối với $\eta$ không?
3. Chứng tỏ rằng $\ker\eta$ không có đĩa xoắn quá mức nào trong miền $r < \frac\pi2$. So sánh $r\tan r \, d\theta$ với $\rho^2 \, d\theta$.
:::
