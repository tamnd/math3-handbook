---
title: Ceva và Menelaus
source: content/G2-classical-geometry/05-affine-geometry/05-afg-ceva-menelaus.md
source_hash: "6d7fb956"
translator: agent
reviewed_by: ""
---

Các định lý Ceva và Menelaus chỉ dùng đường thẳng và tỉ số trên đường thẳng. Trong mục này, $ABC$ là một tam giác trong một mặt phẳng afin trên một trường $F$, và các điểm được cho bởi tọa độ trọng tâm của chúng đối với $A$, $B$, $C$.

## Tỉ số có dấu trên một cạnh

Với một điểm $P \ne C$ của đường thẳng $BC$, tỉ số có dấu $\overline{BP} / \overline{PC}$ của @def:afg-ratio là số $\lambda$ với $P - B = \lambda (C - P)$. Trên $\mathbb{R}$, nó âm khi $P$ nằm ngoài đoạn thẳng.

Ta viết $(x : y : z)$ cho điểm có tọa độ trọng tâm $(x, y, z)/(x + y + z)$, khi $x + y + z \ne 0$. Điểm $P = (0 : p_2 : p_3)$ của đường thẳng $BC$ là $(p_2 B + p_3 C)/(p_2 + p_3)$. Khi đó $P - B$ và $C - P$ bằng $p_3$ và $p_2$ lần vectơ $(C - B)/(p_2 + p_3)$, nên
$$ \frac{\overline{BP}}{\overline{PC}} = \frac{p_3}{p_2} . $$ {#eq:afg-side-ratio}
Mỗi giá trị $\lambda \ne -1$ đều xuất hiện, tại $P = (0 : 1 : \lambda)$.

::: lemma lem:afg-collinear-det (Các điểm thẳng hàng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ba điểm có tọa độ trọng tâm $(x_i : y_i : z_i)$, $i = 1, 2, 3$, nằm trên một đường thẳng khi và chỉ khi
$$ \det \begin{bmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{bmatrix} = 0 . $$
:::

::: proof
Nhân một hàng với một số khác không không làm thay đổi việc định thức có bằng $0$ hay không, nên ta cho mỗi hàng $(x_i, y_i, z_i)$ của ma trận $M$ có tổng $1$. Nếu $cM = 0$ với một vectơ hàng $c$, thì tổng các cột cho $\sum_i c_i = 0$. Với các trọng số có $\sum_i c_i = 0$, vectơ $\sum_i c_i X_i$ là $(\sum_i c_i y_i)(B - A) + (\sum_i c_i z_i)(C - A)$, và $\sum_i c_i x_i = -\sum_i c_i y_i - \sum_i c_i z_i$. Vậy $cM = 0$ với $c \ne 0$ là một quan hệ phụ thuộc afin của ba điểm, nghĩa là chúng nằm trên một đường thẳng.
:::

## Hai định lý

Cho $P$, $Q$, $R$ là các điểm của các đường thẳng $BC$, $CA$, $AB$, không điểm nào là một đỉnh của tam giác. Viết
$$ P = (0 : p_2 : p_3) , \qquad Q = (q_1 : 0 : q_3) , \qquad R = (r_1 : r_2 : 0) , $$
với cả sáu số đều khác không. Theo @eq:afg-side-ratio,
$$ \frac{\overline{BP}}{\overline{PC}} \cdot \frac{\overline{CQ}}{\overline{QA}} \cdot \frac{\overline{AR}}{\overline{RB}} = \frac{p_3}{p_2} \cdot \frac{q_1}{q_3} \cdot \frac{r_2}{r_1} . $$ {#eq:afg-ratio-product}
Một đường thẳng qua một đỉnh và một điểm của đường thẳng chứa cạnh đối diện, chẳng hạn $AP$ trong @fig:afg-ceva, là một [đường Ceva]{.idx}.

::: theorem thm:afg-ceva (Định lý Ceva) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các đường Ceva $AP$, $BQ$, $CR$ đi qua một điểm hoặc song song khi và chỉ khi tích @eq:afg-ratio-product bằng $1$.
:::

::: proof
Các điểm $(1 - t) A + t P$, $t \ne 0$, của đường thẳng $AP$ là các điểm $(x : y : z)$ với $y : z = p_2 : p_3$. Tương tự, $BQ$ chứa các điểm với $x : z = q_1 : q_3$, và $CR$ chứa các điểm với $x : y = r_1 : r_2$. Một vectơ $xA + yB + zC$ với $x + y + z = 0$ có phương của $AP$ khi và chỉ khi $y : z = p_2 : p_3$.

Giả sử tích bằng $1$, và cho $(x, y, z) = (q_1 / q_3, \ p_2 / p_3, \ 1)$. Khi đó $y : z = p_2 : p_3$, $x : z = q_1 : q_3$, và $x : y = q_1 p_3 : q_3 p_2 = r_1 : r_2$. Nếu $x + y + z \ne 0$, điểm $(x : y : z)$ nằm trên ba đường Ceva. Nếu không, $xA + yB + zC$ là phương chung của chúng.

Ngược lại, cho các đường Ceva gặp nhau tại $X = (x : y : z)$, hoặc song song với phương $xA + yB + zC$. Nếu $X = A$, thì $A$ nằm trên $BQ$, nên $Q$ nằm trên các đường thẳng $AB$ và $CA$, và $Q = A$, điều này bị loại trừ. Vậy $y : z = p_2 : p_3$, $x : z = q_1 : q_3$ và $x : y = r_1 : r_2$, và tích bằng $(z/y)(x/z)(y/x) = 1$.
:::

::: figure fig:afg-ceva {fig=g2-afg-ceva width=0.55}
Định lý Ceva với điểm $X = (0.25 : 0.35 : 0.4)$. Ba tỉ số là $0.4/0.35$, $0.25/0.4$ và $0.35/0.25$, với tích bằng $1$.
:::

Định lý thứ hai nói về một đường thẳng gặp ba đường thẳng chứa cạnh, như trong @fig:afg-menelaus.

::: theorem thm:afg-menelaus (Định lý Menelaus) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các điểm $P$, $Q$, $R$ nằm trên một đường thẳng khi và chỉ khi tích @eq:afg-ratio-product bằng $-1$.
:::

::: proof
Theo @lem:afg-collinear-det, các điểm nằm trên một đường thẳng khi và chỉ khi
$$ \det \begin{bmatrix} 0 & p_2 & p_3 \\ q_1 & 0 & q_3 \\ r_1 & r_2 & 0 \end{bmatrix} = p_2 q_3 r_1 + p_3 q_1 r_2 = 0 , $$
tức là khi $p_3 q_1 r_2 / (p_2 q_3 r_1) = -1$.
:::

::: figure fig:afg-menelaus {fig=g2-afg-menelaus width=0.55}
Định lý Menelaus. Đường thẳng gặp $CA$ và $AB$ ở trong các cạnh và gặp đường thẳng $BC$ ở ngoài, nên một tỉ số âm, và tích bằng $-1$.
:::

## Trọng tâm và định lý Varignon

::: proposition prop:afg-centroid (Trọng tâm)
Cho $F$ có đặc số khác $2$ và $3$. Ba đường trung tuyến của một tam giác $ABC$ gặp nhau tại trọng tâm $G = \tfrac13 (A + B + C)$. Nếu $M$ là trung điểm của $BC$, thì $\overline{AG} / \overline{GM} = 2$.
:::

::: proof
$G = \tfrac13 A + \tfrac23 M$ nằm trên đường trung tuyến $AM$, và $G - A = \tfrac23 (M - A) = 2 (M - G)$. Các đường trung tuyến khác cũng vậy.
:::

::: lean prop:afg-centroid
:::

::: proposition prop:afg-varignon (Định lý Varignon)
Cho $A$, $B$, $C$, $D$ là bốn điểm trong một không gian afin, và cho $K$, $L$, $M$, $N$ là trung điểm của $AB$, $BC$, $CD$, $DA$. Khi đó $L - K = M - N = \tfrac12 (C - A)$. Vậy $KLMN$ là một hình bình hành, hoặc bốn điểm của nó nằm trên một đường thẳng.
:::

::: proof
$L - K = \tfrac12 (B + C) - \tfrac12 (A + B) = \tfrac12 (C - A)$, và $M - N = \tfrac12 (C + D) - \tfrac12 (D + A) = \tfrac12 (C - A)$.
:::

::: lean prop:afg-varignon
:::

## Chứng minh afin cho các định lý Euclid

Các phát biểu của mục này chỉ dùng đường thẳng, trung điểm và tỉ số của các đoạn thẳng song song, và các song ánh afin giữ nguyên những thứ này (@prop:afg-ratio-kept). Theo @thm:afg-maps-basis, mỗi tam giác trong $\mathbb{R}^2$ là ảnh của một tam giác đều qua một song ánh afin. Vậy một phát biểu như thế đúng với mọi tam giác nếu nó đúng với một tam giác đều, như trong @exr:afg-medians. Phương pháp này không dùng được cho các đường cao, vì chúng dùng đến góc.

Menelaus thành Alexandria chứng minh định lý của ông vào khoảng năm $100$ [@heath1921], Giovanni Ceva chứng minh định lý của ông năm 1678 [@ceva1678] và Pierre Varignon chứng minh định lý của ông năm 1731 [@varignon1731].

::: check chk:afg-ceva-menelaus
1. Cho $P$ là trung điểm của $BC$ và $Q$ là điểm của $CA$ với $\overline{CQ}/\overline{QA} = 2$. Điểm $R$ nào của $AB$ làm cho $AP$, $BQ$, $CR$ gặp nhau tại một điểm?
2. Với điểm $R$ nào của đường thẳng $AB$ thì $P$, $Q$, $R$ của câu 1 nằm trên một đường thẳng?
3. Điểm $(1 : 1 : -2)$ có được xác định không? Còn $(1 : 1 : -1)$?
:::
