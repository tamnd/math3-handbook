---
title: "Phép quay và phép đồng dạng xoắn"
source: content/G24-olympiad-geometry/08-complex-coordinates/04-cxg-similar.md
source_hash: "d873e86f"
translator: agent
reviewed_by: ""
---

Phép quay, phép vị tự và phép đồng dạng xoắn có dạng $z \mapsto \alpha z + \beta$. Chương 6 tìm tâm của một phép đồng dạng xoắn trên hai đường tròn (@thm:hmt-spiral-centre). Ở đây tâm được cho bởi một thương. Chương 2 của G2 nghiên cứu đầy đủ các phép biến hình này (@sec:ipl-similarities), và ta chỉ chứng minh những gì ta cần.

## Tâm của một phép đồng dạng

::: theorem thm:cxg-similarity-centre (Tâm của một phép đồng dạng) {lean="none: G24 không viết Lean"}
Cho $f(z) = \alpha z + \beta$ với $\alpha \ne 0$.

(a) Nếu $\alpha \ne 1$ thì $f$ giữ nguyên đúng một điểm, đó là điểm $o = \beta/(1 - \alpha)$, và $f(z) = o + \alpha(z - o)$. Vậy $f$ là phép đồng dạng xoắn có tâm $O$, có tỉ số đồng dạng $\lvert\alpha\rvert$ và có góc là một acgumen của $\alpha$.

(b) Nếu $\alpha = 1$ thì $f$ là phép tịnh tiến theo $\beta$.

(c) Cho $A \ne B$ và $A' \ne B'$. Có đúng một phép biến hình $z \mapsto \alpha z + \beta$ biến $A$ thành $A'$ và $B$ thành $B'$. Nó có $\alpha = (b' - a')/(b - a)$, và nó là một phép tịnh tiến khi và chỉ khi $b' - a' = b - a$.
:::

::: proof
(a) Phương trình $f(z) = z$ là $(1 - \alpha)z = \beta$, và nó có nghiệm duy nhất $o$. Vì $\beta = o - \alpha o$ nên $f(z) = \alpha z + o - \alpha o = o + \alpha(z - o)$. Đây là @def:hmt-spiral với $w = \alpha \ne 1$.

(b) Ở đây $f(z) = z + \beta$.

(c) Các điều kiện là $\alpha a + \beta = a'$ và $\alpha b + \beta = b'$. Trừ hai đẳng thức cho nhau, ta được $\alpha(b - a) = b' - a'$, nên $\alpha$ là thương trong phát biểu, và nó khác 0. Khi đó $\beta = a' - \alpha a$, nên phép biến hình là duy nhất, và phép biến hình này thỏa mãn cả hai điều kiện. Theo (b), nó là một phép tịnh tiến khi và chỉ khi $\alpha = 1$.
:::

Điểm được giữ nguyên trong phần (a) cũng có trong @prop:ipl-complex-form của G2. Trong (a), với $\lvert\alpha\rvert = 1$, phép biến hình là một phép quay, và với $\alpha \ne 1$ là số thực, nó là một phép vị tự.

## Hai tam giác đồng dạng

Trong Chương 6, hai tam giác được gọi là *đồng dạng cùng hướng* khi $(c' - a')/(b' - a') = (c - a)/(b - a)$ (@eq:hmt-same-sense). Mệnh đề tiếp theo viết điều kiện này không có phân số và bổ sung trường hợp hai tam giác ngược hướng.

::: proposition prop:cxg-similar-triangles (Hai tam giác đồng dạng) {lean="none: G24 không viết Lean"}
Cho $ABC$ và $A'B'C'$ là hai tam giác.

(a) Hai tam giác đồng dạng cùng hướng khi và chỉ khi
$$ a(b' - c') + b(c' - a') + c(a' - b') = 0 . $$

