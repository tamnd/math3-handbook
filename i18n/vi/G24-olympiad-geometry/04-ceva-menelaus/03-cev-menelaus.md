---
title: "Định lý Menelaus"
source: content/G24-olympiad-geometry/04-ceva-menelaus/03-cev-menelaus.md
source_hash: "3bc47e3c"
translator: agent
reviewed_by: ""
---

Bây giờ ta lấy ba điểm $D$, $E$, $F$ trên các đường thẳng chứa cạnh, và hỏi chúng có cùng nằm trên một đường thẳng không. Vẫn ba tỉ số đó cho câu trả lời, với tích bằng $-1$ thay cho $1$. Theo @lem:cev-area-ratio (a), chỉ cần hai điểm của một đường thẳng là tính được cả ba tỉ số.

## Định lý

::: theorem thm:cev-menelaus (Định lý Menelaus) {lean="none: G24 không viết Lean; chứng minh là một phép tính với diện tích đại số"}
(a) Cho $D$, $E$, $F$ là ba điểm lần lượt nằm trên các đường thẳng $BC$, $CA$, $AB$, không điểm nào là đỉnh của $ABC$. Khi đó $D$, $E$, $F$ cùng nằm trên một đường thẳng khi và chỉ khi
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$ {#eq:cev-menelaus}

(b) Cho $D$ là một điểm của đường thẳng $BC$ và $E$ là một điểm của đường thẳng $CA$, không điểm nào là đỉnh. Khi đó $DE$ song song với $AB$ khi và chỉ khi
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} = 1 . $$
:::

Đây là **định lý Menelaus**. Phần (b) là trường hợp không có điểm thứ ba: đường thẳng $DE$ không cắt $AB$ tại điểm nào.

::: proof
(b) Hai điểm $D$ và $E$ khác nhau, vì hai đường thẳng $BC$ và $CA$ chỉ cắt nhau tại $C$. Do biểu thức ngoặc có tính tuyến tính, $2[ABE] - 2[ABD] = [B - A, E - D]$. Số này bằng $0$ khi và chỉ khi $E - D$ là một bội của $B - A$, tức là khi đường thẳng $DE$ có cùng góc nghiêng với $AB$ (@lem:dan-direction (a)). Đường thẳng $DE$ không trùng với $AB$, vì $D \ne B$. Vậy theo (iii) của @prop:dan-laws, $DE \parallel AB$ khi và chỉ khi $[ABD] = [ABE]$.

Bây giờ ta dùng (a) của @lem:cev-area-ratio với $\ell = AB$. Đường thẳng này chỉ cắt $BC$ tại $B$ và chỉ cắt $CA$ tại $A$, nên
$$ \frac{\overline{BD}}{\overline{BC}} = \frac{[ABD]}{[ABC]} , \qquad \frac{\overline{AE}}{\overline{AC}} = \frac{[ABE]}{[ABC]} . $$
Đặt $x = \overline{BD}/\overline{DC}$ và $y = \overline{CE}/\overline{EA}$. Vì $\overline{BC} = \overline{BD} + \overline{DC}$ và $\overline{AC} = \overline{AE} + \overline{EC}$, hai thương trên lần lượt bằng $x/(x + 1)$ và $1/(1 + y)$. Hai tỉ số $x$ và $y$ đều khác $-1$. Vậy $[ABD] = [ABE]$ khi và chỉ khi $x(1 + y) = x + 1$, tức là khi $xy = 1$.

(a) Giả sử $D$, $E$, $F$ cùng nằm trên một đường thẳng $\ell$. Nếu $\ell$ là đường thẳng $BC$ thì $E$ nằm trên cả $BC$ và $CA$, nên $E = C$. Theo cùng cách đó, $\ell$ không trùng với đường thẳng chứa cạnh nào, và nó cắt mỗi đường thẳng chứa cạnh tại đúng một điểm. Do đó $\ell$ không chứa đỉnh nào: nếu $A$ nằm trên $\ell$ thì $A$ và $F$ là hai điểm chung của $\ell$ và $AB$. Hai điểm $D$ và $E$ khác nhau, như trong (b). Áp dụng (a) của @lem:cev-area-ratio ba lần với $X = D$ và $Y = E$:
$$ \frac{\overline{DB}}{\overline{DC}} = \frac{[DEB]}{[DEC]} , \qquad \frac{\overline{EC}}{\overline{EA}} = \frac{[DEC]}{[DEA]} , \qquad \frac{\overline{FA}}{\overline{FB}} = \frac{[DEA]}{[DEB]} . $$
Ba diện tích đều khác $0$, và tích bằng $1$. Mỗi tỉ số đổi dấu khi ta đổi chiều độ dài ở tử: $\overline{BD} = -\overline{DB}$. Vậy tích trong @eq:cev-menelaus bằng $(-1)^3 = -1$.

