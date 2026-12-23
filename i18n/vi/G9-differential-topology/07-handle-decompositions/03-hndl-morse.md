---
title: "Từ hàm đến quai và ngược lại"
source: content/G9-differential-topology/07-handle-decompositions/03-hndl-morse.md
source_hash: "f65fd4a8"
translator: agent
reviewed_by: ""
---

@thm:mrse-cell so sánh kiểu đồng luân của hai tập mức dưới. Với @lem:hndl-recognition, cùng hình ảnh đó cho một vi phôi.

## Một điểm tới hạn là một quai

::: theorem thm:hndl-morse (Đi qua một mức tới hạn) {lean="none: Mathlib không có hàm Morse"}
Cho $f$ là một hàm Morse trên một $n$-đa tạp $X$ với một trường kiểu gradient $\xi$, và cho $a < c < b$. Giả sử $f^{-1}([a, b])$ compact, và $f^{-1}(a)$ không gặp $\partial X$. Tập $f^{-1}([a, b])$ có thể chứa các thành phần của $\partial X$ mà trên đó $f = b$, với $f \leq b$ ở gần chúng, và nó không gặp thành phần nào khác của $\partial X$. Giả sử các điểm tới hạn $p_1, \dots, p_k$ trong $f^{-1}([a, b])$ đều nằm trên mức $c$. Gọi $\lambda_i$ là chỉ số của $p_i$.

1. Đa tạp $X_b$ vi phôi với $X_a$ có gắn $k$ quai với các chỉ số $\lambda_1, \dots, \lambda_k$. Các quai này được gắn cùng một lúc vào $f^{-1}(a)$, với các miền dán rời nhau. Có thể chọn vi phôi là ánh xạ đồng nhất ở ngoài một lân cận cho trước của $f^{-1}([a, b])$.
2. Mặt cầu dán của quai $h_i$ là biên $S_-(p_i)$ của đĩa đi xuống. Vi phôi này đưa mặt cầu đai đến biên $S_+(p_i)$ của đĩa đi lên.
:::

