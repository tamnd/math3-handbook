---
title: "Lời giải"
source: content/G9-differential-topology/01-sard-theorem/solutions.md
source_hash: "b365b6a6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:msrd-opening
1. Ta có $df = 2x(y - 1) \, dx + x^2 \, dy$. Vi phân này bằng $0$ khi và chỉ khi $x = 0$. Vậy các điểm tới hạn tạo thành đường thẳng $x = 0$, và giá trị tới hạn duy nhất là $0$.
2. Hàm Cantor liên tục nhưng không thuộc lớp $C^1$. Tại các điểm của $K$, các tỉ số gia của nó không bị chặn, vì trên một khoảng của bước $n$ hàm đi lên $2^{-n}$ trên độ dài $3^{-n}$. Vậy các điểm của $K$ không phải là điểm tới hạn của một hàm thuộc lớp $C^1$.
3. Có. Hàm hằng là một ví dụ. Một hàm chỉ không đổi trên một tập mở nào đó là một ví dụ khác.
:::

::: answer chk:msrd-small-sets
1. Có. Cho $x, y \in A$ và $x \neq y$. Khi đó $|x^2 - y^2| = (x + y)|x - y|$. Nếu $1/j$ là số lớn hơn trong hai số thì $|x - y| \geq \frac1j - \frac{1}{j+1} \geq \frac{1}{2j^2}$. Vậy khi $|x - y| < \delta$ ta có $x + y \leq 2/j \leq 2\sqrt{2\delta}$. Số này không vượt quá $\varepsilon$ khi $\delta$ nhỏ.
2. Với một tập tùy ý, các lát cắt có thể có độ đo không trong khi tập đó thì không: tiên đề chọn cho một tập như vậy, thậm chí một tập có nhiều nhất một điểm trong mỗi lát cắt. Chứng minh dùng @lem:pou-fubini, và bổ đề này cần các tập compact: một phủ của một lát cắt compact bằng các hộp mở cũng phủ mọi lát cắt ở gần nó.
3. Khoảng $s$ hình vuông, sai khác một nhân tử hằng số. Nếu $|f(x) - f(y)| \leq \varepsilon|x - y|$ thì tổng độ dài của các ảnh không vượt quá một hằng số nhân với $s \cdot \varepsilon/s = \varepsilon$. Vậy số mũ $1$ là đủ.
:::

::: answer chk:msrd-flat
1. Hàm $xy$ triệt tiêu trên $A$, và $d(xy) = y \, dx + x \, dy$ chỉ bằng $0$ tại gốc tọa độ. Cho $f$ là một hàm bất kỳ thuộc lớp $C^1$ và triệt tiêu trên $A$. Cả hai đạo hàm riêng bằng $0$ tại gốc tọa độ. Vậy $A''$ là gốc tọa độ, và $A'$ là phần còn lại.
2. Không điểm nào của $K$ là điểm cô lập. Vậy $A' = \varnothing$ trong cả hai bước quy nạp, và các mảnh là $K \cap B_i$ với các khoảng compact $B_i$ và các phép bao hàm $\psi_i$. Mọi điểm của $\mathbb{Z}$ đều cô lập, nên $A_0 = \mathbb{Z}$ và không có mảnh nào khác.
3. Khi lấy tích phân dọc theo đoạn thẳng từ $y$ đến $x$. Đoạn thẳng phải nằm trong $B_i$, vì $\psi_i$ chỉ được xác định ở đó.
:::

::: answer chk:msrd-theorem
1. Với $\det$ ta có $m = 9$ và $n = 1$, nên $k = 9$. Với $\mathbb{R}^9 \to \mathbb{R}^8$, hai đạo hàm là đủ.
2. Khi dùng @lem:msrd-slices. Ảnh $f(S_r \cap V)$ phải là hợp đếm được của các tập compact.
3. Tại gốc tọa độ, $df = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ có hạng $1$. Tại các điểm tới hạn khác, cột thứ hai bằng $0$ còn cột thứ nhất khác $0$, nên hạng cũng là $1$.
4. Số mũ là $k - 1 = 1$, và $kn - m = 4 - 3 = 1$.
:::

