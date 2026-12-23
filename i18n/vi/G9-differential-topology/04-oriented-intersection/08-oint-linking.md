---
title: "Sự móc nối"
source: content/G9-differential-topology/04-oriented-intersection/08-oint-linking.md
source_hash: "7634c270"
translator: agent
reviewed_by: ""
---

Hai mắt xích của một sợi xích không thể tách rời nhau. Ở đây hai đường cong trong không gian là đóng và rời nhau, và $1 + 1 < 3$, nên chúng không có số giao. Nhưng nếu một đường cong là biên của một đĩa thì đường cong kia có thể đi xuyên qua đĩa này. Số lần đi xuyên qua, đếm có dấu, không phụ thuộc vào đĩa. Ta định nghĩa số này bằng một bậc, và cách đó không cần đĩa nào.

## Số móc nối

::: definition def:oint-linking-number (Số móc nối) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $K$ và $L$ là các đa tạp compact có định hướng, không có biên, có số chiều $k$ và $l$, với $k + l \geq 1$. Giả sử chúng là các đa tạp con rời nhau của $\mathbb{R}^{k + l + 1}$. **Số móc nối** của $K$ và $L$ là bậc
$$ \operatorname{lk}(K, L) = \deg \lambda , \qquad \lambda \colon K \times L \to S^{k + l} , \quad \lambda(x, y) = \frac{y - x}{|y - x|} . $$ {#eq:oint-linking}
Ở đây $K \times L$ mang định hướng tích. Với hai ánh xạ liên tục $K \to \mathbb{R}^{k + l + 1}$ và $L \to \mathbb{R}^{k + l + 1}$ có ảnh rời nhau, số này được định nghĩa bằng cùng công thức đó.
:::

*Đây là một bất biến.* Nếu cả hai ánh xạ thay đổi liên tục và ảnh của chúng luôn rời nhau thì $\lambda$ thay đổi theo một đồng luân, và số này giữ nguyên. Trong quá trình đó một đường cong thậm chí có thể tự cắt.

*Số này gần như đối xứng.* Ánh xạ $(y, x) \mapsto (x - y)/|x - y|$ là hợp thành của phép đổi chỗ hai thừa số, rồi $\lambda$, rồi ánh xạ xuyên tâm đối. Phép đổi chỗ và ánh xạ xuyên tâm đối có các dấu $(-1)^{kl}$ và $(-1)^{k + l + 1}$ (@prop:drc-antipodal). Vậy
$$ \operatorname{lk}(L, K) = (-1)^{(k + 1)(l + 1)} \operatorname{lk}(K, L) . $$ {#eq:oint-linking-swap}
Với hai đường cong trong $\mathbb{R}^3$, dấu là $+1$.

::: proposition prop:oint-linking-bound (Số móc nối và một đa tạp có biên cho trước) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $K$ và $L$ như trong @def:oint-linking-number. Cho $W$ là một đa tạp compact có định hướng, có số chiều $k + 1$ với $\partial W = K$, và cho $F \colon W \to \mathbb{R}^{k + l + 1}$ là một ánh xạ trơn, là phép bao hàm trên $K$ và hoành với $L$. Khi đó
$$ \operatorname{lk}(K, L) = (-1)^{k + 1} \sum_{F(w) \in L} \operatorname{sign}(w) , $$ {#eq:oint-linking-bound}
trong đó $\operatorname{sign}(w)$ là định hướng nghịch ảnh: $dF(T_wW)$ trước, rồi $T L$. Nói riêng, nếu $K$ là biên của một đa tạp compact có định hướng $W \subset \mathbb{R}^{k + l + 1} \setminus L$ thì $\operatorname{lk}(K, L) = 0$.
:::

::: proof
Cho $\Psi \colon W \times L \to \mathbb{R}^{k + l + 1}$, $\Psi(w, y) = y - F(w)$. Cả nguồn và đích có số chiều $k + l + 1$. Biên của $W \times L$ là $K \times L$ với định hướng tích, vì vectơ hướng ra ngoài của $W$ đứng trước. Trên biên, $\Psi$ không có không điểm, và $\Psi/|\Psi| = \lambda$. Các không điểm của $\Psi$ là các cặp $(w, F(w))$ với $F(w) \in L$. Cho các cột của $A$ và $C$ là ảnh của các cơ sở dương của $T_wW$ và $T_yL$. Khi đó $d\Psi$ có ma trận $\begin{pmatrix} -A & C \end{pmatrix}$, và
$$ \det \begin{pmatrix} -A & C \end{pmatrix} = (-1)^{k + 1} \det \begin{pmatrix} A & C \end{pmatrix} . $$
Định thức này khác $0$, vì $F \pitchfork L$. Dấu của $\det \begin{pmatrix} A & C \end{pmatrix}$ là $\operatorname{sign}(w)$. Vậy khẳng định là @lem:oint-direction cho $\Psi$.
:::

Với một đường cong $K$ trong $\mathbb{R}^3$, thừa số là $+1$: *số móc nối đếm có dấu số lần $L$ đi xuyên qua một mặt có biên là $K$*. @fig:oint-linking cho thấy một đĩa. Theo quy tắc bàn tay phải, một lần đi xuyên qua là dương nếu $L$ đi theo hướng ngón cái khi các ngón còn lại chạy theo $K$.

::: figure fig:oint-linking {fig=g9-oint-linking width=0.95}
Đường cong $K$ là biên của một đĩa. (a) $L$ đi xuyên qua đĩa một lần, với dấu $+1$. Vậy $\operatorname{lk}(K, L) = 1$. (b) $L$ đi xuyên qua hai lần, với các dấu $+1$ và $-1$. Vậy $\operatorname{lk}(K, L) = 0$, và ở đây có thể kéo $L$ ra ngoài.
:::

## Tích phân của Gauss

Một bậc là một tích phân theo @lem:oint-degree-homology. Với các đường cong, điều này cho một công thức mà Gauss đã viết ra năm 1833.

Cho $K$ và $L$ là các đường cong đóng trong $\mathbb{R}^3$ với các tham số hóa $x(s)$ và $y(t)$. Dạng diện tích của $S^2$ là $\sigma_u(a, b) = \det(u, a, b)$, và tích phân của nó là $4\pi$. Đặt $r = y(t) - x(s)$, khi đó $\lambda = r/|r|$. Các đạo hàm của $\lambda$ là các đạo hàm của $r$ chia cho $|r|$, cộng với các bội của $r$, và các bội này không ảnh hưởng đến định thức. Vậy
$$ \lambda^* \sigma (\partial_s, \partial_t) = \frac{\det(r, \partial_s r, \partial_t r)}{|r|^3} = \frac{\det(y - x, -x', y')}{|y - x|^3} = \frac{\det(x - y, x', y')}{|x - y|^3} . $$
Do đó
$$ \operatorname{lk}(K, L) = \frac{1}{4\pi} \oint_K \oint_L \frac{\det \bigl( x(s) - y(t), \, x'(s), \, y'(t) \bigr)}{|x(s) - y(t)|^3} \, dt \, ds . $$ {#eq:oint-gauss}
Đây là **tích phân móc nối Gauss**. Vế phải là một số nguyên, dù không có gì trong công thức cho thấy điều đó.

::: example ex:oint-hopf-link (Vòng móc Hopf)
Hai đường tròn sau đây tạo thành vòng móc (link) Hopf. Cho $K$ là đường tròn đơn vị $x(s) = (\cos s, \sin s, 0)$, và cho $L$ là đường tròn $y(t) = (1 + \cos t, 0, \sin t)$ đi qua tâm của $K$. Chúng rời nhau.

*Bằng đĩa.* $K$ là biên của đĩa đơn vị với cơ sở $(\mathbf{e}_1, \mathbf{e}_2)$. Đường tròn $L$ gặp mặt phẳng $z = 0$ khi $t = 0$ tại $(2, 0, 0)$, ở bên ngoài đĩa, và khi $t = \pi$ tại $\mathbf{0}$. Tại đó $y'(\pi) = (0, 0, -1)$, nên dấu là dấu của $\det(\mathbf{e}_1, \mathbf{e}_2, -\mathbf{e}_3) = -1$. Theo @prop:oint-linking-bound, $\operatorname{lk}(K, L) = -1$. Nếu $L$ chạy theo hướng ngược lại thì số móc nối là $1$.

*Bằng tích phân.* Tính định thức và khoảng cách, ta được
$$ \operatorname{lk}(K, L) = \frac{1}{4\pi} \int_0^{2\pi} \!\! \int_0^{2\pi} \frac{\cos t - \cos s - \cos s \cos t}{\bigl( 3 + 2\cos t - 2\cos s \, (1 + \cos t) \bigr)^{3/2}} \, dt \, ds . $$ {#eq:oint-hopf-integral}
Hàm dưới dấu tích phân trơn và tuần hoàn, nên công thức hình thang hội tụ nhanh. Với $64$ điểm theo mỗi hướng, chương trình của Mục 4.9 cho kết quả $-1.000000000000$.
:::

::: example ex:oint-spheres-link (Một điểm và một mặt cầu)
Định nghĩa cũng bao gồm trường hợp một mặt cầu $K = S^{k}$ trong $\mathbb{R}^{k + 1}$ và $l = 0$, khi đó $L$ là một tập hữu hạn các điểm có dấu. Với một điểm $y$ có dấu $+1$ trong quả cầu mở, @prop:oint-linking-bound với $W$ là quả cầu cho $\operatorname{lk}(S^k, y) = (-1)^{k + 1}$, và với $y$ ở bên ngoài quả cầu, số này là $0$. Với thứ tự ngược lại, @eq:oint-linking-swap cho $\operatorname{lk}(y, S^k) = (-1)^{k+1}(-1)^{k + 1} = 1$. Đây là số vòng quấn của $S^k$ quanh $y$. Vậy số vòng quấn là một trường hợp của số móc nối, và @def:mint-winding-number là giá trị của nó theo modulo $2$.
:::

::: pitfall pit:oint-linking (Một đường cong đi xuyên qua đường cong kia)
Trong một chuyển động, hai đường cong trong $\mathbb{R}^3$ phải luôn rời nhau. Nếu một đoạn của $L$ đi xuyên qua $K$ một lần thì $\operatorname{lk}(K, L)$ thay đổi $1$ hoặc $-1$. Thật vậy, $L$ có thêm hoặc mất đi một giao điểm với một đĩa có biên là $K$. Với hai đường cong, thứ tự của $K$ và $L$ không quan trọng. Trong các số chiều khác, thứ tự có thể quan trọng, do dấu trong @eq:oint-linking-swap, cũng như đối với $S \cdot Z$ và $Z \cdot S$ trong @prop:oint-symmetry.
:::

Nếu có thể tách rời hai đường cong thì số móc nối của chúng là $0$. Điều ngược lại sai, và Mục 4.9 cho một ví dụ. Chương 8 dùng các số móc nối trong số chiều cao hơn: bất biến Hopf của G5 là số móc nối của hai nghịch ảnh.

::: check chk:oint-linking
1. Cho $K$ và $L$ là hai đường tròn rời nhau trong cùng một mặt phẳng. Số $\operatorname{lk}(K, L)$ là bao nhiêu?
2. Với những số chiều $k = l$ nào thì thứ tự của $K$ và $L$ có ý nghĩa?
3. Cho $K$ là đường tròn $x^2 + y^2 = 1$, $z = 0$. Một đường cong $L$ chạy $3$ lần lên phía trên dọc theo trục $z$ và khép kín ở xa. Các số $\operatorname{lk}(K, L)$ và $\operatorname{lk}(-K, L)$ là bao nhiêu?
:::
