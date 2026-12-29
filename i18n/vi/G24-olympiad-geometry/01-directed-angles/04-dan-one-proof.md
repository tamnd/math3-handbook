---
title: "Một chứng minh cho mọi hình vẽ"
source: content/G24-olympiad-geometry/01-directed-angles/04-dan-one-proof.md
source_hash: "98e53b67"
translator: agent
reviewed_by: ""
---

Ta trở lại bài toán mở đầu. Hai hình vẽ của nó cần hai chứng minh ở phổ thông, và nếu thay đường thẳng đi qua $A$ bằng một tiếp tuyến thì lại cần chứng minh thứ ba. Với @thm:dan-concyclic và @prop:dan-tangent, một chuỗi đẳng thức là đủ cho tất cả.

::: theorem thm:dan-reim (Định lý Reim) {lean="none: G24 không viết Lean; chứng minh là một chuỗi các định lý về đường tròn với góc định hướng của chương này"}
Cho hai đường tròn $\Gamma_1$ và $\Gamma_2$ cắt nhau tại hai điểm $A$ và $B$. Cho $a \ne AB$ là một đường thẳng đi qua $A$, và gọi $C$ và $D$ là giao điểm thứ hai của nó với $\Gamma_1$ và $\Gamma_2$. Ở đây $C = A$ khi $a$ tiếp xúc với $\Gamma_1$, và $D = A$ khi $a$ tiếp xúc với $\Gamma_2$. Định nghĩa $E$ và $F$ theo cùng cách đó cho một đường thẳng $b \ne AB$ đi qua $B$.

(a) Nếu $C \ne E$ và $D \ne F$ thì hai đường thẳng $CE$ và $DF$ song song hoặc trùng nhau.

(b) Ngược lại, cho $C$ và $E$ là hai điểm của $\Gamma_1$ khác $A$ và $B$, với $C \ne E$. Cho $D$ là một điểm của đường thẳng $CA$ và $F$ là một điểm của đường thẳng $EB$, sao cho trong các điểm $A$, $B$, $D$, $F$ không có ba điểm nào thẳng hàng. Nếu $DF$ song song với $CE$ thì $A$, $B$, $D$ và $F$ cùng nằm trên một đường tròn.
:::

::: proof
(a) Ta chứng minh rằng $\measuredangle(CE, a) \equiv \measuredangle(b, AB)$. Khẳng định đó với $\Gamma_2$ cho $\measuredangle(DF, a) \equiv \measuredangle(b, AB)$, nên $\measuredangle(CE, DF) \equiv 0$ theo các quy tắc (i) và (ii), và quy tắc (iii) kết thúc chứng minh. Điểm $C$ khác $B$, vì $a \ne AB$, và tương tự $E \ne A$.

*Trường hợp $C \ne A$ và $E \ne B$.* Các điểm $A$, $B$, $C$, $E$ là bốn điểm khác nhau của $\Gamma_1$, nên theo @thm:dan-concyclic với dây cung $EA$,
$$ \measuredangle(CE, a) = \measuredangle ECA \equiv \measuredangle EBA = \measuredangle(b, AB) . $$

*Trường hợp $C = A$ và $E \ne B$.* Đường thẳng $a$ tiếp xúc với $\Gamma_1$ tại $A$, nên $\measuredangle(a, AE) \equiv \measuredangle ABE$ theo @prop:dan-tangent. Theo quy tắc (i), $\measuredangle(CE, a) = \measuredangle(AE, a) \equiv \measuredangle EBA = \measuredangle(b, AB)$.

*Trường hợp $C \ne A$ và $E = B$.* Đường thẳng $b$ tiếp xúc với $\Gamma_1$ tại $B$, nên $\measuredangle(b, BA) \equiv \measuredangle BCA = \measuredangle(CE, a)$ theo @prop:dan-tangent.

*Trường hợp $C = A$ và $E = B$.* Lấy một điểm thứ ba $Y$ của $\Gamma_1$. Theo @prop:dan-tangent, $\measuredangle(a, AB) \equiv \measuredangle AYB$ và $\measuredangle(b, BA) \equiv \measuredangle BYA$. Vậy $\measuredangle(CE, a) = \measuredangle(AB, a) \equiv -\measuredangle AYB = \measuredangle BYA \equiv \measuredangle(b, AB)$.

