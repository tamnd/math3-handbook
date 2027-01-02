---
title: "Mục tiêu xạ ảnh"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/04-fprj-frames.md
source_hash: "b6ac1bb3"
translator: agent
reviewed_by: ""
---

Trên một trường, các ảnh của một mục tiêu xác định một ánh xạ xạ ảnh (@thm:pmap-frame). Trên một vành chia, điều này không còn đúng, vì $cI$ và $\mu_c$ khác nhau. Một mục tiêu của $\mathbf{P}^n(D)$ là một danh sách gồm $n + 2$ điểm sao cho $n + 1$ điểm bất kỳ trong số đó đến từ các vectơ độc lập, như trong @def:pmap-frame. Mục tiêu chuẩn là $[e_1], \dots, [e_{n+1}]$ cùng với điểm đơn vị $[e_1 + \dots + e_{n+1}]$. @fig:fprj-frame cho thấy mục tiêu này với $n = 2$. Với $n = 1$, một mục tiêu là một danh sách gồm ba điểm khác nhau của một đường thẳng.

::: figure fig:fprj-frame {fig=g25-fprj-frame width=0.6}
Mục tiêu chuẩn của $\mathbf{P}^2(D)$: ba điểm $[e_i]$ và điểm đơn vị $U = [e_1 + e_2 + e_3]$. Đường thẳng từ $[e_1]$ qua $U$ cắt cạnh đối diện tại $[e_2 + e_3]$, và với các đỉnh khác cũng vậy. Một ma trận cố định bốn điểm của mục tiêu là một ma trận $aI$.
:::

