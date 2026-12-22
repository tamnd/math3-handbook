---
title: "Buồng Weyl"
source: content/A9-lie-algebras/07-root-systems/06-rsys-chambers.md
source_hash: "88a8e293"
translator: agent
reviewed_by: ""
---

Các vectơ chính quy khác nhau có thể cho cùng một cơ sở nghiệm. Bây giờ ta xem chính xác khi nào điều này xảy ra.

## Các miền giữa các gương

Với $\alpha \in \Phi$ cho $P_\alpha = \{v \in E : (v, \alpha) = 0\}$ là gương của $s_\alpha$. Nó là một siêu phẳng của $E$, và $P_{-\alpha} = P_\alpha$. Một vectơ chính quy khi và chỉ khi nó không nằm trên $P_\alpha$ nào.

::: definition def:rsys-chamber (Buồng Weyl) {lean="none: Mathlib has no Weyl chambers for root systems"}
Hai vectơ chính quy $\gamma, \gamma' \in E$ nằm cùng phía của mọi gương nếu $(\gamma, \alpha)$ và $(\gamma', \alpha)$ có cùng dấu với mọi $\alpha \in \Phi$. Đây là một quan hệ tương đương trên các vectơ chính quy, và các lớp của nó là các **buồng Weyl** của $\Phi$.
:::

Các buồng là các phần liên thông của $E$ sau khi bỏ đi các siêu phẳng $P_\alpha$. Thật vậy, nếu $\gamma$ và $\gamma'$ nằm trong cùng một buồng, thì với $0 \leq t \leq 1$ số $((1 - t)\gamma + t\gamma', \alpha)$ có cùng dấu với $(\gamma, \alpha)$. Vậy đoạn thẳng từ $\gamma$ đến $\gamma'$ nằm hẳn trong buồng này. Nếu chúng nằm trong các buồng khác nhau, thì với một $\alpha$ nào đó các số $(\gamma, \alpha)$ và $(\gamma', \alpha)$ có dấu khác nhau. Trên một đường liên tục từ $\gamma$ đến $\gamma'$ tích trong với $\alpha$ là liên tục, nên nó bằng $0$ ở đâu đó. Đường này gặp $P_\alpha$.

## Các buồng và các cơ sở nghiệm

Với một cơ sở nghiệm $\Delta$ đặt
$$ C(\Delta) = \{v \in E : (v, \alpha) > 0 \text{ với mọi } \alpha \in \Delta\} . $$ {#eq:rsys-fundamental}

::: proposition prop:rsys-chambers-bases (Các buồng và các cơ sở nghiệm) {lean="none: needs Weyl chambers, which Mathlib does not have"}
Cho $\Phi$ là một hệ nghiệm trong $E$.

1. Nếu $\gamma$ và $\gamma'$ nằm trong cùng một buồng Weyl, thì $\Delta(\gamma) = \Delta(\gamma')$.
2. Với mọi cơ sở nghiệm $\Delta$, tập $C(\Delta)$ là một buồng Weyl.
3. Các ánh xạ $C \mapsto \Delta(\gamma)$ với $\gamma \in C$, và $\Delta \mapsto C(\Delta)$, là nghịch đảo của nhau. Vậy chúng cho một tương ứng một-một giữa các buồng Weyl và các cơ sở nghiệm của $\Phi$.
:::

::: proof
1. Theo định nghĩa các số $(\gamma, \alpha)$ và $(\gamma', \alpha)$ có cùng dấu. Vậy $\Phi^+(\gamma) = \Phi^+(\gamma')$, và các phần tử không phân tích được là như nhau.

2. Theo @thm:rsys-base-exists có một $\gamma$ chính quy với $\Delta = \Delta(\gamma)$ và $\Phi^+ = \Phi^+(\gamma)$. Ta chứng tỏ rằng $C(\Delta)$ là buồng của $\gamma$. Cho $v \in C(\Delta)$. Mọi nghiệm dương là một tổ hợp của $\Delta$ với các hệ số $\geq 0$ không cùng bằng $0$, nên $(v, \beta) > 0$ với mọi $\beta \in \Phi^+$, và $(v, \beta) < 0$ với mọi $\beta \in \Phi^-$. Vậy $v$ chính quy và nằm trong buồng của $\gamma$. Ngược lại, cho $v$ nằm trong buồng của $\gamma$. Với $\alpha \in \Delta$ ta có $(\gamma, \alpha) > 0$, nên $(v, \alpha) > 0$. Vậy $v \in C(\Delta)$.

3. Ánh xạ thứ nhất không phụ thuộc vào cách chọn $\gamma \in C$, theo phần 1. Cho $C$ là một buồng, $\gamma \in C$ và $\Delta = \Delta(\gamma)$. Theo chứng minh của phần 2, $C(\Delta)$ là buồng của $\gamma$, tức là $C$. Bây giờ cho $\Delta$ là một cơ sở nghiệm. Trong chứng minh của phần 2 ta đã tìm được $\gamma \in C(\Delta)$ với $\Delta(\gamma) = \Delta$. Vậy ánh xạ thứ nhất đưa $C(\Delta)$ trở lại $\Delta$.
:::

Nếu ta cố định một cơ sở nghiệm $\Delta$, thì $C(\Delta)$ là buồng cơ bản của $\Delta$ (@fig:rsys-chambers-a2). Nó là tập nghiệm của $\ell$ bất đẳng thức ngặt, mỗi nghiệm đơn cho một bất đẳng thức. Các nghiệm dương khác không cho điều kiện mới nào. Mỗi nghiệm đó là một tổng của các nghiệm đơn với hệ số $\geq 0$, nên tích trong của nó với $v$ dương khi các tích trong của các nghiệm đơn dương.

