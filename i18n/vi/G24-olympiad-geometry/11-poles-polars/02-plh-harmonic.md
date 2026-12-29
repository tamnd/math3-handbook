---
title: "Hàng điểm điều hòa"
source: content/G24-olympiad-geometry/11-poles-polars/02-plh-harmonic.md
source_hash: "ad88721f"
translator: agent
reviewed_by: ""
---

Cho $P$ là một điểm không nằm trên đường thẳng $AB$, với $\lvert PA \rvert = 2 \lvert PB \rvert$. Theo định lý đường phân giác (@thm:smr-angle-bisector), đường phân giác của góc $APB$ cắt đoạn thẳng $AB$ tại một điểm $C$ với $\lvert AC \rvert = 2 \lvert CB \rvert$. Đường phân giác thứ hai, vuông góc với đường thứ nhất, cắt đường thẳng $AB$ ở ngoài đoạn thẳng, tại một điểm $D$ với $\lvert AD \rvert = 2 \lvert DB \rvert$, như @prop:plh-bisectors sẽ chỉ ra. Vậy $(A, B; C, D) = 2/(-2) = -1$. Giá trị này xuất hiện trong nhiều hình đến mức nó có tên riêng.

## Giá trị trừ một

::: definition def:plh-harmonic (Hàng điểm điều hòa) {lean="none: G24 không viết Lean; định nghĩa là giá trị trừ một của tỉ số kép"}
Bốn điểm $A$, $B$, $C$, $D$ của một đường thẳng, trong đó có thể có một điểm là $\infty$, tạo thành một *hàng điểm điều hòa* khi $(A, B; C, D) = -1$. Khi đó $D$ được gọi là *điểm liên hợp điều hòa* của $C$ đối với $A$ và $B$. Tương tự, bốn đường thẳng đi qua một điểm tạo thành một chùm đường thẳng điều hòa khi $(a, b; c, d) = -1$, và bốn điểm của một đường tròn $\Gamma$ là bốn điểm điều hòa trên $\Gamma$ khi $(A, B; C, D)_\Gamma = -1$.
:::

Khi đổi chỗ $C$ và $D$, giá trị $k$ trở thành $1/k$, các cách đổi thứ tự trong @eq:plh-swaps giữ nguyên $k$, và $-1$ là nghịch đảo của chính nó. Vậy tính điều hòa là một quan hệ giữa hai cặp $\{A, B\}$ và $\{C, D\}$, không phụ thuộc vào thứ tự. Bốn điểm của một hàng điểm điều hòa đôi một khác nhau, vì $C = A$ hoặc $D = B$ cho giá trị $0$, còn $A = B$ hoặc $C = D$ cho giá trị $1$. Nếu $A$ và $B$ là hai điểm của mặt phẳng thì giá trị âm cho thấy đúng một trong hai điểm $C$ và $D$ nằm giữa $A$ và $B$.

Với trung điểm $M$ của $AB$, ta có $(A, B; M, \infty) = \overline{AM}/\overline{BM} = -1$. Cho $C$ là một điểm của đường thẳng với $C \notin \{A, B\}$. Theo @lem:plh-fourth-point (a), $C$ có đúng một điểm liên hợp điều hòa $D$ trên đường thẳng, trừ khi $-1$ là giá trị bị loại $\overline{AC}/\overline{BC}$, tức là trừ khi $C = M$. Vậy điểm liên hợp điều hòa của trung điểm là $\infty$.

