---
title: "Các nhóm spin và các nhóm có số chiều thấp"
source: content/G12-lie-groups/04-lie-correspondence/06-lcor-spin.md
source_hash: "f5726ae9"
translator: agent
reviewed_by: ""
---

Theo @thm:gsub-pi1-classical, nhóm $\pi_1(SO(n))$ có hai phần tử với $n \ge 3$. Vậy phép phủ phổ dụng của $SO(n)$ có hai lá.

::: definition def:lcor-spin (Nhóm spin) {lean="none: Mathlib có nhóm spin từ đại số Clifford, nhưng không có dưới dạng nhóm phủ phổ dụng"}
Cho $n \ge 3$. **Nhóm spin** $\mathrm{Spin}(n)$ là nhóm phủ phổ dụng của $SO(n)$.
:::

Nó compact, vì hai bản sao của mỗi tập compact được phủ đều cho nghịch ảnh của tập ấy, và hữu hạn tập như vậy phủ $SO(n)$. Số chiều của nó là $n(n - 1)/2$, và nó là duy nhất sai khác một đẳng cấu trên $SO(n)$. Hạt nhân của $\mathrm{Spin}(n) \to SO(n)$ là một nhóm con có hai phần tử nằm trong tâm. Với $n \le 6$, nhóm spin là một nhóm cổ điển của Chương 1, hoặc với $n = 4$ là tích của hai nhóm như vậy.

::: theorem thm:lcor-low-rank (Các phép phủ trong số chiều thấp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các ánh xạ sau là các đồng cấu giữa các nhóm Lie lên nhóm ở bên phải, và mỗi hạt nhân có hai phần tử.

1. $SU(2) \to SO(3)$, ở đó $q$ tác động lên các quaternion thuần ảo bởi $v \mapsto qv\bar q$.
2. $SU(2) \times SU(2) \to SO(4)$, ở đó $(p, q)$ tác động lên các quaternion bởi $x \mapsto px\bar q$.
3. $Sp(2) \to SO(5)$, ở đó $A$ tác động bởi $X \mapsto AXA^*$ lên các ma trận quaternion cỡ $2 \times 2$ với $X^* = X$ và vết $0$.
4. $SU(4) \to SO(6)$, ở đó $A$ tác động bởi $S \mapsto ASA^T$ lên một không gian thực gồm các ma trận phức phản đối xứng cỡ $4 \times 4$.
5. $SL(2, \mathbb{C}) \to SO(1, 3)_0$, ở đó $A$ tác động bởi $X \mapsto AXA^*$ lên các ma trận phức cỡ $2 \times 2$ với $X^* = X$.
6. $SL(2, \mathbb{R}) \to SO(1, 2)_0$, ở đó $A$ tác động bởi $X \mapsto AXA^T$ lên các ma trận thực đối xứng cỡ $2 \times 2$.

Các ánh xạ từ 1 đến 5 là các phép phủ phổ dụng. Vậy $\mathrm{Spin}(3) \cong SU(2)$, $\mathrm{Spin}(4) \cong SU(2) \times SU(2)$, $\mathrm{Spin}(5) \cong Sp(2)$ và $\mathrm{Spin}(6) \cong SU(4)$.
:::

Cả sáu chứng minh có cùng một dạng. Ta tìm một không gian vectơ thực với một dạng toàn phương mà nhóm giữ nguyên. Điều này cho một đồng cấu vào một nhóm trực giao. Nhóm thứ nhất liên thông, nên ảnh nằm trong thành phần đơn vị. Nếu hạt nhân rời rạc thì vi phân là đơn ánh (@prop:gliea-constant-rank). Nếu các số chiều cũng bằng nhau thì vi phân là song ánh, và @lem:lcor-covering-hom cho thấy ánh xạ là một phép phủ. @fig:lcor-low-rank liệt kê sáu ánh xạ.

::: figure fig:lcor-low-rank {fig=g12-lcor-low-rank width=1.0}
Các phép phủ của @thm:lcor-low-rank. Mỗi mũi tên có hai lá, và hai nhóm trong một hàng có cùng số chiều. Nhóm cơ bản của nhóm ở bên trái được ghi ở bên phải: nó tầm thường trừ ở hàng cuối.
:::

::: proof
*Phần 1* là @thm:lgp-su2-so3, và $SU(2)$ đơn liên vì nó là mặt cầu $S^3$.

*Phần 2.* Với các quaternion đơn vị $p$ và $q$, ta có $|px\bar q| = |x|$. Vậy $(p, q)$ cho một phần tử của $O(4)$, và của $SO(4)$ vì nhóm nguồn liên thông. Nếu $px\bar q = x$ với mọi $x$ thì $x = 1$ cho $p = q$, và khi đó $p$ giao hoán với mọi quaternion. Vậy $p$ là số thực, và hạt nhân là $\{(1, 1), (-1, -1)\}$. Cả hai số chiều là $6$.

*Phần 3.* Các ma trận là
$$ X = \begin{pmatrix} t & u \\ \bar u & -t \end{pmatrix} , \quad t \in \mathbb{R}, \; u \in \mathbb{H} , \qquad X^2 = (t^2 + |u|^2)I . $$ {#eq:lcor-spin5}
Chúng tạo thành một không gian thực $V$ có số chiều $5$, với chuẩn $|X|^2 = t^2 + |u|^2$. Cho $A \in Sp(2)$, nên $A^* = A^{-1}$, và cho $X' = AXA^*$. Khi đó $(X')^* = X'$, nên các phần tử trên đường chéo của nó là số thực. Với các quaternion $a$ và $b$, phần thực của $ab$ và $ba$ bằng nhau, nên $\operatorname{Re} \operatorname{tr}(MN) = \operatorname{Re} \operatorname{tr}(NM)$ với các ma trận quaternion. Do đó $\operatorname{tr} X' = \operatorname{Re} \operatorname{tr}(AXA^{-1}) = \operatorname{Re} \operatorname{tr} X = 0$, và $X' \in V$. Từ $(X')^2 = AX^2A^{-1} = |X|^2I$ ta được $|X'| = |X|$. Vậy $Sp(2)$, vốn liên thông, được ánh xạ vào $SO(5)$.

