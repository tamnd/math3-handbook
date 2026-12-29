---
title: "Góc định hướng của các đường thẳng"
source: content/G24-olympiad-geometry/01-directed-angles/02-dan-lines.md
source_hash: "12a91433"
translator: agent
reviewed_by: ""
---

Trong @ex:dan-bhc, kết quả là $180^\circ - \angle A$ với một tam giác nhọn, và là $\angle A$ khi góc tại $B$ tù. Hai kết quả khác nhau vì hai đường thẳng cắt nhau tạo thành hai góc, $x$ và $180^\circ - x$. Góc $\angle BHC$ ở phổ thông chọn một trong hai góc đó nhờ hình vẽ. Bây giờ ta đo góc từ một đường thẳng đến một đường thẳng khác, có tính đến chiều quay, và bỏ qua các bội của $180^\circ$. Khi đó một công thức duy nhất đúng cho mọi hình vẽ.

Ta viết $x \equiv y$ khi $x - y$ là một bội của $180^\circ$, và đọc $\equiv$ là “đồng dư với”. Bạn có thể cộng và trừ các đồng dư thức như thế, và nhân chúng với số nguyên. Bạn không được chia chúng cho 2, như @pit:dan-halving cho thấy. Ta cố định hệ tọa độ như trong S19: phép quay góc $90^\circ$ ngược chiều kim đồng hồ đưa chiều dương của trục $x$ đến chiều dương của trục $y$. Ta viết $P(\theta) = (\cos\theta, \sin\theta)$, như trong @def:uci-sin-cos.

## Định nghĩa

::: definition def:dan-directed-angle (Góc định hướng) {lean="none: G24 không viết Lean; Mathlib có góc định hướng của hai vectơ, và góc định hướng của hai đường thẳng là hai lần góc đó"}
Cho $\ell$ và $m$ là hai đường thẳng có góc nghiêng $\alpha$ và $\beta$ (@def:uci-inclination). **Góc định hướng** từ $\ell$ đến $m$ là $\measuredangle(\ell, m) = \beta - \alpha$, lấy theo môđun $180^\circ$, tức là sai khác một bội của $180^\circ$. Với các điểm $A \ne B$ và $C \ne B$, ta viết $\measuredangle ABC = \measuredangle(BA, BC)$.
:::

Vậy $\measuredangle(\ell, m)$ là góc mà $\ell$ phải quay ngược chiều kim đồng hồ để trở thành song song với $m$ (@fig:dan-turn). Phép quay góc $180^\circ$ đưa một đường thẳng về chính nó, nên chỉ có góc theo môđun $180^\circ$ là có nghĩa. Trong $\measuredangle ABC$, thứ tự các chữ cái là quan trọng: ta quay từ đường thẳng $BA$ đến đường thẳng $BC$. Chẳng hạn, cho $A = (1, 0)$, $B = (0, 0)$ và $C = (1, 1)$. Đường thẳng $BA$ có góc nghiêng $0^\circ$ và $BC$ có góc nghiêng $45^\circ$. Vậy $\measuredangle ABC = 45^\circ$ và $\measuredangle CBA = -45^\circ \equiv 135^\circ$.

::: figure fig:dan-turn {fig=g24-dan-turn width=0.85}
Hai góc định hướng của hai đường thẳng. Đường thẳng $\ell$ quay ngược chiều kim đồng hồ một góc $\measuredangle(\ell, m)$ để trở thành song song với $m$, còn $m$ quay một góc $\measuredangle(m, \ell)$ để trở thành song song với $\ell$. Tổng của hai góc này bằng $180^\circ$.
:::

Bổ đề sau nối định nghĩa với phương của đường thẳng, và cho thấy cách chọn hệ tọa độ không quan trọng. Khi đọc lần đầu, bạn có thể bỏ qua chứng minh của @lem:dan-direction và @lem:dan-orientation. Hãy trở lại với chúng sau @sec:dan-one-proof.

::: lemma lem:dan-direction (Phương và hệ tọa độ) {lean="none: G24 không viết Lean; bổ đề là một phép tính với các công thức cộng"}
(a) Một đường thẳng $\ell$ có góc nghiêng $\alpha$ gồm các điểm $Q + tP(\alpha)$, trong đó $Q$ là một điểm của $\ell$ và $t$ chạy qua các số thực. Nếu $\ell$ chứa hai điểm $Q$ và $Q + P(\theta)$ thì $\alpha \equiv \theta$.

