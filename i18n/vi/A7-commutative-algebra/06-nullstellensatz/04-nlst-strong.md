---
title: "Định lý không điểm mạnh"
source: content/A7-commutative-algebra/06-nullstellensatz/04-nlst-strong.md
source_hash: "72a41f22"
translator: agent
reviewed_by: ""
---

Những đa thức nào triệt tiêu trên $V(J)$? Như trong A4, $I(X)$ là iđêan gồm các đa thức triệt tiêu tại mọi điểm của $X \subseteq k^n$. Trong mục này $P = k[x_1, \dots, x_n]$, và $V(J)$ là một tập các điểm của $k^n$, không phải một tập các iđêan nguyên tố.

Nếu $f^N \in J$ với một $N \geq 1$ nào đó thì $f(a)^N = 0$ tại mỗi $a \in V(J)$, nên $f(a) = 0$. Do đó
$$ \operatorname{rad}(J) \subseteq I(V(J)) $$ {#eq:nlst-easy-inclusion}
trên mọi trường. Chẳng hạn, cho $J = (x^2 + y^2 - 1, y - 1)$, một đường tròn và một tiếp tuyến của nó. Khi đó
$$ x^2 = (x^2 + y^2 - 1) - (y + 1)(y - 1) \in J , $$
nên $x \in \operatorname{rad}(J)$. Hai đường này chỉ gặp nhau tại $(0, 1)$, nơi $x$ triệt tiêu. Nhưng $x \notin J$, vì $J = (x^2, y - 1)$. Sự tiếp xúc kép giữa tiếp tuyến và đường tròn được ghi lại trong $J$ nhưng bị mất trong $V(J)$.

## Thêm một biến

Để quyết định $f$ có nằm trong $\operatorname{rad}(J)$ hay không, có một phương pháp của Rabinowitsch [@rabinowitsch1930]. Thêm một biến mới $t$ và phương trình $tf = 1$. Tại một điểm $a \in V(J)$ với $f(a) \neq 0$, phương trình này có nghiệm $t = 1/f(a)$. Nếu $f$ triệt tiêu trên $V(J)$ thì hệ mở rộng không có nghiệm. Việc chuyển từ $J$ sang iđêan $(J, 1 - tf)$ của $P[t]$ là **thủ thuật Rabinowitsch**.

::: lemma lem:nlst-rabinowitsch (Tiêu chuẩn thuộc căn)
Cho $k$ là một trường bất kỳ, $J$ là một iđêan của $P$ và $f \in P$. Khi đó $f \in \operatorname{rad}(J)$ đúng khi $1$ nằm trong iđêan $(J, 1 - tf)$ của $P[t]$.
:::

::: proof
Nếu $f^N \in J$ thì
$$ 1 = t^N f^N + (1 - t^N f^N) , $$
và $1 - tf$ chia hết $1 - (tf)^N$. Vậy $1 \in (J, 1 - tf)$.

Ngược lại, giả sử $1 = \sum_i g_i f_i + h\,(1 - tf)$ với $f_i \in J$ và $g_i, h \in P[t]$. Nếu $f = 0$ thì $f \in \operatorname{rad}(J)$. Giả sử $f \neq 0$. Thế $t = 1/f$, đây là một đồng cấu từ $P[t]$ vào $P[1/f] \subseteq k(x_1, \dots, x_n)$. Hạng tử cuối trở thành $0$, và
$$ 1 = \sum_i g_i(x_1, \dots, x_n, 1/f)\, f_i . $$
Cho $N$ không nhỏ hơn bậc theo $t$ của mọi $g_i$. Nhân với $f^N$ sẽ khử các mẫu số. Vậy $f^N = \sum_i G_i f_i$ với $G_i = f^N g_i(x_1, \dots, x_n, 1/f) \in P$, và $f^N \in J$.
:::

::: lean lem:nlst-rabinowitsch
:::

Về mặt đại số, mặt $tf = 1$ của @fig:nlst-rabinowitsch chính là đẳng cấu $P[t]/(1 - tf) \cong P[1/f]$ của @prop:lclz-away-quotient.

::: figure fig:nlst-rabinowitsch {fig=a7-nlst-rabinowitsch width=0.75}
Thủ thuật Rabinowitsch với $f = x$ trên mặt phẳng có tọa độ $x$ và $y$. Trên mỗi điểm với $f \neq 0$ có một điểm của mặt $t f = 1$, ở độ cao $t = 1/f$. Mặt này không có điểm nào nằm trên đường thẳng $f = 0$, và nó vọt lên hoặc tụt xuống không bị chặn khi tiến gần đường thẳng này.
:::

## Định lý

::: theorem thm:nlst-strong (Định lý không điểm mạnh)
Cho $k$ là một trường đóng đại số và $J$ là một iđêan của $P = k[x_1, \dots, x_n]$. Khi đó
$$ I(V(J)) = \operatorname{rad}(J) . $$
Nói cách khác, nếu $f$ triệt tiêu tại mọi không điểm chung của $J$ thì $f^N \in J$ với một $N \geq 1$ nào đó.
:::

::: proof
Một chiều bao hàm là @eq:nlst-easy-inclusion. Cho $f \in I(V(J))$. Giả sử $(a, c) \in k^n \times k$ là một không điểm của iđêan $(J, 1 - tf)$ của $P[t]$. Khi đó $a \in V(J)$, nên $f(a) = 0$, và $1 - c f(a) = 1 \neq 0$, mâu thuẫn. Vậy iđêan này không có không điểm nào trong $k^{n+1}$. Theo phần 2 của @thm:nlst-weak, nó chứa $1$. Theo @lem:nlst-rabinowitsch, $f \in \operatorname{rad}(J)$.
:::

::: lean thm:nlst-strong
:::

Định lý sai trên $\mathbb{R}$, chẳng hạn với $J = (x^2 + y^2 + 1)$, khi đó $V(J) = \emptyset$. Với mọi trường $k$, định lý đúng dưới một dạng đã thay đổi. Nếu $f \in P$ triệt tiêu tại mọi không điểm của $J$ trong $\overline{k}^n$ thì $f \in \operatorname{rad}(J)$. Chứng minh vẫn như trên, với phần 2 của @cor:nlst-any-field thay cho @thm:nlst-weak.

Theo @cor:prsp-radical-primes, $\operatorname{rad}(J)$ là giao của mọi iđêan nguyên tố chứa $J$. Ở đây chỉ cần các iđêan tối đại $\mathfrak{m}_a$ với $a \in V(J)$ là đủ.

## Iđêan và đa tạp

::: proposition prop:nlst-varieties (Iđêan căn và đa tạp afin)
Cho $k$ là một trường đóng đại số và $P = k[x_1, \dots, x_n]$. Các ánh xạ $X \mapsto I(X)$ và $J \mapsto V(J)$ là các song ánh ngược nhau giữa các đa tạp afin $X \subseteq k^n$ và các iđêan căn $J$ của $P$. Chúng đảo ngược quan hệ bao hàm. Qua các song ánh này:

1. các đa tạp bất khả quy tương ứng với các iđêan nguyên tố;
2. các điểm tương ứng với các iđêan tối đại.
:::

::: proof
Cho $X = V(S)$. Khi đó $S \subseteq I(X)$, nên $V(I(X)) \subseteq V(S) = X$, và $X \subseteq V(I(X))$ đúng theo định nghĩa. Iđêan $I(X)$ là iđêan căn, vì $f(a)^N = 0$ kéo theo $f(a) = 0$ trong $k$. Nếu $J$ là một iđêan căn thì $I(V(J)) = \operatorname{rad}(J) = J$ theo @thm:nlst-strong. Vậy hai ánh xạ là ngược của nhau. Cả hai đều đảo ngược quan hệ bao hàm, theo định nghĩa của chúng.

1. Cho $X$ bất khả quy. Khi đó $X \neq \emptyset$, nên $1 \notin I(X)$. Giả sử $fg \in I(X)$. Khi đó $X$ là hợp của hai đa tạp $X \cap V(f)$ và $X \cap V(g)$, nên một trong hai bằng $X$. Do đó $f \in I(X)$ hoặc $g \in I(X)$, và $I(X)$ là nguyên tố. Ngược lại, giả sử $I(X)$ là nguyên tố. Khi đó $X \neq \emptyset$. Giả sử $X = W_1 \cup W_2$ với các đa tạp $W_1, W_2 \neq X$. Khi đó $I(W_i) \neq I(X)$, nên có $f_i \in I(W_i)$ nằm ngoài $I(X)$. Tích $f_1 f_2$ triệt tiêu trên $W_1$ và trên $W_2$, nên $f_1 f_2 \in I(X)$, mâu thuẫn với việc $I(X)$ là nguyên tố.
2. Đây là phần 1 của @thm:nlst-weak. Một iđêan tối đại là nguyên tố, nên nó là iđêan căn.
:::

::: lean prop:nlst-varieties
:::

Trên mọi trường, $X \mapsto I(X)$ là đơn ánh, và $X$ bất khả quy đúng khi $I(X)$ là nguyên tố, với cùng lập luận. @fig:nlst-dictionary cho thấy bốn cặp của bộ từ điển này.

::: figure fig:nlst-dictionary {fig=a7-nlst-dictionary width=0.85}
Bốn iđêan căn của $k[x, y]$ và các đa tạp của chúng, với $k$ đóng đại số. Bên trái, các iđêan lớn dần từ dưới lên trên. Bên phải, các đa tạp nhỏ dần từ cả mặt phẳng tới tập rỗng. Ba iđêan đầu là nguyên tố và các đa tạp của chúng bất khả quy. Iđêan thứ ba là tối đại, và đa tạp của nó là một điểm.
:::

A4 đã viết mỗi đa tạp thành một hợp hữu hạn các đa tạp bất khả quy (A4, @prop:noeth-components). Với $X = V(J)$, mệnh đề trên biến các thành phần của nó thành các iđêan nguyên tố tối tiểu trên $J$, tức các iđêan nguyên tố cô lập của @prop:pdec-isolated-minimal, và $\operatorname{rad}(J)$ là giao của chúng. Điều này khớp với @cor:prsp-minimal-components. Một iđêan nguyên tố nhúng của $J$ (@def:pdec-embedded-prime) không cho thành phần nào.

## Vành tọa độ

::: definition def:nlst-coordinate-ring (Vành tọa độ)
Cho $k$ là một trường và $X \subseteq k^n$ là một đa tạp afin. **Vành tọa độ** của $X$ là
$$ k[X] = k[x_1, \dots, x_n]/I(X) . $$
:::

::: lean def:nlst-coordinate-ring
:::

Hai đa thức có cùng lớp trong $k[X]$ đúng khi chúng nhận cùng giá trị trên $X$. Vậy $k[X]$ là vành các hàm $X \to k$ cho bởi đa thức. Các lớp của $x_1, \dots, x_n$ là các hàm tọa độ, và chúng sinh ra vành này. Vành $k[X]$ là một đại số afin rút gọn, và nó là một miền nguyên đúng khi $X$ bất khả quy.

Bây giờ cho $k$ đóng đại số. Mọi đại số afin rút gọn $A$ đều là một vành tọa độ. Thật vậy, $A \cong P/J$ với $J$ là iđêan căn, và $J = I(V(J))$, nên $A \cong k[V(J)]$. Các iđêan tối đại của $k[X]$ là ảnh của các iđêan tối đại $\mathfrak{m}_a \supseteq I(X)$, tức là của những iđêan với $a \in X$. Vậy các điểm của $X$ chính là các iđêan tối đại của $k[X]$.

::: example ex:nlst-coordinate-rings
Cho $k$ đóng đại số.

1. Parabol $y = x^2$ có vành tọa độ $k[x, y]/(y - x^2) \cong k[x]$, giống như một đường thẳng.
2. Hypebol $xy = 1$ có vành tọa độ $k[x, y]/(xy - 1) \cong k[x, 1/x]$. Vành này không đẳng cấu với $k[x]$ như một $k$-đại số, vì nó có các phần tử khả nghịch không phải là hằng số.
3. Đường cong có điểm lùi $y^2 = x^3$ có vành tọa độ $k[x, y]/(y^2 - x^3) \cong k[t^2, t^3]$, theo @exr:intx-cusp-curve. Vành này là một miền nguyên, nên đường cong bất khả quy.
4. Hai trục $xy = 0$ có vành tọa độ $k[x, y]/(xy)$, vành này không phải là miền nguyên.

Trong mỗi trường hợp, iđêan được sinh bởi một đa thức không có nhân tử lặp. Trong miền phân tích duy nhất $k[x, y]$, một iđêan như vậy là iđêan căn, nên theo định lý không điểm mạnh nó bằng $I(X)$.
:::

Một đồng cấu $k$-đại số $\varphi : k[Y] \to k[X]$ cho một ánh xạ $X \to Y$ theo chiều ngược lại, $\mathfrak{n} \mapsto \varphi^{-1}(\mathfrak{n})$, theo phần 2 của @prop:nlst-residue-fields. Nếu $Y \subseteq k^r$ và $\varphi$ gửi lớp của $y_j$ tới $p_j$ thì đó là ánh xạ $a \mapsto (p_1(a), \dots, p_r(a))$. Mục tiếp theo dùng điều này cho $Y = k^r$.

::: check chk:nlst-strong
1. Tìm $I(V(J))$ với $J = (x^2 y^3)$ trong $\mathbb{C}[x, y]$.
2. Dùng đồng nhất thức $1 = t^2 x^2 + (1 + tx)(1 - tx)$ để chứng minh rằng $x$ nằm trong căn của $J = (x^2 + y^2 - 1, y - 1)$. Số mũ $2$ đến từ đâu?
3. Cho $k$ đóng đại số, và cho $f, g \in k[x, y]$ bất khả quy với $V(f) = V(g)$. Chứng minh rằng $g = cf$ với một hằng số $c \neq 0$.
:::
