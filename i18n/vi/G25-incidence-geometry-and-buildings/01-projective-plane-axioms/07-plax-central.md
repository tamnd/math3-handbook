---
title: "Trục và tâm"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/07-plax-central.md
source_hash: "e542b736"
translator: agent
reviewed_by: ""
---

Một phép tịnh tiến của mặt phẳng afin cố định mỗi điểm ở vô cực. Nó cũng cố định mỗi đường thẳng song song với hướng tịnh tiến. Vậy nó cố định mọi điểm của một đường thẳng, và mọi đường thẳng qua một điểm. Một phép co giãn với tâm $0$ cũng cố định mỗi điểm ở vô cực, và mỗi đường thẳng qua $0$. Mục này cho thấy hai tính chất đó luôn đi cùng nhau.

Cho $\alpha \ne 1$ là một phép cộng tuyến của một mặt phẳng xạ ảnh. Một trục của $\alpha$ là một đường thẳng mà mọi điểm của nó đều được $\alpha$ cố định. Một tâm của $\alpha$ là một điểm sao cho mọi đường thẳng qua nó đều được cố định. Một đường thẳng được cố định thì được biến lên chính nó, nhưng các điểm của nó có thể di chuyển. Ta thường dùng điều sau: đường thẳng qua hai điểm bất động khác nhau được cố định, và giao điểm của hai đường thẳng được cố định khác nhau là một điểm bất động.

::: theorem thm:plax-axis-centre (Trục và tâm) {lean="none: thư viện này chưa phát biểu nó"}
Cho $\alpha \ne 1$ là một phép cộng tuyến của một mặt phẳng xạ ảnh. Khi đó $\alpha$ có một trục khi và chỉ khi nó có một tâm. Trong trường hợp này, trục $l$ và tâm $C$ là duy nhất. Mỗi điểm bất động là $C$ hoặc nằm trên $l$, và mỗi đường thẳng được cố định là $l$ hoặc đi qua $C$.
:::

::: proof
*Một trục cho một tâm.* Cho $l$ là một trục. Một đường thẳng $m \ne l$ qua một điểm bất động không nằm trên $l$ chứa hai điểm bất động, là điểm này và $m \cap l$. Vậy $m$ được cố định. Nếu $\alpha$ có một điểm bất động $C$ không nằm trên $l$, thì mọi đường thẳng qua $C$ được cố định, và $C$ là một tâm.

Giả sử $\alpha$ không có điểm bất động nào ngoài $l$. Cho $P$ là một điểm ngoài $l$ và $P' = \alpha(P)$. Khi đó $P' \ne P$, và $P'$ không nằm trên $l$. Cho $X = PP' \cap l$. Đường thẳng $PX$ được biến thành đường thẳng $P'X$, và cả hai là $PP'$. Vậy $PP'$ là một đường thẳng được cố định, với mỗi $P$ ngoài $l$. Chọn một $P$ như vậy và cho $C = PP' \cap l$. Cho $Q$ là một điểm bất kỳ ngoài $l$, và $Q' = \alpha(Q)$. Nếu $QQ' \ne PP'$, thì điểm chung của hai đường thẳng được cố định này là một điểm bất động, nên nó nằm trên $l$, và nó là $C$. Vậy $QQ'$ đi qua $C$ trong mọi trường hợp. Bây giờ cho $m \ne l$ là một đường thẳng qua $C$, và lấy $Q \ne C$ trên nó. Khi đó $m = CQ = QQ'$ được cố định. Đường thẳng $l$ cũng được cố định. Vậy $C$ là một tâm.

*Một tâm cho một trục.* Một phép cộng tuyến của một mặt phẳng là một phép cộng tuyến của mặt phẳng đối ngẫu, trong đó một tâm là một trục và một trục là một tâm. Vậy đây là đối ngẫu của phần thứ nhất.

*Các điểm bất động.* Cho $l$ là một trục và $C$ là một tâm. Cho $R$ là một điểm bất động không nằm trên $l$ và không phải là $C$. Mỗi đường thẳng qua $R$ được cố định, như ta đã thấy. Một điểm $P$ không nằm trên đường thẳng $CR$ là điểm chung của các đường thẳng được cố định $CP$ và $RP$, nên $P$ bất động. Bây giờ cho $P$ nằm trên $CR$, và lấy một đường thẳng $m \ne CR$ qua $P$. Nó chứa hai điểm không nằm trên $CR$, nên $m$ được cố định, và $P = m \cap CR$ bất động, vì $CR$ là một đường thẳng được cố định. Vậy $\alpha = 1$, và đây là một mâu thuẫn. Vậy mỗi điểm bất động là $C$ hoặc nằm trên $l$. Theo đối ngẫu, mỗi đường thẳng được cố định là $l$ hoặc đi qua $C$.

