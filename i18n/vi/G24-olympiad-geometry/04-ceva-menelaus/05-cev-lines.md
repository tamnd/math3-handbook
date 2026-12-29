---
title: "Hai định lý về đường thẳng"
source: content/G24-olympiad-geometry/04-ceva-menelaus/05-cev-lines.md
source_hash: "2f1c46f2"
translator: agent
reviewed_by: ""
---

Định lý Menelaus biến câu “ba điểm nằm trên một đường thẳng” thành một đẳng thức. Vì vậy, một định lý mà cả giả thiết và kết luận đều nói về các điểm thẳng hàng thường có thể được chứng minh bằng đại số, với các tích bằng $-1$. Mục này chứng minh hai định lý cổ điển theo cách đó.

Với ba điểm khác nhau $P$, $Q$, $R$ của một đường thẳng thỏa mãn $Q - P = t(R - Q)$, ta có $\overline{PQ}/\overline{QR} = t$. Thật vậy, với một vectơ đơn vị $w$ của đường thẳng, $\overline{PQ}$ là số $s$ sao cho $Q - P = sw$ (@lem:dan-direction (a)).

## Đường thẳng Newton

Hãy nhớ lại tứ giác toàn phần của Chương 2 (@def:cyq-complete-quadrilateral): bốn đường thẳng, trong đó không có hai đường nào song song và không có ba đường nào cùng đi qua một điểm, với sáu đỉnh. Hai đỉnh được gọi là *đối diện* khi không có đường thẳng nào trong bốn đường chứa cả hai đỉnh đó. Mỗi đỉnh nằm trên hai trong bốn đường thẳng, và hai đường còn lại cắt nhau tại đỉnh đối diện với nó. Vậy sáu đỉnh tạo thành ba cặp đỉnh đối diện, và ba đoạn thẳng nối các cặp này được gọi là các *đường chéo*.

::: theorem thm:cev-newton-line (Đường thẳng Newton) {lean="none: G24 không viết Lean; chứng minh áp dụng định lý Menelaus hai lần"}
Trung điểm của ba đường chéo của một tứ giác toàn phần cùng nằm trên một đường thẳng.
:::

Đường thẳng này được gọi là *đường thẳng Newton* của tứ giác toàn phần. @fig:cev-newton cho thấy đường thẳng này cùng với ba trung điểm.

::: figure fig:cev-newton {fig=g24-cev-newton width=0.62}
Bốn đường thẳng $BC$, $CA$, $AB$ và $DEF$. Các đường chéo $AD$, $BE$, $CF$ có trung điểm là $L$, $M$, $N$, và ba điểm này cùng nằm trên một đường thẳng. Các điểm $A'$, $B'$, $C'$ là trung điểm các cạnh của $ABC$.
:::

::: proof
Ba trong bốn đường thẳng tạo thành một tam giác $ABC$ (xem phần sau @def:cyq-complete-quadrilateral). Đường thẳng thứ tư không song song với đường nào trong ba đường kia, nên nó cắt $BC$, $CA$, $AB$ tại các điểm $D$, $E$, $F$ (@fig:cev-newton). Không có ba đường thẳng nào cùng đi qua một điểm, nên $D$, $E$, $F$ không phải là đỉnh của $ABC$. Các cặp đỉnh đối diện là $A$ và $D$, $B$ và $E$, $C$ và $F$. Theo @thm:cev-menelaus,
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$

Gọi $L$, $M$, $N$ là trung điểm của $AD$, $BE$, $CF$, và gọi $A'$, $B'$, $C'$ là trung điểm của $BC$, $CA$, $AB$. Khi đó $B' - A' = \tfrac12 (A - B)$ và $C' - A' = \tfrac12 (A - C)$, nên $[A'B'C'] = \tfrac14 [ABC] \ne 0$, và $A'B'C'$ là một tam giác.