(b) Nếu ta dời gốc tọa độ và quay các trục thì mỗi góc định hướng giữ nguyên giá trị.
:::

::: proof
(a) Theo @def:uci-inclination, đường thẳng đi qua gốc tọa độ $O$ và $P(\alpha)$ song song hoặc trùng với $\ell$. Một đường thẳng đi qua $Q$ và có cùng hệ số góc đó, hoặc thẳng đứng khi $\cos\alpha = 0$, chính là $\ell$ (@thm:ppl-parallel), nên $\ell$ gồm các điểm $Q + tP(\alpha)$. Nếu $Q + P(\theta)$ nằm trên $\ell$ thì $P(\theta) = tP(\alpha)$ với một số $t$ nào đó, và $t = \pm 1$ vì cả hai điểm nằm trên đường tròn đơn vị. Mà $-P(\alpha) = P(\alpha + 180^\circ)$ theo @thm:uci-symmetry (c). Vậy $\theta$ có cùng cạnh cuối với $\alpha$ hoặc với $\alpha + 180^\circ$, và $\theta \equiv \alpha$ theo @prop:uci-coterminal.

(b) Dời gốc tọa độ không làm thay đổi phương nào. Quay các trục một góc $\varphi$. Các trục mới có các vectơ đơn vị $e_1 = P(\varphi)$ và $e_2 = P(\varphi + 90^\circ) = (-\sin\varphi, \cos\varphi)$ (@prop:uci-quarter). Đó là hai vectơ đơn vị vuông góc với nhau, nên các tọa độ mới của một vectơ $v$ là $v \cdot e_1$ và $v \cdot e_2$. Với $v = P(\theta)$, @thm:afm-addition cho
$$ v \cdot e_1 = \cos(\theta - \varphi), \qquad v \cdot e_2 = \sin(\theta - \varphi). $$
Theo (a), mỗi góc nghiêng thay đổi một lượng $-\varphi$ theo môđun $180^\circ$, còn các hiệu của chúng giữ nguyên.
:::

## Bốn quy tắc

::: proposition prop:dan-laws (Các quy tắc của góc định hướng) {lean="none: G24 không viết Lean; các quy tắc là những phép tính với góc nghiêng"}
Với mọi đường thẳng $\ell$, $m$ và $n$:

(i) $\measuredangle(\ell, m) \equiv -\measuredangle(m, \ell)$;

(ii) $\measuredangle(\ell, m) + \measuredangle(m, n) \equiv \measuredangle(\ell, n)$;

(iii) $\measuredangle(\ell, m) \equiv 0$ khi và chỉ khi $\ell$ và $m$ song song hoặc trùng nhau;

(iv) $\measuredangle(\ell, m) \equiv 90^\circ$ khi và chỉ khi $\ell \perp m$.
:::

::: proof
Gọi $\alpha$, $\beta$ và $\gamma$ là góc nghiêng của $\ell$, $m$ và $n$. Khi đó (i) là $\beta - \alpha = -(\alpha - \beta)$, và (ii) là $(\beta - \alpha) + (\gamma - \beta) = \gamma - \alpha$.

(iii) Cả hai góc thuộc $[0^\circ, 180^\circ)$, nên $\beta - \alpha \equiv 0$ khi và chỉ khi $\alpha = \beta$. Nếu $\alpha = \beta = 90^\circ$ thì cả hai đường thẳng đều thẳng đứng, và hai đường thẳng thẳng đứng thì song song hoặc trùng nhau. Nếu $\alpha = \beta \ne 90^\circ$ thì cả hai hệ số góc bằng $\tan\alpha$ (@prop:uci-slope), và hai đường thẳng song song hoặc trùng nhau theo @thm:ppl-parallel. Ngược lại, giả sử $\ell$ và $m$ song song hoặc trùng nhau. Một đường thẳng không thẳng đứng cắt mọi đường thẳng thẳng đứng. Vì vậy, hoặc cả hai đều thẳng đứng và $\alpha = \beta = 90^\circ$, hoặc cả hai có cùng hệ số góc $k$ theo @thm:ppl-parallel. Trong trường hợp thứ hai, vectơ đơn vị $(1, k)/\sqrt{1 + k^2}$ là $P(\theta)$ với một góc $\theta$ nào đó (@prop:uci-point). Mỗi đường thẳng này, cùng với mỗi điểm $Q$ của nó, chứa cả điểm $Q + P(\theta)$, nên @lem:dan-direction (a) cho $\alpha \equiv \theta \equiv \beta$, và do đó $\alpha = \beta$.

