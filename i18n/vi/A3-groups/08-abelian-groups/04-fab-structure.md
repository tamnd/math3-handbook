---
title: Định lý cấu trúc
source: content/A3-groups/08-abelian-groups/04-fab-structure.md
source_hash: "9f8af116"
translator: agent
reviewed_by: ""
---

Cho $G$ là nhóm abel có hai phần tử sinh $x$ và $y$ và hai quan hệ
$$ 2x + 4y = 0, \qquad 6x + 8y = 0 . $$
Tức là $G = \mathbb{Z}^2 / L$, trong đó $L$ là nhóm con được căng bởi $(2, 4)$ và $(6, 8)$. Đó là nhóm nào? Ta thay đổi các quan hệ và các phần tử sinh cho tới khi đọc ra được câu trả lời. Trừ 3 lần quan hệ thứ nhất khỏi quan hệ thứ hai: $-4y = 0$. Đặt $x' = x + 2y$, để quan hệ thứ nhất thành $2x' = 0$. Bây giờ các quan hệ là $2x' = 0$ và $4y = 0$, và $x'$ và $y$ vẫn sinh ra $G$. Vậy $G \cong \mathbb{Z}/2 \times \mathbb{Z}/4$. Đây là các bước của dạng Smith, được làm trên các phần tử sinh và các quan hệ.

## Ma trận quan hệ

Cho $G$ được sinh bởi $g_1, \dots, g_n$, và cho $K \leq \mathbb{Z}^n$ là nhóm con các quan hệ, như trong @prop:fab-quotient-of-zn. Theo @thm:fab-subgroup-free, $K$ có một cơ sở hữu hạn $k_1, \dots, k_m$. Ma trận $m \times n$ $A$ có các hàng $k_1, \dots, k_m$ là một *ma trận quan hệ* của $G$. Với một ma trận số nguyên $m \times n$ $A$ bất kỳ, viết
$$ R(A) = \{ aA : a \in \mathbb{Z}^m \} \leq \mathbb{Z}^n $$
cho nhóm con được căng bởi các hàng. Khi đó $G \cong \mathbb{Z}^n / R(A)$. Một ma trận quan hệ cũng có thể có nhiều hàng hơn một cơ sở của $K$, miễn là các hàng của nó căng $K$.

::: lemma lem:fab-change-presentation (Thay đổi các quan hệ và các phần tử sinh)
Cho $A$ là một ma trận số nguyên $m \times n$, và cho $P$ và $Q$ là unimodular. Khi đó
$$ \mathbb{Z}^n / R(A) \cong \mathbb{Z}^n / R(PAQ) . $$
:::

::: proof
Các hàng của $PA$ là các tổ hợp nguyên của các hàng của $A$, nên $R(PA) \subseteq R(A)$. Vì $A = P^{-1}(PA)$, nên cũng có $R(A) \subseteq R(PA)$, và hai nhóm bằng nhau. Ánh xạ $\psi \colon \mathbb{Z}^n \to \mathbb{Z}^n$, $\psi(v) = vQ$, là một đẳng cấu, với nghịch đảo $v \mapsto v Q^{-1}$. Nó biến $R(A)$ lên $R(AQ)$, vì $(aA) Q = a(AQ)$. Vậy $\psi$ cảm sinh một đẳng cấu $\mathbb{Z}^n / R(A) \to \mathbb{Z}^n / R(AQ) = \mathbb{Z}^n / R(PAQ)$.
:::

Một phép biến đổi hàng trên $A$ thay các quan hệ bằng các quan hệ khác căng cùng một nhóm con. Một phép biến đổi cột là một phép đổi phần tử sinh. Trong ví dụ, phép biến đổi cột “trừ 2 lần cột 1 khỏi cột 2” ứng với phần tử sinh mới $x' = x + 2y$.

## Định lý

