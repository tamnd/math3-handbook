---
title: "Phép co dịch"
source: content/A15-finite-group-theory/08-projective-special-linear/03-pslq-transvections.md
source_hash: "6ebae739"
translator: agent
reviewed_by: ""
---

Các phép biến đổi hàng đưa một ma trận về một dạng đơn giản, và mỗi phép biến đổi là một phép nhân với một ma trận đơn giản. Nếu không đổi chỗ các hàng và không nhân một hàng với một số, thì một loại ma trận là đủ.

::: definition def:pslq-transvection (Phép co dịch) {lean="none: Mathlib có Matrix.transvection chỉ cho các ma trận 1 + cE_ij"}
Cho $a \in V$ là một vectơ khác không và $f \colon V \to \mathbb{F}_q$ là một dạng tuyến tính khác không với $f(a) = 0$. Ánh xạ tuyến tính
$$
t_{a,f}(v) = v + f(v)a
$$ {#eq:pslq-transvection}
là một **phép co dịch (transvection)** có *tâm* là đường thẳng $\langle a \rangle$ và *trục* là $\ker f$.
:::

Một phép co dịch giữ cố định mỗi vectơ của trục, là một không gian con có số chiều $n - 1$. Nó di chuyển các vectơ khác theo phương song song với $a$, xem @fig:pslq-transvection. Với $i \ne j$, đặt $u_{ij}(c) = 1 + cE_{ij}$. Với $c \ne 0$, đây là một phép co dịch: tâm là đường thẳng $\langle e_i \rangle$, và $f(v) = cv_j$. Trong A1, nó là một trong các loại [[elementary-matrix|ma trận sơ cấp]].

Hai quy tắc suy ra từ định nghĩa. Nếu $f(a) = g(a) = 0$, thì
$$
t_{a,f}\,t_{a,g} = t_{a,f+g}, \qquad\text{và}\qquad h\,t_{a,f}\,h^{-1} = t_{ha,\,f \circ h^{-1}} \quad\text{với } h \in \mathrm{GL}_n(q) ,
$$ {#eq:pslq-rules}
trong đó $t_{a,0} = 1$. Với quy tắc thứ nhất, dùng $f(v + g(v)a) = f(v)$. Với quy tắc thứ hai, áp dụng vế trái cho $v$: ta được $h(h^{-1}v + f(h^{-1}v)a)$.

Theo quy tắc thứ nhất, các phép co dịch có cùng một tâm cho trước, thêm phần tử 1, tạo thành một nhóm abel. Các phần tử của nhóm này có cấp 1 hoặc $p$, vì $t_{a,f}^k = t_{a,kf}$.

::: figure fig:pslq-transvection {fig=a15-pslq-transvection width=0.72}
Phép co dịch $u_{12}(1)$ của mặt phẳng trên $\mathbb{F}_5$. Hàng ở độ cao $y$ dịch sang phải $y$ bước, modulo 5. Hàng $y = 0$ là trục, và ở đây nó cũng là tâm.
:::

## Hệ sinh

::: theorem thm:pslq-generate (Các phép co dịch là một hệ sinh) {lean="none: Mathlib có phân tích với một nhân tử đường chéo, và liên kết chưa được tạo"}
Cho $n \ge 2$. Mỗi phần tử của $\mathrm{SL}_n(q)$ là một tích các ma trận $u_{ij}(c)$.
:::

::: proof
*Kế hoạch chứng minh.* Phép nhân với $u_{ij}(c)$ từ bên trái cộng $c$ lần hàng $j$ vào hàng $i$. Bằng các bước như thế, ta đưa một ma trận $g$ có định thức 1 về ma trận 1. Khi đó $u_k \cdots u_2u_1g = 1$, nên $g = u_1^{-1}u_2^{-1} \cdots u_k^{-1}$, và $u_{ij}(c)^{-1} = u_{ij}(-c)$.

*Bước 1: cột thứ nhất.* Cho $r_1, \dots, r_n$ là các phần tử của cột thứ nhất. Trong đó có ít nhất một phần tử khác 0. Ta muốn có $r_1 = 1$. Nếu $r_1 \ne 1$ và $r_i = 0$ với mọi $i \ge 2$, thì $r_1 \ne 0$, và ta cộng hàng 1 vào hàng 2. Vậy ta có thể giả sử $r_i \ne 0$ với một $i \ge 2$ nào đó. Bây giờ cộng $(1 - r_1)/r_i$ lần hàng $i$ vào hàng 1. Phần tử $r_1$ trở thành 1. Sau đó trừ các bội của hàng 1 khỏi các hàng khác, sao cho mọi phần tử khác của cột trở thành 0.

*Bước 2: các cột khác.* Các hàng và các cột $2, \dots, n$ tạo thành một ma trận cỡ $n - 1$ có định thức 1. Lặp lại Bước 1 với ma trận này. Cột thứ nhất không thay đổi, vì các phần tử của nó ở các hàng $2, \dots, n$ bằng 0. Cuối cùng ta có một ma trận cỡ 1 với định thức 1, nên phần tử của nó là 1. Vậy $g$ đã trở thành một ma trận tam giác trên với các số 1 trên đường chéo.

*Bước 3: phía trên đường chéo.* Trừ các bội của hàng $n$ khỏi các hàng phía trên, sao cho cột cuối trở thành $e_n$. Làm như vậy với hàng $n - 1$, và cứ thế tiếp tục. Kết quả là 1.
:::

::: example ex:pslq-product (Một ma trận trên trường có năm phần tử)
Lấy
$$
g = \begin{pmatrix} 3 & 1 & 2 \\ 1 & 0 & 4 \\ 0 & 1 & 4 \end{pmatrix} \in \mathrm{SL}_3(5) .
$$
Ta cần biến phần tử $r_1 = 3$ thành 1, và ta có $r_2 = 1$. Vậy ta cộng $1 - 3 = 3$ lần hàng 2 vào hàng 1, rồi trừ hàng 1 khỏi hàng 2. Ta được
$$
\begin{pmatrix} 1 & 1 & 4 \\ 1 & 0 & 4 \\ 0 & 1 & 4 \end{pmatrix}, \qquad \begin{pmatrix} 1 & 1 & 4 \\ 0 & 4 & 0 \\ 0 & 1 & 4 \end{pmatrix} .
$$
Trong ma trận nhỏ hơn, ta cộng $1 - 4 = 2$ lần hàng 3 vào hàng 2, rồi trừ hàng 2 khỏi hàng 3. Ta được
$$
\begin{pmatrix} 1 & 1 & 4 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{pmatrix} .
$$
Bước 3 cần thêm ba phép biến đổi. Viết các phép biến đổi ngược theo đúng thứ tự, ta có
$$
g = u_{12}(2)\, u_{21}(1)\, u_{23}(3)\, u_{32}(1)\, u_{13}(4)\, u_{23}(3)\, u_{12}(1) .
$$
:::

## Nhóm hoàn hảo

Nhắc lại rằng $[x, y] = xyx^{-1}y^{-1}$, và một [[perfect-group|nhóm hoàn hảo]] là một nhóm được sinh bởi các hoán tử của nó.

::: theorem thm:pslq-perfect (Nhóm tuyến tính đặc biệt là nhóm hoàn hảo) {lean="none: không có trong Mathlib ở mức tổng quát này"}
1. Nếu $n \ge 3$, thì hai phép co dịch bất kỳ liên hợp với nhau trong $\mathrm{SL}_n(q)$.
2. Nếu $n \ge 3$, hoặc $n = 2$ và $q \ge 4$, thì $\mathrm{SL}_n(q)$ là nhóm hoàn hảo, và $\mathrm{PSL}_n(q)$ cũng vậy.
3. Các nhóm $\mathrm{SL}_2(2)$ và $\mathrm{SL}_2(3)$ không hoàn hảo.
:::

::: proof
*Kế hoạch chứng minh.* Với phần 1, ta tìm một cơ sở mà trong đó một phép co dịch cho trước có ma trận $u_{12}(1)$. Với phần 2, theo @thm:pslq-generate, chỉ cần viết mỗi $u_{ij}(c)$ thành một hoán tử.

*Phần 1.* Cho $t = t_{a,f}$ và đặt $b_1 = a$. Chọn $b_2$ với $f(b_2) = 1$. Vì $f(a) = 0$, ta có thể chọn $b_3, \dots, b_n$ sao cho $b_1, b_3, \dots, b_n$ là một cơ sở của $\ker f$. Khi đó $b_1, \dots, b_n$ là một cơ sở của $V$. Cho $h$ là ma trận có các cột này. Nó có định thức $c \ne 0$. Vì $n \ge 3$, ta có thể thay $b_3$ bằng $c^{-1}b_3$. Việc này không làm thay đổi các tính chất trên, và bây giờ $\det h = 1$. Ta có $tb_2 = b_2 + b_1$, và $t$ giữ cố định các $b_i$ khác. Vậy $h^{-1}th = u_{12}(1)$.

*Phần 2, $n \ge 3$.* Cho $i, j, k$ khác nhau. Từ $E_{ij}E_{jk} = E_{ik}$ và $E_{jk}E_{ij} = E_{ik}E_{ij} = E_{ik}E_{jk} = 0$, ta được $u_{ij}(c)u_{jk}(1) = u_{ik}(c)u_{jk}(1)u_{ij}(c)$. Vậy
$$
[u_{ij}(c), u_{jk}(1)] = u_{ik}(c) .
$$ {#eq:pslq-commutator-three}
Với $i \ne k$ cho trước, có một số thứ ba $j$, vì $n \ge 3$. Lập luận này đúng với mỗi $q$.

*Phần 2, $n = 2$.* Với $s \in \mathbb{F}_q^\times$, cho $h(s)$ là ma trận chéo với các phần tử $s$ và $s^{-1}$ trên đường chéo. Khi đó $h(s)u_{12}(c)h(s)^{-1} = u_{12}(s^2c)$, nên
$$
[h(s), u_{12}(c)] = u_{12}\bigl((s^2 - 1)c\bigr) .
$$ {#eq:pslq-commutator-two}
Phương trình $s^2 = 1$ có nhiều nhất hai nghiệm. Nếu $q \ge 4$, thì $\mathbb{F}_q^\times$ có ít nhất ba phần tử, nên ta có thể chọn $s$ với $s^2 \ne 1$. Khi $c$ chạy qua $\mathbb{F}_q$, thì $(s^2 - 1)c$ cũng chạy qua $\mathbb{F}_q$. Do đó mỗi $u_{12}(c)$ là một hoán tử. Điều này cũng đúng với $u_{21}(c)$, với $s^{-1}$ thay cho $s$. Một nhóm thương của một nhóm hoàn hảo là nhóm hoàn hảo, nên phát biểu về $\mathrm{PSL}_n(q)$ được suy ra.

*Phần 3.* Các nhóm $\mathrm{PSL}_2(2)$ và $\mathrm{PSL}_2(3)$ có cấp 6 và 12, và chúng tác động trung thành lên 3 và 4 điểm. Vậy cả hai đẳng cấu với các nhóm con của $S_4$. Theo @thm:solv-sn và @thm:solv-closure, chúng giải được. Một nhóm giải được khác 1 không hoàn hảo. Vậy chúng không hoàn hảo, và điều này cũng đúng với $\mathrm{SL}_2(2)$ và $\mathrm{SL}_2(3)$, vì hai nhóm này có chúng là nhóm thương.
:::

Trong phần 1, điều kiện $n \ge 3$ là cần thiết để có vectơ $b_3$. Với $n = 2$ và $q$ lẻ, có hai lớp phép co dịch trong $\mathrm{SL}_2(q)$ (@exr:pslq-transvection-classes).

::: check chk:pslq-transvections
1. Có phải mọi ma trận có vết 2 trong $\mathrm{SL}_2(5)$, khác 1, đều là một phép co dịch không?
2. Viết ma trận chéo với các phần tử $2$ và $3$ trên đường chéo, trên $\mathbb{F}_5$, thành một tích của bốn ma trận $u_{12}(c)$, $u_{21}(c)$.
3. Bước nào trong chứng minh của phần 2 không còn đúng với $n = 2$ và $q = 3$?
:::
