---
title: "Các nhóm symplectic"
source: content/A15-finite-group-theory/09-classical-groups/05-liet-symplectic.md
source_hash: "4b96f52c"
translator: agent
reviewed_by: ""
---

Kế hoạch giống như trong Chương 8: các phần tử sinh, một nhóm hoàn hảo, bổ đề Iwasawa. Trong mục này, $V = \mathbb{F}_q^{2m}$ với một dạng thay phiên không suy biến $B$, và $\mathrm{Sp}_{2m}(q)$ là nhóm đẳng cự của nó.

## Các phép co dịch

Khi nào một phép co dịch $t_{a,f}(v) = v + f(v)a$ (@def:pslq-transvection) bảo toàn $B$? Một tính toán ngắn cho $B(t_{a,f}v, t_{a,f}w) - B(v, w) = f(w)B(v, a) + f(v)B(a, w)$. Chọn $w$ với $B(a, w) = 1$ và đặt $c = f(w)$. Nếu hiệu này luôn bằng 0, thì $f(v) = cB(a, v)$ với mọi $v$. Ngược lại, với $f$ này thì hiệu ấy là $c(B(a, w)B(v, a) + B(a, v)B(a, w)) = 0$.

::: definition def:liet-sp-transvection (Phép co dịch symplectic) {lean="none: Mathlib không có khái niệm phép co dịch của một dạng symplectic"}
Cho $a \in V$ là một vectơ khác không và $c \in \mathbb{F}_q^\times$. Phép đẳng cự $\tau_{a,c}(v) = v + cB(a, v)a$ là một **phép co dịch symplectic** với tâm $\langle a \rangle$ và trục $\{a\}^\perp$. Ta cũng đặt $\tau_{a,0} = 1$.
:::