(iv) Theo @lem:dan-direction (a), hai đường thẳng có phương của $P(\alpha)$ và $P(\beta)$, và $P(\alpha) \cdot P(\beta) = \cos(\beta - \alpha)$ theo @thm:afm-addition. Theo @cor:dot-perpendicular, $\ell \perp m$ khi và chỉ khi $\cos(\beta - \alpha) = 0$. Côsin chỉ bằng 0 tại các góc có cùng cạnh cuối với $90^\circ$ hoặc $270^\circ$, tức là khi $\beta - \alpha \equiv 90^\circ$.
:::

Quy tắc (ii) là quy tắc cộng góc: quay từ $\ell$ đến $m$, rồi từ $m$ đến $n$, chính là quay từ $\ell$ đến $n$. Viết với ba chữ cái, (ii) là $\measuredangle ABC + \measuredangle CBD \equiv \measuredangle ABD$ với mọi điểm $A$, $C$, $D$ khác $B$.

Ứng dụng đầu tiên của các quy tắc là một tiêu chuẩn để ba điểm thẳng hàng.

::: corollary cor:dan-collinear (Ba điểm thẳng hàng) {lean="none: G24 không viết Lean; hệ quả được suy ra từ các quy tắc (ii) và (iii)"}
Cho $P$, $A$ và $B$ là các điểm với $A \ne P$ và $B \ne P$, và cho $\ell$ là một đường thẳng. Khi đó $P$, $A$ và $B$ thẳng hàng khi và chỉ khi $\measuredangle(PA, PB) \equiv 0$, và cũng khi và chỉ khi $\measuredangle(PA, \ell) \equiv \measuredangle(PB, \ell)$. Đặc biệt, với một điểm $X \ne P$, chúng thẳng hàng khi và chỉ khi $\measuredangle APX \equiv \measuredangle BPX$.
:::

::: proof
Theo (i) và (ii), $\measuredangle(PA, \ell) - \measuredangle(PB, \ell) \equiv \measuredangle(PA, PB)$. Theo (iii), góc này $\equiv 0$ khi và chỉ khi hai đường thẳng $PA$ và $PB$ song song hoặc trùng nhau. Chúng có điểm chung $P$, nên điều này xảy ra khi và chỉ khi chúng trùng nhau, tức là khi $B$ nằm trên đường thẳng $PA$.
:::

## Góc định hướng và góc thông thường

Để so sánh $\measuredangle ABC$ với $\angle ABC$, ta cần biết ba điểm chạy theo chiều nào (@fig:dan-abc).

::: definition def:dan-orientation (Chiều của ba điểm) {lean="none: G24 không viết Lean; chiều là dấu của một định thức lập từ các tọa độ"}
Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng, và cho $p$, $q$, $u$ và $v$ như trong @prop:cop-triangle-area. Các điểm $A$, $B$, $C$ chạy *ngược chiều kim đồng hồ* khi $pv - qu > 0$, và chạy *theo chiều kim đồng hồ* khi $pv - qu < 0$.
:::

Số $pv - qu$ khác 0, vì tam giác có diện tích dương. Nó giữ nguyên giá trị khi ta quay các trục như trong @lem:dan-direction (b): các tọa độ mới $(p', q')$ là $(p\cos\varphi + q\sin\varphi, -p\sin\varphi + q\cos\varphi)$, điều tương tự đúng với $(u', v')$, và $p'v' - q'u' = (pv - qu)(\cos^2\varphi + \sin^2\varphi) = pv - qu$.

::: lemma lem:dan-orientation (Các tính chất về chiều) {lean="none: G24 không viết Lean; các tính chất là những phép tính với dấu của pv trừ qu"}
Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng.

(a) Các điểm $B$, $C$, $A$ chạy cùng chiều với $A$, $B$, $C$, còn các điểm $B$, $A$, $C$ chạy ngược chiều với chúng.

(b) Hai điểm $X$ và $Y$ không nằm trên đường thẳng $AB$ thì nằm cùng phía đối với nó khi và chỉ khi $A$, $B$, $X$ và $A$, $B$, $Y$ chạy cùng chiều.
:::