::: answer chk:msrd-sharp
1. Đối với $C$, các khoảng có độ dài $\frac14 \cdot \frac13 = \frac1{12}$ và các khoảng hở có độ dài $\frac14 \cdot \frac1{12} = \frac1{48}$. Đối với $K$, các độ dài là $\frac19$ và $\frac1{27}$.
2. Ta có $1 = 0 + 1$. Với $\frac54$, lấy $1$ và $\frac14$. Số $\frac14 = 2\sum_{j \geq 1} 9^{-j}$ có các chữ số $0, 2, 0, 2, \dots$ trong hệ cơ số ba, nên nó nằm trong $K$.
3. Khi đó $C = K$, mọi độ dốc bằng $1$, và giá trị lớn nhất của đạo hàm trên mỗi khoảng hở là $2$. Đạo hàm $G$ không liên tục tại các điểm của $C$. Các độ dốc phải tiến tới $0$.
4. Không. Điểm $(x, y)$ là điểm tới hạn khi và chỉ khi $g'(x) = g'(y) = 0$. Điều kiện này đúng với mọi $x, y$ nằm ngoài $(0, 1)$, vì ở đó $g$ không đổi.
5. Đặt $P = \frac1t + \frac1{1-t} = \frac{1}{t(1-t)}$. Khi đó $P^2 = w^2 + 4P$, nên $P = 2 + \sqrt{w^2 + 4}$. Do đó $-w' = \frac1{t^2} + \frac1{(1-t)^2} = P^2 - 2P = w^2 + 4 + 2\sqrt{w^2 + 4}$, và $h' = -w'/\bigl(4\cosh^2(w/2)\bigr)$. Dùng $2\cosh^2(w/2) = 1 + \cosh w \geq 2 + w^2/2$ và $\sqrt{w^2 + 4} \leq 2 + w^2/4$, ta được $h' \leq (8 + \frac32 w^2)/(4 + w^2) \leq 2$. Với $t = \frac12$ ta có $w = 0$ và $h' = 2$.
:::

::: answer chk:msrd-boundary
1. Cho $q_1, q_2, \dots$ là các số hữu tỉ. Lấy $f$ là một hàm trơn với $f(x) = q_j$ ở gần $x = j$, và giữa các điểm này hàm nối các hằng số bằng các hàm bậc thang trơn. Mỗi số hữu tỉ là một giá trị tới hạn. Tập các giá trị chính quy trù mật và không chứa số hữu tỉ nào, nên nó không phải là tập mở.
2. Với $c \neq \pm 1$. Các điểm tới hạn của $\partial f$ trên đường tròn là $(\pm 1, 0)$, với các giá trị $\pm 1$. Với $|c| < 1$, nghịch ảnh là một đoạn thẳng với hai đầu mút, và với $|c| > 1$, nghịch ảnh rỗng. Với $c = \pm 1$, nghịch ảnh là một điểm của đường tròn. Một điểm là một đa tạp không có biên, nhưng $f^{-1}(c) \cap \partial X$ lại là điểm này.
3. $M_c = f^{-1}([0, c])$ là nghịch ảnh của một tập compact (rỗng khi $c < 0$).
:::

::: answer chk:msrd-whitney
1. Nếu $F$ là ánh xạ riêng thì ảnh của nó đóng (@thm:sie-proper-embedding). Ngược lại, cho ảnh là tập đóng và $L \subseteq \mathbb{R}^N$ là tập compact. Khi đó $L \cap F(M)$ compact, và $F$ là một phép đồng phôi lên $F(M)$. Vậy $F^{-1}(L)$ compact.
2. Chẳng hạn $(x, y) \mapsto \bigl( x, y, 1/(1 - x^2 - y^2) \bigr)$, một cái bát dâng lên vô cực ở phía trên đường tròn đơn vị.
3. Giá của các hàm trong cùng một họ rời nhau, nên ở gần mỗi điểm, tổng có nhiều nhất một số hạng khác $0$. Với một họ duy nhất, các ánh xạ của hai lớp kề nhau sẽ được cộng lại ở chỗ chúng chồng lên nhau, và tổng của hai phép dìm đơn ánh không nhất thiết là một phép dìm đơn ánh.
4. Ở hàm vét cạn. Hàm này tồn tại vì $M$ có một phủ đếm được bằng các tập có bao đóng compact. Việc dùng @prop:pou-mini-sard cũng cần đếm được bản đồ.
:::

::: answer chk:msrd-computing
1. Điểm $\frac12$ là điểm giữa của khoảng hở $(\frac14, \frac34)$ của bước $0$. Với $t = \frac12$ ta được $g(\frac12) = \frac13(1 + \frac12) = \frac12$ và $g'(\frac12) = s_0 h'(\frac12) = \frac23 \cdot 2 = \frac43$.
2. Lấy tích phân của đạo hàm cấp hai dọc theo đoạn thẳng từ $p$ đến $z$. Vì $df_p = 0$, ta được $|df_z| \leq B|z - p| \leq Bh$. Với $q$ trên đoạn thẳng, ta được $|df_q| \leq B|q - p|$ theo cùng cách đó. Lấy tích phân lần thứ hai, ta được $|f(z) - f(p)| \leq \frac12 B|z - p|^2$.
3. Một điểm tới hạn không suy biến là điểm cô lập, nên trên mặt xuyến chỉ có hữu hạn điểm như vậy. Ở gần một điểm $p$ như vậy, ta có $|df_z| \geq a|z - p|$, với một số $a > 0$ chung cho mọi điểm. Bên ngoài các lân cận này, $|df|$ có giá trị nhỏ nhất dương, vì mặt xuyến compact. Vậy khi $s$ lớn, mọi điểm được đánh dấu $z$ nằm trong các lân cận đó, và mỗi điểm cách một điểm tới hạn $p$ không quá $Bh/a$. Khi đó $|f(z) - f(p)| \leq \frac12 B(Bh/a)^2$, và khoảng quanh $f(z)$ có độ dài $Bh^2$. Cả hai là hằng số nhân với $h^2$, tức là hằng số nhân với $1/s^2$.
:::

