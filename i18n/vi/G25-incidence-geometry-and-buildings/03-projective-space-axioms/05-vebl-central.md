---
title: "Các phép cộng tuyến có tâm của một không gian"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/05-vebl-central.md
source_hash: "fab13b16"
translator: agent
reviewed_by: ""
---

Trong Chương 2, hình Desargues cho các phép cộng tuyến có tâm, và các phép cộng tuyến này cho các số. Ta đi theo cùng con đường đó trong một không gian. Phép phản xạ qua một mặt phẳng là một hình ảnh tốt. Mỗi điểm của gương đứng yên, và mỗi điểm $A$ đi tới điểm $B$ phía sau gương. Mọi đường thẳng $AB$ có cùng một hướng, nên chúng cắt nhau tại một điểm $C$ ở vô cực. Bây giờ gương là một siêu phẳng, và một ảnh xác định mọi thứ.

Một phép cộng tuyến của một không gian xạ ảnh tổng hợp $\mathcal{P}$ là một song ánh trên các điểm của $\mathcal{P}$ biến các đường thẳng lên các đường thẳng. Khi đó phép cộng tuyến biến các không gian con lên các không gian con và bảo toàn số chiều của chúng. Với một siêu phẳng $H$ và một điểm $C$, cho $\Gamma(C, H)$ là nhóm mọi phép cộng tuyến của $\mathcal{P}$ cố định mỗi điểm của $H$ và mỗi đường thẳng qua $C$.