Ngược lại, giả sử tích bằng $-1$. Nếu đường thẳng $DE$ song song với $AB$ thì theo (b), hai tỉ số đầu có tích bằng $1$, và $\overline{AF}/\overline{FB} = -1$, nhưng không điểm nào có tỉ số này. Vậy $DE$ cắt $AB$ tại một điểm $F'$. Nếu $F' = A$ thì đường thẳng $DE$ là đường thẳng $EA = CA$, và $D$ nằm trên $CA$, nên $D = C$. Theo cùng cách đó, $F' \ne B$. Theo phần đầu, $D$, $E$, $F'$ cho tích bằng $-1$. Vậy $\overline{AF'}/\overline{F'B} = \overline{AF}/\overline{FB}$, và $F' = F$ theo @prop:rax-signed-ratio.
:::

Tích $-1$ là số âm, nên có một hoặc ba tỉ số âm. Một đường thẳng không đi qua đỉnh nào thì hoặc cắt hai cạnh tại các điểm bên trong, hoặc không cắt cạnh nào (@fig:cev-menelaus).

::: figure fig:cev-menelaus {fig=g24-cev-menelaus width=0.9}
(a) Đường thẳng cắt hai cạnh $CA$, $AB$ và cắt đường thẳng $BC$ tại điểm $D$ nằm ngoài cạnh. (b) Đường thẳng không cắt tam giác, và cắt ba đường thẳng chứa cạnh tại các điểm nằm ngoài các cạnh.
:::

::: pitfall pit:cev-sign (Độ dài không có dấu)
Với độ dài không có dấu, hai định lý nói cùng một điều: tích $\frac{BD}{DC} \cdot \frac{CE}{EA} \cdot \frac{AF}{FB}$ bằng $1$. Vậy tích này không phân biệt được ba đường thẳng đồng quy với ba điểm thẳng hàng. Cho $D$ là trung điểm của $BC$ và $\lvert CE \rvert = 2\lvert EA \rvert$ với $E$ nằm bên trong cạnh $CA$. Có hai điểm $F$ của đường thẳng $AB$ thỏa mãn $\lvert AF \rvert / \lvert FB \rvert = \tfrac12$. Điểm nằm bên trong cạnh cho ba đường cevian đồng quy, còn điểm nằm bên ngoài cho một đường thẳng đi qua $D$ và $E$. Hãy giữ các dấu, hoặc chứng minh vị trí của các điểm bằng cách khác.
:::

## Một đường trung tuyến và một đường cevian

::: example ex:cev-median (Một đường cevian cắt một đường trung tuyến)
Cho $D$ là trung điểm của $BC$, cho $E$ là một điểm của đường thẳng $CA$ và không phải là đỉnh, và đặt $q = \overline{CE}/\overline{EA}$. Giả sử đường thẳng $BE$ cắt đường thẳng $AD$ tại $P$. Chứng minh rằng $\overline{AP}/\overline{PD} = 2/q$.
:::

Ba điểm $P$, $E$, $B$ của đường thẳng $BE$ lần lượt nằm trên ba đường thẳng chứa cạnh $AD$, $CA$, $DC$ của tam giác $ADC$. Vậy định lý Menelaus trong tam giác $ADC$ cho một phương trình chứa tỉ số cần tìm.

::: proof
Điểm $P$ khác $A$, vì nếu $P = A$ thì $BE$ là đường thẳng $AB$ và $E = A$. Điểm $P$ khác $D$, vì nếu $P = D$ thì $BE = BC$ và $E = C$. Điểm $B$ nằm trên đường thẳng $DC$ và khác $D$, $C$. Vậy ta áp dụng được (a) của @thm:cev-menelaus cho tam giác $ADC$ và các điểm $P$, $B$, $E$ nằm trên các đường thẳng chứa cạnh $AD$, $DC$, $CA$ của nó:
$$ \frac{\overline{AP}}{\overline{PD}} \cdot \frac{\overline{DB}}{\overline{BC}} \cdot \frac{\overline{CE}}{\overline{EA}} = -1 . $$
Vì $D$ là trung điểm, $\overline{DB} = -\overline{DC}$ và $\overline{BC} = 2\,\overline{DC}$, nên tỉ số ở giữa bằng $-\tfrac12$. Vậy $\overline{AP}/\overline{PD} = 2/q$.
:::

Với $q = 2$, đây là kết quả $\overline{AP}/\overline{PD} = 1$ của @ex:cev-two-cevians. Với $q = -2$, công thức sẽ cho $-1$, là tỉ số mà không điểm nào có. Khi đó $BE$ song song với $AD$, và không có điểm $P$.

::: check chk:cev-menelaus
1. Cho $D$ và $E$ lần lượt là trung điểm của $BC$ và $CA$. Điểm $F$ nào của đường thẳng $AB$ nằm trên đường thẳng $DE$?
2. Cho $\overline{BD}/\overline{DC} = 2$ và $\overline{CE}/\overline{EA} = 3$. Tìm $\overline{AF}/\overline{FB}$ với $F$ là điểm của đường thẳng $AB$ nằm trên đường thẳng $DE$, và nói $F$ nằm ở đâu.
3. Một đường thẳng có thể cắt ba đường thẳng chứa cạnh tại ba điểm đều nằm bên trong ba cạnh không?
:::
