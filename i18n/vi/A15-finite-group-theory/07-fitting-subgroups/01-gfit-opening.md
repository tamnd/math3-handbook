---
title: "Phần nào kiểm soát phần còn lại?"
source: content/A15-finite-group-theory/07-fitting-subgroups/01-gfit-opening.md
source_hash: "0b5c565e"
translator: agent
reviewed_by: ""
---

Lấy một phần tử $g \in S_4$ giao hoán với mỗi phần tử của $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Nhóm $V_4$ đưa điểm 1 đến cả bốn điểm, nên có $v \in V_4$ với $v(1) = g(1)$. Khi đó $h = v^{-1}g$ giữ cố định 1 và vẫn giao hoán với $V_4$. Với $w \in V_4$, ta được $h(w(1)) = w(h(1)) = w(1)$, nên $h$ giữ cố định mọi điểm. Vậy $g = v$ nằm trong $V_4$.

Sự kiện nhỏ này cho ta biết nhiều điều về $S_4$. Mỗi $g$ tác động lên nhóm con chuẩn tắc $V_4$ bằng phép liên hợp $x \mapsto gxg^{-1}$. Ta được một đồng cấu $S_4 \to \operatorname{Aut}(V_4)$. Hạt nhân của nó là tâm hóa tử của $V_4$, và đó chính là $V_4$. Vậy $S_4/V_4$ là một nhóm các tự đẳng cấu của $V_4$. Vì $\operatorname{Aut}(V_4)$ chỉ có 6 phần tử, một nhóm có một nhóm con chuẩn tắc $V_4$ như thế có nhiều nhất 24 phần tử.

## Một nhóm con chuẩn tắc chứa tâm hóa tử của nó

Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$. Phép liên hợp cho một đồng cấu
$$
G \to \operatorname{Aut}(N), \quad g \mapsto (x \mapsto gxg^{-1}), \qquad \text{với hạt nhân } C_G(N) .
$$ {#eq:gfit-action}
Nếu $C_G(N) \le N$, thì hạt nhân là $Z(N)$. Vậy $G/Z(N)$ nhúng vào $\operatorname{Aut}(N)$, và
$$
|G| \text{ là ước của } |Z(N)| \cdot |\operatorname{Aut}(N)| .
$$ {#eq:gfit-bound}
Khi đó ta nói rằng $N$ kiểm soát $G$. Với một $N$ cho trước, chỉ có thể có hữu hạn nhóm $G$, và mỗi thương $G/Z(N)$ đẳng cấu với một nhóm con của $\operatorname{Aut}(N)$.

Cách chọn $N = G$ luôn có tính chất này. Nhóm con $N$ chỉ có ích nếu nó đơn giản hơn $G$. Trong $S_4$, nó là abel. Có phải lúc nào ta cũng tìm được một nhóm con chuẩn tắc $N$ có dạng đơn giản và kiểm soát $G$?

## Hai nhóm mà ở đó một nhóm con lũy linh không đủ

Trong $S_5$, các nhóm con chuẩn tắc là $1$, $A_5$ và $S_5$ (@cor:alt-normal-sn). Chỉ $1$ là lũy linh, và tâm hóa tử của nó là cả $S_5$. Vậy không nhóm con chuẩn tắc lũy linh nào kiểm soát $S_5$. Nhưng $A_5$ thì có. Tâm hóa tử của nó là một nhóm con chuẩn tắc không chứa $A_5$, nên tâm hóa tử này là $1$. Theo @eq:gfit-action, nhóm $S_5$ nhúng vào $\operatorname{Aut}(A_5)$. Ở đây một nhóm đơn giữ vai trò của $V_4$, như trong phần bên phải của @fig:gfit-opening.

Bây giờ ta dựng một nhóm cần cả hai loại. Trong $\mathrm{GL}_2(5)$, ma trận vô hướng $2I$ có cấp 4, và $(2I)^2 = 4I = -I$. Cho
$$
G = \mathrm{SL}_2(5) \cdot \langle 2I \rangle .
$$ {#eq:gfit-sl25-four}
Nhóm $\mathrm{SL}_2(5)$ có cấp 120, và giao của nó với $Z = \langle 2I \rangle$ là $\{\pm I\}$. Vậy $|G| = 120 \cdot 4/2 = 240$. Ta dùng hai sự kiện về $\mathrm{SL}_2(5)$ mà Mục 7.4 sẽ quay lại: thương theo $\{\pm I\}$ đẳng cấu với $A_5$, và nhóm này bằng nhóm con hoán tử của nó.

::: example ex:gfit-sl25-four (Không phải tâm, cũng không phải một nhóm đơn)
Cho $N$ là một nhóm con chuẩn tắc lũy linh của nhóm $G$ trong @eq:gfit-sl25-four. Ảnh của $N$ trong $G/Z \cong A_5$ lũy linh và chuẩn tắc, nên nó là $1$, và $N \le Z$. Vậy nhóm con chuẩn tắc lũy linh lớn nhất là $Z$. Tâm hóa tử của nó là $G$, vì các ma trận vô hướng giao hoán với mọi ma trận. Vậy $Z$ không kiểm soát $G$.

Một nhóm đơn không abel cũng không giúp được, vì $G$ không có nhóm con chuẩn tắc $N$ nào là đơn và không abel. Một $N$ như thế sẽ có giao với $Z$ là $1$ và có ảnh là $A_5$ trong $G/Z$. Khi đó $G = N \times Z$, và $G' = N' = N$ có cấp 60. Nhưng $\mathrm{SL}_2(5)$ là nhóm con hoán tử của chính nó, nên nó nằm trong $G'$, mà nó có 120 phần tử.

Cuối cùng, $\mathrm{SL}_2(5)$ chuẩn tắc, nhưng tâm hóa tử của nó chứa phần tử $2I$ không nằm trong $\mathrm{SL}_2(5)$. Trong nhóm này, ta cần tích của $Z$ và $\mathrm{SL}_2(5)$, và tích này là $G$.
:::

## Những mảnh không chuẩn tắc

Với nhóm giải được $S_4$, nhóm con chuẩn tắc lũy linh lớn nhất là đủ. Mục 7.2 chứng minh điều này cho mọi nhóm giải được hữu hạn. Với hai nhóm còn lại, ta phải thêm các mảnh chuẩn tắc như $A_5$ và $\mathrm{SL}_2(5)$. Các mảnh thích hợp không phải lúc nào cũng chuẩn tắc trong $G$. Trong $A_5 \wr \mathbb{Z}/2$, hai nhân tử $A_5$ bị đổi chỗ, và mỗi nhân tử chỉ chuẩn tắc trong $A_5 \times A_5$. Vì thế Mục 7.3 trước hết nghiên cứu các nhóm con mà ta đi tới qua nhiều bước, mỗi nhóm con chuẩn tắc trong nhóm con tiếp theo.

::: check chk:gfit-opening
1. Chứng minh rằng nhóm con $\{1, (1\ 2)(3\ 4)\}$ của $V_4$ không chứa tâm hóa tử của nó trong $S_4$. Tâm hóa tử này có bao nhiêu phần tử?
2. Một nhóm hữu hạn $G$ có một nhóm con chuẩn tắc $N$ cấp 7 với $C_G(N) = N$. @eq:gfit-bound cho phép những cấp nào của $G$?
3. Trong $S_3 \times \mathbb{Z}/2$, nhóm con chuẩn tắc cấp 6 nào chứa tâm hóa tử của nó và là abel?
:::