(b) Đường thẳng $DA$ là đường thẳng $CA$, và $BF$ là đường thẳng $BE$. Vì $DF \parallel CE$, các quy tắc (ii) và (iii) cùng với @thm:dan-concyclic trong $\Gamma_1$ cho
$$ \measuredangle FDA = \measuredangle(DF, CA) \equiv \measuredangle(CE, CA) = \measuredangle ECA \equiv \measuredangle EBA = \measuredangle FBA . $$
Hai điểm $D$ và $B$ không nằm trên đường thẳng $FA$, nên $A$, $B$, $D$, $F$ cùng nằm trên một đường tròn theo @thm:dan-concyclic.
:::

Phần (a), khi $a$ và $b$ không phải là tiếp tuyến, chính là bài toán mở đầu, cho cả hai hình vẽ của @fig:dan-opening cùng một lúc. Chứng minh không hỏi $A$ nằm ở đâu so với đoạn thẳng $CD$. Trong trường hợp này, hai đường thẳng không trùng nhau. Ta có $C \ne D$, vì điểm chung khác $A$ của hai đường tròn là $B$, và $B$ không nằm trên $a$. Nếu $CE$ và $DF$ là cùng một đường thẳng thì đường thẳng đó chứa $C$ và $D$, nên nó là $a$. Nhưng $a$ chỉ cắt $\Gamma_1$ tại $A$ và $C$, không cắt tại $E$. @fig:dan-reim-tangent cho thấy trường hợp $C = A$; ở đó đường thẳng $CE$ là đường thẳng $AE$.

::: figure fig:dan-reim-tangent {fig=g24-dan-reim-tangent width=0.85}
Định lý Reim với một tiếp tuyến. Đường thẳng $a$ tiếp xúc với $\Gamma_1$ tại $A$ và cắt lại $\Gamma_2$ tại $D$. Một đường thẳng đi qua $B$ cắt lại hai đường tròn tại $E$ và $F$. Hai đường thẳng $AE$ và $DF$ song song.
:::

## Một bài toán Olympic

Bài toán sau là Bài 4 của kỳ thi Olympic Toán học Quốc tế năm 2015 [@imo2015]. Ta phát biểu lại nó.

::: example ex:dan-imo2015 (IMO 2015, Bài 4)
Tam giác $ABC$ có đường tròn ngoại tiếp $\Omega$ tâm $O$. Một đường tròn $\Gamma$ tâm $A$ cắt đoạn thẳng $BC$ tại $D$ và $E$, trong đó $B$, $D$, $E$, $C$ khác nhau và nằm trên $BC$ theo thứ tự này. Hai đường tròn $\Gamma$ và $\Omega$ cắt nhau tại $F$ và $G$, trong đó $A$, $F$, $B$, $C$, $G$ nằm trên $\Omega$ theo thứ tự này. Đường tròn đi qua $B$, $D$, $F$ cắt lại đoạn thẳng $AB$ tại $K$, và đường tròn đi qua $C$, $G$, $E$ cắt lại đoạn thẳng $CA$ tại $L$. Hai đường thẳng $FK$ và $GL$ khác nhau và cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AO$.
:::

Hãy nhìn @fig:dan-imo2015. Hình vẽ có một phần đối xứng: $F$ và $G$ đối xứng với nhau qua $AO$, vì cả $A$ và $O$ đều cách đều hai điểm đó. Vì vậy ta thử chỉ ra rằng phép đối xứng qua $AO$ biến đường thẳng $FK$ thành đường thẳng $GL$. Theo @prop:dan-reflection, chỉ cần chỉ ra $\measuredangle(FK, FG) \equiv \measuredangle(GF, GL)$, và ta tính mỗi vế bằng vài bước đi qua các đường tròn $BDFK$, $\Gamma$ và $CGEL$.

::: figure fig:dan-imo2015 {fig=g24-dan-imo2015 width=0.85}
IMO 2015, Bài 4. Đường tròn $\Gamma$ tâm $A$ cắt $BC$ tại $D$ và $E$, và cắt đường tròn ngoại tiếp tại $F$ và $G$. Các đường tròn $BDF$ và $CGE$ cho $K$ và $L$, và hai đường thẳng $FK$ và $GL$ cắt nhau tại $X$ trên đường thẳng $AO$.
:::