Cho $D = PAQ$ là dạng Smith của $A$, với các phần tử đường chéo $d_1, \dots, d_r$, trong đó $r = \min(m, n)$. Các hàng của $D$ là $d_1 e_1, \dots, d_r e_r$ và có thể có các hàng không, nên
$$ R(D) = d_1 \mathbb{Z} \times \dots \times d_r \mathbb{Z} \times \{0\} \times \dots \times \{0\} , $$
với $n - r$ thừa số $\{0\}$ khi $n > r$. Nhóm thương của một tích theo một tích các nhóm con là tích các nhóm thương. Vậy
$$ \mathbb{Z}^n / R(A) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_r \times \mathbb{Z}^{n - r} . $$ {#eq:fab-quotient}
Một thừa số với $d_i = 1$ là tầm thường và có thể bỏ đi, và một thừa số với $d_i = 0$ là $\mathbb{Z}/0 = \mathbb{Z}$.

::: theorem thm:fab-structure (Nhóm abel hữu hạn sinh)
Mọi nhóm abel hữu hạn sinh $G$ đều đẳng cấu với
$$ \mathbb{Z}^s \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t $$
với một số nguyên $s \geq 0$ và các số nguyên $d_1, \dots, d_t \geq 2$ với $d_1 \mid d_2 \mid \dots \mid d_t$. Số $s$ và các số $d_1, \dots, d_t$ được xác định bởi $G$.
:::

::: proof
Sự tồn tại. Chọn các phần tử sinh và một ma trận quan hệ $A$, sao cho $G \cong \mathbb{Z}^n / R(A)$. Theo @thm:fab-smith và @lem:fab-change-presentation, $G \cong \mathbb{Z}^n / R(D)$ với dạng Smith $D$ của $A$. Phương trình @eq:fab-quotient cho tích. Bỏ đi các thừa số với $d_i = 1$, và gom các thừa số $\mathbb{Z}$, cả những thừa số với $d_i = 0$ lẫn $n - r$ thừa số cuối. Các $d_i \geq 2$ còn lại vẫn chia hết nhau theo thứ tự.

Tính duy nhất. Trong tích, nhóm con xoắn là $\{0\} \times \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$, vì một phần tử có cấp hữu hạn khi và chỉ khi tọa độ của nó trong $\mathbb{Z}^s$ bằng $0$. Một đẳng cấu biến phần tử xoắn thành phần tử xoắn. Vậy $T(G)$ được xác định bởi $G$, sai khác đẳng cấu, và $G / T(G) \cong \mathbb{Z}^s$ cũng vậy. Theo @thm:fab-rank-invariant, $s$ được xác định. Nhóm hữu hạn $T(G) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ xác định các $d_i$ theo @thm:fab-uniqueness của mục sau.
:::

::: lean thm:fab-structure
:::

::: definition def:fab-invariant-factors (Các nhân tử bất biến)
Các số $d_1, \dots, d_t$ của @thm:fab-structure là **các nhân tử bất biến** của $G$, và $s$ là *hạng* của $G$.
:::

Với một nhóm abel tự do, hai nghĩa của hạng trùng nhau. Định lý cấu trúc có ba hệ quả mà ta thường dùng.

::: corollary cor:fab-torsion-free (Nhóm không xoắn là tự do)
Cho $G$ là một nhóm abel hữu hạn sinh có hạng $s$.

1. Nhóm con xoắn $T(G)$ hữu hạn, và $G \cong \mathbb{Z}^s \times T(G)$.
2. Nếu $G$ không xoắn, thì $G$ tự do có hạng $s$.
3. Nếu $G$ hữu hạn, thì $s = 0$ và $|G| = d_1 d_2 \cdots d_t$.
:::

::: proof
Viết $G \cong \mathbb{Z}^s \times H$ với $H = \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$, như trong @thm:fab-structure. Chứng minh tính duy nhất cho thấy $T(G) \cong H$, là nhóm hữu hạn, và điều này cho phần 1. Nếu $G$ không xoắn, thì $H$ tầm thường, và $G \cong \mathbb{Z}^s$. Nếu $G$ hữu hạn, thì $\mathbb{Z}^s$ hữu hạn, nên $s = 0$, và $|G| = |H| = d_1 \cdots d_t$.
:::

::: lean cor:fab-torsion-free
:::

Phần thứ hai không còn đúng với các nhóm không hữu hạn sinh: $\mathbb{Q}$ không xoắn nhưng không tự do (@exr:fab-q-not-free).

## Đọc ra nhóm

::: algorithm alg:fab-structure (Nhóm của một ma trận quan hệ)
Đầu vào: một ma trận số nguyên $m \times n$ $A$. Đầu ra: hạng $s$ và các nhân tử bất biến của $\mathbb{Z}^n / R(A)$.

1. Tính dạng Smith $D$ của $A$ bằng @alg:fab-smith.
2. Đặt $s$ bằng $n$ trừ số phần tử đường chéo khác không của $D$.
3. Trả về $s$ và các phần tử đường chéo của $D$ lớn hơn hoặc bằng 2, theo thứ tự.
:::

Hàm `Structure` của gói `smith` làm theo các bước này.

::: example ex:fab-structure (Nhóm từ các quan hệ)
1. Với các quan hệ $(2, 4)$ và $(6, 8)$ ở đầu mục, $A = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$. Hàng 2 trừ 3 lần hàng 1, rồi cột 2 trừ 2 lần cột 1, rồi nhân hàng 2 với $-1$, cho $D = \operatorname{diag}(2, 4)$. Vậy $G \cong \mathbb{Z}/2 \times \mathbb{Z}/4$, và $|G| = 8 = |\det A|$. Phép biến đổi cột có $Q = \begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}$, nên ánh xạ $(a, b) \mapsto (a, b - 2a)$ theo sau bởi phép rút gọn modulo 2 và 4 là một đồng cấu từ $\mathbb{Z}^2$ lên $\mathbb{Z}/2 \times \mathbb{Z}/4$ với hạt nhân $L$.
2. Các hàng $(2, 4, 4)$ và $(-6, 6, 12)$ trong $\mathbb{Z}^3$ có dạng Smith với đường chéo $2, 6$. Vậy $\mathbb{Z}^3 / R(A) \cong \mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}$, có hạng 1.
3. Nhóm $\mathbb{Z}/6 \times \mathbb{Z}/10 \times \mathbb{Z}/15$ có ma trận quan hệ $\operatorname{diag}(6, 10, 15)$. Ma trận này là ma trận đường chéo nhưng không ở dạng Smith. Các phần tử của nó có $\gcd$ bằng $1$, các định thức con cấp $2 \times 2$ $60$, $90$ và $150$ của nó có $\gcd$ bằng $30$, và định thức của nó là $900$. Vậy dạng Smith là $\operatorname{diag}(1, 30, 30)$, và nhóm là $\mathbb{Z}/30 \times \mathbb{Z}/30$.
:::