Ta có $L - B' = \tfrac12 (D - C)$ và $C' - L = \tfrac12 (B - D)$. Điểm $L$ nằm trên đường thẳng $B'C'$, vì $L - B'$ và $C' - B'$ là các bội của $B - C$. Nếu $D - C = t(B - D)$ thì $L - B' = t(C' - L)$, nên
$$ \frac{\overline{B'L}}{\overline{LC'}} = \frac{\overline{CD}}{\overline{DB}} = \frac{\overline{DC}}{\overline{BD}} . $$
Theo cùng cách đó, với $B$ rồi $C$ thay cho $A$, điểm $M$ nằm trên $C'A'$ với $\overline{C'M}/\overline{MA'} = \overline{EA}/\overline{CE}$, và $N$ nằm trên $A'B'$ với $\overline{A'N}/\overline{NB'} = \overline{FB}/\overline{AF}$. Điểm $L$ khác $B'$ và $C'$, vì $D \ne C$ và $D \ne B$. Với $M$ và $N$ cũng vậy. Tích của ba tỉ số mới là $1/(-1) = -1$. Theo @thm:cev-menelaus trong tam giác $A'B'C'$, các điểm $L$, $M$, $N$ cùng nằm trên một đường thẳng.
:::

## Định lý Desargues

::: definition def:cev-perspective (Hai tam giác phối cảnh) {lean="none: G24 không viết Lean; định nghĩa này đặt tên cho một cấu hình gồm các điểm và các đường thẳng"}
Hai tam giác $ABC$ và $A'B'C'$ được gọi là *phối cảnh từ một điểm* $O$ khi $OA$, $OB$, $OC$ là ba đường thẳng khác nhau và điều kiện sau được thỏa mãn: các điểm $O$, $A$, $A'$ là ba điểm khác nhau của một đường thẳng, và với $B$ và với $C$ cũng vậy. Hai tam giác được gọi là *phối cảnh từ một đường thẳng* khi các cặp $BC$ và $B'C'$, $CA$ và $C'A'$, $AB$ và $A'B'$ cắt nhau tại ba điểm của một đường thẳng. *Định lý Desargues* nói rằng hai tam giác phối cảnh từ một điểm thì phối cảnh từ một đường thẳng, khi cả ba cặp đều cắt nhau.
:::

Ta chứng minh định lý này bằng định lý Menelaus, và xét riêng các cặp đường thẳng song song.

::: theorem thm:cev-desargues (Định lý Desargues) {lean="none: G24 không viết Lean; chứng minh áp dụng định lý Menelaus ba lần"}
Cho hai tam giác $ABC$ và $A'B'C'$ phối cảnh từ một điểm $O$. Khi đó $BC \ne B'C'$, $CA \ne C'A'$ và $AB \ne A'B'$.

(a) Nếu $BC$ cắt $B'C'$ tại $X$, $CA$ cắt $C'A'$ tại $Y$ và $AB$ cắt $A'B'$ tại $Z$ thì $X$, $Y$, $Z$ cùng nằm trên một đường thẳng.

(b) Nếu $BC \parallel B'C'$ và hai cặp còn lại cắt nhau tại $Y$ và $Z$ thì $YZ \parallel BC$.

(c) Nếu $BC \parallel B'C'$ và $CA \parallel C'A'$ thì $AB \parallel A'B'$.
:::

@fig:cev-desargues minh họa phần (a).

::: figure fig:cev-desargues {fig=g24-cev-desargues width=0.62}
Hai tam giác $ABC$ và $A'B'C'$ phối cảnh từ $O$. Các cặp đường thẳng chứa cạnh tương ứng cắt nhau tại $X$, $Y$, $Z$, và ba điểm này cùng nằm trên một đường thẳng.
:::

::: proof
Hai đường thẳng $OB$ và $OC$ khác nhau, nên $O$, $B$, $C$ không thẳng hàng, và $OBC$ là một tam giác. $OCA$ và $OAB$ cũng là tam giác. Đường thẳng $OB$ không trùng với $BC$, vì $C$ không nằm trên $OB$, nên nó chỉ cắt $BC$ tại $B$. Nếu $B'C' = BC$ thì $B'$ nằm trên cả $OB$ và $BC$, nên $B' = B$. Điều này trái giả thiết, nên $BC \ne B'C'$, và với các cặp còn lại cũng vậy.

Các điểm $B'$ và $C'$ nằm trên các đường thẳng chứa cạnh $OB$ và $OC$ của tam giác $OBC$, và chúng không phải là đỉnh (@fig:cev-desargues). Trong (a), điểm $X$ nằm trên đường thẳng chứa cạnh thứ ba $BC$ của tam giác này. Nếu $X = B$ thì $B$ và $B'$ nằm trên $B'C'$, nên $B'C' = OB$, và $C'$ nằm trên cả $OB$ và $OC$, nên $C' = O$. Điều này sai, và theo cùng cách đó $X \ne C$. Cũng lập luận ấy cho thấy $Y$ và $Z$ không phải là đỉnh, trong (a) và trong (b). Vậy ta áp dụng được @thm:cev-menelaus trong các tam giác $OBC$, $OCA$, $OAB$:
$$ \frac{\overline{OB'}}{\overline{B'B}} \cdot \frac{\overline{BX}}{\overline{XC}} \cdot \frac{\overline{CC'}}{\overline{C'O}} = -1 , \quad \frac{\overline{OC'}}{\overline{C'C}} \cdot \frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AA'}}{\overline{A'O}} = -1 , \quad \frac{\overline{OA'}}{\overline{A'A}} \cdot \frac{\overline{AZ}}{\overline{ZB}} \cdot \frac{\overline{BB'}}{\overline{B'O}} = -1 . $$
Nhân ba đẳng thức với nhau. Các thừa số chứa $B'$ cho $\frac{\overline{OB'}}{\overline{B'O}} \cdot \frac{\overline{BB'}}{\overline{B'B}} = (-1)(-1) = 1$, và với $A'$ và $C'$ cũng vậy. Vậy $\frac{\overline{BX}}{\overline{XC}} \cdot \frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AZ}}{\overline{ZB}} = -1$. Các điểm $X$, $Y$, $Z$ không phải là đỉnh của $ABC$, nên chúng cùng nằm trên một đường thẳng theo @thm:cev-menelaus.

(b) Áp dụng (b) của @thm:cev-menelaus cho tam giác $CBO$, trong đó $B'C' \parallel BC$: ta được $\frac{\overline{BB'}}{\overline{B'O}} \cdot \frac{\overline{OC'}}{\overline{C'C}} = 1$. Nhân đẳng thức thứ hai với đẳng thức thứ ba của (a). Các thừa số chứa $A'$ cho $1$, và các thừa số chứa $B'$ và $C'$ cho $1$ theo đẳng thức vừa có. Vậy $\frac{\overline{CY}}{\overline{YA}} \cdot \frac{\overline{AZ}}{\overline{ZB}} = 1$, và (b) của @thm:cev-menelaus trong $ABC$, sau khi hoán vị vòng quanh các chữ cái, cho $YZ \parallel BC$.

(c) Làm như trong (b) với các tam giác $CBO$ và $ACO$, từ các cặp đường thẳng song song ta được $\frac{\overline{BB'}}{\overline{B'O}} \cdot \frac{\overline{OC'}}{\overline{C'C}} = 1$ và $\frac{\overline{CC'}}{\overline{C'O}} \cdot \frac{\overline{OA'}}{\overline{A'A}} = 1$. Trong tích của hai đẳng thức này, các thừa số chứa $C'$ cho $1$, nên $\frac{\overline{OA'}}{\overline{A'A}} \cdot \frac{\overline{BB'}}{\overline{B'O}} = 1$. Lấy nghịch đảo của cả hai phân số, rồi đổi chiều cả hai độ dài đại số trong mỗi phân số: $\frac{\overline{AA'}}{\overline{A'O}} \cdot \frac{\overline{OB'}}{\overline{B'B}} = 1$. Theo (b) của @thm:cev-menelaus trong tam giác $BAO$, $A'B' \parallel AB$.
:::

::: check chk:cev-lines
1. Trong chứng minh của @thm:cev-newton-line, vì sao $D$ không phải là đỉnh của $ABC$?
2. Cho hai tam giác phối cảnh từ $O$ với $AB \parallel A'B'$ và $BC \parallel B'C'$. Bạn biết gì về $CA$ và $C'A'$?
3. Cho $O$, $A$, $B$ cùng nằm trên một đường thẳng, và cho $A'$, $B'$ là hai điểm khác của đường thẳng đó. Phần nào của chứng minh của @thm:cev-desargues không còn đúng?
:::