::: theorem thm:fprj-frames (Nhóm con ổn định của một mục tiêu) {lean="none: Mathlib has the action of PGL on the projective space of a field, but not over a division ring; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $D$ là một vành chia và $n \ge 1$.

1. Nhóm $\mathrm{PGL}_{n+1}(D)$ tác động bắc cầu trên các mục tiêu có thứ tự của $\mathbf{P}^n(D)$.
2. Các phần tử của $\mathrm{PGL}_{n+1}(D)$ cố định mỗi điểm của mục tiêu chuẩn là các ánh xạ $\mathbf{P}(aI)$ với $a \in D^{\times}$. Các phần tử này tạo thành một nhóm đẳng cấu với $D^{\times}/Z(D)^{\times}$ và với $\operatorname{Inn}(D)$. Vậy với hai mục tiêu có thứ tự bất kỳ, có đúng một phần tử của $\mathrm{PGL}_{n+1}(D)$ biến mục tiêu thứ nhất thành mục tiêu thứ hai khi và chỉ khi $D$ là một trường.
3. Giả sử $n \ge 2$. Các phép cộng tuyến của $\mathbf{P}^n(D)$ cố định mỗi điểm của mục tiêu chuẩn là các ánh xạ $\mathbf{P}(\tau)$ với $\tau \in \operatorname{Aut}(D)$, và $\tau \mapsto \mathbf{P}(\tau)$ là một đẳng cấu từ $\operatorname{Aut}(D)$ lên nhóm này.
:::

::: proof
*Phần 1.* Cho $[v_1], \dots, [v_{n+2}]$ là một mục tiêu. Khi đó $v_1, \dots, v_{n+1}$ là một cơ sở, và $v_{n+2} = \sum_i v_i\alpha_i$. Mỗi $\alpha_i$ khác $0$, vì nếu không thì $n + 1$ điểm của mục tiêu đến từ các vectơ phụ thuộc. Ta thay $v_i$ bởi $v_i\alpha_i$, và khi đó $v_{n+2} = v_1 + \dots + v_{n+1}$. Ma trận $A$ có các cột $v_1, \dots, v_{n+1}$ là khả nghịch, và $\mathbf{P}(A)$ biến mục tiêu chuẩn thành mục tiêu đã cho. Để biến một mục tiêu thành một mục tiêu khác, ta đi ngược về mục tiêu chuẩn rồi từ đó đi tới mục tiêu kia.

*Phần 2.* Giả sử $\mathbf{P}(A)$ cố định mục tiêu chuẩn. Khi đó $Ae_i = e_ia_i$, và $A(e_1 + \dots + e_{n+1}) = (e_1 + \dots + e_{n+1})a$. Vậy $a_i = a$ với mọi $i$, và $A = aI$. Ngược lại, mỗi $aI$ cố định mục tiêu. Theo phần 2 của @thm:fprj-fundamental, một ánh xạ tuyến tính $A$ với $\mathbf{P}(A) = 1$ là $\mu_c$ với $c$ thuộc tâm $Z(D)$. Vậy đồng cấu $a \mapsto \mathbf{P}(aI)$ có hạt nhân $Z(D)^{\times}$. Ánh xạ $a \mapsto (\alpha \mapsto a\alpha a^{-1})$ từ $D^{\times}$ lên $\operatorname{Inn}(D)$ cũng có hạt nhân $Z(D)^{\times}$. Theo tọa độ,
$$ \mathbf{P}(aI)\,[x_1 : \dots : x_{n+1}] = [ax_1 : \dots : ax_{n+1}] = [ax_1a^{-1} : \dots : ax_{n+1}a^{-1}] , $$
nên $\mathbf{P}(aI)$ áp dụng tự đẳng cấu trong $\alpha \mapsto a\alpha a^{-1}$ vào từng tọa độ. Nhóm con ổn định là $1$ khi và chỉ khi $D$ giao hoán. Theo phần 1, mọi nhóm con ổn định của các mục tiêu có thứ tự đều liên hợp với nhau, và khẳng định cuối suy ra từ điều này.

*Phần 3.* Cho $\varphi$ là một phép cộng tuyến cố định mục tiêu chuẩn. Theo @thm:fprj-fundamental và @eq:fprj-coordinates, $\varphi = \mathbf{P}(f)$ với $f(x) = A\sigma(x)$. Như trong phần 2, $A = cI$, nên $f(x)$ là cột gồm các $c\sigma(x_i)$. Đặt $\tau(\alpha) = c\sigma(\alpha)c^{-1}$. Khi đó $\tau \in \operatorname{Aut}(D)$, và $f(x)c^{-1} = \tau(x)$. Vậy $\varphi = \mathbf{P}(f) = \mathbf{P}(\tau)$. Ngược lại, mỗi $\mathbf{P}(\tau)$ cố định mục tiêu, và $\tau \mapsto \mathbf{P}(\tau)$ là một đồng cấu. Nếu $\mathbf{P}(\tau) = 1$, thì $[1 : \tau(\alpha) : 0 : \dots] = [1 : \alpha : 0 : \dots]$, nên $\tau(\alpha) = \alpha$ với mọi $\alpha$.
:::

Các tự đẳng cấu trong là phần của $\operatorname{Aut}(D)$ nằm trong $\mathrm{PGL}_{n+1}(D)$: với $\tau(\alpha) = a\alpha a^{-1}$, ta có $\mathbf{P}(\tau) = \mathbf{P}(aI)$.

::: example ex:fprj-conjugation (Phép liên hợp phức)
Cho $\kappa$ là phép liên hợp phức, và cho $\varphi = \mathbf{P}(\kappa)$ trên $\mathbf{P}^2(\mathbb{C})$. Ánh xạ này cố định mục tiêu chuẩn và biến $[1 : i : 0]$ thành $[1 : -i : 0]$. Theo phần 2, phép biến đổi xạ ảnh duy nhất của $\mathbf{P}^2(\mathbb{C})$ cố định mục tiêu là ánh xạ đồng nhất. Vậy không ma trận nào cho $\varphi$, như trong @ex:fprj-squares.
:::

::: example ex:fprj-quaternion-frame (Một mục tiêu của mặt phẳng quaternion)
Cho $A = iI$ trên $\mathbb{H}^3$. Khi đó $\mathbf{P}(A)$ là một phép biến đổi xạ ảnh của $\mathbf{P}^2(\mathbb{H})$ cố định bốn điểm của mục tiêu chuẩn. Phép biến đổi này di chuyển một điểm thứ năm:
$$ \mathbf{P}(A)[1 : j : 0] = [i : ij : 0] = [i : k : 0] = [1 : -j : 0] , $$
vì $(1, -j, 0)i = (i, -ji, 0) = (i, k, 0)$. Hai điểm này khác nhau, vì $j \ne -j$. Theo phần 2, $\mathbf{P}(A)$ áp dụng $\alpha \mapsto i\alpha i^{-1}$ vào từng tọa độ, và thật vậy, $iji^{-1} = -j$.
:::

Theo các phần 1 và 2, $\mathbf{P}^n(\mathbb{F}_q)$ có $|\mathrm{PGL}_{n+1}(\mathbb{F}_q)|$ mục tiêu có thứ tự. Chương trình xác nhận điều này với $q$ và $n$ nhỏ.

::: check chk:fprj-frames
1. $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ và $[1 : 1 : 0]$ có phải là một mục tiêu của $\mathbf{P}^2(D)$ không?
2. Với những $a \in \mathbb{H}^{\times}$ nào thì $\mathbf{P}(aI)$ là ánh xạ đồng nhất của $\mathbf{P}^1(\mathbb{H})$?
3. Có bao nhiêu phép cộng tuyến của $\mathbf{P}^2(\mathbb{F}_9)$ cố định bốn điểm của mục tiêu chuẩn?
:::