::: proof
*Các quai.* Lấy các bản đồ Morse rời nhau tại các điểm $p_i$ với $\xi = (-\mathbf{x}, \mathbf{y})$, và lấy $\varepsilon > 0$ sao cho mỗi bản đồ chứa quả cầu $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 3\varepsilon$ và $a < c - \varepsilon$, $c + \varepsilon < b$. Trong bản đồ của $p_i$, đặt
$$ h_i(x, y) = (\mathbf{x}, \mathbf{y}) = \Bigl( \sqrt{\varepsilon \bigl( 1 + \tfrac12 |y|^2 \bigr)} \; x , \ \sqrt{\varepsilon/2} \; y \Bigr) . $$ {#eq:hndl-morse-model}
Trên $D^{\lambda_i} \times D^{n - \lambda_i}$ ta có $|\mathbf{x}|^2 + |\mathbf{y}|^2 \leq 2\varepsilon$, nên $h_i$ là một phép nhúng của một lân cận của tích này. Giá trị của $f$ là
$$ f(h_i(x, y)) = c - |\mathbf{x}|^2 + |\mathbf{y}|^2 = c - \varepsilon - \varepsilon \bigl( 1 + \tfrac12 |y|^2 \bigr) \bigl( |x|^2 - 1 \bigr) . $$ {#eq:hndl-morse-level}
Vậy $f \leq c - \varepsilon$ khi và chỉ khi $|x| \geq 1$. Đây là điều kiện @eq:hndl-inside với $W = X_{c - \varepsilon}$. Trong quai ta có $f \leq c + \varepsilon/2$, nên các quai nằm trong phần trong của $Y = X_{c + \varepsilon}$. @fig:hndl-cross cho thấy miền này.

*Trường.* Tập $K = \overline{Y \setminus Z}$ nằm trong $f^{-1}([c - \varepsilon, c + \varepsilon])$, nên nó compact. Các điểm tới hạn là các điểm trong của các quai, nên $\xi f > 0$ trên một lân cận của $K$. Ta lấy $\eta = \xi$ và $g = f$. Trường $\xi$ hướng ra ngoài $W$ và ra ngoài $Y$, vì $f$ tăng. Dọc theo trường này, $|\mathbf{y}|^2$ tăng với tốc độ $2|\mathbf{y}|^2 > 0$, nên trường hướng ra ngoài các quai. Theo @lem:hndl-recognition, $X_{c+\varepsilon}$ là $X_{c-\varepsilon}$ có gắn các quai $h_1, \dots, h_k$. Nếu $X$ có biên thì biên này không gặp $K$, vì $a < c - \varepsilon$ và $c + \varepsilon < b$. Vậy ta áp dụng bổ đề trong $X \setminus \partial X$ hoặc trong một đa tạp lớn hơn một chút.

*Các mức khác.* Theo @thm:mrse-regular-interval, phần nằm giữa $a$ và $c - \varepsilon$ và phần nằm giữa $c + \varepsilon$ và $b$ là các tích dọc theo các đường dòng của $\xi$. Do đó $X_b \cong X_{c + \varepsilon}$, và có một vi phôi từ $X_{c-\varepsilon}$ đến $X_a$ đưa $f^{-1}(c - \varepsilon)$ đến $f^{-1}(a)$ dọc theo các đường dòng. Ta dùng vi phôi này cho phần 3 của @lem:hndl-side.

*Phần 2.* Lõi của $h_i$ là $\{ \mathbf{y} = \mathbf{0}, |\mathbf{x}|^2 \leq \varepsilon \}$. Theo chứng minh của @prop:mrse-discs, đây là phần của $D_-(p_i)$ ở phía trên mức $c - \varepsilon$, và các đường dòng qua biên của phần này kết thúc trên $S_-(p_i)$. Đối lõi $\{ \mathbf{x} = \mathbf{0}, |\mathbf{y}|^2 \leq \varepsilon/2 \}$ là một phần của $D_+(p_i)$. Vi phôi của @lem:hndl-recognition di chuyển biên của đối lõi dọc theo các đường dòng, và các đường dòng này kết thúc trên $S_+(p_i)$.
:::

::: figure fig:hndl-cross {fig=g9-hndl-cross width=0.9}
Miền nằm giữa hai mức $c - \varepsilon$ và $c + \varepsilon$ ở gần một điểm tới hạn, với quai của @eq:hndl-morse-model và các đường dòng của $\xi$. Trục nằm ngang là $\mathbf{x}$ và trục thẳng đứng là $\mathbf{y}$. Các đường dòng rời khỏi phần dưới và quai, và lấp kín phần còn lại của miền cho đến mức $c + \varepsilon$.
:::

## Phân tích quai

::: definition def:hndl-decomposition (Phân tích quai) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $W$ là một đa tạp compact với $\partial W = V \sqcup V'$, trong đó $V$ và $V'$ là các hợp của các thành phần và có thể rỗng. Một **phân tích quai** của $W$ tương đối với $V$ gồm các đa tạp
$$ V \times [0, 1] \cong W_0 \subset W_1 \subset \dots \subset W_m \cong W . $$
Ở đây $W_j$ nhận được từ $W_{j-1}$ bằng cách gắn một quai vào *biên trên* $\partial_+W_{j-1} = \partial W_{j-1} \setminus V$, và các vi phôi là ánh xạ đồng nhất trên $V = V \times 0$. Khi $V = \emptyset$, ta có $W_0 = \emptyset$ và ta nói gọn là một phân tích quai của $W$.
:::

::: corollary cor:hndl-existence (Phân tích quai tồn tại) {lean="none: Mathlib không có hàm Morse"}
Cho $W$ là một đa tạp compact với $\partial W = V \sqcup V'$ như trên. Khi đó $W$ có một phân tích quai tương đối với $V$. Với mỗi hàm Morse $f \colon W \to [0, 1]$ như trong @cor:mrse-cobordism, có một phân tích gồm một $\lambda$-quai cho mỗi điểm tới hạn có chỉ số $\lambda$, theo thứ tự của các giá trị.
:::

::: proof
@cor:mrse-cobordism cho hàm $f$. Gọi $c_1 < \dots < c_m$ là các giá trị tới hạn, và chọn các mức chính quy $a_0 < c_1 < a_1 < \dots < c_m < a_m$ trong $(0, 1)$. Theo @thm:mrse-regular-interval, $W_{a_0} \cong V \times [0, a_0]$ và $W_{a_m} \cong W$, bằng các ánh xạ là ánh xạ đồng nhất trên $V$. Theo @thm:hndl-morse, $W_{a_j}$ là $W_{a_{j-1}}$ có gắn một quai.
:::

Điều ngược lại cũng đúng.

::: proposition prop:hndl-function (Từ các quai đến một hàm) {lean="none: Mathlib không có hàm Morse"}
Giả sử $W$ có một phân tích quai tương đối với $V$ gồm các quai $h_1, \dots, h_m$ với các chỉ số $\lambda_1, \dots, \lambda_m$. Khi đó có một hàm Morse $f \colon W \to [0, m + 1]$ và một trường kiểu gradient $\xi$ của $f$ với $f^{-1}(0) = V$ và $f^{-1}(m + 1) = V'$ và với các tính chất sau. Các điểm tới hạn là $p_1, \dots, p_m$, với $f(p_j) = j$ và với chỉ số $\lambda_j$. Sai khác một vi phôi, tập $\{ f \leq j + \tfrac12 \}$ là $W_j$. Quai mà @thm:hndl-morse cho tại $p_j$ có mặt cầu dán và khung pháp của $h_j$.
:::

::: proof
*Một quai trên một vành cổ.* Đặt $N = \partial_+W_{j-1}$, gọi $\varphi \colon S^{\lambda-1} \times D^{n-\lambda} \to N$ là ánh xạ dán của $h = h_j$, và đặt $P = (N \times [-1, 0]) \cup_\varphi h$, được dán dọc theo $N \times 0$. Ta viết $s$ cho tọa độ trong $[-1, 0]$, và trong @lem:hndl-side ta dùng vành cổ $\kappa(q, s') = (q, -s')$. Vậy ở gần miền dán, $s$ và $t$ là các tọa độ của @eq:hndl-brick-coordinates, với $s = 1 - |x|^2$ và $t = |y|^2 - 1$ trên quai. Chọn một hàm trơn $\beta \geq 0$ trên $N$ với $\beta(\varphi(u, y)) = |y|^2$ và với $\beta = 1 + t$ ở gần $C$ về phía bên kia của $C$. Đặt
$$ F_0 = -|x|^2 + |y|^2 \ \text{ trên } h , \qquad F_0 = s - 1 + \beta \ \text{ trên } N \times [-1, 0] . $$ {#eq:hndl-glued-function}
Ở gần $\varphi(S^{\lambda-1} \times D^{n-\lambda})$, cả hai công thức đều là $s + t$. Vậy $F_0$ trơn trên $P$ ở ngoài mép $C$. Điểm tới hạn duy nhất của nó là tâm của $h$, vì $\partial F_0/\partial s = 1$ trên $N \times [-1, 0]$. Điểm này không suy biến và có chỉ số $\lambda$.

*Một trường.* Trên $h$, đặt $\xi = (-x, y)$. Khi đó $\xi s = 2(1 - s)$ và $\xi t = 2(1 + t)$. Trên $N \times [-1, 0]$, đặt $\xi = 2(1 - s) \, \partial/\partial s + \zeta$. Ở đây $\zeta$ là trường $y \, \partial/\partial y$ trên miền dán, còn ở ngoài miền dán nó là trường $2(1+t) \, \partial/\partial t$ nhân với một hàm bằng $1$ ở gần $C$ và có giá nằm ở gần $C$. Khi đó $\zeta\beta \geq 0$, nên $\xi F_0 > 0$ ở ngoài tâm của $h$. Trường $\xi$ trơn ở ngoài $C$. Nó hướng ra ngoài $P$ tại biên trên ở ngoài $C$, và hướng vào trong $P$ dọc theo $N \times \{-1\}$.

*Biên trơn.* Như trong Bước 2 của chứng minh @lem:hndl-recognition, $P$ vi phôi với một phần $P_\delta$ của $P$ không gặp $C$ và có biên trên hoành với $\xi$. Vi phôi này là ánh xạ đồng nhất ở xa biên trên của $P$. Trên $P_\delta$, cả $F_0$ và $\xi$ đều trơn.

*Các giá trị không đổi trên biên.* Lấy $(q, r)$ với $-\varepsilon \leq r \leq 0$ là các tọa độ ở gần biên trên của $P_\delta$ sao cho $r = 0$ trên biên và $\xi = \partial/\partial r$. Chọn $M > \varepsilon + \max |F_0|$, và chọn một hàm trơn $\mu(r)$ với $\mu' \geq 0$, bằng $0$ ở gần $-\varepsilon$ và bằng $1$ ở gần $0$. Trong các tọa độ này, hãy thay $F_0$ bằng
$$ F = (1 - \mu) F_0 + \mu \cdot (M + r) , \qquad \xi F = (1 - \mu) \, \xi F_0 + \mu + \mu' \cdot (M + r - F_0) > 0 . $$ {#eq:hndl-level-top}
Ở gần biên, $F = M + r$. Theo cùng cách đó, ta làm cho $F = -M + r'$ ở gần biên dưới, trong đó $r' \geq 0$ là thời gian tính từ biên dưới dọc theo $\xi$. Vậy $F$ là một hàm Morse trên $P_\delta \cong P$ có một điểm tới hạn, $\xi$ là một trường kiểu gradient của nó, và $F$ là hằng trên mỗi biên trong hai biên. Đĩa đi xuống của điểm tới hạn là lõi cùng với các đường thẳng đi từ $\varphi(u, 0)$ thẳng xuống dưới, vì ở đó $\zeta = 0$. Vậy biên của đĩa này là mặt cầu dán. Khung của quai trong @thm:hndl-morse được cho bởi các tọa độ $\mathbf{y}$ của bản đồ, cũng như với $h$.

*Tất cả các quai.* Hãy cắt một vành cổ khỏi $W_{j-1}$. Khi đó $W_j$ là $W_{j-1}$ và một bản sao $P_j$ của $P$, được dán dọc theo $\partial_+W_{j-1}$. Hãy hợp $F$ trên $P_j$ với một vi phôi tăng của $\mathbb{R}$ sao cho các giá trị đi từ $j - \frac12$ đến $j + \frac12$, giá trị tới hạn là $j$, và ở gần hai đầu, $F$ là một hằng số cộng với $r$. Trên $W_0 = V \times [0, 1]$, lấy một hàm của tọa độ thứ hai đi từ $0$ đến $\frac12$, có cùng dạng đó ở gần đầu trên, và ở cuối thêm một vành cổ với các giá trị từ $m + \frac12$ đến $m + 1$. Ta dùng các đường dòng của $\xi$ ở gần các biên làm các vành cổ. Khi đó các hàm và các trường khớp với nhau thành một hàm trơn và một trường trơn.
:::

::: example ex:hndl-spheres (Mặt cầu và không gian xạ ảnh)
Độ cao trên $S^n$ có hai điểm tới hạn, với chỉ số $0$ và $n$. Vậy $S^n$ là một 0-quai có gắn một $n$-quai: hai quả cầu, được dán dọc theo biên của chúng. Hàm của @ex:mrse-rpn trên $\mathbb{R}P^2$ có một điểm tới hạn cho mỗi chỉ số $0, 1, 2$. Ở đây, 1-quai phải là dải bị xoắn nửa vòng. Thật vậy, một đĩa với một dải không xoắn có hai đường tròn biên, và một nắp không đậy kín được cả hai. Điều này khớp với bảng của Mục 7.1.

Hàm của @ex:mrse-torus trên mặt xuyến có các chỉ số $0, 1, 1, 2$. Trên $\mathbb{C}P^n$ có một hàm với các chỉ số $0, 2, 4, \dots, 2n$ (@ex:mrse-cpn). Vậy trong phân tích này, $\mathbb{C}P^n$ không có quai nào có chỉ số lẻ.
:::

Theo @lem:hndl-core, mỗi quai dán thêm một ô. Vậy sai khác một đồng luân, $W$ là $V$ có dán thêm một $\lambda$-ô cho mỗi $\lambda$-quai. Nói riêng,
$$ \chi(W) = \chi(V) + \sum_{\lambda=0}^{n} (-1)^\lambda c_\lambda , $$ {#eq:hndl-euler}
trong đó $c_\lambda$ là số các $\lambda$-quai.

::: check chk:hndl-morse
1. Tại sao ta cần @eq:hndl-morse-model với nhân tử $1 + \frac12|y|^2$, chứ không phải tích $\{ |\mathbf{x}|^2 \leq \varepsilon, |\mathbf{y}|^2 \leq \varepsilon/2 \}$?
2. Quai nào được thêm vào tại một cực đại địa phương của $f$? Điều gì xảy ra với tập mức?
3. Một cobordism không có quai nào. Đó là cobordism nào?
4. Thứ tự của các quai trong @cor:hndl-existence có phụ thuộc vào $f$ không?
:::
