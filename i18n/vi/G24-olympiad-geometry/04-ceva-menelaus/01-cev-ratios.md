---
title: "Tỉ số và diện tích đại số"
source: content/G24-olympiad-geometry/04-ceva-menelaus/01-cev-ratios.md
source_hash: "54ee2df3"
translator: agent
reviewed_by: ""
---

Một đường thẳng đi qua đỉnh $A$ cắt đường thẳng $BC$ tại một điểm $D$. Theo @prop:rax-signed-ratio, điểm $D$ được xác định bởi một số, đó là $\overline{BD}/\overline{DC}$. Làm thế nào để tính số này khi đường thẳng được cho bởi một điểm thứ hai $P$ của nó? Hai tam giác $PAB$ và $PCA$ có cạnh chung $PA$, và diện tích của chúng có tỉ số $\lvert BD \rvert : \lvert DC \rvert$. Nếu ta gắn dấu cho diện tích thì chính đẳng thức đó cho ta cả dấu của tỉ số.

Trong cả chương, $ABC$ là một tam giác, và $BC$, $CA$, $AB$ là các *đường thẳng chứa cạnh* của nó. Độ dài đại số trên một đường thẳng được hiểu như trong Chương 3. Tỉ số của hai độ dài đại số không phụ thuộc vào cái thước (@lem:rax-directed-rules (c)), nên ta không cần nêu cái thước.

## Đường cevian

::: definition def:cev-cevian (Đường cevian) {lean="none: G24 không viết Lean; đường cevian là đường thẳng đi qua một đỉnh và một điểm của đường thẳng chứa cạnh"}
Một **đường cevian** của tam giác $ABC$ là một đường thẳng đi qua một đỉnh và một điểm của đường thẳng chứa cạnh đối diện, điểm này khác hai đỉnh nằm trên đường thẳng chứa cạnh đó. Với đường cevian $AD$, điểm $D$ nằm trên đường thẳng $BC$, $D \ne B$ và $D \ne C$, và $D$ được gọi là *chân* của đường cevian.
:::

Đường cevian $AD$ không phải là một đường thẳng chứa cạnh: nếu $AD = AB$ thì $D$ nằm trên cả $AB$ và $BC$, nên $D = B$. Vậy nó chỉ cắt $BC$ tại $D$, còn tỉ số $\overline{BD}/\overline{DC}$ xác định và khác $0$. Theo @prop:rax-signed-ratio, tỉ số này xác định $D$, và nó dương khi và chỉ khi $D$ nằm giữa $B$ và $C$.

## Diện tích đại số

Diện tích của một tam giác là giá trị tuyệt đối của một số mà @prop:cop-triangle-area viết bằng tọa độ. Ở đây ta giữ lại dấu của số đó.

::: definition def:cev-signed-area (Diện tích đại số) {lean="none: G24 không viết Lean; diện tích đại số là một nửa của một định thức các tọa độ"}
Với ba điểm $A$, $B$, $C$, đặt $(p, q) = B - A$ và $(u, v) = C - A$. Khi đó **diện tích đại số của tam giác** $ABC$ là số
$$ [ABC] = \tfrac12 (pv - qu) . $$
:::

Như trong chứng minh của @lem:dan-orientation, với hai vectơ $U$ và $V$, ta viết $[U, V] = U_x V_y - U_y V_x$ và gọi số này là *biểu thức ngoặc* của $U$ và $V$. Khi đó $2[ABC] = [B - A, C - A]$. Biểu thức ngoặc tuyến tính theo từng vectơ; ngoài ra $[V, U] = -[U, V]$ và $[U, U] = 0$.

::: lemma lem:cev-signed-rules (Các quy tắc của diện tích đại số) {lean="none: G24 không viết Lean; các quy tắc là những phép tính với biểu thức ngoặc"}
Cho các điểm $A$, $B$, $C$, $P$, $Q$, $R$, $X$, $Y$ với $X \ne Y$.

(a) $[ABC] = 0$ khi và chỉ khi $A$, $B$, $C$ thẳng hàng. Nếu chúng không thẳng hàng thì $\lvert [ABC] \rvert$ là diện tích của tam giác $ABC$, và $[ABC] > 0$ khi và chỉ khi $A$, $B$, $C$ chạy ngược chiều kim đồng hồ.

(b) $[ABC] = [BCA] = [CAB] = -[BAC]$.

(c) Nếu $P \ne Q$ và đường thẳng $PQ$ song song với đường thẳng $XY$ thì $[XYP] = [XYQ]$.