::: figure fig:rsys-chambers-a2 {fig=a9-rsys-chambers-a2 width=0.58}
Sáu buồng Weyl của $A_2$. Buồng cơ bản của cơ sở nghiệm $\alpha_1, \alpha_2$ được tô đậm. Biên của nó nằm trên các gương của $\alpha_1$ và $\alpha_2$, và nghiệm $\alpha_1 + \alpha_2$ chỉ dọc theo đường giữa của nó.
:::

::: example ex:rsys-a2-sectors (Sáu hình quạt và sáu cơ sở nghiệm)
Trong @fig:rsys-chambers-a2 nghiệm $\alpha_1$ có hướng $0^\circ$ và $\alpha_2$ có hướng $120^\circ$. Các gương có các hướng $30^\circ$, $90^\circ$ và $150^\circ$. Vậy đường giữa của mỗi hình quạt chỉ dọc theo một nghiệm, và ta lấy nghiệm này làm $\gamma$. Các nghiệm dương là $\gamma$ và hai nghiệm kề nó, và $\gamma$ là tổng của chúng. Vậy hai nghiệm kề là cơ sở nghiệm.

| Đường giữa | $\gamma$ | Cơ sở nghiệm $\Delta(\gamma)$ |
| --- | --- | --- |
| $60^\circ$ | $\alpha_1 + \alpha_2$ | $\alpha_1$, $\alpha_2$ |
| $120^\circ$ | $\alpha_2$ | $\alpha_1 + \alpha_2$, $-\alpha_1$ |
| $180^\circ$ | $-\alpha_1$ | $\alpha_2$, $-\alpha_1 - \alpha_2$ |
| $240^\circ$ | $-\alpha_1 - \alpha_2$ | $-\alpha_1$, $-\alpha_2$ |
| $300^\circ$ | $-\alpha_2$ | $-\alpha_1 - \alpha_2$, $\alpha_1$ |
| $0^\circ$ | $\alpha_1$ | $-\alpha_2$, $\alpha_1 + \alpha_2$ |

Từ một hàng đến hàng tiếp theo ta đi qua một gương. Nghiệm đơn của gương này đổi dấu.
:::

::: example ex:rsys-chambers-rank-two (Các buồng trong mặt phẳng)
$2m$ nghiệm của $R_m$ có $m$ gương, và $m$ đường thẳng qua $0$ cắt mặt phẳng thành $2m$ hình quạt. Vậy $A_1 \times A_1$ có $4$ buồng, $A_2$ có $6$, $B_2$ có $8$ và $G_2$ có $12$ (@fig:rsys-chambers-g2). Các gương có các hướng là bội của $180^\circ/m$, sai khác một phép quay chung, nên mỗi hình quạt có góc $180^\circ/m$. Theo @prop:rsys-chambers-bases đây cũng là số các cơ sở nghiệm.
:::

::: figure fig:rsys-chambers-g2 {fig=a9-rsys-chambers-g2 width=0.62}
Mười hai buồng Weyl của $G_2$ giữa sáu gương của nó, mỗi buồng có góc $30^\circ$. Buồng cơ bản của $\alpha_1, \alpha_2$ được tô đậm.
:::

Trong hạng $2$ có bao nhiêu nghiệm thì có bấy nhiêu buồng. Đây là một điều ngẫu nhiên của mặt phẳng. Lấy $A_3$, hệ nghiệm của $\mathfrak{sl}_4$. $12$ nghiệm của nó là $\varepsilon_i - \varepsilon_j$ trong không gian các vectơ của $\mathbb{R}^4$ có tổng các tọa độ bằng $0$ (Mục 7.9). Nó có $24$ buồng. Gương của $\varepsilon_i - \varepsilon_j$ cho bởi $v_i = v_j$. Vậy một buồng là một tập các vectơ có các tọa độ theo một thứ tự cố định như $v_2 > v_4 > v_1 > v_3$, và có $4! = 24$ thứ tự. Mỗi thứ tự của các tọa độ xuất hiện trong không gian này, vì ta có thể trừ đi trung bình.

## Các gương chuyển các buồng

Một phép phản xạ $s_\alpha$ với $\alpha \in \Phi$ giữ nguyên tích trong và đưa $\Phi$ đến $\Phi$. Vậy nó đưa các vectơ chính quy đến các vectơ chính quy. Nó cũng giữ các buồng nguyên vẹn: nếu $\gamma$ và $\gamma'$ có cùng dấu đối với mọi nghiệm, thì $(s_\alpha\gamma, \beta) = (\gamma, s_\alpha\beta)$ và $(s_\alpha\gamma', \beta) = (\gamma', s_\alpha\beta)$ có cùng dấu với mọi nghiệm $\beta$. Vậy $s_\alpha$ đưa mỗi buồng vào một buồng. Vì $s_\alpha^2 = 1$, nó đưa buồng thứ nhất lên toàn bộ buồng đó. Theo cùng một cách $s_\alpha(\Delta)$ là một cơ sở nghiệm khi $\Delta$ là một cơ sở nghiệm.

Trong @fig:rsys-chambers-a2 các gương lần lượt chuyển buồng cơ bản đến cả sáu buồng. Điều này có đúng trong mọi hệ nghiệm không, và ta có thể đếm các buồng theo cách này không? Chương 8 trả lời cả hai câu hỏi bằng nhóm mà các phép phản xạ sinh ra, và nó giải thích các số $6$, $8$, $12$ và $24$.

::: check chk:rsys-chambers
1. Với $B_2$ và cơ sở nghiệm $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2$, mô tả buồng cơ bản bằng các bất đẳng thức và vẽ nó.
2. Cơ sở nghiệm nào của $A_2$ thuộc về buồng đối diện với buồng cơ bản?
3. Một hệ nghiệm hạng $1$ có bao nhiêu buồng?
:::
