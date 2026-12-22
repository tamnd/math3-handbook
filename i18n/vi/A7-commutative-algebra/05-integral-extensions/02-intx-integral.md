---
title: "Phần tử nguyên"
source: content/A7-commutative-algebra/05-integral-extensions/02-intx-integral.md
source_hash: "0983c671"
translator: agent
reviewed_by: ""
---

Trong suốt mục này, $A \subseteq B$ là một vành con, nên $B$ là một $A$-đại số. Mọi điều dưới đây cũng áp dụng cho một đồng cấu vành $\varphi : A \to B$, với $\varphi(A)$ thay cho $A$.

::: definition def:intx-integral (Phần tử nguyên)
Một phần tử $b \in B$ là một **phần tử nguyên** trên $A$ khi $f(b) = 0$ với một đa thức monic $f \in A[x]$ nào đó, tức là
$$ b^n + a_1 b^{n-1} + \dots + a_{n-1} b + a_n = 0 $$ {#eq:intx-integral-equation}
với một $n \ge 1$ và các $a_1, \dots, a_n \in A$ nào đó. Ta cũng nói $b$ nguyên trên $A$, và gọi @eq:intx-integral-equation là một phương trình phụ thuộc nguyên.
:::

::: lean def:intx-integral
:::

::: definition def:intx-integral-extension (Mở rộng nguyên)
Vành $B$ nguyên trên $A$ khi mọi phần tử của $B$ đều nguyên trên $A$. Khi đó $A \subseteq B$ là một **mở rộng nguyên**. Một đồng cấu vành $\varphi : A \to B$ là nguyên khi $B$ nguyên trên $\varphi(A)$.
:::

::: lean def:intx-integral-extension
:::

::: definition def:intx-finite-algebra (Đại số hữu hạn)
Một $A$-đại số $B$ là một **đại số hữu hạn** trên $A$ khi $B$ hữu hạn sinh như một $A$-môđun.
:::

::: lean def:intx-finite-algebra
:::

Ta cũng gọi một $A$-môđun hữu hạn sinh là một $A$-môđun hữu hạn.

Một số sách nói “hữu hạn như môđun” thay cho hữu hạn, để nhấn mạnh sự khác biệt với một đại số kiểu hữu hạn. Đại số kiểu hữu hạn là một đại số hữu hạn sinh như một vành. Vành $k[x]$ có kiểu hữu hạn trên $k$, được sinh bởi $x$, nhưng nó không phải là một đại số hữu hạn trên $k$.

Mọi $a \in A$ đều nguyên, vì nó là nghiệm của $x - a$. Vành $\mathbb{Z}[i]$ nguyên trên $\mathbb{Z}$, vì $i$ là nghiệm của $x^2 + 1$, và nó là một đại số hữu hạn với cơ sở $1, i$. Vành $k[x, y]/(y^2 - x)$ là một đại số hữu hạn trên $k[x]$ với cơ sở $1, y$, và $y$ là nghiệm của $T^2 - x$. Trên một trường $K$, một phần tử của một trường mở rộng là nguyên đúng khi nó là đại số. Lý do là ta có thể chia một đa thức khác không cho hệ số cao nhất của nó. Vậy một mở rộng nguyên của các trường là một mở rộng đại số.

Phần tử $1/x$ của $k[x, 1/x]$ không nguyên trên $k[x]$. Một phương trình @eq:intx-integral-equation cho $b = 1/x$, nhân với $x^{n-1}$, sẽ cho
$$ \frac1x = -(a_1 + a_2 x + \dots + a_n x^{n-1}) \in k[x] , $$
điều này sai. Về mặt hình học, hypebol $xy = 1$ nằm trên đường thẳng nhưng thiếu điểm nằm trên $0$, như trong @fig:lclz-hyperbola. @sec:intx-going-up chỉ ra rằng trên một mở rộng nguyên không có điểm nào bị thiếu.

## Mẹo định thức

Một phương trình monic cho $b$ đến từ một ma trận. Bổ đề sau biến một quan hệ tuyến tính giữa các phần tử sinh thành một phương trình như vậy.

::: lemma lem:intx-determinant-trick (Mẹo định thức)
Cho $M$ là một $A$-môđun sinh bởi $m_1, \dots, m_n$, cho $I$ là một iđêan của $A$, và cho $\theta : M \to M$ là $A$-tuyến tính với $\theta(M) \subseteq IM$. Khi đó có $a_1, \dots, a_n \in I$ sao cho
$$ \theta^n + a_1 \theta^{n-1} + \dots + a_{n-1}\theta + a_n = 0 $$ {#eq:intx-determinant-trick}
như một ánh xạ $M \to M$.
:::

::: proof
Vì $\theta(m_i) \in IM$, và $IM$ là tập các tổng $\sum_j c_j m_j$ với $c_j \in I$, ta có thể viết $\theta(m_i) = \sum_j p_{ij} m_j$ với $p_{ij} \in I$. Cho $x$ tác động lên $M$ như $\theta$. Vì $\theta$ là $A$-tuyến tính, điều này biến $M$ thành một môđun trên vành giao hoán $A[x]$. Đặt $P = (p_{ij})$ và $Q = x I_n - P$, một ma trận cỡ $n \times n$ trên $A[x]$. Các hệ thức nói rằng $\sum_j Q_{ij} m_j = 0$ với mỗi $i$. Theo A6, @prop:talg-adjugate, $\operatorname{adj}(Q) Q = \det(Q) I_n$, nên với mỗi $l$
$$ \det(Q)\, m_l = \sum_i \operatorname{adj}(Q)_{li} \sum_j Q_{ij} m_j = 0 . $$
Vậy $\det(Q)$ tác động như không trên $M$. Khai triển định thức cho $\det(Q) = x^n + a_1 x^{n-1} + \dots + a_n$, trong đó $a_l$ là một tổng các tích của $l$ phần tử của $P$. Mỗi tích như vậy nằm trong $I$. Thay $x$ bởi $\theta$ ta được @eq:intx-determinant-trick.
:::

::: lean lem:intx-determinant-trick
:::

Đa thức $\det(xI_n - P)$ là đa thức đặc trưng của $P$. Khi $M = A^n$ tự do với cơ sở $m_1, \dots, m_n$, bổ đề với $I = A$ chính là định lý Cayley-Hamilton (A6, @thm:talg-cayley-hamilton) cho chuyển vị của $P$. Chứng minh là lập luận bằng ma trận phụ hợp đứng sau định lý đó. Điểm mấu chốt của bổ đề là $M$ không cần tự do (@fig:intx-determinant-trick).

::: figure fig:intx-determinant-trick {fig=a7-intx-determinant-trick width=0.9}
Mẹo định thức. Các phần tử sinh $m_1, \dots, m_n$ của $M$ thỏa phương trình ma trận $(\theta I_n - P)\,\mathbf{m} = 0$. Nhân phương trình đó với ma trận phụ hợp của $\theta I_n - P$ ta được $\det(\theta I_n - P)\,\mathbf{m} = 0$, nên đa thức đặc trưng của $P$, lấy giá trị tại $\theta$, triệt tiêu $M$.
:::

Chẳng hạn, phép nhân với $\omega$ trên $M = \mathbb{Z}[\omega]$ gửi các phần tử sinh $1, \omega$ tới $\omega = 0 \cdot 1 + 1 \cdot \omega$ và tới $\omega^2 = -1 \cdot 1 + 1 \cdot \omega$. Vậy
$$ P = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}, \qquad \det(x I_2 - P) = x(x - 1) + 1 = x^2 - x + 1 , $$
và bổ đề trả lại phương trình @eq:intx-omega.

## Tính nguyên và môđun hữu hạn

::: theorem thm:intx-integral-criteria (Phần tử nguyên và môđun hữu hạn)
Cho $A \subseteq B$ và $b \in B$. Các điều sau tương đương.

1. Phần tử $b$ nguyên trên $A$.
2. Vành $A[b]$ là một $A$-môđun hữu hạn sinh.
3. Vành $A[b]$ nằm trong một vành con $C$ của $B$, và vành con này là một $A$-môđun hữu hạn sinh.
4. Có một $A[b]$-môđun $M$ trung thành và hữu hạn sinh như một $A$-môđun. Trung thành nghĩa là $yM = 0$ kéo theo $y = 0$, với $y \in A[b]$.
:::

::: proof
(1) kéo theo (2). Theo @eq:intx-integral-equation, $b^n$ nằm trong $A$-môđun $N = A + Ab + \dots + Ab^{n-1}$. Nếu $b^t \in N$, thì $b^{t+1} = b \cdot b^t$ nằm trong $bN \subseteq N + Ab^n \subseteq N$. Vậy mọi lũy thừa của $b$ đều nằm trong $N$, và $A[b] = N$.

(2) kéo theo (3). Lấy $C = A[b]$.

(3) kéo theo (4). Lấy $M = C$. Nó là một $A[b]$-môđun vì $A[b] \subseteq C$. Nếu $yC = 0$, thì $y = y \cdot 1 = 0$.

(4) kéo theo (1). Cho $\theta : M \to M$ là phép nhân với $b$, một ánh xạ $A$-tuyến tính với $\theta(M) \subseteq M = AM$. Áp dụng @lem:intx-determinant-trick với $I = A$, ta được $a_1, \dots, a_n \in A$ sao cho $(b^n + a_1 b^{n-1} + \dots + a_n) M = 0$. Vì $M$ trung thành, $b^n + a_1 b^{n-1} + \dots + a_n = 0$.
:::

::: lean thm:intx-integral-criteria
:::

Phần 4 là phần hữu ích: nó cho tính nguyên mà không cần một phương trình. Mệnh đề tiếp theo dùng phần 3 để chỉ ra rằng tổng và tích của các phần tử nguyên là nguyên. Tìm phương trình của chúng bằng tay thì tốn công, như @exr:intx-sqrt2-sqrt3 cho thấy.

::: proposition prop:intx-tower (Các phần tử nguyên tạo thành một vành, và các tháp)
Cho $A \subseteq B \subseteq C$ là các vành.

1. Nếu $B$ là một đại số hữu hạn trên $A$, thì $B$ nguyên trên $A$.
2. Nếu $b_1, \dots, b_n \in B$ nguyên trên $A$, thì $A[b_1, \dots, b_n]$ là một đại số hữu hạn trên $A$.
3. Các phần tử của $B$ nguyên trên $A$ tạo thành một vành con của $B$ chứa $A$.
4. Nếu $B$ nguyên trên $A$ và $C$ nguyên trên $B$, thì $C$ nguyên trên $A$.
:::

::: proof
1. Với $b \in B$, lấy $C = B$ trong phần 3 của @thm:intx-integral-criteria.
2. Đặt $A_l = A[b_1, \dots, b_l]$. Phần tử $b_l$ nguyên trên $A$, nên cũng nguyên trên $A_{l-1}$, và $A_l = A_{l-1}[b_l]$ được sinh như một $A_{l-1}$-môđun bởi một số phần tử $y_1, \dots, y_s$. Nếu $x_1, \dots, x_r$ sinh ra $A_{l-1}$ như một $A$-môđun, thì các tích $x_i y_j$ sinh ra $A_l$ như một $A$-môđun. Quy nạp theo $l$ hoàn tất chứng minh.
3. Cho $b, c \in B$ nguyên. Theo phần 2, $A[b, c]$ là một $A$-môđun hữu hạn, và nó chứa $b + c$, $b - c$ và $bc$. Phần 3 của @thm:intx-integral-criteria chỉ ra rằng các phần tử này nguyên.
4. Cho $c \in C$, với $c^n + b_1 c^{n-1} + \dots + b_n = 0$ và $b_i \in B$. Theo phần 2, $B' = A[b_1, \dots, b_n]$ là một $A$-môđun hữu hạn. Phần tử $c$ nguyên trên $B'$, nên $B'[c]$ là một $B'$-môđun hữu hạn và, như trong phần 2, là một $A$-môđun hữu hạn. Phần 3 của @thm:intx-integral-criteria chỉ ra rằng $c$ nguyên trên $A$.
:::

::: lean prop:intx-tower
:::

Phần 1 và phần 2 cùng nói rằng một đại số kiểu hữu hạn là hữu hạn đúng khi nó nguyên. Với $A = \mathbb{Z}$ và $B = \mathbb{C}$, phần 3 nói rằng các số phức nguyên trên $\mathbb{Z}$ tạo thành một vành. Mục cuối của chương này trở lại điều đó.

::: check chk:intx-integral
1. Thực hiện mẹo định thức cho phép nhân với $i$ trên $\mathbb{Z}[i]$, với các phần tử sinh $1, i$.
2. Chứng minh rằng $\mathbb{Z}[\tfrac12]$ là một đại số kiểu hữu hạn trên $\mathbb{Z}$ nhưng không phải là một đại số hữu hạn.
3. Cho $b \in B$ thỏa @eq:intx-integral-equation, và cho $a \in A$. Viết ra các phương trình monic bậc $n$ cho $ab$ và cho $a + b$.
:::