*Tính duy nhất.* Cho $l'$ là một trục với $l' \ne l$. Nó có ít nhất ba điểm. Một điểm nằm trên $l$, và các điểm khác là các điểm bất động ngoài $l$. Nhưng có nhiều nhất một điểm như vậy, và đây là một mâu thuẫn. Theo đối ngẫu, tâm là duy nhất.
:::

::: definition def:plax-central (Phép cộng tuyến có tâm, phép elation, phép vị tự xạ ảnh) {lean="none: Mathlib không có phép cộng tuyến có tâm của một mặt phẳng; liên kết với Lean còn chờ tệp Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Một **phép cộng tuyến có tâm** là một phép cộng tuyến $\alpha \ne 1$ với một trục $l$ và một tâm $C$. Nó là một **phép elation** nếu $C$ nằm trên $l$, và là một **phép vị tự xạ ảnh** nếu $C$ không nằm trên $l$.
:::

Phép đồng nhất không phải là phép elation cũng không phải là phép vị tự xạ ảnh. Ta nói rõ điều này mỗi khi cần thêm phép đồng nhất để có một nhóm. Trong tiếng Anh, phép vị tự xạ ảnh được gọi là homology. Từ này có một nghĩa khác trong tôpô, là đồng điều, và hai nghĩa đó không liên quan gì tới nhau.

::: example ex:plax-elation-three (Các phép elation và phép vị tự xạ ảnh trên $\mathbb{F}_3$)
Cho $\alpha$ là ánh xạ $[x : y : z] \mapsto [x + z : y : z]$ của $\mathbf{P}^2(\mathbb{F}_3)$. Nó cố định mỗi điểm có $z = 0$, nên đường thẳng $z = 0$ là trục của nó. Một đường thẳng $by + cz = 0$ qua $[1 : 0 : 0]$ được biến thành chính nó, vì $y$ và $z$ không đổi. Vậy $[1 : 0 : 0]$ là tâm. Tâm nằm trên trục, nên $\alpha$ là một phép elation. Các lũy thừa của nó là $\alpha^2 \colon [x : y : z] \mapsto [x + 2z : y : z]$ và $\alpha^3 = 1$.

Các ánh xạ $[x : y : z] \mapsto [x + sz : y + tz : z]$ với $s, t \in \mathbb{F}_3$ đều cố định từng điểm của đường thẳng $z = 0$. Với $(s, t) \ne (0, 0)$, một ánh xạ như vậy có tâm $[s : t : 0]$. Chúng tạo thành một nhóm chín phần tử. Nhóm này có tám phép elation, và mỗi điểm trong bốn điểm của trục là tâm của hai phép trong số đó.

Ánh xạ $[x : y : z] \mapsto [x : y : 2z]$ có cùng trục đó. Nó cố định mỗi đường thẳng qua $[0 : 0 : 1]$. Vậy nó là một phép vị tự xạ ảnh với tâm $[0 : 0 : 1]$, và cấp của nó là $2$.
:::

::: example ex:plax-moulton-elations (Các phép tịnh tiến của mặt phẳng Moulton)
Với $s \in \mathbb{R}$, $s \ne 0$, ánh xạ $(x, y) \mapsto (x + s, y)$ biến mỗi đường thẳng của mặt phẳng Moulton lên một đường thẳng có cùng hệ số góc. Một đường gãy với điểm gãy $(a, 0)$ được biến thành đường gãy với điểm gãy $(a + s, 0)$. Vậy ánh xạ này mở rộng thành một phép cộng tuyến của mặt phẳng mở rộng, và nó cố định mỗi điểm ở vô cực. Các đường thẳng nằm ngang được cố định. Vậy đây là một phép elation. Trục của nó là đường thẳng ở vô cực, và tâm của nó là điểm ở vô cực của các đường thẳng nằm ngang. Ánh xạ $(x, y) \mapsto (x, y + s)$ không phải là một phép cộng tuyến, vì nó đưa điểm gãy của một đường gãy ra khỏi trục $x$.
:::

## Một ảnh là đủ

::: proposition prop:plax-determined (Một phép cộng tuyến có tâm được xác định bởi một ảnh) {lean="none: thư viện này chưa phát biểu nó"}
Cho $l$ là một đường thẳng, $C$ là một điểm, và $P \ne C$ là một điểm không nằm trên $l$. Cho $P' \ne C$ là một điểm trên $CP$ không nằm trên $l$. Khi đó có nhiều nhất một phép cộng tuyến $\alpha$ cố định mỗi điểm của $l$ và mỗi đường thẳng qua $C$ và có $\alpha(P) = P'$. Với mỗi điểm $Q$ không nằm trên $l$ và không nằm trên $CP$,
$$ \alpha(Q) = CQ \cap P'X \qquad \text{với } X = PQ \cap l . $$ {#eq:plax-image}
:::

::: proof
Điểm $Q$ nằm trên đường thẳng $PX$, và $\alpha$ biến đường thẳng này thành $P'X$, vì $X$ bất động. Đường thẳng $CQ$ được cố định. Vậy $\alpha(Q)$ nằm trên $CQ$ và trên $P'X$. Hai đường thẳng này khác nhau: $C$ và $P'$ là hai điểm khác nhau của $CP$, nên một đường thẳng chứa cả hai là $CP$, và $Q$ không nằm trên $CP$. Điều này chứng minh @eq:plax-image.

Vậy $\alpha$ được xác định tại mọi điểm ngoài $CP$ và tại các điểm của $l$. Điểm $C$ bất động, vì nó là điểm chung của hai đường thẳng được cố định. Cho $R$ là một điểm trên $CP$ không phải là $C$ và không nằm trên $l$. Lấy $Q$ như trên, và cho $Q' = \alpha(Q)$. Khi đó @eq:plax-image với $Q, Q'$ thay cho $P, P'$ cho $\alpha(R)$, vì $R$ không nằm trên $CQ$. Vậy $\alpha$ được xác định.
:::

@fig:plax-elation cho thấy phép dựng. Bạn luôn có thể vẽ $Q'$ từ $C$, $l$, $P$ và $P'$. Nhưng ánh xạ mà bạn được không nhất thiết là một phép cộng tuyến. Nếu nó là một phép cộng tuyến với mỗi cách chọn $C$, $l$, $P$ và $P'$, thì mặt phẳng là mặt phẳng Desargues, và điều ngược lại cũng đúng. Chương 2 chứng minh điều này.

::: figure fig:plax-elation {fig=g25-plax-elation width=0.75}
Tâm $C$, trục $l$ và một ảnh $P'$ của $P$ xác định ảnh $Q'$ của mỗi điểm $Q$ khác. Đường thẳng $PQ$ cắt trục tại $X$, và $X$ bất động. Vậy $Q'$ nằm trên đường thẳng $P'X$ và trên đường thẳng được cố định $CQ$. Ở đây $C$ nằm trên $l$, và ánh xạ là một phép elation.
:::

## Nhóm các phép elation

::: theorem thm:plax-elation-group (Các phép elation có cùng một trục) {lean="none: thư viện này chưa phát biểu nó"}
Cho $l$ là một đường thẳng của một mặt phẳng xạ ảnh.

1. Các phép elation với trục $l$, cùng với $1$, tạo thành một nhóm $E$. Với mỗi điểm $C$ của $l$, các phép có tâm $C$, cùng với $1$, tạo thành một nhóm con $E_C$.
2. Giả sử $E$ chứa hai phép elation với các tâm khác nhau. Khi đó $E$ là nhóm abel. Hoặc mọi phần tử của $E$ trừ $1$ có cấp vô hạn, hoặc có một số nguyên tố $p$ sao cho tất cả chúng có cấp $p$.
:::

::: proof
*Phần 1.* Nghịch đảo của một phép elation với trục $l$ và tâm $C$ cố định cùng những điểm và đường thẳng đó, nên nó cũng là một phép như vậy. Cho $\alpha, \beta \in E$ và $\alpha \beta \ne 1$. Tích này cố định mỗi điểm của $l$, nên nó có một tâm. Giả sử tâm không nằm trên $l$. Nó là một điểm bất động $R$ của $\alpha \beta$, nên $\beta(R) = \alpha^{-1}(R)$. Gọi điểm này là $R'$. Nếu $R' = R$, thì $\alpha$ và $\beta$ có một điểm bất động ngoài $l$. Theo @thm:plax-axis-centre, một phép elation không có điểm như vậy, nên $\alpha = \beta = 1$, điều đã bị loại trừ. Vậy $R' \ne R$. Đường thẳng $RR'$ được $\beta$ cố định: trong chứng minh của @thm:plax-axis-centre, ta đã thấy $R \beta(R)$ là một đường thẳng được cố định. Vậy tâm của $\beta$ là $RR' \cap l$. Điều đó cũng đúng với $\alpha^{-1}$. Theo @prop:plax-determined, $\beta = \alpha^{-1}$ và $\alpha \beta = 1$. Đây là một mâu thuẫn. Vậy $\alpha \beta \in E$.

Nếu $\alpha$ và $\beta$ có tâm $C$, thì $\alpha \beta$ cố định mỗi đường thẳng qua $C$. Vậy $\alpha \beta$ là $1$ hoặc có tâm $C$.

*Phần 2, nhóm này là nhóm abel.* Cho $\alpha \in E_C$ và $\beta \in E_D$ với $C \ne D$, cả hai khác $1$. Phép cộng tuyến $\alpha \beta \alpha^{-1}$ có trục $\alpha(l) = l$ và tâm $\alpha(D) = D$. Vậy nó thuộc $E_D$, và $\gamma = (\alpha \beta \alpha^{-1}) \beta^{-1}$ thuộc $E_D$. Tương tự, $\gamma = \alpha (\beta \alpha^{-1} \beta^{-1})$ thuộc $E_C$. Một phép cộng tuyến $\ne 1$ chỉ có một tâm, nên $\gamma = 1$, và $\alpha$ và $\beta$ giao hoán.

Cho $\alpha, \alpha'$ là hai phần tử của $E_C$ khác $1$. Theo giả thiết, có một phép elation $\beta \in E$ với một tâm $D \ne C$. Khi đó $\alpha \beta$ không thuộc $E_C$, vì nếu không thì $\beta$ cũng thuộc $E_C$. Vậy $\alpha \beta$ là một phép elation với một tâm khác $C$, và $\alpha'$ giao hoán với $\alpha \beta$ và với $\beta$. Vậy nó giao hoán với $\alpha = (\alpha \beta) \beta^{-1}$. Điều này cho thấy $E$ là nhóm abel.

*Phần 2, các cấp.* Giả sử một phần tử nào đó khác $1$ của $E$ có cấp hữu hạn. Một lũy thừa của nó có cấp là một số nguyên tố $p$. Gọi lũy thừa này là $\alpha$ và cho $C$ là tâm của nó. Cho $\beta \in E$ có một tâm $D \ne C$. Tích $\alpha \beta$ không thuộc $E_C$ và không thuộc $E_D$, nên nó là một phép elation với một tâm thứ ba $G$. Vì $E$ là nhóm abel,
$$ (\alpha \beta)^p = \alpha^p \beta^p = \beta^p . $$
Vế trái thuộc $E_G$ và vế phải thuộc $E_D$. Vậy $\beta^p = 1$. Điều này đúng với mỗi $\beta$ trong $E$ có tâm khác $C$, và một $\beta \ne 1$ như vậy tồn tại. Bây giờ cho $\alpha' \ne 1$ là một phần tử bất kỳ của $E_C$. Cùng lập luận đó với $\beta$ thay cho $\alpha$ cho $\alpha'^p = 1$. Vậy mỗi phần tử của $E$ trừ $1$ có cấp $p$.
:::

Trong một mặt phẳng hữu hạn, mọi phần tử của $E$ có cấp hữu hạn. Vậy nếu hai phép elation với trục $l$ có các tâm khác nhau, thì $E$ là một nhóm abel trong đó mỗi phần tử trừ $1$ có cùng một cấp nguyên tố $p$. Với $\mathbf{P}^2(\mathbb{F}_3)$, ta đã thấy nhóm có chín phần tử và $p = 3$. Với $\mathbf{P}^2(\mathbb{R})$, mọi phép elation có cấp vô hạn.

::: check chk:plax-central
1. Tìm trục và tâm của phép cộng tuyến $[x : y : z] \mapsto [2x : y : z]$ của $\mathbf{P}^2(\mathbb{F}_5)$. Nó là một phép elation hay một phép vị tự xạ ảnh?
2. Một phép cộng tuyến cố định mỗi điểm của một đường thẳng $l$ và hai điểm không nằm trên $l$. Nó là gì?
3. Trong mặt phẳng cấp $2$, có bao nhiêu phép elation có một trục cho trước?
:::