::: definition def:vebl-central (Phép cộng tuyến có tâm của một không gian) {lean="none: Mathlib has linear transvections and dilatransvections, but no collineations of a space with a centre; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Một **phép cộng tuyến có tâm của không gian** $\mathcal{P}$ là một phép cộng tuyến $\ne 1$ trong một nhóm $\Gamma(C, H)$ nào đó. Siêu phẳng $H$ là trục của nó, và $C$ là tâm của nó. Phép cộng tuyến này là một phép elation nếu $C \in H$, và là một phép vị tự xạ ảnh nếu $C \notin H$.
:::

Với một mặt phẳng, đây là các phép cộng tuyến có tâm của @def:plax-central. Cho $\alpha \in \Gamma(C, H)$, và cho $E$ là một mặt phẳng qua $C$ không được chứa trong $H$. Mặt phẳng $E$ là một hợp của các đường thẳng qua $C$, nên $\alpha(E) = E$. Thu hẹp của $\alpha$ lên $E$ cố định các điểm của đường thẳng $E \cap H$ và các đường thẳng của $E$ qua $C$. Vậy thu hẹp này là một phần tử của nhóm $\Gamma(C, E \cap H)$ của mặt phẳng $E$. Theo cách này, một phép cộng tuyến có tâm của không gian được tạo thành từ các phép cộng tuyến có tâm của các mặt phẳng.

::: lemma lem:vebl-determined (Một ảnh là đủ) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ có số chiều ít nhất là $2$. Cho $H$ là một siêu phẳng, $C$ là một điểm, và $A \ne C$ là một điểm không thuộc $H$. Nếu $\alpha, \beta \in \Gamma(C, H)$ thỏa $\alpha(A) = \beta(A)$, thì $\alpha = \beta$.
:::

::: proof
Phép cộng tuyến $\gamma = \beta^{-1} \alpha$ thuộc $\Gamma(C, H)$ và cố định $A$. Cho $E$ là một mặt phẳng chứa đường thẳng $CA$. Mặt phẳng này không được chứa trong $H$. Thu hẹp của $\gamma$ lên $E$ cố định $A$, nên theo @prop:plax-determined cho đường thẳng $E \cap H$, thu hẹp này là $1$. Mỗi điểm nằm trong một mặt phẳng $E$ như vậy. Vậy $\gamma = 1$.
:::

::: corollary cor:vebl-one-axis (Một trục và một tâm) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ có số chiều ít nhất là $2$. Một phép cộng tuyến có tâm của $\mathcal{P}$ chỉ có một trục và chỉ có một tâm.
:::

::: proof
Cho $\alpha \in \Gamma(C, H)$ với $\alpha \ne 1$. Theo @lem:vebl-determined với $\beta = 1$, ánh xạ $\alpha$ không cố định điểm nào ngoài $H$, có thể trừ $C$. Cho $H' \ne H$ là một siêu phẳng khác. Siêu phẳng này chứa một đường thẳng không được chứa trong $H$, và đường thẳng này có ít nhất hai điểm ngoài $H$. Vậy $\alpha$ không cố định mọi điểm của $H'$.

Cho $C' \ne C$ là một điểm, và giả sử rằng $\alpha$ cố định mỗi đường thẳng qua $C'$. Có một điểm $A$ không thuộc $H$ và không nằm trên đường thẳng $CC'$. Nếu $CC'$ được chứa trong $H$, thì đây là một điểm bất kỳ ngoài $H$. Nếu không, lấy một điểm $X$ của $CC'$ ngoài $H$ và một điểm $Y$ của $H$ không nằm trên $CC'$. Khi đó một điểm thứ ba của $XY$ là một điểm như vậy. Các đường thẳng $CA$ và $C'A$ khác nhau, và $\alpha$ cố định cả hai đường thẳng. Vậy $\alpha$ cố định điểm chung $A$ của chúng. Đây là một mâu thuẫn.
:::

::: theorem thm:vebl-central (Mọi phép cộng tuyến có tâm đều tồn tại) {lean="none: this library has not stated it yet"}
Cho $\mathcal{P}$ là một không gian xạ ảnh tổng hợp có số chiều ít nhất là $3$. Cho $H$ là một siêu phẳng, $C$ là một điểm, và $A$ và $B$ là hai điểm nằm trên một đường thẳng với $C$, khác $C$ và không thuộc $H$. Khi đó có đúng một $\alpha \in \Gamma(C, H)$ với $\alpha(A) = B$.
:::

Kế hoạch:

1. Cho $m$ là đường thẳng $CA$. Mỗi điểm ngoài $m$ nằm trong một mặt phẳng qua $m$, và theo Chương 2, mặt phẳng này có một phép cộng tuyến có tâm.
2. Hình Desargues trong không gian so sánh hai mặt phẳng như vậy.
3. Điều này cho thấy mọi mặt phẳng cho cùng một ánh xạ trên $m$.
4. Điều này cũng cho thấy một đường thẳng không cắt $m$ được biến thành một đường thẳng.

::: proof
Theo @lem:vebl-determined, có nhiều nhất một $\alpha$. Nếu $A = B$, thì $\alpha = 1$. Cho $A \ne B$.

*Ánh xạ trong một mặt phẳng.* Cho $E$ là một mặt phẳng chứa $m$. Mặt phẳng này không được chứa trong $H$, nên $h_E = E \cap H$ là một đường thẳng, và $h_E \ne m$. Theo @thm:vebl-desargues, mặt phẳng $E$ là mặt phẳng Desargues. Theo @cor:dsrg-all, có một phép cộng tuyến $\alpha_E \in \Gamma(C, h_E)$ của $E$ với $\alpha_E(A) = B$. Các điểm bất động duy nhất của phép cộng tuyến này là $C$ và các điểm của $h_E$. Cho $Q$ và $R$ là hai điểm của $E$ không phải là $C$ và không thuộc $H$. Khi đó
$$ QR \cap H = \alpha_E(Q) \alpha_E(R) \cap H , $$ {#eq:vebl-same-point}
vì điểm của $QR$ trên $h_E$ được $\alpha_E$ cố định.

Một điểm $Q$ không nằm trên $m$ nằm trong đúng một mặt phẳng $E$ chứa $m$. Ta đặt $Q' = \alpha_E(Q)$. Ta cũng viết $A' = B$.

*Hai mặt phẳng.* Cho $E \ne F$ là hai mặt phẳng chứa $m$. Khi đó $E \cap F = m$. Cho $Q \in E$ và $R \in F$ là các điểm không nằm trên $m$ và không thuộc $H$. Ta khẳng định rằng $QR$ và $Q'R'$ cắt $H$ tại cùng một điểm. Các điểm $A, Q, R$ không cùng nằm trên một đường thẳng, vì đường thẳng $AQ$ nằm trong $E$ còn $R$ thì không. Theo cùng cách, $B, Q', R'$ không cùng nằm trên một đường thẳng. Các tam giác $AQR$ và $BQ'R'$ phối cảnh từ $C$. Thật vậy, không đỉnh nào là $C$, mỗi đỉnh đều được di chuyển, và các đường thẳng $CA$, $CQ$, $CR$ khác nhau. Cho $X$ là điểm chung của $AQ$ và $BQ'$, và $Y$ là điểm chung của $AR$ và $BR'$. Theo @eq:vebl-same-point cho $E$ và cho $F$, cả hai điểm đều thuộc $H$. Nếu $X = Y$, thì các đường thẳng $AQ$ và $AR$ đều chứa $A$ và $X$, nên chúng bằng nhau, và điều này sai. Theo @thm:vebl-desargues, điểm chung $Z$ của $QR$ và $Q'R'$ nằm trên đường thẳng $XY$, và đường thẳng này được chứa trong $H$. Đây là điều ta khẳng định. @fig:vebl-central cho thấy các điểm.

*Ánh xạ trên $m$.* Cho $S$ là một điểm của $m$ không phải là $C$ và không thuộc $H$. Ta chỉ ra rằng $\alpha_E(S) = \alpha_F(S)$. Lấy $Q \in E$ và $R \in F$ như trước, và cho $S' = \alpha_E(S)$. Như trước, các tam giác $SQR$ và $S'Q'R'$ phối cảnh từ $C$. Theo @eq:vebl-same-point, các đường thẳng $SQ$ và $S'Q'$ cắt nhau tại một điểm $X_1$ của $H$. Theo khẳng định trên, các đường thẳng $QR$ và $Q'R'$ cắt nhau tại điểm $Z$ của $H$. Nếu $X_1 = Z$, thì $SQ$ và $QR$ là cùng một đường thẳng, và điều này sai. Vậy theo @thm:vebl-desargues, các đường thẳng $SR$ và $S'R'$ cắt nhau tại một điểm $Y_1$ của $H$. Vậy $S'$ là điểm chung của $m$ và đường thẳng $R' Y_1$, trong đó $Y_1 = SR \cap H$. Theo @eq:vebl-same-point cho $F$, điểm $\alpha_F(S)$ nằm trên cùng hai đường thẳng đó. Hai đường thẳng này khác nhau, vì $R'$ không nằm trên $m$. Vậy $\alpha_F(S) = S'$.

*Phép cộng tuyến.* Vậy mọi ánh xạ $\alpha_E$ cùng nhau định nghĩa một ánh xạ $\alpha$ trên các điểm của $\mathcal{P}$. Ánh xạ này cố định các điểm của $H$, vì các điểm này nằm trên các đường thẳng $h_E$. Ánh xạ này biến mỗi mặt phẳng $E$ chứa $m$ lên chính mặt phẳng đó. Ánh xạ này là một song ánh, và nghịch đảo của ánh xạ này đến từ cùng phép dựng đó với $B$ và $A$ đổi chỗ cho nhau. Mỗi đường thẳng qua $C$ nằm trong một mặt phẳng chứa $m$, nên đường thẳng đó được cố định. Cho $k$ là một đường thẳng bất kỳ không được chứa trong $H$. Nếu $k$ cắt $m$, thì $k$ nằm trong một mặt phẳng chứa $m$, và $\alpha(k)$ là một đường thẳng. Giả sử rằng $k$ không cắt $m$. Cho $W$ là điểm của $k$ trong $H$, và cho $Q \ne W$ là một điểm của $k$. Cho $R$ là một điểm thứ ba của $k$. Khi đó $Q$ và $R$ không nằm trong một mặt phẳng với $m$, vì nếu không thì $k$ cắt $m$. Vậy theo khẳng định trên, đường thẳng $Q'R'$ chứa điểm $QR \cap H = W$. Vậy $\alpha$ biến các điểm của $k$ vào đường thẳng $Q'W$. Ánh xạ ngược có cùng tính chất. Vậy $\alpha(k)$ là đường thẳng $Q'W$. Vậy $\alpha$ là một phép cộng tuyến trong $\Gamma(C, H)$, và $\alpha(A) = B$.
:::

::: figure fig:vebl-central {fig=g25-vebl-central width=0.85}
Hai mặt phẳng qua đường thẳng $m = CA$, được nhìn như hai trang của một cuốn sách. Trang trái cho $Q'$ từ $Q$, và trang phải cho $R'$ từ $R$. Ba cạnh của tam giác $AQR$ cắt các cạnh của $BQ'R'$ tại các điểm $X$, $Y$, $Z$ của $H$. Đây là một hình Desargues trong không gian.
:::

::: example ex:vebl-central-three (Có bao nhiêu phép như vậy)
Trong $\mathbf{P}^3(\mathbb{F}_q)$, một đường thẳng $m$ qua $C$ không nằm trong $H$ có $q$ điểm không phải là $C$ và không thuộc $H$ nếu $C \in H$, và có $q - 1$ điểm như vậy nếu $C \notin H$. Vậy $\Gamma(C, H)$ có $q$ hoặc $q - 1$ phần tử. Chương trình dựng các ánh xạ của chứng minh với $q = 2$ và $q = 3$ và kiểm tra mọi đường thẳng. Trên $\mathbb{F}_2$, không có phép vị tự xạ ảnh nào. Có $15 \cdot 7$ cặp gồm một mặt phẳng $H$ và một điểm $C$ của $H$, nên có $105$ phép elation. Một phép elation với trục $w = 0$ và tâm $[s : t : u : 0]$ là ánh xạ
$$ [x : y : z : w] \mapsto [x + sw : y + tw : z + uw : w] . $$
:::

::: check chk:vebl-central
1. Cho $H$ là mặt phẳng $w = 0$ của $\mathbf{P}^3(\mathbb{R})$ và $C = [0 : 0 : 0 : 1]$. Mô tả $\Gamma(C, H)$ trong bản đồ $w = 1$.
2. Trong khẳng định của chứng minh, vì sao đường thẳng $CQ$ khác $CR$?
3. @thm:vebl-central có đúng trong một mặt phẳng xạ ảnh không?
:::
