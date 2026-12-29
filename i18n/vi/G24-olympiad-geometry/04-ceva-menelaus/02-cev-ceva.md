---
title: "Định lý Ceva"
source: content/G24-olympiad-geometry/04-ceva-menelaus/02-cev-ceva.md
source_hash: "e33df47d"
translator: agent
reviewed_by: ""
---

Ba đường cevian $AD$, $BE$, $CF$ cho ba tỉ số. Khi chúng cắt nhau tại một điểm $P$, @lem:cev-area-ratio viết mỗi tỉ số thành thương của hai trong ba diện tích $[PAB]$, $[PBC]$, $[PCA]$. Mỗi diện tích có mặt một lần ở tử và một lần ở mẫu, nên tích của ba tỉ số bằng $1$.

Hai đường cevian đi qua hai đỉnh khác nhau là hai đường thẳng khác nhau: nếu $AD = BE$ thì đường thẳng này chứa $A$ và $B$, nên nó là đường thẳng chứa cạnh $AB$.

## Định lý

::: theorem thm:cev-ceva (Định lý Ceva) {lean="none: G24 không viết Lean; chứng minh là một phép tính với diện tích đại số"}
Cho $D$, $E$, $F$ là ba điểm lần lượt nằm trên các đường thẳng $BC$, $CA$, $AB$, không điểm nào là đỉnh của $ABC$. Các đường cevian $AD$, $BE$, $CF$ cùng đi qua một điểm hoặc song song với nhau khi và chỉ khi
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = 1 . $$ {#eq:cev-ceva}
:::

Đây là **định lý Ceva**. Các chữ cái chạy một vòng quanh tam giác: từ $B$ qua $D$ đến $C$, từ $C$ qua $E$ đến $A$, và từ $A$ qua $F$ đến $B$. @fig:cev-ceva cho thấy ba loại hình có thể gặp.

::: figure fig:cev-ceva {fig=g24-cev-ceva width=1.0}
(a) Các đường cevian cắt nhau tại một điểm nằm bên trong tam giác, và $D$, $E$, $F$ nằm bên trong các cạnh. (b) Chúng cắt nhau tại một điểm nằm bên ngoài, và hai trong ba chân nằm ngoài các cạnh. (c) Ba đường cevian song song.
:::

::: proof
Trước hết, điểm chung $P$ của hai trong ba đường cevian luôn nằm ngoài ba đường thẳng chứa cạnh. Hãy xét $BE$ và $CF$. Đường thẳng $BE$ chỉ cắt $BC$ tại $B$ và chỉ cắt $CA$ tại $E$, còn đường thẳng $CF$ chỉ cắt $BC$ tại $C$ và chỉ cắt $CA$ tại $C$. Nếu $P$ nằm trên $BC$ thì $P = B$ và $P = C$. Nếu $P$ nằm trên $CA$ thì $P = E = C$. Nếu $P$ nằm trên $AB$ thì $P$ là điểm chung $B$ của $BE$ và $AB$, và cũng là điểm chung $F$ của $CF$ và $AB$, nên $F = B$. Cả ba trường hợp đều không thể xảy ra. Với hai cặp còn lại cũng vậy, sau khi hoán vị vòng quanh các chữ cái.

*Tích bằng 1 khi các đường cevian cắt nhau tại $P$.* Khi đó $P$ nằm ngoài các đường thẳng chứa cạnh, và các đường cevian là các đường thẳng $AP$, $BP$, $CP$. Áp dụng @eq:cev-area-ratio cho từng đường và hoán vị vòng quanh các chữ cái, ta được
$$ \frac{\overline{BD}}{\overline{DC}} = \frac{[PAB]}{[PCA]} , \qquad \frac{\overline{CE}}{\overline{EA}} = \frac{[PBC]}{[PAB]} , \qquad \frac{\overline{AF}}{\overline{FB}} = \frac{[PCA]}{[PBC]} . $$
Ba diện tích đều khác $0$, và tích của ba thương bằng $1$.

*Tích bằng 1 khi các đường cevian song song.* Hai đường thẳng $BE$ và $CF$ song song với $AD$ (@fig:cev-ceva (c)). Theo (c) của @lem:cev-signed-rules, $[ADE] = [ADB]$ và $[ADF] = [ADC]$. Bây giờ ta dùng (a) của @lem:cev-area-ratio ba lần với $\ell = AD$. Đường thẳng $AD$ chỉ cắt $BC$ tại $D$, và nó chỉ cắt $CA$ và $AB$ tại $A$. Đặt $k = \overline{DB}/\overline{DC}$. Khi đó
$$ k = \frac{[ADB]}{[ADC]} , \qquad \frac{\overline{AE}}{\overline{AC}} = \frac{[ADE]}{[ADC]} = k , \qquad \frac{\overline{AB}}{\overline{AF}} = \frac{[ADB]}{[ADF]} = k . $$
Ở đây $k \ne 0$ vì $D \ne B$, và $k \ne 1$ vì $B \ne C$. Theo các quy tắc của độ dài đại số (@lem:rax-directed-rules), $\overline{CE} = \overline{CA} + \overline{AE} = (k - 1)\overline{AC}$ và $\overline{EA} = -k\,\overline{AC}$. Theo cùng cách đó, $\overline{AF} = \overline{AB}/k$ và $\overline{FB} = \overline{FA} + \overline{AB} = (k - 1)\overline{AB}/k$. Vậy
$$ \frac{\overline{BD}}{\overline{DC}} = -k , \qquad \frac{\overline{CE}}{\overline{EA}} = \frac{1 - k}{k} , \qquad \frac{\overline{AF}}{\overline{FB}} = \frac{1}{k - 1} , $$ {#eq:cev-parallel}
và tích bằng $(-k)(1 - k)/(k(k - 1)) = 1$.

*Chiều đảo.* Giả sử tích bằng $1$. Hai đường thẳng $BE$ và $CF$ khác nhau, nên chúng cắt nhau tại một điểm hoặc song song.

Giả sử chúng cắt nhau tại $P$. Khi đó $P$ nằm ngoài các đường thẳng chứa cạnh, và @eq:cev-area-ratio cho thương thứ hai và thương thứ ba ở trên. Tích bằng $1$, nên $\overline{BD}/\overline{DC} = [PAB]/[PCA]$. Nếu đường thẳng $AP$ song song với $BC$ thì thương này bằng $-1$, theo nhận xét sau @lem:cev-area-ratio. Không điểm nào của $BC$ có tỉ số $-1$ (@prop:rax-signed-ratio), nên $AP$ cắt $BC$ tại một điểm $D'$. Theo @eq:cev-area-ratio, $\overline{BD'}/\overline{D'C} = [PAB]/[PCA] = \overline{BD}/\overline{DC}$. Tỉ số xác định điểm, nên $D' = D$, và $AD$ đi qua $P$.

Giả sử $BE$ và $CF$ song song. Gọi $m$ là đường thẳng đi qua $A$ và song song với $BE$. Đường thẳng $m$ không song song với $BC$, vì nếu song song thì $BE$ và $BC$ là hai đường thẳng cùng đi qua $B$ và cùng song song với $m$. Vậy $m$ cắt $BC$ tại một điểm $D'$. Nếu $D' = B$ thì $m = AB$, và $AB$ song song với $BE$; điều này không thể xảy ra, vì cả hai đều đi qua $B$. Theo cùng cách đó, $D' \ne C$, vì $m$ song song với $CF$. Vậy $AD'$ là một đường cevian, và $AD'$, $BE$, $CF$ song song với nhau. Theo phần trên, tích với $D'$ thay cho $D$ bằng $1$. Tỉ số thứ hai và tỉ số thứ ba không đổi và khác $0$, nên $\overline{BD'}/\overline{D'C} = \overline{BD}/\overline{DC}$. Do đó $D' = D$, và $AD$ song song với $BE$ và $CF$.
:::

## Bên trong hay bên ngoài

Dấu của mỗi tỉ số cho biết chân của đường cevian nằm ở đâu (@prop:rax-signed-ratio), nên định lý cũng cho thông tin về vị trí.

::: example ex:cev-positions (Có bao nhiêu chân nằm bên trong)
Cho $AD$, $BE$, $CF$ là ba đường cevian cùng đi qua một điểm $P$ hoặc song song với nhau. Chứng minh rằng có đúng một chân hoặc cả ba chân nằm bên trong các cạnh. Chứng minh rằng ba đường cevian song song có đúng một chân nằm bên trong cạnh của nó. Chứng minh rằng cả ba chân đều nằm bên trong các cạnh khi và chỉ khi $P$ nằm bên trong tam giác.
:::

Tích của ba tỉ số bằng $1$, là một số dương, nên số các tỉ số âm là số chẵn. Với trường hợp song song, hãy đọc các dấu trong @eq:cev-parallel. Với khẳng định cuối, dấu của $[PAB]$ cho biết điểm $P$ nằm về phía nào của $AB$.

::: proof
Theo @thm:cev-ceva, tích bằng $1$. Vậy có $0$ hoặc $2$ tỉ số âm, và có $3$ hoặc $1$ chân nằm bên trong các cạnh.

Với các đường cevian song song, hãy xem @eq:cev-parallel. Nếu $k > 1$ thì dấu của ba tỉ số lần lượt là $-$, $-$, $+$. Nếu $0 < k < 1$ thì chúng là $-$, $+$, $-$. Nếu $k < 0$ thì chúng là $+$, $-$, $-$. Trong mỗi trường hợp có đúng một tỉ số dương.

Giả sử các đường cevian cắt nhau tại $P$. Khi đó $P$ nằm ngoài các đường thẳng chứa cạnh. Theo (b) của @lem:dan-orientation, $P$ nằm cùng phía với $C$ đối với $AB$ khi và chỉ khi $[ABP]$ và $[ABC]$ cùng dấu, và $[ABP] = [PAB]$. Vậy $P$ nằm bên trong tam giác khi và chỉ khi ba diện tích $[PAB]$, $[PBC]$, $[PCA]$ đều cùng dấu với $[ABC]$. Khi đó ba thương trong chứng minh của @thm:cev-ceva đều dương, và ba chân nằm bên trong các cạnh. Ngược lại, giả sử ba chân nằm bên trong các cạnh. Các tỉ số $\overline{CE}/\overline{EA} = [PBC]/[PAB]$ và $\overline{AF}/\overline{FB} = [PCA]/[PBC]$ đều dương, nên ba diện tích cùng dấu với nhau. Tổng của chúng là $[ABC]$ theo (d) của @lem:cev-signed-rules, nên dấu chung đó là dấu của $[ABC]$, và $P$ nằm bên trong tam giác.
:::

Vậy nếu ba chân nằm bên trong các cạnh và tích bằng $1$ thì các đường cevian không song song, và chúng cắt nhau tại một điểm nằm bên trong tam giác.

Trong @fig:cev-ceva (b), điểm $P$ nằm bên ngoài, và các tỉ số có dấu $+$, $-$, $-$.

::: check chk:cev-ceva
1. Cho $D$ và $E$ lần lượt là trung điểm của $BC$ và $CA$. Điểm $F$ nằm ở đâu nếu $AD$, $BE$, $CF$ cùng đi qua một điểm?
2. Cho $\overline{BD}/\overline{DC} = -2$ và $\overline{CE}/\overline{EA} = -2$. Tìm $\overline{AF}/\overline{FB}$ để các đường cevian cắt nhau tại một điểm hoặc song song với nhau. Điểm $F$ có nằm bên trong cạnh $AB$ không?
3. Vì sao ba đường cevian đồng quy không thể có cả ba chân nằm ngoài các cạnh?
:::