::: proof
Viết $[U, V] = U_x V_y - U_y V_x$ với hai vectơ $U$ và $V$. Khi đó $pv - qu = [B - A, C - A]$. Biểu thức $[U, V]$ đổi dấu khi $U$ và $V$ đổi chỗ cho nhau, và $[U, V + tU] = [U, V]$.

(a) $[C - B, A - B] = [(C - A) - (B - A), -(B - A)] = [B - A, C - A]$, và $[A - B, C - B] = [-(B - A), (C - A) - (B - A)] = -[B - A, C - A]$.

(b) Đặt $f(P) = [B - A, P - A]$. Khi đó $f(P) = 0$ khi và chỉ khi $P$ nằm trên đường thẳng $AB$, và $f(X + t(Y - X)) = (1 - t)f(X) + tf(Y)$. Nếu $f(X)$ và $f(Y)$ cùng dấu thì $f$ khác 0 trên đoạn thẳng $XY$, nên đoạn thẳng này không cắt $AB$. Khi đó $X$ và $Y$ nằm cùng phía theo Tiên đề 3 (b) của @def:prf-axiom-plane. Nếu hai giá trị đó trái dấu thì $f$ bằng 0 tại $t = f(X)/(f(X) - f(Y))$, và số này nằm giữa 0 và 1. Vậy đoạn thẳng cắt $AB$, và $X$, $Y$ nằm khác phía theo Tiên đề 3 (a).
:::

::: figure fig:dan-abc {fig=g24-dan-abc width=0.85}
Hai chiều của ba điểm. Trong (a), các điểm $A$, $B$, $C$ chạy theo chiều kim đồng hồ, và $\measuredangle ABC \equiv \angle ABC$. Trong (b), chúng chạy ngược chiều kim đồng hồ, và $\measuredangle ABC \equiv -\angle ABC$.
:::

::: proposition prop:dan-signed (Góc định hướng và góc thông thường) {lean="none: G24 không viết Lean; chứng minh so sánh tích vô hướng và định thức của hai vectơ"}
Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng. Nếu chúng chạy theo chiều kim đồng hồ thì $\measuredangle ABC \equiv \angle ABC$. Nếu chúng chạy ngược chiều kim đồng hồ thì $\measuredangle ABC \equiv -\angle ABC$.
:::

::: proof
Theo @prop:uci-point, có các góc $a$ và $c$ với $A - B = \lvert BA \rvert P(a)$ và $C - B = \lvert BC \rvert P(c)$, và theo @lem:dan-direction (a), $\measuredangle ABC \equiv c - a$. Gọi $\gamma$ là góc thuộc $[0^\circ, 360^\circ)$ có cùng cạnh cuối với $c - a$. Theo @thm:afm-addition,
$$ (A - B) \cdot (C - B) = \lvert BA \rvert \lvert BC \rvert \cos\gamma, \qquad [A - B, C - B] = \lvert BA \rvert \lvert BC \rvert \sin\gamma . $$
Biểu thức thứ hai bằng $-[B - A, C - A]$ theo (a) của @lem:dan-orientation, nên nó khác 0, và $\gamma \ne 0^\circ, 180^\circ$. Theo @thm:dot-cosine, tích vô hướng cũng bằng $\lvert BA \rvert \lvert BC \rvert \cos\angle ABC$.

Nếu $0^\circ < \gamma < 180^\circ$ thì $\sin\gamma > 0$, nên $[B - A, C - A] < 0$ và ba điểm chạy theo chiều kim đồng hồ. Cả $\gamma$ và $\angle ABC$ nằm giữa $0^\circ$ và $180^\circ$ và có cùng côsin, nên $\angle ABC = \gamma \equiv \measuredangle ABC$ theo @prop:law-cosine-fixes. Nếu $180^\circ < \gamma < 360^\circ$ thì $\sin\gamma < 0$ và ba điểm chạy ngược chiều kim đồng hồ. Khi đó $\cos(360^\circ - \gamma) = \cos\gamma$ theo @thm:uci-symmetry (a), nên $\angle ABC = 360^\circ - \gamma \equiv -\measuredangle ABC$.
:::

Vì sao theo chiều kim đồng hồ lại ứng với dấu cộng? Hãy đứng tại $B$. Khi $A$, $B$, $C$ chạy theo chiều kim đồng hồ, phép quay ngắn hơn từ tia $BA$ đến tia $BC$ là phép quay ngược chiều kim đồng hồ, nên góc của nó được tính là dương.