## Bài tập

::: solution exr:msrd-cubic
Ta có $df = (3x^2 - 3) \, dx + 2y \, dy$. Các điểm tới hạn là $(1, 0)$ và $(-1, 0)$, với các giá trị $-2$ và $2$. Vậy theo @prop:msrd-sublevel, tập $f \leq c$ là một đa tạp có biên với mọi $c \neq \pm 2$.
:::

::: solution exr:msrd-constant
Cho $\dim N \geq 1$. Khi đó $df_p = 0$ không là toàn ánh, nên mỗi điểm của $M$ là điểm tới hạn. Có một giá trị tới hạn. Nếu $\dim N = 0$ thì $df_p$ là toàn ánh lên không gian $\{0\}$, và không có điểm tới hạn nào. Định lý đòi hỏi $k \geq \max(m - n + 1, 1)$, và $f$ trơn, nên nó thuộc mọi lớp.
:::

::: solution exr:msrd-saddle
Điểm tới hạn duy nhất là gốc tọa độ, với giá trị $0$. Vậy mọi $c \neq 0$ là giá trị chính quy. Với $c > 0$, tập mức là một đường hypebol có một nhánh trong $x > 0$ và một nhánh trong $x < 0$. Với $c < 0$, các nhánh nằm trong $y > 0$ và trong $y < 0$. Tập mức của $0$ gồm hai đường thẳng $y = \pm x$. Đây không phải là một đa tạp. Trong tập này, một lân cận liên thông nhỏ của gốc tọa độ tách thành bốn phần nếu ta bỏ gốc tọa độ đi, còn một khoảng thì tách thành hai phần.
:::

::: solution exr:msrd-determinant
Với $\det = x_{11}x_{22} - x_{12}x_{21}$, các đạo hàm riêng là $x_{22}, -x_{21}, -x_{12}, x_{11}$. Chúng chỉ cùng bằng $0$ tại ma trận $0$. Vậy $0$ là giá trị tới hạn duy nhất, và $\det^{-1}(c)$ là một đa tạp con có số chiều $3$ với mỗi $c \neq 0$. Với $c = 0$, chỉ các ma trận có hạng $1$ tạo thành một đa tạp con có số chiều $3$.
:::

::: hint exr:msrd-line
Cho $R, \varepsilon > 0$, và gọi $E_j$ là tập các điểm $x \in [-R, R]$ sao cho $|f(y) - f(x)| \leq \varepsilon|y - x|$ mỗi khi $|y - x| < 1/j$. Hãy chứng tỏ $E_j$ đóng. Ảnh của $E_j$ có thể dài đến đâu?
:::

::: solution exr:msrd-line
Lấy $R$, $\varepsilon$ và $E_j$ như trong gợi ý. Hàm $f$ liên tục. Cho $x_i \in E_j$ với $x_i \to x$, và cho $|y - x| < 1/j$. Khi đó $|y - x_i| < 1/j$ khi $i$ lớn, và lấy giới hạn của $|f(y) - f(x_i)| \leq \varepsilon|y - x_i|$ ta thấy $x \in E_j$. Vậy $E_j$ compact, và $f(E_j)$ cũng vậy.

Cắt $[-R, R]$ thành các khoảng $I$ có độ dài nhỏ hơn $1/j$. Với $x, y \in E_j \cap I$ ta có $|f(x) - f(y)| \leq \varepsilon|x - y|$. Vậy $f(E_j \cap I)$ nằm trong một khoảng độ dài $\varepsilon|I|$, và $f(E_j)$ có độ dài không vượt quá $2R\varepsilon$.

Nếu $|x| \leq R$ và $f'(x) = 0$ thì $x \in E_j$ với một $j$ nào đó. Các tập này thỏa mãn $E_1 \subseteq E_2 \subseteq \cdots$. Vậy các giá trị đang xét nằm trong hợp tăng của các tập compact $f(E_j)$. Theo tính cộng tính đếm được của độ đo Lebesgue, hợp này có độ đo không vượt quá $2R\varepsilon$. Ở đây $\varepsilon$ tùy ý, nên các giá trị tại các điểm của $[-R, R]$ có độ đo không. Lấy hợp theo $R = 1, 2, \dots$
:::