(d) $[ABC] = [PBC] + [APC] + [ABP]$.

(e) Với mọi số $t$, $[XYR] = (1 - t)[XYP] + t[XYQ]$ khi $R = (1 - t)P + tQ$.
:::

::: proof
Đặt $U = B - A$ và $V = C - A$.

(a) Nếu ba điểm thẳng hàng và $A \ne B$ thì $C - A = sU$ với một số $s$ nào đó (@lem:dan-direction (a)), và $[U, sU] = 0$. Nếu $A = B$ thì $U = 0$. Nếu ba điểm không thẳng hàng thì theo @prop:cop-triangle-area, $\lvert [ABC] \rvert$ là diện tích của tam giác, và diện tích này khác $0$; còn dấu cho biết chiều của ba điểm theo @def:dan-orientation.

(b) $2[BCA] = [V - U, -U] = -[V, U] = [U, V]$, và $2[BAC] = [-U, V - U] = -[U, V]$. Với $[CAB]$, hãy áp dụng đẳng thức thứ nhất hai lần.

(c) Hai đường thẳng song song có cùng góc nghiêng (@prop:dan-laws (iii)), nên theo @lem:dan-direction (a), $Q - P = s(Y - X)$ với một số $s$ nào đó. Khi đó $[Y - X, Q - X] = [Y - X, P - X] + s[Y - X, Y - X] = [Y - X, P - X]$.

(d) Do tính tuyến tính, $2[ABC] = [B, C] + [C, A] + [A, B]$, trong đó các điểm được xem là các vectơ. Hãy viết ba số hạng ở vế phải theo cùng cách đó rồi cộng lại. Các số hạng chứa $P$ triệt tiêu từng cặp.

(e) $R - X = (1 - t)(P - X) + t(Q - X)$, và biểu thức ngoặc tuyến tính theo vectơ thứ hai của nó.
:::

## Tỉ số tính bằng diện tích

::: lemma lem:cev-area-ratio (Tỉ số tính bằng diện tích) {lean="none: G24 không viết Lean; đây là tỉ số của hai giá trị của một hàm afin"}
(a) Cho $B \ne C$, và cho đường thẳng $\ell$ cắt đường thẳng $BC$ tại đúng một điểm $D$, với $D \ne C$. Với hai điểm khác nhau bất kỳ $X$ và $Y$ của $\ell$, ta có
$$ \frac{\overline{DB}}{\overline{DC}} = \frac{[XYB]}{[XYC]} . $$

(b) Cho $P$ là một điểm nằm ngoài các đường thẳng chứa cạnh của $ABC$, và giả sử đường thẳng $AP$ cắt đường thẳng $BC$ tại $D$. Khi đó $D \ne B$, $D \ne C$ và
$$ \frac{\overline{BD}}{\overline{DC}} = \frac{[PAB]}{[PCA]} . $$ {#eq:cev-area-ratio}
:::

@fig:cev-areas minh họa phần (b) với $P$ nằm bên trong và với $P$ nằm bên ngoài tam giác.

::: figure fig:cev-areas {fig=g24-cev-areas width=0.9}
Đường cevian $AD$ đi qua $P$, và hai tam giác $PAB$, $PCA$. (a) $P$ nằm bên trong tam giác: hai tam giác chạy cùng chiều, và $D$ nằm giữa $B$ và $C$. (b) $P$ nằm bên ngoài: hai tam giác chạy ngược chiều nhau, và $D$ nằm ngoài đoạn thẳng $BC$.
:::

::: proof
(a) Gọi $w$ là vectơ đơn vị theo hướng từ $B$ đến $C$. Các điểm của đường thẳng $BC$ là các điểm $B + sw$ (@lem:dan-direction (a)), và khoảng cách từ $B + sw$ đến $B + s'w$ là $\lvert s - s' \rvert$, nên $s$ là một cái thước. Viết $C = B + cw$ và $D = B + dw$. Do tính tuyến tính,
$$ 2[XY(B + sw)] = [Y - X, B - X] + s[Y - X, w] = 2[XYB] + sk , \qquad k = [Y - X, w] . $$
Đặt $X' = X + w$. Khi đó $2[XX'Y] = [w, Y - X] = -k$. Nếu $k = 0$ thì theo (a) của @lem:cev-signed-rules, các điểm $X$, $X'$, $Y$ thẳng hàng, nên $\ell$ song song hoặc trùng với $BC$. Điều này trái giả thiết, nên $k \ne 0$. Điểm $D$ nằm trên $\ell$, nên $[XYD] = 0$ và $2[XYB] = -dk$. Vậy $2[XY(B + sw)] = k(s - d)$, và
$$ \frac{[XYB]}{[XYC]} = \frac{0 - d}{c - d} = \frac{\overline{DB}}{\overline{DC}} . $$