## Chỉ số của một dàn con

::: proposition prop:fab-index-det (Chỉ số là định thức)
Cho $A$ là một ma trận số nguyên $n \times n$. Nếu $\det A \neq 0$, thì $\mathbb{Z}^n / R(A)$ hữu hạn có cấp $|\det A|$. Nếu $\det A = 0$, nó vô hạn.
:::

::: proof
Cho $D = PAQ$ là dạng Smith. Khi đó $\det D = \det P \det A \det Q = \pm \det A$. Nếu $\det A \neq 0$, mọi $d_i$ đều dương, và theo @eq:fab-quotient, nhóm thương có $d_1 \cdots d_n = |\det A|$ phần tử. Nếu $\det A = 0$, thì $d_n = 0$, và nhóm thương có một thừa số $\mathbb{Z}$.
:::

::: lean prop:fab-index-det
:::

Mệnh đề có một hình ảnh. Các hàng của $A$ căng một hình bình hành, hoặc một hình hộp trong các số chiều cao hơn, có thể tích $|\det A|$ theo @thm:det-volume. Lấy các điểm $s_1 a_1 + \dots + s_n a_n$ với $0 \leq s_i < 1$, trong đó $a_1, \dots, a_n$ là các hàng. Mọi lớp kề của $R(A)$ gặp hình hộp này tại đúng một điểm: trừ khỏi $v$ các phần nguyên của các tọa độ $s_i$ của nó. Vậy hình hộp chứa $|\det A|$ điểm của $\mathbb{Z}^n$, mỗi điểm ứng với một phần tử của $\mathbb{Z}^n / R(A)$. Trong @fig:fab-opening hình hộp chứa 5 điểm, và trong @fig:fab-torus nó chứa 12 điểm.

Lấy $L$ được căng bởi $(2, 4)$ và $(4, 2)$, với $\det = 4 - 16 = -12$. Trừ 2 lần cột 1 khỏi cột 2, rồi trừ 2 lần hàng 1 khỏi hàng 2:
$$ \begin{pmatrix} 2 & 4 \\ 4 & 2 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 4 & -6 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & -6 \end{pmatrix} . $$
Vậy $\mathbb{Z}^2 / L \cong \mathbb{Z}/2 \times \mathbb{Z}/6$. Với $Q = \begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}$, ánh xạ
$$ f(x, y) = (x \bmod 2, \ (y - 2x) \bmod 6) $$
biến $\mathbb{Z}^2$ lên $\mathbb{Z}/2 \times \mathbb{Z}/6$ với hạt nhân $L$. @fig:fab-torus gán nhãn cho 12 điểm trong hình hộp bằng ảnh của chúng. Nếu ta dán các cạnh đối diện của hình hộp, ta được một mặt xuyến, và 12 điểm trên đó lập thành nhóm $\mathbb{Z}/2 \times \mathbb{Z}/6$.

::: figure fig:fab-torus {fig=a3-fab-torus width=1.0}
Nhóm thương $\mathbb{Z}^2 / L$ với $L$ được căng bởi $(2, 4)$ và $(4, 2)$. (a) 12 điểm của $\mathbb{Z}^2$ trong hình hộp được căng bởi hai vectơ, gán nhãn bởi $f(x, y) = (x \bmod 2, (y - 2x) \bmod 6)$. Không nhãn nào lặp lại. (b) Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/6$. Các mũi tên nét đứt cộng $(0, 1)$ và quay vòng lại ở cuối mỗi hàng, và các đoạn nét liền cộng $(1, 0)$.
:::

::: check chk:fab-structure
1. Tìm nhóm $\mathbb{Z}^2 / R(A)$ với $A = \begin{pmatrix} 3 & 6 \\ 6 & 3 \end{pmatrix}$.
2. Tìm nhóm có các phần tử sinh $x, y, z$ và các quan hệ $2x = 0$, $3y = 0$ và $x + y + z = 0$.
3. $\mathbb{Z}^3 / R(A)$ có bao nhiêu phần tử khi $A$ là ma trận của @fig:fab-smith-steps?
:::