::: proof
*Các điểm khác nhau.* Đường thẳng $BC$ chỉ cắt $\Gamma$ tại $D$ và $E$, và chỉ cắt $\Omega$ tại $B$ và $C$ (@cor:cir-line-twice). Vậy $D$ và $E$ không nằm trên $\Omega$, còn $B$ và $C$ không nằm trên $\Gamma$. Do đó $D$, $E$, $F$, $G$ là bốn điểm khác nhau của $\Gamma$. Đường thẳng $AB$ chỉ cắt $\Omega$ tại $A$ và $B$, và $F \ne A, B$, nên $F$ không nằm trên $AB$, và $F \ne K$. Điểm $K$ khác $D$, vì hai đường thẳng $AB$ và $BC$ chỉ có điểm chung $B$. Vậy $B$, $D$, $F$, $K$ là bốn điểm khác nhau của một đường tròn, và tương tự với $C$, $G$, $E$, $L$.

*Trục đối xứng.* Ta có $\lvert AF \rvert = \lvert AG \rvert$ và $\lvert OF \rvert = \lvert OG \rvert$, nên $A$ và $O$ nằm trên đường trung trực của $FG$ theo @thm:iso-perp-bisector, và đường trung trực này là $AO$. Gọi $t$ là tiếp tuyến của $\Omega$ tại $A$. Cả $t$ và $FG$ đều vuông góc với $AO$ (@thm:cir-tangent-radius (b)), nên $\measuredangle(FG, t) \equiv 0$ theo các quy tắc (ii) và (iv), và @prop:dan-tangent cho
$$ \measuredangle(FG, CA) \equiv \measuredangle(t, AC) \equiv \measuredangle ABC . $$

*Các góc tại $F$ và $G$.* Theo @thm:dan-concyclic trong đường tròn $BDFK$, trong $\Gamma$ và trong đường tròn $CGEL$,
$$ \measuredangle(FK, FG) \equiv \measuredangle KFD + \measuredangle DFG \equiv \measuredangle KBD + \measuredangle DFG = \measuredangle ABC + \measuredangle DFG , $$
$$ \begin{aligned} \measuredangle(GF, GL) &\equiv \measuredangle FGE + \measuredangle EGL \equiv \measuredangle FDE + \measuredangle ECL \\ &= \measuredangle(DF, BC) + \measuredangle(BC, CA) \equiv \measuredangle(DF, FG) + \measuredangle(FG, CA) . \end{aligned} $$
Tổng cuối cùng là $\measuredangle DFG + \measuredangle ABC$. Vậy $\measuredangle(FK, FG) \equiv \measuredangle(GF, GL)$.

*Phép đối xứng.* Gọi $\sigma$ là phép đối xứng qua $AO$. Theo @def:mov-flip, nó đổi chỗ $F$ và $G$, nên nó biến đường thẳng $FG$ thành chính nó và biến đường thẳng $FK$ thành một đường thẳng $m$ đi qua $G$. Theo @prop:dan-reflection (b), $\measuredangle(m, GF) \equiv -\measuredangle(FK, FG) \equiv -\measuredangle(GF, GL) = \measuredangle(GL, GF)$. Vậy $\measuredangle(m, GL) \equiv 0$, và $m = GL$ theo quy tắc (iii), vì cả hai đường thẳng đi qua $G$. Thực hiện một phép đối xứng hai lần liên tiếp thì mọi điểm trở về chỗ cũ, nên $\sigma$ cũng biến $GL$ thành $FK$. Khi đó $\sigma(X)$ nằm trên cả hai đường thẳng, mà hai đường thẳng này chỉ cắt nhau tại $X$. Vậy $\sigma(X) = X$, và $X$ nằm trên trục đối xứng $AO$.
:::

Chứng minh không hề dùng thứ tự của các điểm trên $\Omega$, cũng không dùng việc $K$ và $L$ nằm trên các đoạn thẳng.

::: check chk:dan-one-proof
1. Trong @thm:dan-reim, đường thẳng $a$ tiếp xúc với $\Gamma_2$ tại $A$ nhưng không tiếp xúc với $\Gamma_1$. $C$ và $D$ là những điểm nào?
2. Trong phần (b) của @thm:dan-reim, vì sao phải giả thiết rằng trong các điểm $A$, $B$, $D$, $F$ không có ba điểm nào thẳng hàng?
3. Trong chứng minh của @ex:dan-imo2015, ta dùng điều kiện hai đường thẳng $FK$ và $GL$ khác nhau ở chỗ nào?
:::