Tâm xác định trục, và đó là điểm khác so với $\mathrm{SL}_n(q)$. Các quy tắc cho phép co dịch trong Chương 8 trở thành
$$
\tau_{a,c}\tau_{a,d} = \tau_{a,c+d}, \qquad g\tau_{a,c}g^{-1} = \tau_{ga,c} \ \text{ với } g \in \mathrm{Sp}_{2m}(q), \qquad \tau_{ba,c} = \tau_{a,b^2c} .
$$ {#eq:liet-sp-rules}
Vậy với một điểm $x = \langle a \rangle$, tập $A_x = \{\tau_{a,c} : c \in \mathbb{F}_q\}$ là một nhóm abel cấp $q$. Nó chỉ phụ thuộc vào $x$, và $gA_xg^{-1} = A_{gx}$. Do đó $A_x$ là một nhóm con chuẩn tắc của nhóm con ổn định của $x$.

@fig:liet-transvection cho một ví dụ với $q = 2$. Với mỗi điểm $v$ trong tám điểm nằm ngoài $\{a\}^\perp$, phép co dịch này đổi chỗ $v$ và $v + a$.

::: figure fig:liet-transvection {fig=a15-liet-transvection width=0.72}
Phép co dịch $v \mapsto v + B(a, v)a$ trên 15 điểm của $\mathbb{F}_2^4$ với $a = 1000$. Điểm lớn là tâm $a$. Ba đường thẳng đi qua $a$ được vẽ đậm, và bảy điểm của chúng đứng yên. Các mũi tên nối bốn cặp điểm được đổi chỗ cho nhau.
:::

::: theorem thm:liet-sp-generate (Các phép co dịch sinh ra nhóm) {lean="none: không có trong Mathlib"}
Nhóm $\mathrm{Sp}_{2m}(q)$ được sinh ra bởi các phép co dịch của nó. Vậy mỗi phần tử của nó có định thức 1.
:::

::: proof
*Kế hoạch chứng minh.* Cho $T$ là nhóm mà các phép co dịch sinh ra. Ta chứng minh rằng $T$ bắc cầu trên các cặp hyperbolic. Khi đó ta có thể hiệu chỉnh một phần tử của $\mathrm{Sp}_{2m}(q)$ bằng các phần tử của $T$ cho đến khi nó là ánh xạ đồng nhất trên một cặp hyperbolic, và ta dùng quy nạp theo $m$.

*Bước 1: $T$ bắc cầu trên các vectơ khác không.* Cho $v \ne w$ là các vectơ khác không. Nếu $B(v, w) \ne 0$, đặt $a = w - v$ và $c = B(w, v)^{-1}$. Khi đó $\tau_{a,c}(v) = v + cB(w - v, v)(w - v) = w$. Nếu $B(v, w) = 0$, chọn $z$ với $B(v, z) \ne 0$ và $B(w, z) \ne 0$. Có thể làm được điều này, vì $V$ không phải là hợp của hai siêu phẳng $\{v\}^\perp$ và $\{w\}^\perp$. Ta chuyển $v$ thành $z$ rồi chuyển $z$ thành $w$.

*Bước 2: $T$ bắc cầu trên các cặp hyperbolic.* Theo Bước 1, chỉ cần so sánh hai cặp $(e, f)$ và $(e, f')$ với $f \ne f'$. Nếu $B(f, f') \ne 0$, lấy $a = f' - f$. Khi đó $B(a, e) = 0$, nên phép co dịch của Bước 1 chuyển $f$ thành $f'$ giữ cố định $e$. Nếu $B(f, f') = 0$, đặt $f'' = e + f$. Khi đó $B(e, f'') = 1$, $B(f, f'') = -1$ và $B(f'', f') = 1$. Vậy ta đi từ $f$ tới $f''$ rồi từ $f''$ tới $f'$, và $e$ vẫn được giữ cố định.

*Bước 3: quy nạp.* Cho $(e, f)$ là một cặp hyperbolic, $V' = \{e, f\}^\perp$ và $g \in \mathrm{Sp}_{2m}(q)$. Theo Bước 2, có một $t \in T$ sao cho $h = tg$ giữ cố định $e$ và $f$. Nếu $m = 1$, thì $h = 1$. Nếu $m > 1$, thì $h$ biến $V'$ thành chính nó, và theo giả thiết quy nạp, thu hẹp của nó lên $V'$ là một tích các phép co dịch $\tau_{a,c}$ của $V'$. Cũng tích ấy trên $V$ giữ cố định $e$ và $f$. Vậy nó là $h$, và $g = t^{-1}h \in T$.

Mỗi phép co dịch có định thức 1.
:::

Từ $M^TJM = J$, với $J$ là ma trận của dạng, ta chỉ được $\det M = \pm 1$, xem @exr:liet-sp-polynomial.

## Các nhóm đơn

Bổ đề sau đây cũng được dùng trong Mục 9.6.

::: lemma lem:liet-primitive (Nguyên thủy trên một không gian cực) {lean="none: không có trong Mathlib"}
Cho $V$ là một không gian với một dạng không suy biến và chỉ số Witt ít nhất là 2. Giả sử một nhóm $G$ các phép đẳng cự bắc cầu trên các cặp có thứ tự gồm hai điểm đẳng hướng thẳng hàng khác nhau, và bắc cầu trên các cặp có thứ tự gồm hai điểm đẳng hướng không thẳng hàng. Khi đó $G$ tác động nguyên thủy lên tập các điểm đẳng hướng.
:::

::: proof
Theo @cor:liet-witt, với mỗi điểm đẳng hướng có một điểm khác thẳng hàng với nó. Vậy $G$ bắc cầu trên các điểm. Cho $Y$ là một khối có ít nhất hai điểm.

Trước hết giả sử $Y$ chứa hai điểm thẳng hàng khác nhau $x$ và $y$. Cho $z \ne x$ thẳng hàng với $x$. Có một $g \in G$ với $gx = x$ và $gy = z$. Khi đó $gY = Y$, vì $Y$ là một khối, và $z \in Y$. Vì $G$ bắc cầu, điều này đúng với mỗi điểm của $Y$: mọi điểm thẳng hàng với nó đều nằm trong $Y$. Bây giờ cho $z$ là một điểm đẳng hướng bất kỳ. Có một đường thẳng đi qua $x$, vì chỉ số Witt ít nhất là 2, và nó chứa một điểm $y$ thẳng hàng với $z$. Vậy $y \in Y$ và do đó $z \in Y$.

Tiếp theo giả sử $Y$ chứa hai điểm không thẳng hàng. Cũng theo cách ấy, cùng với $x$, khối $Y$ chứa mỗi điểm không thẳng hàng với $x$. Cho $z \ne x$ thẳng hàng với $x$. Theo @lem:liet-hyperbolic, có các cặp hyperbolic $(e_1, f_1)$ và $(e_2, f_2)$ trực giao với nhau, với $x = \langle e_1 \rangle$ và $z = \langle e_2 \rangle$. Điểm $w = \langle f_1 + f_2 \rangle$ đẳng hướng và không thẳng hàng với $x$ cũng không thẳng hàng với $z$. Vậy $w \in Y$ và $z \in Y$. Trong cả hai trường hợp, $Y$ chứa mọi điểm.
:::

::: proposition prop:liet-sp-perfect (Các nhóm symplectic hoàn hảo) {lean="none: không có trong Mathlib"}
Nhóm $\mathrm{Sp}_{2m}(q)$ là nhóm hoàn hảo, trừ $\mathrm{Sp}_2(2)$, $\mathrm{Sp}_2(3)$ và $\mathrm{Sp}_4(2)$.
:::

::: proof
Cho $G = \mathrm{Sp}_{2m}(q)$, và cho $e_1, f_1, \dots, e_m, f_m$ là một cơ sở symplectic. Nhóm con hoán tử $G'$ là chuẩn tắc, và $G$ bắc cầu trên các vectơ khác không. Vậy theo @eq:liet-sp-rules và @thm:liet-sp-generate, chỉ cần chứng minh rằng $\tau_{e_1,c} \in G'$ với mọi $c$.

*Trường hợp $q \ge 4$.* Cho $g \in \mathrm{SL}_2(q)$ tác động lên $\langle e_1, f_1 \rangle$ và tác động như phép đồng nhất trên các vectơ cơ sở khác. Trên mặt phẳng này $B(gv, gw) = \det(g)B(v, w)$, vì ở đó $B$ là một bội của định thức. Vậy ta được một nhóm con của $G$ đẳng cấu với $\mathrm{SL}_2(q)$. Nó hoàn hảo theo @thm:pslq-perfect, và nó chứa các $\tau_{e_1,c}$.

*Hai loại phần tử.* Cho $m \ge 2$. Với một ma trận đối xứng $S = (s_{ij})$ cỡ $m \times m$, cho $u_S$ là ánh xạ tuyến tính với $u_S(e_j) = e_j$ và $u_S(f_j) = f_j + \sum_i s_{ij}e_i$. Nó thuộc $G$, vì $B(u_Sf_j, u_Sf_k) = s_{kj} - s_{jk} = 0$, và các giá trị khác không thay đổi. Với $A \in \mathrm{GL}_m(q)$, cho $d_A$ tác động lên $\langle e_1, \dots, e_m \rangle$ bằng ma trận $A$ và lên $\langle f_1, \dots, f_m \rangle$ bằng ma trận $(A^T)^{-1}$. Khi đó $B(d_Ae_j, d_Af_k)$ là phần tử ở vị trí $(j, k)$ của $A^T(A^T)^{-1} = 1$, nên $d_A \in G$. Ta có $u_Su_{S'} = u_{S+S'}$, và phép nhân các ma trận khối cho
$$
\begin{pmatrix} A & 0 \\ 0 & (A^T)^{-1} \end{pmatrix}\begin{pmatrix} 1 & S \\ 0 & 1 \end{pmatrix}\begin{pmatrix} A^{-1} & 0 \\ 0 & A^T \end{pmatrix} = \begin{pmatrix} 1 & ASA^T \\ 0 & 1 \end{pmatrix}, \qquad\text{nên}\qquad [d_A, u_S] = u_{ASA^T - S} .
$$ {#eq:liet-sp-commutator}
Cho $E_{11}$ là ma trận có phần tử 1 ở vị trí $(1, 1)$ và 0 ở các vị trí khác. Khi đó $\tau_{e_1,c} = u_{cE_{11}}$. Vậy chỉ cần viết các ma trận $cE_{11}$ thành tổng của các ma trận $ASA^T - S$.

*Trường hợp $q$ lẻ, $m \ge 2$.* Cho $A$ có các phần tử 1 trên đường chéo và ở vị trí $(1, 2)$, và 0 ở các vị trí khác. Cho $S$ có phần tử $b$ ở $(1, 2)$ và $(2, 1)$, và 0 ở các vị trí khác. Khi đó $ASA^T - S = 2bE_{11}$. Vì 2 khác 0, ta được mọi $cE_{11}$.

*Trường hợp $q = 2$, $m \ge 3$.* Với các vectơ cột $y, z \ne 0$ trong $\mathbb{F}_2^m$, có một $A$ với $Ay = z$. Với $S = yy^T$, ta được $ASA^T - S = zz^T + yy^T$. Lấy bảy vectơ khác không của $\mathbb{F}_2^m$ có mọi phần tử sau phần tử thứ ba bằng 0. Tổng của bảy ma trận $zz^T$ bằng 0: một phần tử trên đường chéo bằng 1 với bốn ma trận trong số đó, và một phần tử ngoài đường chéo bằng 1 với hai ma trận. Với $z$ là vectơ đơn vị thứ nhất, ma trận $zz^T$ là $E_{11}$. Vậy $E_{11}$ là tổng của sáu ma trận còn lại. Ta chia chúng thành ba cặp, và mỗi cặp cho một phần tử của $G'$.

*Các ngoại lệ.* Các nhóm $\mathrm{Sp}_2(2) = \mathrm{SL}_2(2)$ và $\mathrm{Sp}_2(3) = \mathrm{SL}_2(3)$ không hoàn hảo theo @thm:pslq-perfect. Đẳng thức $\mathrm{Sp}_2(q) = \mathrm{SL}_2(q)$ suy ra từ tính toán trong trường hợp thứ nhất và từ việc hai cấp bằng nhau. Nhóm $\mathrm{Sp}_4(2)$ là chủ đề của @ex:liet-sp-exception.
:::

::: example ex:liet-sp-exception (Ngoại lệ $\mathrm{Sp}_4(2)$)
Cho $q = 2$, $m = 2$ và $G = \mathrm{Sp}_4(2)$, có cấp 720. Ta xét các dạng toàn phương $Q$ loại $-$ trên $\mathbb{F}_2^4$ có dạng cực là $B$. Tổng cộng có $|\mathrm{GL}_4(2)|/|\mathrm{O}_4^-(2)| = 20160/120 = 168$ dạng loại $-$ và $20160/720 = 28$ dạng thay phiên không suy biến. Nhóm $\mathrm{GL}_4(2)$ bắc cầu trên 28 dạng này. Vậy mỗi dạng trong số đó là dạng cực của $168/28 = 6$ dạng trong 168 dạng kia.

Nhóm $G$ hoán vị sáu dạng. Cho $a \ne 0$. Nếu $B(a, v) = 1$, thì $Q(v + a) = Q(v) + Q(a) + 1$. Vậy $\tau_{a,1}$ giữ cố định $Q$ khi và chỉ khi $Q(a) = 1$. Mỗi $Q$ có năm vectơ đẳng hướng, và nó nhận giá trị 1 tại mười vectơ còn lại. Vậy có $6 \cdot 10 = 60$ cặp $(Q, a)$ với $Q(a) = 1$. Vì $G$ bắc cầu trên 15 vectơ $a$, mỗi $a$ xuất hiện trong bốn cặp. Vậy $\tau_{a,1}$ giữ cố định bốn trong sáu dạng và đổi chỗ hai dạng còn lại.

Đó là một hoán vị lẻ của các dạng. Các phần tử cho hoán vị chẵn tạo thành một nhóm con chuẩn tắc chỉ số 2, và $G$ không hoàn hảo.
:::

::: theorem thm:liet-sp-simple (Các nhóm symplectic đơn) {lean="none: không có trong Mathlib"}
Nhóm $\mathrm{PSp}_{2m}(q)$ là một nhóm đơn không abel, trừ $\mathrm{PSp}_2(2)$, $\mathrm{PSp}_2(3)$ và $\mathrm{PSp}_4(2)$.
:::

::: proof
Cho $G = \mathrm{Sp}_{2m}(q)$ tác động lên tập $X$ gồm mọi điểm. Ta kiểm tra các giả thiết của @lem:pslq-iwasawa.

*Nguyên thủy.* Với $m = 1$, ta có $G = \mathrm{SL}_2(q)$, nhóm này 2-bắc cầu trên $X$ theo @lem:pslq-points, nên nó nguyên thủy theo @prop:prim-two-transitive. Cho $m \ge 2$. Mọi điểm đều đẳng hướng. Hai điểm thẳng hàng khác nhau $\langle v \rangle, \langle w \rangle$ sinh ra một mặt phẳng hoàn toàn đẳng hướng với cơ sở $v, w$. Với hai điểm không thẳng hàng, ta có thể chọn $v, w$ là một cặp hyperbolic. Trong cả hai trường hợp, @thm:liet-witt chuyển cặp này thành mỗi cặp khác cùng loại. Vậy $G$ nguyên thủy theo @lem:liet-primitive.

*Hạt nhân.* Một phần tử giữ cố định mỗi điểm là một vô hướng theo @lem:pslq-points. Các vô hướng thuộc $G$ là $1$ và $-1$.

*Nhóm con $A_x$.* Nó là nhóm abel và chuẩn tắc trong nhóm con ổn định của $x$. Các nhóm liên hợp của nó là các nhóm $A_y$ với mọi điểm $y$, và chúng sinh ra $G$ theo @thm:liet-sp-generate.

*Hoàn hảo.* Đó là @prop:liet-sp-perfect, cho mọi nhóm ngoài ba ngoại lệ.

Vậy $\mathrm{PSp}_{2m}(q)$ là nhóm đơn và không abel. Các ngoại lệ có cấp 6, 12 và 720. Hai nhóm đầu là $\mathrm{PSL}_2(2)$ và $\mathrm{PSL}_2(3)$, và chúng giải được. Nhóm thứ ba có một nhóm con chuẩn tắc chỉ số 2 theo @ex:liet-sp-exception.
:::

::: example ex:liet-psp43 (Một nhóm đơn cấp 25920)
Cho $q = 3$ và $m = 2$. Nhóm $\mathrm{PSp}_4(3)$ là nhóm đơn, và cấp của nó là $25920 = 2^6 \cdot 3^4 \cdot 5$. Nó tác động lên 40 điểm của $\mathbb{F}_3^4$. Với một điểm $x$, có $(27 - 3)/2 = 12$ điểm khác thẳng hàng với $x$, và có $40 - 13 = 27$ điểm không thẳng hàng với $x$. Cấp của $A_x$ là 3, nên có 80 phép co dịch. Theo quy tắc cuối cùng trong @eq:liet-sp-rules, $\tau_{a,1}$ và $\tau_{2a,1}$ bằng nhau. Vậy các phép co dịch với $c = 1$ và các phép co dịch với $c = 2$ tạo thành hai lớp, mỗi lớp có 40 phần tử.
:::

::: check chk:liet-symplectic
1. $\mathrm{Sp}_6(2)$ có bao nhiêu phép co dịch? Mỗi phép co dịch ấy giữ cố định bao nhiêu vectơ?
2. Cho $q$ lẻ và cho $c$ không phải là một bình phương. Hỏi $\tau_{a,1}$ và $\tau_{a,c}$ có liên hợp với nhau trong $\mathrm{Sp}_{2m}(q)$ không?
3. Với $\mathrm{Sp}_4(2)$, chứng minh của @prop:liet-sp-perfect không dùng được ở chỗ nào?
:::