(b) Đường thẳng $AP$ khác $AB$ và $AC$, vì $P$ nằm ngoài hai đường thẳng này. Vậy nó chỉ cắt $BC$ tại $D$, và $D \ne B$, $D \ne C$. Áp dụng (a) với $X = A$ và $Y = P$, rồi dùng các quy tắc của độ dài đại số và của diện tích đại số, ta được
$$ \frac{\overline{BD}}{\overline{DC}} = -\frac{\overline{DB}}{\overline{DC}} = -\frac{[APB]}{[APC]} = \frac{[PAB]}{[PCA]} . $$
Cả hai diện tích đều khác $0$, vì $P$ nằm ngoài các đường thẳng $AB$ và $CA$.
:::

@eq:cev-area-ratio nói rằng tỉ số dương khi và chỉ khi $P, A, B$ và $P, C, A$ chạy cùng chiều. Trong @fig:cev-areas (a), cả hai bộ ba đều chạy ngược chiều kim đồng hồ. Nếu đường thẳng $AP$ song song với $BC$ thì không có điểm $D$, và (c) của @lem:cev-signed-rules cho $[APB] = [APC]$, nên thương $[PAB]/[PCA]$ bằng $-1$. Đây chính là giá trị mà tỉ số không nhận tại điểm nào của $BC$.

## Hai đường cevian

::: example ex:cev-two-cevians (Giao điểm của hai đường cevian)
Cho $D$ là trung điểm của $BC$, và cho $E$ là điểm của cạnh $CA$ với $\lvert CE \rvert = 2 \lvert EA \rvert$. Hai đường thẳng $AD$ và $BE$ cắt nhau tại $P$. Tìm $[PAB] : [PBC] : [PCA]$ và $\overline{AP}/\overline{PD}$.
:::

Bổ đề cho tỉ số của từng cặp trong ba diện tích, và hai tỉ số xác định cả ba diện tích, sai khác một thừa số chung.

::: proof
Hai điểm $D$ và $E$ nằm bên trong các cạnh, nên theo @lem:ctr-cevians-cross, hai đoạn thẳng $AD$ và $BE$ cắt nhau tại một điểm $P$ nằm bên trong tam giác, và $P$ nằm ngoài các đường thẳng chứa cạnh. Theo @eq:cev-area-ratio với đường cevian $AD$, $[PAB]/[PCA] = 1$. Bây giờ ta hoán vị vòng quanh các chữ cái ($A$ thành $B$, $B$ thành $C$, $C$ thành $A$, và $D$ thành $E$, $E$ thành $F$, $F$ thành $D$). Khi đó đẳng thức ấy, viết cho đường cevian $BE$, trở thành $\overline{CE}/\overline{EA} = [PBC]/[PAB]$, nên $[PBC] = 2[PAB]$. Vậy $[PAB] : [PBC] : [PCA] = 1 : 2 : 1$. Cả ba diện tích đều cùng dấu với $[ABC]$, và theo (d) của @lem:cev-signed-rules, $[PBC] = \tfrac12 [ABC]$.

Với câu hỏi thứ hai, hãy dùng (a) của @lem:cev-area-ratio, trong đó đường thẳng $AP$ thay cho $BC$, còn $\ell = BC$ là đường thẳng chỉ cắt $AP$ tại $D$: $\overline{DA}/\overline{DP} = [BCA]/[BCP] = [ABC]/[PBC] = 2$. Vậy $\overline{DA} = 2\,\overline{DP}$, $P$ là trung điểm của $AD$, và $\overline{AP}/\overline{PD} = 1$.
:::

::: check chk:cev-ratios
1. Tìm $[ABC]$ và $[ACB]$ với $A = (0, 0)$, $B = (1, 0)$, $C = (0, 1)$.
2. Đường cevian $AD$ có $\overline{BD}/\overline{DC} = -3$. Điểm $D$ nằm ở đâu?
3. Cho $P \ne A$ là một điểm của đường trung tuyến kẻ từ $A$, nằm ngoài đường thẳng $BC$. Chứng minh rằng $[PAB] = [PCA]$.
:::
