---
title: "Độ dài đại số"
source: content/G24-olympiad-geometry/03-radical-axis/01-rax-directed-lengths.md
source_hash: "3310151c"
translator: agent
reviewed_by: ""
---

S16 chứng minh rằng nếu một đường thẳng đi qua $P$ cắt một đường tròn tại $A$ và $B$ thì $\lvert PA \rvert \cdot \lvert PB \rvert = \lvert \lvert OP \rvert^2 - \rho^2 \rvert$ (@prop:cir-power). Ở đây $O$ và $\rho$ là tâm và bán kính. Giá trị tuyệt đối che mất việc $P$ có nằm giữa $A$ và $B$ hay không, tức là $P$ có nằm bên trong đường tròn hay không. Một tiêu chuẩn để bốn điểm cùng nằm trên một đường tròn cần thông tin này. Chương 1 đã gắn dấu cho góc để bỏ những trường hợp như thế. Mục này gắn dấu cho độ dài dọc theo một đường thẳng.

## Định nghĩa và các quy tắc

Một cái thước trên đường thẳng $\ell$ là một sự tương ứng giữa các điểm của nó và các số thực, như trong Tiên đề 2 của S16 (@def:prf-axiom-ruler). Ta viết $x(P)$ cho số của $P$. Các số tăng theo một chiều dọc theo đường thẳng.

::: definition def:rax-directed-length (Độ dài đại số) {lean="none: G24 không viết Lean"}
Cho $\ell$ là một đường thẳng với một cái thước $x$. Với hai điểm $A$ và $B$ của $\ell$, **độ dài đại số** từ $A$ đến $B$ là số
$$ \overline{AB} = x(B) - x(A) . $$
:::

::: lemma lem:rax-directed-rules (Các quy tắc của độ dài đại số) {lean="none: G24 không viết Lean"}
Cho $A$, $B$, $C$ là các điểm của một đường thẳng $\ell$ với một cái thước.

(a) $\lvert \overline{AB} \rvert = \lvert AB \rvert$, $\overline{BA} = -\overline{AB}$, và $\overline{AA} = 0$.

(b) $\overline{AB} + \overline{BC} = \overline{AC}$.

(c) Nếu ta dùng một cái thước thứ hai trên $\ell$ thì hoặc mọi độ dài đại số giữ nguyên, hoặc mọi độ dài đại số đổi dấu. Vậy tích của hai độ dài đại số trên $\ell$, và tỉ số của hai độ dài đó, không phụ thuộc vào cái thước.

(d) Cho $P$ là một điểm của $\ell$ khác $A$ và $B$, với $A \ne B$. Khi đó $P$ nằm giữa $A$ và $B$ khi và chỉ khi $\overline{PA} \cdot \overline{PB} < 0$.
:::

::: proof
(a) Tiên đề 2 cho $\lvert AB \rvert = \lvert x(B) - x(A) \rvert$. Hai quy tắc còn lại suy ra ngay từ định nghĩa.

(b) $(x(B) - x(A)) + (x(C) - x(B)) = x(C) - x(A)$.

(c) Cho $y$ là cái thước thứ hai. Gọi $E$ và $F$ là các điểm với $x(E) = 0$ và $x(F) = 1$, và đặt $\varepsilon = y(F) - y(E)$. Theo Tiên đề 2, $\varepsilon = 1$ hoặc $\varepsilon = -1$. Với một điểm $P$, đặt $p = x(P)$ và $q = \varepsilon (y(P) - y(E))$. Vì $\varepsilon^2 = 1$, ta có $q - 1 = \varepsilon (y(P) - y(F))$. Tiên đề 2 cho $\lvert q \rvert = \lvert p \rvert$ và $\lvert q - 1 \rvert = \lvert p - 1 \rvert$, nên $q^2 = p^2$ và $q^2 - 2q = p^2 - 2p$, và $q = p$. Vậy $y(P) = \varepsilon x(P) + y(E)$ với mọi $P$, và mỗi độ dài đại số tính theo $y$ bằng $\varepsilon$ lần độ dài đại số tính theo $x$. Trong tích của hai độ dài đại số, thừa số này là $\varepsilon^2 = 1$, còn trong tỉ số thì nó được rút gọn.

(d) Viết $a$, $b$, $p$ cho các số của $A$, $B$, $P$. Tích $(a - p)(b - p)$ âm khi và chỉ khi một thừa số dương và thừa số kia âm, tức là khi $a < p < b$ hoặc $b < p < a$. Theo @prop:prf-between-numbers, điều này xảy ra khi và chỉ khi $P$ nằm giữa $A$ và $B$.
:::

Theo quy tắc (c), tích hay tỉ số của hai độ dài đại số trên một đường thẳng không phụ thuộc vào cái thước. Khi một công thức chỉ chứa những tích và tỉ số như thế, ta không nêu cái thước. Khi công thức chứa một độ dài đại số đứng riêng, như trong @lem:rax-difference, ta nói rõ chiều nào là chiều dương. Các độ dài đại số trên hai đường thẳng cắt nhau không có chiều chung, và ta không bao giờ so sánh chúng.

## Tỉ số đại số