(b) Hai tam giác đồng dạng, với $A$, $B$, $C$ lần lượt tương ứng với $A'$, $B'$, $C'$, khi và chỉ khi đẳng thức của (a) đúng với $a'$, $b'$, $c'$ hoặc với $\overline{a'}$, $\overline{b'}$, $\overline{c'}$. Trong trường hợp thứ hai, hai tam giác chạy ngược chiều nhau.
:::

::: proof
(a) Khai triển, ta thấy vế trái là $(b - a)(c' - a') - (c - a)(b' - a')$. Chia cho $(b - a)(b' - a') \ne 0$.

(b) Đặt $q = (c - a)/(b - a)$ và $q' = (c' - a')/(b' - a')$. Giả sử hai tam giác đồng dạng. Khi đó $\lvert q' \rvert = \lvert A'C' \rvert / \lvert A'B' \rvert = \lvert AC \rvert / \lvert AB \rvert = \lvert q \rvert$. Gọi $\theta$ và $\theta'$ lần lượt là acgumen của $q$ và $q'$ trong $(-180^\circ, 180^\circ)$. Theo @prop:cxg-angle (d) tại đỉnh $A$, $\lvert\theta'\rvert = \angle B'A'C' = \angle BAC = \lvert\theta\rvert$. Vậy $q' = q$ hoặc $q' = \overline{q}$. Khả năng thứ nhất là (a). Khả năng thứ hai có nghĩa là $\overline{q'} = q$, tức là đẳng thức của (a) với các số phức liên hợp. Ngược lại, nếu đẳng thức của (a) đúng với $a'$, $b'$, $c'$ thì hai tam giác đồng dạng theo @sec:hmt-same-sense. Phép biến hình $z \mapsto \overline{z}$ là phép đối xứng qua trục thực. Nó giữ nguyên độ dài và góc nhưng đảo chiều, vì nó đổi dấu của $pv - qu$ trong @def:dan-orientation. Vậy nếu đẳng thức của (a) đúng với các số phức liên hợp thì hai tam giác đồng dạng và chạy ngược chiều nhau.
:::

## Tam giác đều

Đặt $\omega = \cos 120^\circ + i\sin 120^\circ = e^{i120^\circ}$, như trong @prop:uni-equilateral. Đây là @eq:uni-omega với $n = 3$. Khi đó $\omega^3 = 1$, $1 + \omega + \omega^2 = 0$ và $\overline{\omega} = \omega^2$. S23 chứng minh @prop:uni-equilateral cho $a \ne b$. Ta bổ sung trường hợp các điểm trùng nhau và trường hợp chiều ngược lại.

::: proposition prop:cxg-equilateral (Tam giác đều) {lean="none: G24 không viết Lean"}
Cho $a$, $b$, $c$ là các số phức.

(a) Ta có $a + \omega b + \omega^2 c = 0$ khi và chỉ khi $a = b = c$, hoặc $A$, $B$, $C$ tạo thành một tam giác đều theo thứ tự ngược chiều kim đồng hồ.

(b) Ta có $a + \omega^2 b + \omega c = 0$ khi và chỉ khi $a = b = c$, hoặc $A$, $B$, $C$ tạo thành một tam giác đều theo chiều kim đồng hồ.
:::

::: proof
(a) Nhân đẳng thức với $\omega$, ta được $c + \omega a + \omega^2 b = 0$, tức là cùng đẳng thức đó cho $c$, $a$, $b$. Vì vậy, nếu có hai số bằng nhau thì ta có thể coi hai số đó là $a = b$. Khi đó đẳng thức là $(1 + \omega)a + \omega^2 c = \omega^2(c - a) = 0$, nên $c = a$. Ngược lại, $a = b = c$ cho $a(1 + \omega + \omega^2) = 0$. Bây giờ xét trường hợp $a$, $b$, $c$ khác nhau. Với $1 + \omega = -\omega^2$, đẳng thức trở thành $c - b = \omega(b - a)$, tức là
$$ \frac{c - b}{a - b} = -\omega = e^{-i60^\circ} . $$
Nếu điều này đúng thì $\lvert BC \rvert = \lvert BA \rvert$, và theo @prop:cxg-angle (d), $\angle ABC = 60^\circ$ và $A$, $B$, $C$ chạy ngược chiều kim đồng hồ. Một tam giác cân có góc ở đỉnh bằng $60^\circ$ là tam giác đều. Ngược lại, với một tam giác đều theo thứ tự ngược chiều kim đồng hồ, thương có môđun 1 và acgumen $-60^\circ$ theo @prop:cxg-angle (d), nên nó bằng $e^{-i60^\circ}$.

(b) Lấy liên hợp hai vế của đẳng thức, ta được $\overline{a} + \omega\overline{b} + \omega^2\overline{c} = 0$. Phép đối xứng qua trục thực đảo chiều, nên khi áp dụng (a) cho các số phức liên hợp, ta được (b).
:::

## Định lý Napoleon

::: theorem thm:cxg-napoleon (Định lý Napoleon) {lean="none: định lý Napoleon không có trong Mathlib (mới)"}
Cho $A$, $B$, $C$ là ba điểm khác nhau. Gọi $X$, $Y$, $Z$ là các điểm sao cho mỗi bộ ba $B, X, C$ và $C, Y, A$ và $A, Z, B$ tạo thành một tam giác đều theo thứ tự ngược chiều kim đồng hồ, và gọi $P$, $Q$, $R$ lần lượt là tâm của ba tam giác này. Gọi $G$ là trọng tâm của $A$, $B$, $C$.

(a) Hoặc $P$, $Q$, $R$ tạo thành một tam giác đều theo thứ tự ngược chiều kim đồng hồ có tâm $G$, hoặc $P = Q = R = G$.

(b) Ta có $P = Q = R$ khi và chỉ khi $A$, $B$, $C$ tạo thành một tam giác đều theo chiều kim đồng hồ.

(c) Giả sử $A$, $B$, $C$ chạy ngược chiều kim đồng hồ. Khi đó $X$ và $A$ nằm khác phía đối với đường thẳng $BC$, $Y$ và $B$ nằm khác phía đối với $CA$, còn $Z$ và $C$ nằm khác phía đối với $AB$. Nếu $A$, $B$, $C$ chạy theo chiều kim đồng hồ thì hai điểm trong mỗi cặp này nằm cùng phía.

Kết quả tương tự đúng khi ta đổi chỗ “theo chiều kim đồng hồ” và “ngược chiều kim đồng hồ” ở mọi chỗ.
:::

::: proof
Theo @prop:cxg-equilateral (a), $b + \omega x + \omega^2 c = 0$, nên $x = -\omega^2 b - \omega c$, và
$$ p = \tfrac13(b + c + x) = \tfrac13\bigl((1 - \omega^2)b + (1 - \omega)c\bigr) . $$
Theo cùng cách đó, $q = \tfrac13\bigl((1 - \omega^2)c + (1 - \omega)a\bigr)$ và $r = \tfrac13\bigl((1 - \omega^2)a + (1 - \omega)b\bigr)$.

(a) Trong $p + \omega q + \omega^2 r$, hệ số của $a$ là $\tfrac13\bigl(\omega(1 - \omega) + \omega^2(1 - \omega^2)\bigr) = \tfrac13(\omega - \omega^4) = 0$. Tương tự, các hệ số của $b$ và $c$ là $\tfrac13(1 - \omega^3) = 0$. Vậy $p + \omega q + \omega^2 r = 0$, và @prop:cxg-equilateral (a) cho hai trường hợp. Ngoài ra $p + q + r = \tfrac13(2 - \omega - \omega^2)(a + b + c) = a + b + c$, nên trọng tâm của $P$, $Q$, $R$ là $G$, và trọng tâm là tâm của một tam giác đều.

(b) Cũng phép tính đó cho $p + \omega^2 q + \omega r = -(a + \omega^2 b + \omega c)$. Nếu $P = Q = R$ thì vế trái là $p(1 + \omega + \omega^2) = 0$. Vậy $a + \omega^2 b + \omega c = 0$, và theo @prop:cxg-equilateral (b), $A$, $B$, $C$ tạo thành một tam giác đều theo chiều kim đồng hồ. Ngược lại, giả sử điều này đúng. Khi đó $p + \omega q + \omega^2 r = 0 = p + \omega^2 q + \omega r$. Trừ hai đẳng thức cho nhau, ta được $(\omega - \omega^2)(q - r) = 0$, nên $q = r$, và khi đó $p = -(\omega + \omega^2)q = q$.

(c) Các điểm $B, X, C$ chạy ngược chiều kim đồng hồ, nên $B, C, X$ chạy theo chiều kim đồng hồ (@lem:dan-orientation (a)). Các điểm $B, C, A$ chạy cùng chiều với $A, B, C$. Vậy $X$ và $A$ nằm khác phía đối với $BC$ khi và chỉ khi $A$, $B$, $C$ chạy ngược chiều kim đồng hồ (@lem:dan-orientation (b)). Với $Y$ và $Z$ cũng vậy.

Với chiều còn lại, ta áp dụng định lý cho các điểm liên hợp, như trong chứng minh của @prop:cxg-equilateral (b).
:::

Với một tam giác có $A$, $B$, $C$ chạy ngược chiều kim đồng hồ, (c) nói rằng định lý dựng các tam giác đều ở bên ngoài, và theo (b), tâm của chúng không bao giờ trùng nhau tại một điểm. Khi ta đổi chỗ hai chiều, mỗi tam giác đều nằm cùng phía với $ABC$ đối với đường thẳng chứa cạnh của nó. Tâm của ba tam giác này tạo thành tam giác Napoleon trong, và tam giác này chỉ là một điểm khi và chỉ khi $ABC$ đều (@fig:cxg-napoleon). Điều này trả lời câu hỏi mở đầu chương, và trường hợp các tam giác đều nằm bên ngoài là @exr:uni-napoleon của S23.

::: figure fig:cxg-napoleon {fig=g24-cxg-napoleon width=0.95}
Bên trái: các tam giác đều bên ngoài $ABC$ và tam giác Napoleon ngoài $PQR$ tạo bởi các tâm của chúng. Bên phải: các tam giác đều nằm cùng phía với $ABC$ và tam giác Napoleon trong $P'Q'R'$, nhỏ hơn và chạy theo chiều ngược lại. Cả hai tam giác nét đứt đều có tâm $G$, chấm đen trong hình.
:::

::: check chk:cxg-similar
1. Tìm tâm, tỉ số đồng dạng và góc của $f(z) = iz + 1 + i$.
2. Ba điểm $0$, $1$, $e^{i60^\circ}$ có tạo thành một tam giác đều theo thứ tự ngược chiều kim đồng hồ không? Kiểm tra bằng @prop:cxg-equilateral.
3. Cho $ABC$ là tam giác đều theo chiều kim đồng hồ. Các tâm $P$, $Q$, $R$ của @thm:cxg-napoleon nằm ở đâu?
:::
