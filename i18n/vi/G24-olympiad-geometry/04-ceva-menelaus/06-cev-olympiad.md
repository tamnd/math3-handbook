---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/04-ceva-menelaus/06-cev-olympiad.md
source_hash: "f4f15699"
translator: agent
reviewed_by: ""
---

Trong một bài toán Olympic, tam giác để áp dụng định lý Ceva hoặc Menelaus thường không có trong đề bài. Bước đầu tiên là tìm một tam giác mà các đường thẳng chứa cạnh của nó đi qua các điểm của bài toán.

## Một lục giác đều

::: example ex:cev-imo1982 (IMO 1982, Bài 5)
Cho lục giác đều $ABCDEF$, điểm $M$ nằm bên trong đường chéo $AC$ và điểm $N$ nằm bên trong đường chéo $CE$, với $\lvert AM \rvert / \lvert AC \rvert = \lvert CN \rvert / \lvert CE \rvert = r$. Với $r$ nào thì $B$, $M$, $N$ thẳng hàng?
:::

@fig:cev-olympiad (a) cho thấy lục giác cùng với hai điểm $M$ và $N$.

::: figure fig:cev-olympiad {fig=g24-cev-olympiad width=1.0}
(a) Lục giác của @ex:cev-imo1982 với $r = 1/\sqrt3$; đường thẳng $BMN$ cắt tam giác $GCE$. (b) Hình của @ex:cev-cmo1994: đường thẳng đi qua $A$ và song song với $BC$ cắt $DF$ tại $P$ và cắt $DE$ tại $Q$.
:::

Đây là bài toán thứ năm của kỳ thi Olympic tại Budapest [@imo1982, Problem 5]. Ta muốn có ba điểm thẳng hàng, nên ta tìm cách dùng định lý Menelaus. Các điểm $M$ và $N$ nằm trên các đường thẳng $CA$ và $CE$, nên tam giác cần tìm có đỉnh $C$ và có hai cạnh nằm trên hai đường thẳng này. Đường thẳng chứa cạnh thứ ba của nó phải đi qua $B$. Đường thẳng $BE$ cắt $CA$ tại một điểm $G$, và tam giác đó là $GCE$ (@fig:cev-olympiad (a)).

::: proof
Lấy tâm của lục giác làm gốc tọa độ và bán kính đường tròn ngoại tiếp của nó bằng $1$, sao cho $A = (-\tfrac{\sqrt3}2, \tfrac12)$, $B = (0, 1)$, $C = (\tfrac{\sqrt3}2, \tfrac12)$ và $E = (0, -1)$. Đường thẳng $AC$ có phương trình $y = \tfrac12$ và đường thẳng $BE$ có phương trình $x = 0$, nên chúng cắt nhau tại $G = (0, \tfrac12)$, trung điểm của $AC$. Các điểm $G$, $C$, $E$ không thẳng hàng. Điểm $B$ nằm trên đường thẳng chứa cạnh $EG$, và $\overline{EB}/\overline{BG} = 2/(-\tfrac12) = -4$.

Trên đường thẳng $AC$, đặt $\overline{AM} = r\,\overline{AC}$ với $0 < r < 1$. Khi đó $\overline{GM} = (r - \tfrac12)\overline{AC}$ và $\overline{MC} = (1 - r)\overline{AC}$. Trên đường thẳng $CE$, $\overline{CN}/\overline{NE} = r/(1 - r)$.

Nếu $r = \tfrac12$ thì $M = G$, và đường thẳng $BM$ là $BE$. Nó chỉ cắt $CE$ tại $E$, và $N \ne E$. Vậy với $r = \tfrac12$, ba điểm không thẳng hàng. Xét $r \ne \tfrac12$. Khi đó $M$, $N$, $B$ là các điểm của các đường thẳng chứa cạnh $GC$, $CE$, $EG$ và không phải là đỉnh. Theo @thm:cev-menelaus, chúng thẳng hàng khi và chỉ khi
$$ \frac{r - \frac12}{1 - r} \cdot \frac{r}{1 - r} \cdot (-4) = -1 , $$
tức là khi $4r^2 - 2r = (1 - r)^2$, hay $3r^2 = 1$. Đáp số là $r = 1/\sqrt3$.
:::