## Tam giác, tam giác cân, phép đối xứng

::: proposition prop:dan-triangle-sum (Tổng trong một tam giác) {lean="none: G24 không viết Lean; tổng này được suy ra từ các quy tắc (ii) và (iii)"}
Với ba điểm khác nhau $A$, $B$ và $C$,
$$ \measuredangle ABC + \measuredangle BCA + \measuredangle CAB \equiv 0 . $$
:::

::: proof
Tổng đó là $\measuredangle(AB, BC) + \measuredangle(BC, CA) + \measuredangle(CA, AB)$. Dùng (ii) hai lần rồi dùng (iii), ta thấy nó bằng $\measuredangle(AB, AB) \equiv 0$.
:::

::: proposition prop:dan-isosceles (Tam giác cân) {lean="none: G24 không viết Lean; mệnh đề kết hợp góc có dấu với dấu hiệu nhận biết tam giác cân ở phổ thông"}
Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng. Khi đó $\lvert AB \rvert = \lvert AC \rvert$ khi và chỉ khi $\measuredangle ABC \equiv \measuredangle BCA$.
:::

::: proof
Hai bộ ba $A, B, C$ và $B, C, A$ chạy cùng chiều (@lem:dan-orientation (a)). Vậy @prop:dan-signed cho $\measuredangle ABC \equiv s\angle B$ và $\measuredangle BCA \equiv s\angle C$ với cùng một dấu $s = \pm 1$. Hiệu $\angle B - \angle C$ lớn hơn $-180^\circ$ và nhỏ hơn $180^\circ$, nên nó $\equiv 0$ khi và chỉ khi $\angle B = \angle C$. Theo @cor:iso-iff, điều này xảy ra khi và chỉ khi $\lvert AB \rvert = \lvert AC \rvert$.
:::

::: proposition prop:dan-reflection (Phép đối xứng đổi dấu góc) {lean="none: G24 không viết Lean; chứng minh là một phép tính trong hệ tọa độ có một trục là trục đối xứng"}
Cho $\sigma$ là phép đối xứng qua đường thẳng $s$ có góc nghiêng $\lambda$.

(a) Ảnh của một đường thẳng có góc nghiêng $\theta$ có góc nghiêng $\equiv 2\lambda - \theta$.

(b) Với mọi đường thẳng $\ell$ và $m$, $\measuredangle(\sigma(\ell), \sigma(m)) \equiv -\measuredangle(\ell, m)$.
:::

::: proof
(a) Đặt gốc tọa độ trên $s$ và quay các trục một góc $\lambda$, để $s$ là trục $x$ mới. Theo chứng minh của @lem:dan-direction (b), đường thẳng đã cho bây giờ có góc nghiêng $\equiv \theta - \lambda$. Theo @def:mov-flip, $\sigma$ biến $(x, y)$ thành $(x, -y)$ trong hệ tọa độ này, nên nó biến các điểm $Q + tP(\theta - \lambda)$ thành các điểm $\sigma(Q) + tP(\lambda - \theta)$, theo @thm:uci-symmetry (a). Ảnh của đường thẳng có góc nghiêng $\equiv \lambda - \theta$ trong hệ mới, và $\equiv 2\lambda - \theta$ trong hệ cũ.

(b) Nếu $\ell$ và $m$ có góc nghiêng $\alpha$ và $\beta$ thì (a) cho $(2\lambda - \beta) - (2\lambda - \alpha) = -(\beta - \alpha)$.
:::

Hai đường phân giác của một góc cho thấy điều mà góc định hướng không làm được.

::: pitfall pit:dan-order (Hai đường phân giác trông như nhau)
Cho $d$ là đường phân giác của góc $\angle BAC$, và $e$ là đường thẳng đi qua $A$ và vuông góc với $d$. Một điểm $D \ne A$ của $d$ nằm bên trong góc thì nằm cùng phía với $C$ đối với $AB$ và cùng phía với $B$ đối với $AC$. Theo @lem:dan-orientation, hai bộ ba $B, A, D$ và $D, A, C$ chạy cùng chiều, nên $\measuredangle(AB, d) \equiv \measuredangle(d, AC)$ theo @prop:dan-signed. Cộng $90^\circ$ vào hai vế, ta cũng được $\measuredangle(AB, e) \equiv \measuredangle(e, AC)$. Đẳng thức $\measuredangle(AB, \ell) \equiv \measuredangle(\ell, AC)$ nói rằng các góc nghiêng thỏa mãn $2\lambda \equiv \beta + \gamma$, và trong các đường thẳng đi qua $A$ nó có đúng hai nghiệm này. Vậy một đẳng thức giữa các góc định hướng không bao giờ phân biệt được đường phân giác trong với đường phân giác ngoài. Khi bài toán cần đường phân giác trong, hãy thêm một lập luận về các phía của đường thẳng.
:::