::: proposition prop:plh-midpoint (Hàng điểm điều hòa và trung điểm) {lean="none: G24 không viết Lean; chứng minh là một phép tính với một tọa độ"}
Cho $M$ là trung điểm của đoạn thẳng $AB$, và cho $C$, $D$ là hai điểm của đường thẳng $AB$ với $C \ne B$ và $D \ne A$. Khi đó $(A, B; C, D) = -1$ khi và chỉ khi
$$ \overline{MC} \cdot \overline{MD} = \lvert MA \rvert^2 . $$ {#eq:plh-midpoint}
Trong trường hợp này, $C$ và $D$ là hai điểm nghịch đảo của nhau đối với đường tròn đường kính $AB$, và đường tròn này trực giao với mọi đường tròn đi qua $C$ và $D$.
:::

::: proof
Lấy một tọa độ trên đường thẳng với $M = 0$, $A = -s$ và $B = s$, trong đó $s = \lvert MA \rvert > 0$. Gọi $c \ne s$ và $d \ne -s$ là tọa độ của $C$ và $D$. Khi đó điều kiện $(A, B; C, D) = -1$ trở thành $(c + s)(d - s) = -(c - s)(d + s)$. Khai triển cả hai vế: $cd - cs + ds - s^2 = -cd - cs + ds + s^2$. Vậy điều kiện này là $cd = s^2$, tức là @eq:plh-midpoint.

Khi đó $cd > 0$, nên $C$ và $D$ nằm trên cùng một tia gốc $M$, và $\lvert MC \rvert \lvert MD \rvert = s^2$. Theo @def:ivc-inversion, chúng là hai điểm nghịch đảo của nhau đối với đường tròn có tâm $M$ và bán kính $s$. Cho $\omega$ là một đường tròn đi qua $C$ và $D$. Đường thẳng $CD$ cắt $\omega$ tại $C$ và $D$, nên phương tích của $M$ đối với $\omega$ là $\overline{MC} \cdot \overline{MD} = s^2$ (@prop:rax-power). Theo @prop:rax-orthogonal, hai đường tròn trực giao.
:::

## Hai đường phân giác

Kết quả của ví dụ ở đầu mục đúng với mọi tam giác. Trong trường hợp tam giác cân tại $P$, $\infty$ thay cho $D$.

::: proposition prop:plh-bisectors (Hai đường phân giác) {lean="none: G24 không viết Lean; chứng minh tính tỉ số kép của bốn đường thẳng"}
Cho $P$, $A$, $B$ là ba điểm không thẳng hàng. Gọi $c$ và $d$ lần lượt là đường phân giác của góc $APB$ và của góc kề bù với nó, và gọi $C$ là giao điểm của $c$ và đường thẳng $AB$.

(a) Bốn đường thẳng $PA$, $PB$, $c$, $d$ tạo thành một chùm đường thẳng điều hòa.

(b) Nếu $\lvert PA \rvert \ne \lvert PB \rvert$ thì $d$ cắt đường thẳng $AB$ tại một điểm $D$, và $(A, B; C, D) = -1$.

(c) Nếu $\lvert PA \rvert = \lvert PB \rvert$ thì $d$ song song với $AB$, $C$ là trung điểm của $AB$, và $(A, B; C, \infty) = -1$.
:::

::: proof
(a) Hai đường thẳng $c$ và $d$ vuông góc với nhau, và phép đối xứng qua mỗi đường biến đường thẳng $PA$ thành đường thẳng $PB$. Quay các trục sao cho $c$ có góc nghiêng $0^\circ$. Khi đó $d$ có góc nghiêng $90^\circ$, còn $PA$ và $PB$ ứng với các góc $\alpha$ và $-\alpha$, với $\sin\alpha \ne 0$ và $\cos\alpha \ne 0$, vì $PA$ khác cả $c$ và $d$. Theo @eq:plh-pencil,
$$ (PA, PB; c, d) = \frac{\sin(-\alpha) \sin(90^\circ + \alpha)}{\sin\alpha \sin(90^\circ - \alpha)} = \frac{-\sin\alpha \cos\alpha}{\sin\alpha \cos\alpha} = -1 . $$

(b) và (c). Đường thẳng $d$ song song với $AB$ khi và chỉ khi $c$ vuông góc với $AB$. Phép đối xứng qua $c$ biến tia $PA$ thành tia $PB$. Nếu $\lvert PA \rvert = \lvert PB \rvert$ thì phép này biến $A$ thành $B$, nên $c$ là đường trung trực của $AB$ và cắt $AB$ tại trung điểm. Nếu $c \perp AB$ thì phép đối xứng qua $c$ biến đường thẳng $AB$ thành chính nó và biến $PA$ thành $PB$, nên nó biến $A$ thành $B$, và $\lvert PA \rvert = \lvert PB \rvert$. Bây giờ áp dụng @thm:plh-perspectivity với đường thẳng $AB$: từ (a) ta được (b), hoặc được (c) với $\infty$ thay cho đường thẳng song song $d$.
:::

@fig:plh-apollonius cho thấy hai đường phân giác, cùng với một đường tròn mà phần tiếp theo sẽ giải thích.

::: figure fig:plh-apollonius {fig=g24-plh-apollonius width=0.8}
Hai đường phân giác tại $P$ cắt $AB$ tại $C$ và $D$, và $(A, B; C, D) = -1$. Góc $CPD$ vuông, nên $P$ nằm trên đường tròn đường kính $CD$ (được tô màu). Tâm $N$ của đường tròn này nằm trên $AB$.
:::

Chứng minh của (a) liên kết ba điều: một góc vuông, một đường phân giác và giá trị $-1$. Từ hai điều bất kỳ trong số đó suy ra điều thứ ba.

::: proposition prop:plh-right-angle (Góc vuông và đường phân giác) {lean="none: G24 không viết Lean; chứng minh giải các phương trình với sin"}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường thẳng $\ell$, và cho $P$ là một điểm không nằm trên $\ell$. Xét ba mệnh đề

(i) $(A, B; C, D) = -1$,

(ii) $PC \perp PD$,

(iii) đường thẳng $PC$ là đường phân giác của một trong hai góc tạo bởi hai đường thẳng $PA$ và $PB$.

Từ hai mệnh đề bất kỳ suy ra mệnh đề còn lại.
:::

::: proof
Bốn đường thẳng đi qua $P$ khác nhau, và $(A, B; C, D) = P(A, B; C, D)$ theo @thm:plh-perspectivity. Quay các trục sao cho $PC$ ứng với góc $0^\circ$, và gọi $\alpha$, $\beta$, $\delta$ lần lượt là các góc ứng với $PA$, $PB$, $PD$. Khi đó $\sin\alpha \ne 0$ và $\sin\beta \ne 0$, và @eq:plh-pencil cho
$$ P(A, B; C, D) = \frac{\sin\alpha \, \sin(\delta - \beta)}{\sin\beta \, \sin(\delta - \alpha)} . $$
Mệnh đề (ii) có nghĩa là $\delta \equiv 90^\circ$, và (iii) có nghĩa là $\beta \equiv -\alpha$, đều theo môđun $180^\circ$.

Từ (ii) và (iii), giá trị là $-1$, như trong @prop:plh-bisectors (a). Từ (i) và (ii), giá trị là $\sin\alpha \cos\beta/(\sin\beta \cos\alpha) = -1$, nên $\tan\beta = -\tan\alpha$. Hàm tang có chu kỳ $180^\circ$ và nhận mỗi giá trị một lần trong một chu kỳ, nên $\beta \equiv -\alpha$. Từ (i) và (iii), với $\beta = -\alpha$, giá trị là $-\sin(\delta + \alpha)/\sin(\delta - \alpha) = -1$. Vậy $\sin(\delta + \alpha) - \sin(\delta - \alpha) = 2 \cos\delta \sin\alpha = 0$, và $\cos\delta = 0$ vì $\sin\alpha \ne 0$.
:::

## Đường tròn Apollonius

Cố định $A \ne B$ và $k > 0$. Những điểm $X$ nào thỏa mãn $\lvert XA \rvert = k \lvert XB \rvert$? Với $k = 1$, chúng tạo thành đường trung trực của $AB$. Với $k \ne 1$, góc vuông giữa hai đường phân giác tại $X$ cho thấy $X$ nằm trên một đường tròn.

::: definition def:plh-apollonius (Đường tròn Apollonius) {lean="none: G24 không viết Lean; định nghĩa đặt tên cho đường tròn có đường kính nối hai điểm của một hàng điểm điều hòa"}
Cho $A \ne B$ là hai điểm và cho $k > 0$ với $k \ne 1$. Gọi $C$ và $D$ là các điểm của đường thẳng $AB$ với
$$ \frac{\overline{AC}}{\overline{CB}} = k , \qquad \frac{\overline{AD}}{\overline{DB}} = -k . $$
Đường tròn đường kính $CD$ được gọi là **đường tròn Apollonius** của $A$ và $B$ với tỉ số $k$.
:::

Theo @prop:rax-signed-ratio, hai điểm này tồn tại và khác nhau, vì $k \ne -1$, $-k \ne -1$ và $k \ne -k$. Tỉ số kép của bốn điểm là $(A, B; C, D) = k/(-k) = -1$.

::: proposition prop:plh-apollonius (Đường tròn Apollonius) {lean="none: G24 không viết Lean; chứng minh dùng các đường phân giác, góc vuông và phép nghịch đảo"}
Cho $A \ne B$, cho $k > 0$ với $k \ne 1$, và gọi $\omega$ là đường tròn Apollonius của $A$ và $B$ với tỉ số $k$.

(a) Một điểm $X$ nằm trên $\omega$ khi và chỉ khi $\lvert XA \rvert = k \lvert XB \rvert$.

(b) Tâm $N$ của $\omega$ nằm trên đường thẳng $AB$, với $\overline{AN} = \dfrac{k^2}{k^2 - 1} \, \overline{AB}$, và bán kính là $\rho = \dfrac{k \lvert AB \rvert}{\lvert k^2 - 1 \rvert}$.

(c) Hai điểm $A$ và $B$ là hai điểm nghịch đảo của nhau đối với $\omega$.

(d) Ngược lại, cho $A \ne B$ là hai điểm nghịch đảo của nhau đối với một đường tròn $\sigma$ có tâm $S$ và bán kính $r$. Khi đó $\lvert XA \rvert / \lvert XB \rvert = \lvert SA \rvert / r$ với mọi điểm $X$ của $\sigma$, và $\sigma$ là đường tròn Apollonius của $A$ và $B$ với tỉ số $\lvert SA \rvert / r$.
:::

::: proof
(b) Lấy một tọa độ trên đường thẳng $AB$ với $A = 0$ và $B = b = \lvert AB \rvert$. Khi đó $C$ và $D$ có tọa độ $c$ và $d$ với $c/(b - c) = k$ và $d/(b - d) = -k$, nên $c = kb/(k + 1)$ và $d = kb/(k - 1)$. Tâm là trung điểm của $CD$, có tọa độ $(c + d)/2 = k^2 b/(k^2 - 1)$, và bán kính là $\lvert d - c \rvert / 2 = kb/\lvert k^2 - 1 \rvert$.

(c) Theo @eq:plh-swaps, $(C, D; A, B) = (A, B; C, D) = -1$. Áp dụng @prop:plh-midpoint cho cặp $C$, $D$ và trung điểm $N$ của nó, ta thấy $A$ và $B$ là hai điểm nghịch đảo của nhau đối với đường tròn đường kính $CD$, tức là $\omega$.

(a), phần thứ nhất. Giả sử $\lvert XA \rvert = k \lvert XB \rvert$. Nếu $X$ nằm trên đường thẳng $AB$ thì $\overline{AX}/\overline{XB} = \pm k$, nên $X$ là $C$ hoặc $D$ theo @prop:rax-signed-ratio. Nếu không, $XAB$ là một tam giác. Đường phân giác của góc $AXB$ cắt đoạn thẳng $AB$ tại một điểm $C'$ với $\lvert AC' \rvert / \lvert C'B \rvert = k$ (@thm:smr-angle-bisector). Vậy $\overline{AC'}/\overline{C'B} = k$, và $C' = C$. Bây giờ (i) và (iii) của @prop:plh-right-angle đúng, với $X$ thay cho $P$. Vậy $XC \perp XD$, và $X$ nằm trên đường tròn đường kính $CD$ theo @cor:cir-semicircle (b).

(d) Điểm $A$ không nằm trên $\sigma$, vì mỗi điểm của đường tròn nghịch đảo là ảnh của chính nó, mà $B \ne A$. Cho $X$ là một điểm của $\sigma$, khi đó $X$ là ảnh của chính nó. Áp dụng @lem:ivc-similar (a) cho $A$ và $X$, ta được
$$ \lvert BX \rvert = \frac{r^2 \lvert AX \rvert}{\lvert SA \rvert \, \lvert SX \rvert} = \frac{r \lvert AX \rvert}{\lvert SA \rvert} . $$
Vậy $\lvert XA \rvert / \lvert XB \rvert = \lvert SA \rvert / r$. Tỉ số này khác $1$, vì $\lvert SA \rvert \lvert SB \rvert = r^2$ và $A \ne B$ nằm trên cùng một tia gốc $S$. Theo phần thứ nhất của (a), mọi điểm của $\sigma$ nằm trên đường tròn Apollonius với tỉ số này. Ba điểm của $\sigma$ không thẳng hàng (@cor:cir-line-twice), và chỉ có một đường tròn đi qua chúng (@prop:cir-three-points). Vậy $\sigma$ là đường tròn Apollonius đó.

(a), phần thứ hai. Cho $X$ nằm trên $\omega$. Theo (c) và (d), $\lvert XA \rvert / \lvert XB \rvert$ như nhau với mọi điểm $X$ của $\omega$. Tại $X = C$, tỉ số này là $\lvert AC \rvert / \lvert CB \rvert = k$.
:::

S23 đã tìm ra một đường tròn như thế bằng số phức trong @ex:plane-apollonius. Đừng nhầm đường tròn này với định lý Apollonius về đường trung tuyến (@thm:cop-apollonius).

## Tứ giác toàn phần

Bốn đường thẳng ở vị trí tổng quát cắt nhau tại sáu điểm. Hai trong sáu điểm được gọi là *đối diện* khi không có đường nào trong bốn đường thẳng đi qua cả hai điểm đó. Có ba cặp điểm đối diện, và ba đường thẳng nối các cặp này là các đường chéo.

::: theorem thm:plh-quadrilateral (Tứ giác toàn phần) {lean="none: G24 không viết Lean; chứng minh dùng định lý Ceva và định lý Menelaus"}
Cho bốn đường thẳng, trong đó không có hai đường nào song song và không có ba đường nào cùng đi qua một điểm. Đặt tên cho sáu giao điểm của chúng sao cho bốn đường thẳng là $ADF$, $BCF$, $ABE$ và $CDE$. Các đường chéo là $AC$, $BD$ và $EF$.

(a) Nếu $BD$ cắt $AC$ tại $X$ và $EF$ cắt $AC$ tại $G$ thì $(A, C; X, G) = -1$.

(b) Có nhiều nhất một trong hai đường thẳng $BD$ và $EF$ song song với $AC$. Nếu $BD \parallel AC$ thì $G$ là trung điểm của $AC$. Nếu $EF \parallel AC$ thì $X$ là trung điểm của $AC$.

Điều tương tự cũng đúng trên mỗi đường chéo trong hai đường chéo còn lại.
:::

@fig:plh-quadrilateral cho thấy bốn đường thẳng và ba đường chéo.

::: figure fig:plh-quadrilateral {fig=g24-plh-quadrilateral width=0.8}
Bốn đường thẳng (màu đen) cắt nhau tại sáu điểm. Đường chéo $AC$ (được tô màu) cắt hai đường chéo $BD$ và $EF$ (màu xám) tại $X$ và $G$, và $(A, C; X, G) = -1$.
:::

::: proof
Sáu điểm này khác nhau, vì không có ba đường thẳng nào cùng đi qua một điểm. Xét tam giác $FAC$. Điểm $B$ nằm trên đường thẳng chứa cạnh $FC$, điểm $D$ nằm trên đường thẳng chứa cạnh $FA$, và cả hai điểm đều không phải là đỉnh. Hai đường cevian $AB$ và $CD$ của tam giác này cắt nhau tại $E$. Đặt
$$ u = \frac{\overline{CB}}{\overline{BF}} \cdot \frac{\overline{FD}}{\overline{DA}} , $$
là một số thực với $u \ne 0$. Với một điểm $Y$ của đường thẳng $AC$, viết $r(Y) = \overline{AY}/\overline{YC}$.

Theo @thm:cev-menelaus (b) trong tam giác $FAC$, $BD \parallel AC$ khi và chỉ khi $u = 1$. Nếu $u \ne 1$ thì có điểm $X$ của $AC$ với $r(X) = -1/u$ (@prop:rax-signed-ratio), và theo @thm:cev-menelaus (a), các điểm $X$, $B$, $D$ thẳng hàng. Vậy $BD$ cắt $AC$ tại $X$.

Đường thẳng $EF$ không đi qua $A$ và cũng không đi qua $C$, vì $E$ không nằm trên $FA$ và không nằm trên $FC$. Nếu $u \ne -1$ thì có điểm $G$ của $AC$ với $r(G) = 1/u$. Theo @thm:cev-ceva, các đường thẳng $FG$, $AB$, $CD$ cùng đi qua một điểm hoặc song song với nhau. Hai đường sau cắt nhau tại $E$, nên $FG$ đi qua $E$, và $EF$ cắt $AC$ tại $G$. Nếu $u = -1$ mà $EF$ cắt $AC$ tại một điểm $G$ thì theo @thm:cev-ceva, $r(G) = 1/u = -1$, là giá trị mà không điểm nào có. Vậy $EF \parallel AC$ khi và chỉ khi $u = -1$.

Số $u$ không thể vừa bằng $1$ vừa bằng $-1$, và điều này chứng minh phần đầu của (b). Nếu $u \ne \pm 1$ thì $(A, C; X, G) = r(X)/r(G) = -1$. Nếu $u = 1$ thì $r(G) = 1$ và $G$ là trung điểm của $AC$. Nếu $u = -1$ thì $r(X) = 1$ và $X$ là trung điểm.

Với hai đường chéo còn lại, ta đổi tên các điểm. Đổi chỗ hai tên $A$ và $B$, và đổi chỗ hai tên $C$ và $D$. Bốn đường thẳng vẫn có dạng như trong định lý, và $BD$ thay cho $AC$. Đổi chỗ $A$ và $F$, và đổi chỗ $C$ và $E$, khi đó $EF$ thay cho $AC$.
:::

Theo @thm:plh-perspectivity, các đường thẳng $FA$, $FC$, $FX$, $FG$ cũng tạo thành một chùm đường thẳng điều hòa. @exr:plh-feet áp dụng định lý cho các đường cao của một tam giác.

::: check chk:plh-harmonic

1. Trên một đường thẳng, $A = 0$, $B = 6$ và $C = 2$. Tìm điểm liên hợp điều hòa $D$ của $C$ đối với $A$ và $B$, và kiểm tra @eq:plh-midpoint.
2. Trong tam giác $PAB$, $\lvert PA \rvert = 4$, $\lvert PB \rvert = 2$ và $\lvert AB \rvert = 3$. Tìm $\lvert CD \rvert$, trong đó $C$ và $D$ là giao điểm của hai đường phân giác tại $P$ với đường thẳng $AB$.
3. Cho hai điểm $A$ và $B$ của một đường thẳng. Với những điểm $C$ nào của đường thẳng này, không có điểm nào của đường thẳng là điểm liên hợp điều hòa của $C$ đối với $A$ và $B$?
4. Bốn điểm $A$, $B$, $C$, $D$ của một đường thẳng thỏa mãn $\overline{MC} \cdot \overline{MD} = \lvert MA \rvert^2$, trong đó $M$ là trung điểm của $AB$. Hai điểm $C$ và $D$ có thể cùng nằm giữa $A$ và $B$ không?
:::