Một điểm $P$ của đường thẳng $AB$ chia đoạn thẳng $AB$ thành hai phần. Tỉ số của hai phần, kèm theo dấu, xác định điểm đó.

::: proposition prop:rax-signed-ratio (Tỉ số đại số) {lean="none: G24 không viết Lean"}
Cho $A \ne B$ là hai điểm của một đường thẳng $\ell$. Với mỗi điểm $P$ của $\ell$ khác $B$, đặt $r(P) = \overline{AP} / \overline{PB}$. Khi đó $r$ nhận mọi giá trị thực trừ $-1$, và nhận mỗi giá trị tại đúng một điểm. Ngoài ra, $r(P) > 0$ khi và chỉ khi $P$ nằm giữa $A$ và $B$, còn $r(P) < -1$ khi và chỉ khi $B$ nằm giữa $A$ và $P$.
:::

@fig:rax-signed-ratio cho thấy dấu của $r$ trên đường thẳng và đồ thị của $r$.

::: figure fig:rax-signed-ratio {fig=g24-rax-signed-ratio width=0.95}
(a) Dấu của $r(P)$ trên ba phần của đường thẳng $AB$. (b) Đồ thị của $r$ với $A$ ở số $0$ và $B$ ở số $1$. Đồ thị không bao giờ gặp đường thẳng nét đứt ở độ cao $-1$.
:::

::: proof
Ta chọn cái thước với $A$ ở số $0$ và $B$ ở một số $d > 0$ (Tiên đề 2 (c)); theo quy tắc (c) của @lem:rax-directed-rules, tỉ số không thay đổi. Với $P$ ở số $x \ne d$, đẳng thức $r(P) = k$ có nghĩa là $x = k(d - x)$, tức là $(1 + k)\,x = kd$. Với $k = -1$, đẳng thức này là $0 = -d$, và nó sai. Với $k \ne -1$, nghiệm duy nhất là $x = kd/(1 + k)$, và nghiệm này khác $d$.

Về dấu, nếu $0 < x < d$ thì cả $x$ và $d - x$ đều dương, nên $r(P) > 0$. Nếu $x > d$ thì $r(P) = -x/(x - d) < -1$. Nếu $x \le 0$ thì $-1 < r(P) \le 0$. Theo @prop:prf-between-numbers, đó chính là các vị trí của $P$ trong mệnh đề. @fig:rax-signed-ratio (a) cho thấy ba phần của đường thẳng.
:::

Trung điểm của $AB$ có tỉ số $1$. Giá trị còn thiếu $-1$ ứng với một điểm ở vô cực, mà Chương 11 sẽ thêm vào đường thẳng.

## Một phép tính đầu tiên

::: example ex:rax-midpoint (Tích và trung điểm)
Cho $M$ là trung điểm của đoạn thẳng $AB$, và $P$ là một điểm của đường thẳng $AB$. Chứng minh rằng
$$ \overline{PA} \cdot \overline{PB} = \overline{PM}^2 - \overline{MA}^2 . $$
:::

*Từ hình vẽ đến ý tưởng.* Hãy vẽ $P$ bên ngoài đoạn thẳng, rồi vẽ $P$ bên trong đoạn thẳng. Khi $P$ nằm bên ngoài, $\lvert PA \rvert$ và $\lvert PB \rvert$ là $\lvert PM \rvert - \lvert MA \rvert$ và $\lvert PM \rvert + \lvert MA \rvert$, theo một thứ tự nào đó. Khi $P$ nằm bên trong, chúng là $\lvert MA \rvert - \lvert PM \rvert$ và $\lvert MA \rvert + \lvert PM \rvert$. Mỗi tích là một hiệu của hai bình phương, và độ dài đại số gộp hai hình vẽ thành một phép tính.

::: proof
Vì $M$ là trung điểm, $\overline{MB} = \overline{AM} = -\overline{MA}$. Theo quy tắc (b) của @lem:rax-directed-rules, $\overline{PA} = \overline{PM} + \overline{MA}$ và $\overline{PB} = \overline{PM} + \overline{MB} = \overline{PM} - \overline{MA}$. Tích của hai vế phải là $\overline{PM}^2 - \overline{MA}^2$.
:::

Đẳng thức này đúng với mọi vị trí của $P$. Theo quy tắc (a), vế phải của nó là $\lvert PM \rvert^2 - \lvert MA \rvert^2$, không còn phụ thuộc vào chiều. @sec:rax-power dùng đẳng thức này để tính phương tích.

::: check chk:rax-directed-lengths
1. Trên một đường thẳng với một cái thước, $A$, $B$, $C$, $D$ có các số $-2$, $1$, $3$, $7$. Tìm $\overline{AC}$, $\overline{CA}$, $\overline{BD} + \overline{DA}$ và tỉ số $r(C) = \overline{AC}/\overline{CB}$.
2. Với $A$ ở số $0$ và $B$ ở số $6$, tìm các điểm $P$ có $r(P) = 2$, $r(P) = -3$ và $r(P) = -\tfrac12$.
3. Giải thích vì sao dấu của $\overline{AB}$ phụ thuộc vào cái thước, còn $\overline{AB} \cdot \overline{AC}$ thì không.
:::