## Góc tại trực tâm

::: example ex:dan-orthocentre (Trực tâm trong mọi tam giác)
Cho $ABC$ là một tam giác không có góc vuông, và gọi $H$ là trực tâm của nó. Chứng minh rằng $\measuredangle BHC \equiv \measuredangle CAB$. Suy ra rằng $\angle BHC = 180^\circ - \angle A$ khi hai góc tại $B$ và $C$ đều nhọn, và $\angle BHC = \angle A$ khi một trong hai góc đó tù.
:::

Hai đường thẳng $HB$ và $HC$ là hai đường cao, và mỗi đường cao vuông góc với một cạnh. Quy tắc (iv) đổi mỗi góc vuông thành $90^\circ$, còn quy tắc (ii) đưa ta từ đường cao này sang đường cao kia qua hai cạnh tại $A$. Với góc thông thường, ta chỉ cần biết $H$ nằm về phía nào của $BC$.

::: proof
Gọi $h_b$ và $h_c$ là các đường cao kẻ từ $B$ và $C$. Nếu $H = B$ thì $B$ nằm trên $h_c$, nên $AB \perp BC$, và tam giác có góc vuông tại $B$. Vậy $H \ne B$, tương tự $H \ne C$, và $HB = h_b$, $HC = h_c$. Theo (ii) và (iv),
$$ \measuredangle BHC = \measuredangle(h_b, h_c) \equiv \measuredangle(h_b, CA) + \measuredangle(CA, AB) + \measuredangle(AB, h_c) \equiv 90^\circ + \measuredangle CAB + 90^\circ \equiv \measuredangle CAB . $$
Bây giờ lấy hệ tọa độ có gốc tại chân $D$ của đường cao kẻ từ $A$, với $BC$ nằm trên trục $x$. Khi đó $A = (0, a)$ với $a > 0$, $B = (b, 0)$ và $C = (c, 0)$. Đường cao kẻ từ $B$ vuông góc với $C - A = (c, -a)$, và nó cắt đường thẳng $x = 0$ tại $H = (0, -bc/a)$. Theo @lem:dan-foot, $b \ne 0 \ne c$, và $D$ nằm giữa $B$ và $C$ khi và chỉ khi hai góc tại $B$ và $C$ đều nhọn. Trong trường hợp đó $bc < 0$, và $H$ nằm cùng phía với $A$ đối với $BC$. Nếu một trong hai góc tù thì $bc > 0$, và $H$ nằm ở phía bên kia.

Theo @lem:dan-orientation, $C, A, B$ chạy cùng chiều với $A, B, C$ và ngược chiều với $B, A, C$. Trong trường hợp thứ nhất, $B, H, C$ chạy cùng chiều với $B, A, C$, nên theo @prop:dan-signed, đẳng thức trên trở thành $s\angle BHC \equiv -s\angle A$ với $s = \pm 1$. Cả hai góc nằm giữa $0^\circ$ và $180^\circ$, nên $\angle BHC + \angle A = 180^\circ$. Trong trường hợp thứ hai, $B, H, C$ và $C, A, B$ chạy cùng chiều, đẳng thức trở thành $\angle BHC \equiv \angle A$, và hai góc bằng nhau.
:::

::: check chk:dan-lines
1. Đường thẳng $\ell$ có góc nghiêng $150^\circ$, và $m$ có góc nghiêng $40^\circ$. Tìm $\measuredangle(\ell, m)$ và $\measuredangle(m, \ell)$ trong $[0^\circ, 180^\circ)$.
2. Các điểm $A$, $B$, $C$ chạy ngược chiều kim đồng hồ, và $\angle ABC = 35^\circ$. Tìm $\measuredangle ABC$ và $\measuredangle CBA$ trong $[0^\circ, 180^\circ)$.
3. $\measuredangle(\ell, m) \equiv 90^\circ$ có cùng nghĩa với $\measuredangle(m, \ell) \equiv 90^\circ$ không?
:::