::: solution exr:msrd-square-curve
1. Cho $|\gamma'| \leq L$ với $L > 0$. Cắt $[0, 1]$ thành $s$ phần bằng nhau. Ảnh của mỗi phần nằm trong một hình vuông cạnh $2L/s$. Tổng diện tích không vượt quá $s \cdot 4L^2/s^2 = 4L^2/s$, và số này tiến tới $0$.
2. Nếu hai điểm của $K$ có khoảng cách nhỏ hơn $3^{-2n}$ thì $2n$ chữ số đầu của chúng trùng nhau. Khi đó $n$ chữ số đầu của cả hai tọa độ của các ảnh trùng nhau, và mỗi tọa độ thay đổi không quá $2^{-n}$. Vậy ánh xạ liên tục trên $K$. Nó là toàn ánh lên $[0, 1]^2$, vì mỗi số trong $[0, 1]$ có một khai triển nhị phân. Trên mỗi khoảng hở $(a, b)$ của $K$, lấy ánh xạ tuyến tính có các giá trị đã cho tại $a$ và $b$. Các giá trị của nó nằm trong hình vuông, vì hình vuông lồi. Ánh xạ mở rộng liên tục tại mỗi điểm của $K$. Ở gần một điểm như vậy, mọi giá trị tại các điểm của $K$ đều gần giá trị tại điểm đó. Trên một khoảng hở ngắn ở gần điểm đó, các giá trị nằm trên đoạn thẳng nối hai giá trị như vậy. Tại một đầu mút của một khoảng hở, ánh xạ tuyến tính có đúng giới hạn cần có.
:::

::: solution exr:msrd-middle-parts
Xét hai khoảng của bước $n$ có độ dài $\ell = r^n$ và các điểm đầu $a$ và $b$. Tổng của chúng là khoảng $[a + b, a + b + 2\ell]$. Các tổng của những phần ở bước $n + 1$ của chúng bắt đầu tại $a + b$, tại $a + b + (1 - r)\ell$ (hai lần) và tại $a + b + 2(1 - r)\ell$. Chúng có độ dài $2r\ell$.

Cho $r \geq \frac13$. Khi đó $2r \geq 1 - r$, nên ba khoảng này phủ $[a + b, a + b + 2\ell]$. Cho $c \in [0, 2]$. Từng bước một, ta tìm được các khoảng $I_n$ và $J_n$ của bước $n$ với $c \in I_n + J_n$, $I_{n+1} \subseteq I_n$ và $J_{n+1} \subseteq J_n$. Điểm chung $x$ của các $I_n$ và điểm chung $y$ của các $J_n$ nằm trong $K_r$. Ta có $|x + y - c| \leq 2r^n$ với mọi $n$, nên $x + y = c$.

Cho $r < \frac13$. Ở mỗi bước, một khoảng các tổng được thay bằng ba khoảng. Vậy $K_r + K_r$ nằm trong $3^n$ khoảng độ dài $2r^n$. Tổng độ dài $2(3r)^n$ tiến tới $0$.
:::

::: solution exr:msrd-onto
Ảnh có độ đo không (@sec:msrd-small-sets). Đa tạp $N$ khác rỗng, nên nó chứa miền của một bản đồ, và ảnh của miền này trong bản đồ là một tập mở của $\mathbb{R}^n$ và không có độ đo không. Vậy ảnh của ánh xạ không phải là $N$. Chứng minh phủ $M$ bằng đếm được bản đồ, và ở đây nó dùng việc $M$ thỏa tiên đề đếm được thứ hai. Cho $M$ là tập $\mathbb{R}$ với tôpô rời rạc. Tập này thỏa mãn các điều kiện còn lại của một đa tạp có số chiều $0$. Ánh xạ đồng nhất $M \to \mathbb{R}$ là hằng địa phương, nên nó trơn, và nó là toàn ánh.
:::

::: solution exr:msrd-polynomial
Đạo hàm có bậc $d - 1$ và khác $0$, nên nó có nhiều nhất $d - 1$ nghiệm. Với $d$ chẵn, đạo hàm có bậc lẻ và có một nghiệm, nên có một giá trị tới hạn. Với $d$ lẻ, đa thức $x^d + x$ có đạo hàm $dx^{d-1} + 1 > 0$ và không có giá trị tới hạn nào. Vậy câu trả lời là: với các $d$ chẵn. Với bậc $4$, lấy đạo hàm $12x(x - 1)(x + 2) = 12x^3 + 12x^2 - 24x$. Đa thức $3x^4 + 4x^3 - 12x^2$ có các giá trị tới hạn $0$ tại $0$, $-5$ tại $1$ và $-32$ tại $-2$.
:::

::: solution exr:msrd-shifts
Gọi $C_j \subseteq \mathbb{R}^n$ là tập các giá trị tới hạn của $f_j$. Tập này có độ đo không, và mỗi tập $C_j - q$ với $q \in \mathbb{Q}^n$ cũng vậy. Có đếm được cặp $(j, q)$. Vậy hợp của các tập $C_j - q$ có độ đo không, và có một điểm $a$ nằm ngoài hợp này. Khi đó $a + q \notin C_j$ với mọi $j$ và $q$. Đối với một hàm $f \colon M \to \mathbb{R}$, mọi mức $a + j$ với $j \in \mathbb{Z}$ đều chính quy. Chúng cắt $M$ thành các phần $a + j \leq f \leq a + j + 1$. Áp dụng @prop:msrd-sublevel cho $f$ và $-f$, ta thấy mỗi phần là một đa tạp có biên, vì hai tập mức của nó rời nhau.
:::

