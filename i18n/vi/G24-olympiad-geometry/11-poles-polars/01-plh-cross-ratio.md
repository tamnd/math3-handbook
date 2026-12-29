---
title: "Tỉ số kép"
source: content/G24-olympiad-geometry/11-poles-polars/01-plh-cross-ratio.md
source_hash: "0a025cd2"
translator: agent
reviewed_by: ""
---

Hãy chiếu các điểm của một đường thẳng $\ell$ từ một điểm $P$ lên một đường thẳng thứ hai $m$: mỗi điểm $X$ của $\ell$ biến thành giao điểm của $PX$ và $m$. Phép chiếu này làm thay đổi các độ dài và các tỉ số, nhưng thương của hai tỉ số thì không đổi. Thương này là công cụ của cả chương.

## Bốn điểm trên một đường thẳng

Ta chọn một chiều trên đường thẳng, khi đó mỗi đoạn thẳng $AB$ của nó có độ dài đại số $\overline{AB}$ (@def:rax-directed-length).

::: definition def:plh-cross-ratio (Tỉ số kép của bốn điểm) {lean="none: G24 không viết Lean; định nghĩa là một thương của các độ dài đại số"}
Cho $A$, $B$, $C$, $D$ là các điểm của một đường thẳng, với $C \ne B$ và $D \ne A$. *Tỉ số kép* của chúng là
$$ (A, B; C, D) = \frac{\overline{AC} \cdot \overline{BD}}{\overline{BC} \cdot \overline{AD}} . $$ {#eq:plh-cross-ratio}
Có thể thay một trong bốn chữ cái bằng ký hiệu $\infty$, *điểm ở vô cực* của đường thẳng. Khi đó ta bỏ đi hai thừa số có chứa $\infty$:
$$ (\infty, B; C, D) = \frac{\overline{BD}}{\overline{BC}}, \quad (A, \infty; C, D) = \frac{\overline{AC}}{\overline{AD}}, \quad (A, B; \infty, D) = \frac{\overline{BD}}{\overline{AD}}, \quad (A, B; C, \infty) = \frac{\overline{AC}}{\overline{BC}} . $$
:::

Nếu ta đổi chiều của đường thẳng thì cả bốn độ dài đại số đều đổi dấu, và giá trị của tỉ số kép không đổi. Khi có thêm $D \ne B$, tỉ số kép là thương $r(C)/r(D)$ của hai tỉ số $r(X) = \overline{AX}/\overline{XB}$ trong @prop:rax-signed-ratio. Với một tọa độ $x$ trên đường thẳng, ta có $\overline{XY} = y - x$.

Ký hiệu $\infty$ không phải là một điểm của mặt phẳng, mà chỉ là một cách nói. Quy tắc trên có được từ một giới hạn. Cố định $A$, $B$, $C$ và cho $D$ chạy ra xa trên đường thẳng, theo chiều nào cũng được. Khi đó $\overline{BD}/\overline{AD} = 1 + \overline{BA}/\overline{AD}$ dần tới $1$, nên $(A, B; C, D)$ dần tới $\overline{AC}/\overline{BC} = (A, B; C, \infty)$. Với ba vị trí còn lại của $\infty$ cũng vậy.

Ba cách đổi thứ tự sau đây giữ nguyên tỉ số kép:
$$ (A, B; C, D) = (B, A; D, C) = (C, D; A, B) = (D, C; B, A) . $$ {#eq:plh-swaps}
Mỗi cách chỉ đổi chỗ các thừa số của @eq:plh-cross-ratio, và hoặc đổi dấu tất cả các thừa số, hoặc không đổi dấu thừa số nào. Vậy các đẳng thức này cũng đúng khi có $\infty$, và nhờ chúng, ta đưa được $\infty$ đến bất kỳ vị trí nào ta muốn. Với bốn điểm khác nhau, nếu đổi chỗ $C$ và $D$ thì ta được giá trị nghịch đảo: $(A, B; D, C) = 1/(A, B; C, D)$.

## Bốn đường thẳng đi qua một điểm

Cho bốn đường thẳng đi qua một điểm $P$ và cắt một đường thẳng $m$ tại $A$, $B$, $C$, $D$. Ta muốn có một số, chỉ tính từ bốn đường thẳng, và bằng $(A, B; C, D)$ với mọi đường thẳng $m$ như thế. Số đó là một thương của các sin.

::: definition def:plh-pencil (Tỉ số kép của bốn đường thẳng) {lean="none: G24 không viết Lean; định nghĩa là một thương của sin của các hiệu góc nghiêng"}
Cho $a$, $b$, $c$, $d$ là các đường thẳng cùng đi qua một điểm $P$, với $c \ne b$ và $d \ne a$, và gọi $\alpha$, $\beta$, $\gamma$, $\delta$ lần lượt là góc nghiêng của chúng (@def:uci-inclination). Tỉ số kép của chúng là
$$ (a, b; c, d) = \frac{\sin(\gamma - \alpha) \sin(\delta - \beta)}{\sin(\gamma - \beta) \sin(\delta - \alpha)} . $$ {#eq:plh-pencil}
Với các điểm $A$, $B$, $C$, $D$ khác $P$, ta viết $P(A, B; C, D)$ thay cho $(PA, PB; PC, PD)$. Phép biến các điểm của một đường thẳng thành các điểm của một đường thẳng khác, dọc theo các đường thẳng đi qua $P$, được gọi là *phép phối cảnh* có tâm $P$. Điểm $P$ không nằm trên đường nào trong hai đường thẳng đó. Nếu đường thẳng đi qua $P$ và một điểm song song với đường thẳng kia thì ảnh của điểm này là $\infty$.
:::

Các góc nghiêng thuộc $[0^\circ, 180^\circ)$, nên với $c \ne b$ và $d \ne a$, mẫu số khác $0$. Nếu ta thay $\gamma$ bằng $\gamma + 180^\circ$ thì hai sin có chứa $\gamma$ đổi dấu, và thương không đổi. Vậy với mỗi đường thẳng, ta dùng được góc $\theta$ bất kỳ sao cho đường thẳng có phương $(\cos\theta, \sin\theta)$ (@lem:dan-direction (a)).

Chọn các số thực $x$, $y$, $z$ với $x \equiv \measuredangle(a, b)$, $y \equiv \measuredangle(a, c)$ và $z \equiv \measuredangle(a, d)$. Ta có thể lấy $\alpha$, $\alpha + x$, $\alpha + y$, $\alpha + z$ làm bốn góc, và @eq:plh-pencil trở thành
$$ (a, b; c, d) = \frac{\sin y \, \sin(z - x)}{\sin(y - x) \, \sin z} . $$ {#eq:plh-pencil-angles}
Mỗi số $x$, $y$, $z$ xuất hiện một lần ở tử số và một lần ở mẫu số, nên khi một số thay đổi $180^\circ$, giá trị không thay đổi. Theo @lem:dan-direction (b), giá trị cũng không đổi khi ta dời gốc tọa độ hoặc quay các trục.

::: theorem thm:plh-perspectivity (Phép phối cảnh giữ nguyên tỉ số kép) {lean="none: G24 không viết Lean; chứng minh là một phép tính với côtang"}
Cho $a$, $b$, $c$, $d$ là bốn đường thẳng khác nhau cùng đi qua một điểm $P$, và cho $m$ là một đường thẳng không đi qua $P$.

(a) Nếu $m$ cắt $a$, $b$, $c$, $d$ lần lượt tại $A$, $B$, $C$, $D$ thì $(A, B; C, D) = (a, b; c, d)$.

(b) Có nhiều nhất một trong bốn đường thẳng song song với $m$. Nếu có một đường như thế thì $m$ cắt ba đường còn lại, và (a) vẫn đúng khi ta đặt $\infty$ vào vị trí của đường thẳng song song.
:::

@fig:plh-pencil cho thấy bốn đường thẳng đi qua $P$ và hai đường thẳng cắt chúng.

::: figure fig:plh-pencil {fig=g24-plh-pencil width=0.75}
Các đường thẳng $a$, $b$, $c$, $d$ đi qua $P$, cắt $m$ tại $A$, $B$, $C$, $D$ và cắt $m'$ tại $A'$, $B'$, $C'$, $D'$. Cả hai bộ bốn điểm đều có tỉ số kép bằng tỉ số kép của bốn đường thẳng.
:::

::: proof
Qua $P$ chỉ có một đường thẳng song song với $m$, nên có nhiều nhất một trong bốn đường thẳng song song với $m$. Cả hai vế của (a) giữ nguyên giá trị khi ta dời gốc tọa độ hoặc quay các trục. Vậy ta có thể lấy $m$ làm trục $x$, và lấy chiều của trục này làm chiều của đường thẳng. Khi đó $P = (p, q)$ với $q \ne 0$, vì $P$ không nằm trên $m$.

Một đường thẳng đi qua $P$ có góc nghiêng $\theta \ne 0^\circ$ gồm các điểm $P + t(\cos\theta, \sin\theta)$ (@lem:dan-direction (a)). Nó cắt trục $x$ khi $q + t \sin\theta = 0$, tức là tại điểm có tọa độ $p - q \cot\theta$. Vậy theo công thức cộng của sin, ta được
$$ \overline{AC} = q(\cot\alpha - \cot\gamma) = \frac{q \sin(\gamma - \alpha)}{\sin\alpha \sin\gamma} , $$
và tương tự cho ba độ dài đại số còn lại trong @eq:plh-cross-ratio. Trong thương, các thừa số $q$, $\sin\alpha$, $\sin\beta$, $\sin\gamma$ và $\sin\delta$ triệt tiêu, và phần còn lại là @eq:plh-pencil. Điều này chứng minh (a).

Với (b), các đẳng thức @eq:plh-swaps cũng đúng cho các đường thẳng, với cùng chứng minh. Vậy ta có thể lấy $d$ là đường thẳng song song với $m$, tức là $\delta = 0^\circ$. Công thức ở trên cho
$$ (A, B; C, \infty) = \frac{\overline{AC}}{\overline{BC}} = \frac{\sin(\gamma - \alpha) \sin\beta}{\sin\alpha \sin(\gamma - \beta)} , $$
và đây là @eq:plh-pencil với $\delta = 0^\circ$.
:::

Vậy nếu hai đường thẳng $m$ và $m'$ cùng cắt bốn đường thẳng thì $(A, B; C, D) = (A', B'; C', D')$, như trong @fig:plh-pencil. Theo (b), điều này cũng đúng khi một trong các điểm trên $m$ hoặc trên $m'$ là $\infty$.

## Bốn điểm trên một đường tròn

Cho $A$, $B$, $C$, $D$ nằm trên một đường tròn $\Gamma$, và cho $P$ là một điểm thứ năm của $\Gamma$. Khi $P$ chạy trên $\Gamma$, các góc giữa các đường thẳng $PA$, $PB$, $PC$, $PD$ không thay đổi. Vậy tỉ số kép của bốn đường thẳng này chỉ phụ thuộc vào bốn điểm.

::: proposition prop:plh-circle (Tỉ số kép trên một đường tròn) {lean="none: G24 không viết Lean; chứng minh dùng định lý góc nội tiếp với góc định hướng"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường tròn $\Gamma$. Với một điểm $P$ của $\Gamma$ và một điểm $X$ của $\Gamma$, gọi $p_X$ là đường thẳng $PX$ nếu $X \ne P$, và là tiếp tuyến của $\Gamma$ tại $P$ nếu $X = P$.

(a) Bốn đường thẳng $p_A$, $p_B$, $p_C$, $p_D$ khác nhau, và tỉ số kép của chúng như nhau với mọi điểm $P$ của $\Gamma$. Số này là tỉ số kép $(A, B; C, D)_\Gamma$ của bốn điểm trên $\Gamma$.

(b) $\lvert (A, B; C, D)_\Gamma \rvert = \dfrac{\lvert AC \rvert \lvert BD \rvert}{\lvert BC \rvert \lvert AD \rvert}$.

(c) $(A, B; C, D)_\Gamma < 0$ khi và chỉ khi $A$ và $B$ tách $C$ và $D$.
:::

Với $P = A$, đường thẳng $p_A$ là tiếp tuyến $t_A$ tại $A$, và $(A, B; C, D)_\Gamma = (t_A, AB; AC, AD)$. @fig:plh-circle cho thấy trường hợp này và một điểm $P$ không phải là điểm nào trong bốn điểm.

::: figure fig:plh-circle {fig=g24-plh-circle width=0.7}
Bốn điểm của một đường tròn, nhìn từ một điểm $P$ của đường tròn (màu xám) và nhìn từ $A$ (được tô màu), trong đó tiếp tuyến $t_A$ thay cho đường thẳng đi đến $A$. Cả hai bộ bốn đường thẳng có cùng tỉ số kép.
:::

::: proof
(a) Cho $X \ne Y$ là hai trong bốn điểm. Nếu $P$ khác cả hai điểm này thì $p_X \ne p_Y$, vì một đường thẳng cắt $\Gamma$ tại nhiều nhất hai điểm (@cor:cir-line-twice). Nếu $P = X$ thì $p_X$ là tiếp tuyến, chỉ gặp $\Gamma$ tại $P$ (@def:cir-tangent), còn $p_Y$ đi qua $Y \ne P$. Vậy bốn đường thẳng khác nhau.

Cố định một điểm $P_0$ của $\Gamma$ không phải là điểm nào trong bốn điểm. Ta chỉ ra rằng $\measuredangle(p_X, p_Y) \equiv \measuredangle X P_0 Y$ với mọi điểm $P$ của $\Gamma$ và mọi $X \ne Y$ trong các điểm $A$, $B$, $C$, $D$. Nếu $P \notin \{X, Y\}$ thì hai điểm $P$ và $P_0$ không nằm trên đường thẳng $XY$, và @thm:dan-concyclic cho $\measuredangle XPY \equiv \measuredangle XP_0Y$. Nếu $P = X$ thì các điểm $X$, $Y$, $P_0$ khác nhau, và @prop:dan-tangent cho $\measuredangle(t_X, XY) \equiv \measuredangle XP_0Y$. Nếu $P = Y$ thì cũng mệnh đề đó cho $\measuredangle(t_Y, YX) \equiv \measuredangle YP_0X$. Cả hai vế đổi dấu khi ta đổi thứ tự của hai đường thẳng (@def:dan-directed-angle), nên $\measuredangle(YX, t_Y) \equiv \measuredangle XP_0Y$.

Vậy ba góc định hướng từ $p_A$ đến $p_B$, $p_C$, $p_D$ tại $P$ bằng ba góc tương ứng tại $P_0$. Theo @eq:plh-pencil-angles, tỉ số kép cũng như nhau.

(b) Lấy $P$ khác bốn điểm. Theo @eq:plh-pencil-angles và (a), mỗi sin trong tỉ số kép là sin của một góc định hướng $\measuredangle XPY$. Theo @prop:dan-signed, góc này bằng $\pm \angle XPY$ theo môđun $180^\circ$, nên sin này bằng $\pm \sin \angle XPY$. Tam giác $XPY$ có đường tròn ngoại tiếp $\Gamma$, bán kính $R$. Theo @thm:law-sines-circle, $\lvert XY \rvert = 2R \sin\angle XPY$. Thay vào bốn sin thì các thừa số $2R$ triệt tiêu.

(c) Đường thẳng đi qua $C$ và đường thẳng đi qua $D$, cùng song song với $AB$, cắt $\Gamma$ tại tổng cộng nhiều nhất bốn điểm. Chọn $P$ trên $\Gamma$ khác các điểm này và khác $A$, $B$, $C$, $D$. Khi đó $PC$ và $PD$ cắt đường thẳng $AB$ lần lượt tại $C'$ và $D'$. Theo @thm:plh-perspectivity, $(A, B; C, D)_\Gamma = (A, B; C', D')$. Điểm $C'$ khác $A$, vì nếu không thì đường thẳng $PA$ chứa $C$, là điểm thứ ba của $\Gamma$ trên đường thẳng này. Tương tự, $C' \ne B$, $D' \ne A$ và $D' \ne B$. Vậy giá trị là $r(C')/r(D')$, và $r(X) > 0$ khi và chỉ khi $X$ nằm giữa $A$ và $B$ (@prop:rax-signed-ratio).

Theo @prop:rax-power, $\overline{C'A} \cdot \overline{C'B} = \overline{C'P} \cdot \overline{C'C}$, vì cả hai đều là phương tích của $C'$. Theo @lem:rax-directed-rules (d), $C'$ nằm giữa $A$ và $B$ khi và chỉ khi $C'$ nằm giữa $P$ và $C$. Điều này xảy ra khi và chỉ khi $P$ và $C$ nằm khác phía đối với đường thẳng $AB$. Với $D'$ và $D$ cũng vậy.

Vậy giá trị âm khi và chỉ khi $C$ và $D$ nằm khác phía đối với $AB$. Theo tiêu chuẩn khác phía trong @sec:lgt-ptolemy, điều này có nghĩa là $A$ và $B$ tách $C$ và $D$.
:::

Với một hình vuông $ABCD$ nội tiếp một đường tròn, $A$ và $C$ tách $B$ và $D$, và bốn cạnh bằng nhau. Vậy $(A, C; B, D)_\Gamma = -1$.

## Ba điểm và một giá trị xác định điểm thứ tư

Nhiều chứng minh trong chương này chỉ ra rằng hai điểm trùng nhau vì chúng có cùng tỉ số kép với cùng ba điểm. Bổ đề sau đây cho phép ta làm như vậy.

::: lemma lem:plh-fourth-point (Ba điểm và một giá trị xác định điểm thứ tư) {lean="none: G24 không viết Lean; bổ đề giải một phương trình bậc nhất để tìm một điểm của một đường thẳng"}
(a) Cho $A$, $B$, $C$ là ba điểm khác nhau của một đường thẳng $\ell$, và đặt $\lambda = \overline{AC}/\overline{BC} = (A, B; C, \infty)$. Với mỗi số thực $k \ne \lambda$, có đúng một điểm $D \ne A$ của $\ell$ sao cho $(A, B; C, D) = k$. Không có điểm $D$ nào cho giá trị $\lambda$. Điểm $D$ khác $A$, $B$, $C$ khi và chỉ khi $k \notin \{0, 1, \lambda\}$.

(b) Cho $a$, $b$, $c$ là ba đường thẳng khác nhau cùng đi qua một điểm $P$. Với mỗi số thực $k$, có đúng một đường thẳng $d \ne a$ đi qua $P$ sao cho $(a, b; c, d) = k$. Đường thẳng này khác $b$ và $c$ khi và chỉ khi $k \notin \{0, 1\}$.

(c) Cho $A$, $B$, $C$ là ba điểm khác nhau của một đường tròn $\Gamma$. Với mỗi số thực $k \notin \{0, 1\}$, có đúng một điểm $D$ của $\Gamma$, khác $A$, $B$, $C$, sao cho $(A, B; C, D)_\Gamma = k$. Không có điểm $D$ nào như thế cho giá trị $0$ hoặc $1$.

Trong mỗi trường hợp, hai điểm hoặc hai đường thẳng có cùng tỉ số kép với cùng ba điểm hoặc ba đường thẳng thì trùng nhau.
:::

::: proof
(a) Nếu $D = B$ thì giá trị là $0$. Với $D \ne B$, giá trị là $r(C)/r(D)$, và $r(C) \ne 0$ vì $C \ne A$. Vậy ta cần $r(D) = r(C)/k$, với $k \ne 0$. Theo @prop:rax-signed-ratio, $r$ nhận mọi giá trị trừ $-1$, và nhận mỗi giá trị đúng một lần. Vậy có đúng một điểm $D$ như thế, trừ khi $r(C)/k = -1$, tức là $k = -r(C) = \overline{AC}/\overline{BC} = \lambda$. Giá trị $1$ ứng với $D = C$, và ta luôn có $D \ne A$.

(b) Cho $m$ là một đường thẳng song song với $a$ và không đi qua $P$. Đường thẳng $m$ không song song với $b$ và cũng không song song với $c$, nên nó cắt $b$ và $c$ lần lượt tại $B$ và $C$, và $B \ne C$. Mỗi đường thẳng $d \ne a$ đi qua $P$ cắt $m$ tại một điểm $D$, và mỗi điểm của $m$ nằm trên đúng một đường thẳng như thế. Nếu $d$ khác $b$ và $c$ thì $(a, b; c, d) = (\infty, B; C, D) = \overline{BD}/\overline{BC}$ theo @thm:plh-perspectivity (b). Với $d = b$ và $d = c$, @eq:plh-pencil cho $0$ và $1$, và $\overline{BD}/\overline{BC}$ cũng có các giá trị đó. Với mỗi $k$, có đúng một điểm $D$ của $m$ sao cho $\overline{BD} = k \, \overline{BC}$. Giá trị $0$ ứng với $D = B$ và giá trị $1$ ứng với $D = C$.

(c) Gọi $t_A$ là tiếp tuyến tại $A$, khi đó $(A, B; C, D)_\Gamma = (t_A, AB; AC, AD)$ với mỗi điểm thứ tư $D$. Theo (b), có đúng một đường thẳng $d \ne t_A$ đi qua $A$ sao cho $(t_A, AB; AC, d) = k$, và $d$ khác $AB$ và $AC$. Theo @thm:cir-tangent-radius (b), mọi tiếp tuyến tại $A$ đều vuông góc với $OA$, trong đó $O$ là tâm của $\Gamma$. Vậy $t_A$ là tiếp tuyến duy nhất tại $A$, nên $d$ không phải là tiếp tuyến, và $d$ cắt $\Gamma$ tại một điểm thứ hai $D$ (@def:cir-tangent). Điểm $D$ này khác $B$ và $C$, và có giá trị $k$. Nếu một điểm $D'$ cũng có giá trị $k$ thì đường thẳng $AD'$ có cùng tỉ số kép, nên $AD' = d$ và $D' = D$. Các giá trị $0$ và $1$ chỉ ứng với hai đường thẳng $AB$ và $AC$.
:::

Giá trị bị loại $\lambda$ trong (a) ứng với $\infty$. Vậy nếu ta chấp nhận cả $\infty$ thì trên một đường thẳng, mỗi giá trị trừ $0$ và $1$ cũng cho đúng một điểm thứ tư mới.

::: check chk:plh-cross-ratio

1. Các điểm $A$, $B$, $C$, $D$ có tọa độ $0$, $1$, $2$, $3$ trên một đường thẳng. Tính $(A, B; C, D)$ và $(A, B; D, C)$.
2. Với cùng các điểm $A$, $B$, $C$ đó, giá trị nào của $(A, B; C, D)$ không ứng với điểm $D \ne A$ nào?
3. Bốn đường thẳng đi qua $P$ có góc nghiêng $0^\circ$, $90^\circ$, $45^\circ$ và $135^\circ$. Tính tỉ số kép của chúng.
4. Bốn điểm nằm trên một đường tròn theo thứ tự vòng quanh $A$, $B$, $C$, $D$. Số nào trong hai số $(A, B; C, D)_\Gamma$ và $(A, C; B, D)_\Gamma$ là số âm?
:::