Cho $A$ nằm trong hạt nhân. Khi đó $AX = XA$ với mọi $X \in V$. Với $t = 1$ và $u = 0$, điều này buộc $A$ là ma trận đường chéo với các phần tử $a$ và $b$. Với $t = 0$, nó nói rằng $au = ub$ với mọi $u$. Với $u = 1$ ta được $a = b$, nên $a$ giao hoán với mọi quaternion và là số thực. Vì $|a| = 1$, hạt nhân là $\{I, -I\}$. Cả hai số chiều là $10$ (@prop:gliea-classical-dimensions), và $Sp(2)$ đơn liên theo @thm:gsub-pi1-classical.

*Phần 4.* Cho $E$ là không gian phức gồm các ma trận phức phản đối xứng $S$ cỡ $4 \times 4$, có số chiều $6$. Nó có các tọa độ $s_{ij}$ với $i < j$. Với $S \in E$, cho $S' \in E$ là ma trận với
$$ s'_{12} = s_{34} , \; s'_{13} = -s_{24} , \; s'_{14} = s_{23} , \; s'_{23} = s_{14} , \; s'_{24} = -s_{13} , \; s'_{34} = s_{12} . $$ {#eq:lcor-dual}
Cho $\operatorname{Pf}(S) = s_{12}s_{34} - s_{13}s_{24} + s_{14}s_{23}$ là Pfaffian của $S$. Nhân trực tiếp cho $SS' = -\operatorname{Pf}(S)I$, và $\det S = \operatorname{Pf}(S)^2$. Ta khẳng định rằng với $A \in SU(4)$
$$ (ASA^T)' = \bar A S' A^* . $$ {#eq:lcor-dual-rule}
Trước hết cho $\det S \ne 0$. Khi đó $\operatorname{Pf}(ASA^T)^2 = \det(ASA^T) = \det S = \operatorname{Pf}(S)^2$. Vậy hàm liên tục $A \mapsto \operatorname{Pf}(ASA^T)$ nhận nhiều nhất hai giá trị trên nhóm liên thông $SU(4)$. Nó là hằng số, và giá trị của nó là giá trị tại $I$, tức là $\operatorname{Pf}(S)$. Bây giờ $S' = -\operatorname{Pf}(S)S^{-1}$, và
$$ (ASA^T)' = -\operatorname{Pf}(S)(ASA^T)^{-1} = (A^T)^{-1}S'A^{-1} = \bar AS'A^* . $$
Cả hai vế của @eq:lcor-dual-rule tuyến tính theo $S$, và các ma trận với $\det S \ne 0$ trù mật trong $E$. Vậy quy tắc đúng với mọi $S$.

Cho $V = \{ S \in E : S' = \bar S \}$. Với $S \in V$, quy tắc cho $(ASA^T)' = \bar A\bar SA^* = \overline{ASA^T}$, nên $SU(4)$ biến $V$ vào chính nó. Một phần tử của $V$ được cho bởi ba số phức $s_{12}, s_{13}, s_{14}$, vì $s_{34} = \bar s_{12}$, $s_{24} = -\bar s_{13}$ và $s_{23} = \bar s_{14}$. Vậy $V$ là một không gian thực có số chiều $6$. Với một ma trận unita $A$, số $\operatorname{tr}(SS^*)$ không đổi dưới $S \mapsto ASA^T$. Trên $V$, nó là $4(|s_{12}|^2 + |s_{13}|^2 + |s_{14}|^2)$. Vậy $SU(4)$ được ánh xạ vào $SO(6)$.

Cho $A$ nằm trong hạt nhân. Khi đó $ASA^T = S$ với $S \in V$, và do đó với mọi $S \in V + iV = E$. Với $S = uv^T - vu^T$, các cột của $S$ sinh ra mặt phẳng của các vectơ $u$ và $v$, nếu chúng độc lập. Các cột của $ASA^T = (Au)(Av)^T - (Av)(Au)^T$ sinh ra mặt phẳng của $Au$ và $Av$. Vậy $A$ biến mỗi mặt phẳng của $\mathbb{C}^4$ thành chính nó. Mỗi đường thẳng là giao của hai mặt phẳng, nên $A$ biến mỗi đường thẳng thành chính nó, và $A = cI$. Từ $c^2S = S$ ta được $c = \pm 1$. Cả hai số chiều là $15$, và $SU(4)$ đơn liên theo @thm:gsub-pi1-classical.

*Phần 5.* Viết một ma trận phức với $X^* = X$ dưới dạng
$$ X = \begin{pmatrix} x_0 + x_3 & x_1 - ix_2 \\ x_1 + ix_2 & x_0 - x_3 \end{pmatrix} , \qquad \det X = x_0^2 - x_1^2 - x_2^2 - x_3^2 . $$ {#eq:lcor-hermitian}
Với $\det A = 1$ ta có $(AXA^*)^* = AXA^*$ và $\det(AXA^*) = \det X$. Nhóm $SL(2, \mathbb{C})$ liên thông, nên nó được ánh xạ vào $SO(1, 3)_0$. Nếu $A$ nằm trong hạt nhân thì $X = I$ cho $AA^* = I$, nên $AX = XA$ với mọi $X$ có $X^* = X$. Mỗi ma trận phức cỡ $2 \times 2$ là $X_1 + iX_2$ với $X_1$ và $X_2$ như vậy. Vậy $A = cI$ với $c^2 = 1$. Cả hai số chiều thực là $6$. Nhóm $SL(2, \mathbb{C})$ đơn liên, như trong @ex:lcor-integrate.

*Phần 6.* Lấy $x_2 = 0$ trong @eq:lcor-hermitian và $A$ thực. Khi đó định thức là một dạng với một dấu cộng và hai dấu trừ. Hạt nhân là $\{I, -I\}$: nếu $AA^T = I$ và $A$ giao hoán với mọi ma trận thực đối xứng thì nó giao hoán với $\operatorname{diag}(1, -1)$, nên nó là ma trận đường chéo, và với $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, nên nó là $cI$. Cả hai số chiều là $3$. Theo @cor:gsub-components, nhóm cơ bản của $SL(2, \mathbb{R})$ là $\mathbb{Z}$, nên phép phủ này không phải là phép phủ phổ dụng.
:::

Định lý cho các đẳng cấu giữa các đại số Lie:
$$ \mathfrak{so}(4) \cong \mathfrak{su}(2) \oplus \mathfrak{su}(2) , \quad \mathfrak{so}(5) \cong \mathfrak{sp}(2) , \quad \mathfrak{so}(6) \cong \mathfrak{su}(4) , \quad \mathfrak{so}(1, 3) \cong \mathfrak{sl}(2, \mathbb{C}) . $$ {#eq:lcor-low-algebras}
Trong đẳng cấu cuối, $\mathfrak{sl}(2, \mathbb{C})$ là một đại số Lie thực có số chiều $6$. Vậy hai dãy, dãy các ma trận giữ một dạng đối xứng và dãy các ma trận quaternion, gặp nhau ở số chiều $10$, như Chương 1 đã báo trước.

## Nhóm Lorentz

Trong phần 5, các điểm của nón ánh sáng $x_0^2 = x_1^2 + x_2^2 + x_3^2$ là các ma trận có định thức $0$. @fig:lcor-lorentz cho thấy một phép tăng tốc, tức là một phần tử của $SO(1, 3)_0$ chỉ thay đổi $x_0$ và một tọa độ nữa.

::: figure fig:lcor-lorentz {fig=g12-lcor-lorentz width=1.0}
(a) Nón ánh sáng trong các tọa độ $x_1, x_3$ (nằm ngang) và $x_0$ (hướng lên), với $x_2 = 0$. Các điểm của nó là các ma trận với $\det X = 0$. Các điểm ở phía trên nón có $\det X > 0$. (b) Phép tăng tốc có độ nhanh $1$ trong mặt phẳng của $x_3$ và $x_0$. Nó kéo giãn một đường thẳng ánh sáng theo hệ số $e$ và đường kia theo hệ số $1/e$, và điểm $(0, 1)$ di chuyển dọc theo hyperbol $x_0^2 - x_3^2 = 1$.
:::

::: example ex:lcor-boost (Phép tăng tốc có độ nhanh $1$)
Cho $A = \operatorname{diag}(e^{1/2}, e^{-1/2}) \approx \operatorname{diag}(1.6487, 0.6065)$. Khi đó
$$ AXA^* = \begin{pmatrix} e(x_0 + x_3) & x_1 - ix_2 \\ x_1 + ix_2 & e^{-1}(x_0 - x_3) \end{pmatrix} . $$
Vậy $x_1$ và $x_2$ không đổi. Một nửa tổng và một nửa hiệu của các phần tử trên đường chéo là
$$ x_0' = \cosh(1) \, x_0 + \sinh(1) \, x_3 , \qquad x_3' = \sinh(1) \, x_0 + \cosh(1) \, x_3 , $$
với $\cosh 1 \approx 1.5431$ và $\sinh 1 \approx 1.1752$. Đây là phép tăng tốc có độ nhanh $1$ dọc theo trục $x_3$. Ma trận $-A$ cho cùng phép tăng tốc.
:::

::: pitfall pit:lcor-half (Nửa góc)
Số trong $SU(2)$ hay $SL(2, \mathbb{C})$ là một nửa của góc hay một nửa của độ nhanh. Một phép tăng tốc có độ nhanh $1$ đến từ $e^{1/2}$ chứ không phải từ $e$. Nếu bạn quên hệ số này thì phép tăng tốc nhận được là bình phương của phép đúng.
:::

::: check chk:lcor-spin
1. Tìm cả hai phần tử của $SU(2) \times SU(2)$ nằm trên ánh xạ $x \mapsto ix\bar i$ của các quaternion. Ánh xạ này làm gì với $1$, $i$, $j$ và $k$?
2. Có một đẳng cấu từ $SO(4)$ đến $SU(2) \times SO(3)$ không?
3. $A \in SL(2, \mathbb{C})$ nào cho phép tăng tốc có độ nhanh $2$ dọc theo trục $x_3$?
:::