::: hint exr:msrd-sum-of-m
Trong phần 1, hãy xét mọi số mũ $i - mn$. Trong phần 2, hãy so sánh độ dài của một khoảng hở ở bước $n$ của $K_i$ với $2^{-mn}$, và bắt đầu với đạo hàm cấp cao nhất.
:::

::: solution exr:msrd-sum-of-m
1. Khi $0 \leq i \leq m - 1$ và $n \geq 1$, số $mn - i$ nhận mỗi giá trị $1, 2, 3, \dots$ đúng một lần. Vậy các phần tử của $K_0 + \dots + K_{m-1}$ là các tổng $\sum_{j \geq 1} \varepsilon_j 2^{-j}$ với $\varepsilon_j \in \{0, 1\}$. Theo khai triển nhị phân, đó là các số trong $[0, 1]$.
2. Nếu cố định $\varepsilon_1, \dots, \varepsilon_n$ thì các số hạng còn lại có tổng nằm giữa $0$ và $\kappa_n = \sum_{j > n} 2^{i - mj} = 2^{i - mn}/(2^m - 1)$. Vậy $K_i$ là một tập Cantor trong $[0, \kappa_0]$ với $2^n$ khoảng độ dài $\kappa_n$ ở bước $n$. Khoảng hở của bước $n$ nằm giữa các tổng với $\varepsilon_{n+1} = 0$ và các tổng với $\varepsilon_{n+1} = 1$. Nó có độ dài
$$ d_n = 2^{i - m(n+1)} - \kappa_{n+1} = 2^{i - m(n+1)} \, \frac{2^m - 2}{2^m - 1} , \qquad 0 < d_n \leq 2^{-mn} . $$
   Gọi $b_n = 2^{-n}/((n+1)(n+2))$ là độ dài của các khoảng hở ở bước $n$ của $C$, và gọi $h$ là hàm bậc thang trong @lem:msrd-cantor-function. Với $1 \leq j \leq m - 1$, cho $G_j$ bằng $0$ trên $C$ và bên ngoài $[0, 1]$. Trên một khoảng hở $(a, b)$ của bước $n$, đặt
$$ G_j(x) = d_n b_n^{-j} \, h^{(j)}\Bigl( \frac{x - a}{b_n} \Bigr) . $$
   Với $c_j = \max |h^{(j)}|$ ta có
$$ |G_j| \leq c_j 2^{-mn} \bigl( 2^n(n+1)(n+2) \bigr)^j \leq c_j 2^{-n} \bigl( (n+1)(n+2) \bigr)^{m-1} $$
   trên khoảng hở này, và vế phải tiến tới $0$ khi $n \to \infty$. Các đạo hàm của $h$ tiến tới $0$ tại hai đầu $0$ và $1$. Vậy $G_j$ liên tục, theo lập luận trong chứng minh của @lem:msrd-cantor-function.

   Đặt $g_i(x) = \int_0^x G_1$. Khi đó $g_i$ thuộc lớp $C^1$ với $g_i' = G_1$. Với $1 \leq j \leq m - 2$ ta có $G_j(x) = \int_0^x G_{j+1}$. Thật vậy, trong mỗi khoảng hở, $G_{j+1}$ là đạo hàm của $G_j$, và tích phân của nó trên cả khoảng hở bằng $0$, vì $G_j$ tiến tới $0$ ở cả hai đầu. Vì $C$ có độ đo không, chỉ khoảng hở chứa $x$ có đóng góp, và đóng góp đó là $G_j(x)$. Vậy $G_j$ thuộc lớp $C^1$ và có đạo hàm $G_{j+1}$. Do đó $g_i$ thuộc lớp $C^{m-1}$, và các đạo hàm cấp $1, \dots, m - 1$ của nó bằng $0$ trên $C$. Tích phân của $G_1 \geq 0$ trên một khoảng hở của bước $n$ là $d_n$. Các khoảng ở bước $n$ của $K_i$ có tổng độ dài $2^n\kappa_n \to 0$. Vậy, như trong chứng minh của bổ đề, $g_i$ đưa mỗi điểm của $C$ tới điểm của $K_i$ có cùng địa chỉ, và $g_i(C) = K_i$.
3. Đặt $f(x) = g_0(x_1) + g_1(x_2) + \dots + g_{m-1}(x_m)$. Hàm này thuộc lớp $C^{m-1}$. Mọi đạo hàm riêng cấp $1$ của nó bằng $0$ trên $C^m = C \times \dots \times C$, và $f(C^m) = K_0 + \dots + K_{m-1} = [0, 1]$.
:::

::: hint exr:msrd-planes
Một mặt phẳng có vectơ pháp tuyến đơn vị $a$ tiếp xúc với $S$ tại $p$ khi và chỉ khi $a$ là pháp tuyến của $S$ tại $p$ và $c = p \cdot a$. Có bao nhiêu cặp như vậy?
:::