## Hai góc bằng nhau tại chân một đường cao

::: example ex:cev-cmo1994 (CMO 1994, Bài 5)
Cho $ABC$ là một tam giác nhọn, cho $D$ là chân đường cao kẻ từ $A$, và cho $H$ là một điểm nằm giữa $A$ và $D$. Đường thẳng $BH$ cắt $CA$ tại $E$, và đường thẳng $CH$ cắt $AB$ tại $F$. Chứng minh rằng $\angle EDH = \angle FDH$.
:::

Đây là bài toán thứ năm của kỳ thi Olympic Canada năm 1994 [@cmo1994, Problem 5]. Hai góc này có đỉnh $D$ và nằm ở hai phía của đường thẳng $DA$. Hãy vẽ đường thẳng đi qua $A$ và song song với $BC$ (@fig:cev-olympiad (b)). Đường thẳng vừa vẽ vuông góc với $DA$, nên điều cần chứng minh đúng nếu $DE$ và $DF$ cắt nó tại hai điểm cách đều $A$. Hai khoảng cách này tính được từ các tam giác đồng dạng, và định lý Ceva liên hệ chúng với nhau.

::: proof
*Vị trí.* Tam giác nhọn, nên $D$ nằm giữa $B$ và $C$ (@lem:dan-foot (a)). Khi đó $H$ nằm bên trong tam giác, nên các đường cevian $AD$, $BE$, $CF$ cắt nhau tại một điểm nằm bên trong tam giác, và $E$, $F$ nằm bên trong các cạnh (@ex:cev-positions). Gọi $m$ là đường thẳng đi qua $A$ và song song với $BC$. Đường thẳng $DF$ chỉ cắt $BC$ tại $D$, nên nó không song song với $m$, và nó cắt $m$ tại một điểm $P$. Theo cùng cách đó, $DE$ cắt $m$ tại $Q$. Điểm $F$ nằm giữa hai đường thẳng song song $BC$ và $m$ và không thuộc đường nào trong hai đường đó, nên $F$ nằm giữa $D$ và $P$, và theo cùng cách đó $E$ nằm giữa $D$ và $Q$.

*Độ dài.* Hai tam giác $AFP$ và $BFD$ có hai góc đối đỉnh tại $F$ bằng nhau và hai góc so le trong tại $A$ và $B$ bằng nhau, vì $AP \parallel BD$. Theo @thm:smr-aa, chúng đồng dạng, nên $\lvert AP \rvert = \lvert BD \rvert \cdot \lvert AF \rvert / \lvert FB \rvert$. Theo cùng cách đó, $\lvert AQ \rvert = \lvert DC \rvert \cdot \lvert AE \rvert / \lvert EC \rvert$. Mọi tỉ số của @thm:cev-ceva ở đây đều dương, nên
$$ \frac{\lvert AF \rvert}{\lvert FB \rvert} = \frac{\lvert DC \rvert}{\lvert BD \rvert} \cdot \frac{\lvert EA \rvert}{\lvert CE \rvert} , \qquad \text{do đó} \qquad \lvert AP \rvert = \frac{\lvert DC \rvert \, \lvert EA \rvert}{\lvert CE \rvert} = \lvert AQ \rvert . $$

*Góc.* Đường thẳng $DA$ vuông góc với $BC$, nên nó vuông góc với $m$. Hai tam giác vuông $DAP$ và $DAQ$ có cạnh chung $DA$ và $\lvert AP \rvert = \lvert AQ \rvert$, nên chúng bằng nhau (@thm:cng-sas), và $\angle ADP = \angle ADQ$. Tia $DH$ là tia $DA$, tia $DF$ là tia $DP$, và tia $DE$ là tia $DQ$. Vậy $\angle FDH = \angle EDH$.
:::

::: check chk:cev-olympiad
1. Trong @ex:cev-imo1982, vì sao ta không áp dụng được định lý Menelaus khi $r = \tfrac12$?
2. Trong @ex:cev-cmo1994, bước nào dùng giả thiết rằng tam giác nhọn?
:::