::: solution exr:msrd-planes
1. Xét $f_a \colon S \to \mathbb{R}$, $f_a(p) = p \cdot a$. Theo định lý Sard, hầu hết mọi $c$ là giá trị chính quy. Khi đó $f_a^{-1}(c)$ là tập rỗng hoặc là một đường cong trơn (@thm:sie-regular-level-set), và nó là giao của $S$ với mặt phẳng.
2. Mặt phẳng của $(a, c)$ tiếp xúc với $S$ tại $p$ khi và chỉ khi $p \cdot a = c$ và $a \perp T_pS$. Phủ $S$ bằng đếm được các tập mở $V_i$, mỗi tập có một trường pháp tuyến đơn vị trơn $\nu_i$. Khi đó các cặp đang xét là các điểm thuộc ảnh của các ánh xạ
$$ V_i \to S^2 \times \mathbb{R} , \qquad p \mapsto \bigl( \pm\nu_i(p), \, \pm p \cdot \nu_i(p) \bigr) . $$
   Có đếm được các ánh xạ như vậy, và chúng là các ánh xạ trơn từ các mặt vào một đa tạp có số chiều $3$. Theo @prop:pou-mini-sard, các ảnh có độ đo không.
:::

::: solution exr:msrd-one-more
1. Nếu $M = \varnothing$ thì không có gì phải chứng minh. Cho $\rho$ là một hàm vét cạn trơn (@prop:pou-exhaustion). Ánh xạ $(F, \rho) \colon M \to \mathbb{R}^{N+1}$ là đơn ánh, và đạo hàm của nó là đơn ánh, vì $F$ có các tính chất này. Nghịch ảnh của một tập compact là một tập con đóng của một tập compact $\rho \leq R$ nào đó, nên nó compact. Một phép dìm đơn ánh và là ánh xạ riêng thì là một phép nhúng có ảnh đóng (@thm:sie-proper-embedding).
2. Phép bao hàm là một phép nhúng. Giả sử $F \colon \mathbb{R}^2 \setminus \{0\} \to \mathbb{R}^2$ là một phép nhúng có ảnh đóng. Hai số chiều bằng nhau, nên $F$ là một vi phôi địa phương, và ảnh là tập mở. Ảnh cũng là tập đóng và khác rỗng, nên nó là $\mathbb{R}^2$. Khi đó $\mathbb{R}^2 \setminus \{0\}$ đồng phôi với $\mathbb{R}^2$. Điều này sai, vì chỉ một trong hai không gian là đơn liên.
:::

::: hint exr:msrd-dense-embeddings
Bắt đầu với $(f, e) \colon M \to \mathbb{R}^{N+q}$, trong đó $e \colon M \to \mathbb{R}^q$ là một phép nhúng, rồi lần lượt bỏ các tọa độ cuối. Để thực hiện một bước, hãy xét một phép dìm đơn ánh $(g, s) \colon M \to \mathbb{R}^{N'} \times \mathbb{R}$ với $N' \geq 2n + 1$. Với những $a \in \mathbb{R}^{N'}$ nào thì $g + sa$ không phải là một phép dìm đơn ánh?
:::

::: solution exr:msrd-dense-embeddings
Cho $(g, s) \colon M \to \mathbb{R}^{N'} \times \mathbb{R}$ là một phép dìm đơn ánh với $N' \geq 2n + 1$. Ta chứng tỏ rằng $g + sa$ là một phép dìm đơn ánh với hầu hết mọi $a \in \mathbb{R}^{N'}$.

*Đơn ánh.* Cho $g(p) + s(p)a = g(q) + s(q)a$ với $p \neq q$. Nếu $s(p) = s(q)$ thì $g(p) = g(q)$, và điều này vô lý. Vậy $a = -(g(p) - g(q))/(s(p) - s(q))$. Các vectơ này tạo thành ảnh của một ánh xạ trơn trên tập mở $s(p) \neq s(q)$ của $M \times M$, một tập có số chiều $2n < N'$. Ảnh này có độ đo không.

*Phép dìm.* Cho $dg(v) + ds(v)a = 0$ với $v \neq 0$. Nếu $ds(v) = 0$ thì $dg(v) = 0$, và điều này vô lý. Vậy ta có thể nhân $v$ với một số để $ds(v) = 1$, và khi đó $a = -dg(v)$. Hàm $ds$ trên $TM$ có giá trị chính quy $1$, vì đạo hàm của nó dọc theo tia qua $v$ bằng $1$ tại đó. Vậy các vectơ với $ds(v) = 1$ tạo thành một đa tạp có số chiều $2n - 1 < N'$ (với $n = 0$ không có vectơ nào như vậy). Ảnh của đa tạp này qua $v \mapsto -dg(v)$ có độ đo không.

Bây giờ bắt đầu với $(f, e) \colon M \to \mathbb{R}^{N+q}$. Đây là một phép dìm đơn ánh, vì $e$ là một phép dìm đơn ánh (@prop:pou-compact-embedding). Ta bỏ tọa độ cuối $q$ lần. Ở mỗi lần, không gian đích mới có số chiều ít nhất là $N \geq 2n + 1$, nên có một $a$ tốt và nhỏ tùy ý. Các hàm bị chặn trên đa tạp compact $M$. Vì vậy ở mỗi bước, $N$ tọa độ đầu thay đổi một vectơ có độ dài nhỏ hơn $\varepsilon/q$. Cuối cùng ta có một phép dìm đơn ánh $F \colon M \to \mathbb{R}^N$ với $|F - f| < \varepsilon$. Vì $M$ compact, $F$ là ánh xạ riêng, nên nó là một phép nhúng (@thm:sie-proper-embedding).
:::

::: solution exr:msrd-connected
1. Hàm $f$ liên tục, nên $f(A)$ liên thông, tức là một khoảng, một điểm hoặc tập rỗng. Áp dụng @thm:msrd-morse-sard với $n = 1$ và $k = m$, ta thấy tập này có độ đo không. Vậy nó chứa nhiều nhất một điểm.
2. Cho $\gamma \colon [0, 1] \to U$ là một đường cong liên tục có ảnh $A$ và độ dài $L$. Có một $r > 0$ sao cho tập $B$ gồm các điểm cách $A$ không quá $r$ là một tập con compact của $U$. Trên $B$ đạo hàm $df$ liên tục đều. Cho $\varepsilon > 0$, và lấy $0 < \delta < r$ sao cho $|df_z| \leq \varepsilon$ nếu $z$ cách một điểm của $A$ một khoảng nhỏ hơn $\delta$. Với $x, y \in A$ mà $|x - y| < \delta$, đoạn thẳng từ $x$ đến $y$ nằm trong miền này, nên $|f(x) - f(y)| \leq \varepsilon|x - y|$. Lấy $0 \leq t < t' \leq 1$ và các điểm $t = t_0 < \dots < t_l = t'$ với $|\gamma(t_j) - \gamma(t_{j-1})| < \delta$. Khi đó
$$ |f(\gamma(t')) - f(\gamma(t))| \leq \varepsilon \sum_{j=1}^{l} |\gamma(t_j) - \gamma(t_{j-1})| \leq \varepsilon L . $$
   Ở đây $\varepsilon$ tùy ý, nên $f$ không đổi trên $A$.
:::

::: hint exr:msrd-hoelder
Lặp lại chứng minh của @lem:msrd-flat. Hãy chứng tỏ rằng các hàm thuộc lớp $C^{k,\beta}$ triệt tiêu trên $A$ thỏa mãn $|f(\psi_i(x))| \leq c|x - y|^{k+\beta}$ trên các mảnh. Hàm $h$ của định lý hàm ẩn thuộc lớp nào?
:::

::: solution exr:msrd-hoelder
Với $k = 0$, gọi $C^{0,\beta}$ là lớp các hàm thỏa mãn điều kiện Hölder với số mũ $\beta$ ở gần mỗi điểm. Trên một tập compact $L$, một hàm như vậy thỏa mãn $|f(x) - f(y)| \leq c|x - y|^\beta$ với một hằng số chung. Đối với các điểm gần nhau, điều này suy ra từ một phủ hữu hạn, và đối với các điểm khác, từ cận của $f$ trên $L$.

*Một dạng của bổ đề.* Khẳng định: với mọi $m, k \geq 0$ và mỗi $A \subseteq U \subseteq \mathbb{R}^m$ có các mảnh $A_i$ và các phép nhúng $\psi_i$ như trong @lem:msrd-flat với tính chất sau. Mỗi $f$ thuộc lớp $C^{k,\beta}$ trên $U$ với $f = 0$ trên $A$ có các hằng số $c_i$ sao cho
$$ |f(\psi_i(x))| \leq c_i|x - y|^{k+\beta} \qquad \text{với mọi } x, y \in B_i \text{ mà } \psi_i(y) \in A_i . $$
Ta đi lại chứng minh của @lem:msrd-flat với lớp hàm $\mathcal{F}$ này. Trường hợp $m = 0$ giống như trước. Với $k = 0$, khẳng định là điều kiện Hölder trên $B_i$. Trong bước quy nạp, các điểm của $A''$ không cần thay đổi gì: các đạo hàm riêng thuộc lớp $C^{k-1,\beta}$ và triệt tiêu trên $A''$, nên chúng không vượt quá $c|z - y|^{k-1+\beta}$ dọc theo $\psi_i$. Tích phân trên đoạn thẳng cho $c'|x - y|^{k+\beta}$.

Đối với các điểm của $A'$, ta cần $f \circ \varphi$ thuộc lớp $C^{k,\beta}$, trong đó $\varphi(w) = (w, h(w))$. Tổng và tích của các hàm thuộc lớp $C^{j,\beta}$ cũng thuộc lớp này, và $1/u$ cũng vậy khi $u \neq 0$. Nếu $u$ thuộc lớp $C^{0,\beta}$ và $\varphi$ thuộc lớp $C^1$ thì $u \circ \varphi$ thuộc lớp $C^{0,\beta}$. Theo quy tắc dây chuyền và quy nạp theo $j$, với $j \geq 1$, hàm $u \circ \varphi$ thuộc lớp $C^{j,\beta}$ nếu $u$ và $\varphi$ thuộc lớp này. Đối với hàm $h$ ta có
$$ \partial_i h(w) = -\frac{\partial_i g(w, h(w))}{\partial_m g(w, h(w))} , \qquad 1 \leq i \leq m - 1 . $$
Các đạo hàm riêng của $g$ thuộc lớp $C^{k-1,\beta}$, và $h$ thuộc lớp $C^1$. Nếu $h$ thuộc lớp $C^{j,\beta}$ với một $1 \leq j \leq k - 1$ nào đó, hoặc nếu $j = 0$, thì vế phải thuộc lớp $C^{j,\beta}$. Vậy $h$ thuộc lớp $C^{j+1,\beta}$. Sau $k$ bước, $h$ thuộc lớp $C^{k,\beta}$. Khẳng định được chứng minh.

*Các giá trị.* Bây giờ cho $f$ và $A$ như trong bài tập. Các hàm $\partial_j f$ thuộc lớp $C^{k-1,\beta}$ và triệt tiêu trên $A$. Ta áp dụng khẳng định với $k - 1$. Tập đếm được $A_0$ có ảnh đếm được. Cho $A_i$ là một mảnh khác với $\psi = \psi_i$ và $B = B_i$. Lấy tích phân như trong @eq:msrd-rank-zero, ta được
$$ |f(\psi(x)) - f(\psi(y))| \leq c|x - y|^{k+\beta} \qquad \text{với } x, y \in B , \ \psi(x), \psi(y) \in A_i . $$
Có một $\mu > 0$ sao cho $|\psi(x) - \psi(y)| \geq \mu|x - y|$ với mọi $x, y \in B$. Nếu không thì có $x_l \neq y_l$ trong $B$ với $|\psi(x_l) - \psi(y_l)|/|x_l - y_l| \to 0$. Sau khi chuyển sang các dãy con, ta có $x_l \to x$ và $y_l \to y$. Khi đó $\psi(x) = \psi(y)$, nên $x = y$. Nhưng áp dụng định lý hàm ngược cho một ánh xạ mở rộng $\psi$, ta thấy thương này có một cận dưới dương ở gần $(x, x)$. Đây là một mâu thuẫn. Vậy
$$ |f(p) - f(q)| \leq c\mu^{-k-\beta}|p - q|^{k+\beta} \qquad \text{với mọi } p, q \in A_i . $$
Cho $\varepsilon > 0$ và cho $D_j$ là các tập trong giả thiết. Khi đó $f(A_i \cap D_j)$ nằm trong một khoảng độ dài $c\mu^{-k-\beta}(\operatorname{diam} D_j)^{k+\beta}$. Nếu đường kính bằng $0$ thì khoảng này là một điểm. Tổng của các độ dài này nhỏ hơn $c\mu^{-k-\beta}\varepsilon$. Vậy $f(A_i)$ có độ đo không, và $f(A)$ cũng vậy.

Bài báo của Norton xử lý trường hợp này và các trường hợp khác bằng cùng phép quy nạp đó [@norton1986].
:::

::: solution exr:msrd-random
Chương trình `examples/G9/sard` cho phương pháp Newton xuất phát từ $24 \times 24$ điểm đối với mỗi hàm.

1. Các hàm có từ $10$ đến $34$ điểm tới hạn, trung bình là $21.8$. Số hay gặp nhất là $20$. Với mỗi hàm, tổng trong bước 3 của @alg:msrd-critical-values bằng $0$.
2. Hiệu nhỏ nhất là khoảng $5.5 \cdot 10^{-5}$. Vậy mọi giá trị tới hạn của mỗi hàm đều khác nhau. Với các số ngẫu nhiên khác, bạn được các con số khác nhưng tương tự.
3. Số điểm cực trị trừ số điểm yên ngựa bằng $0$. Vậy hai số này bằng nhau, và tổng của hai số nguyên bằng nhau là số chẵn.
:::

::: solution exr:msrd-lean
Bổ đề cần một đạo hàm trong $s$ tại mỗi điểm và định thức của nó. Đạo hàm là ánh xạ tuyến tính $t \mapsto t \cdot 0$ của $\mathbb{R}$, và định thức của nó bằng $0$.

```lean
open MeasureTheory in
example {f : ℝ → ℝ} {s : Set ℝ} (h : ∀ x ∈ s, HasDerivWithinAt f 0 s x) :
    volume (f '' s) = 0 := by
  refine addHaar_image_eq_zero_of_det_fderivWithin_eq_zero volume
    (fun x hx => (h x hx).hasFDerivWithinAt) fun x _ => ?_
  simp
```

Phát biểu không đòi hỏi đạo hàm liên tục, nên nó cũng giải @exr:msrd-line.
:::
