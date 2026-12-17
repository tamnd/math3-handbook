---
title: Các biến ngẫu nhiên độc lập
source: content/P1-probability/07-joint-distributions/03-jd-independence.md
source_hash: "27bb1f68"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc đỏ và một con xúc xắc xanh. Số trên con xúc xắc đỏ không cho biết gì về số trên con xúc xắc xanh: mỗi cặp trong 36 cặp có xác suất $\frac{1}{36} = \frac16 \cdot \frac16$. Trong bảng của hàm khối xác suất đồng thời, mỗi ô là tích của hai giá trị ở lề của nó. Hãy so sánh với các đồng xu của @sec:jd-joint-densities: ở đó ô $(0, 3)$ trống, nhưng cả hai giá trị ở lề đều dương. Số mặt ngửa trong hai lần tung đầu cho ta biết một điều về tổng số mặt ngửa. Mục này biến cụm từ “không cho biết gì” thành một định nghĩa.

## Định nghĩa

::: definition def:independent-random-variables (Các biến ngẫu nhiên độc lập)
Các biến ngẫu nhiên $X_1, \ldots, X_n$ trên cùng một không gian xác suất là **các biến ngẫu nhiên độc lập** nếu
$$ \mathbb{P}(X_1 \in B_1, \ldots, X_n \in B_n) = \mathbb{P}(X_1 \in B_1) \cdots \mathbb{P}(X_n \in B_n) $$
với mọi tập Borel $B_1, \ldots, B_n \subseteq \mathbb{R}$. Một họ vô hạn các biến ngẫu nhiên là độc lập nếu mỗi họ con hữu hạn của nó là độc lập.
:::

Lấy $B_i = \mathbb{R}$ với các chỉ số nằm ngoài một tập $I$: khi đó công thức tích đúng cho các biến có chỉ số trong $I$. Vậy các biến cố $\{X_1 \in B_1\}, \ldots, \{X_n \in B_n\}$ độc lập toàn phần theo nghĩa của @def:mutually-independent, với mỗi cách chọn các tập Borel.

Chương 3 dùng một điều kiện trông có vẻ yếu hơn, chỉ với các nửa đường thẳng $B_i = (-\infty, x_i]$. Định lý tiếp theo chứng tỏ rằng hai điều kiện là tương đương. Một nửa của chứng minh cần một định lý duy nhất của N6.

::: theorem thm:jd-independence-criterion (Tính độc lập qua hàm phân phối)
Các biến ngẫu nhiên $X_1, \ldots, X_n$ độc lập khi và chỉ khi hàm phân phối đồng thời của chúng là tích của các hàm phân phối biên:
$$ \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n) = F_{X_1}(x_1) \cdots F_{X_n}(x_n) \qquad \text{với mọi } x_1, \ldots, x_n \in \mathbb{R} . $$
:::

::: proof
Nếu các biến độc lập, lấy $B_i = (-\infty, x_i]$. Với chiều ngược lại, ta chứng minh cho $n = 2$; trường hợp tổng quát giống hệt, chỉ có nhiều chỉ số hơn. Giả sử $F_{X,Y}(x, y) = F_X(x) F_Y(y)$. Công thức hình chữ nhật của @thm:jd-joint-cdf-properties cho
$$ \mathbb{P}(a < X \le b, c < Y \le d) = \big(F_X(b) - F_X(a)\big)\big(F_Y(d) - F_Y(c)\big) = \mathbb{P}(a < X \le b) \, \mathbb{P}(c < Y \le d) . $$
Vậy phân phối đồng thời $\mu_{X,Y}$ và tích của hai phân phối biên trùng nhau trên mọi hình chữ nhật. Cả hai đều là xác suất trên $\mathcal{B}(\mathbb{R}^2)$, và định lý duy nhất của N6 đứng sau @thm:jd-joint-cdf-determines chứng tỏ rằng chúng trùng nhau trên mọi tập Borel của mặt phẳng, nói riêng trên $B_1 \times B_2$.
:::

::: lean thm:jd-independence-criterion
:::

Các tọa độ $U$ và $V$ của @ex:jd-min-max-cdf độc lập và có phân phối đều, vì $F_{U,V}(s, t) = st$. Với các phân phối bất kỳ trên đường thẳng, luôn có các biến độc lập với các phân phối này, kể cả một dãy vô hạn: @thm:cp-coin-tossing cho ý tưởng, và N6 cho chứng minh.

## Hàm khối xác suất và mật độ phân tích được thành tích

Với các biến rời rạc và với các biến có mật độ đồng thời, tính độc lập là một tính chất của hàm khối xác suất hoặc của mật độ. Điều này cho ta phép kiểm tra trong thực hành.

::: theorem thm:independence-product-density (Tính độc lập và tích của các phân phối biên)
1. Các biến ngẫu nhiên rời rạc $X$ và $Y$ độc lập khi và chỉ khi $p_{X,Y}(x, y) = p_X(x) \, p_Y(y)$ với mọi $x$ và $y$.
2. Cho $X$ và $Y$ có các mật độ $f_X$ và $f_Y$. Nếu $X$ và $Y$ độc lập thì $f(x, y) = f_X(x) f_Y(y)$ là một mật độ đồng thời của $(X, Y)$. Ngược lại, nếu $(X, Y)$ có một mật độ đồng thời dạng $f(x, y) = g(x) h(y)$ với $g, h \ge 0$ thì $X$ và $Y$ độc lập, và $f_X = c g$, $f_Y = h / c$ với một hằng số $c > 0$.
:::

::: proof
1. Nếu $X$ và $Y$ độc lập, lấy $B_1 = \{x\}$ và $B_2 = \{y\}$. Ngược lại, giả sử hàm khối xác suất phân tích được thành tích, và cho $X$ nhận giá trị trong $S_1$, $Y$ trong $S_2$. Với các tập Borel $B_1$, $B_2$, biến cố $\{X \in B_1, Y \in B_2\}$ là hợp rời của các biến cố $\{X = x, Y = y\}$ với $x \in B_1 \cap S_1$ và $y \in B_2 \cap S_2$. Một tổng kép các số hạng không âm có thể tính theo thứ tự nào cũng được, nên
$$ \mathbb{P}(X \in B_1, Y \in B_2) = \sum_{x \in B_1 \cap S_1} \sum_{y \in B_2 \cap S_2} p_X(x) \, p_Y(y) = \mathbb{P}(X \in B_1) \, \mathbb{P}(Y \in B_2) . $$

2. Giả sử các biến độc lập. Với một hình chữ nhật, tích phân lặp của một tích tách thành tích của hai tích phân:
$$ \int_a^b \!\! \int_c^d f_X(x) f_Y(y) \, dy \, dx = \int_a^b f_X \cdot \int_c^d f_Y = \mathbb{P}(a < X \le b) \, \mathbb{P}(c < Y \le d) = \mathbb{P}(a < X \le b, c < Y \le d) . $$
Vậy $f_X(x) f_Y(y)$ thỏa mãn @def:joint-density. Ngược lại, cho $f = g(x) h(y)$ là một mật độ đồng thời, và đặt $c = \int h$. Tổng thể tích là $\int g \cdot \int h = 1$, nên $\int g = 1/c$. Theo @prop:jd-marginal-density, $f_X(x) = g(x) \int h = c\,g(x)$ và $f_Y(y) = h(y) / c$. Khi đó
$$ F_{X,Y}(x, y) = \int_{-\infty}^x g \cdot \int_{-\infty}^y h = \int_{-\infty}^x f_X \cdot \int_{-\infty}^y f_Y = F_X(x) F_Y(y) , $$
và @thm:jd-independence-criterion cho tính độc lập.
:::

::: example ex:jd-independence-tests (Ba mật độ)
1. $f(x, y) = 4xy$ trên $[0, 1]^2$: đây là $(2x)(2y)$, nên $X$ và $Y$ độc lập, mỗi biến có mật độ $2t$ trên $[0, 1]$.
2. $f(x, y) = x + y$ trên $[0, 1]^2$ (@ex:jd-x-plus-y): tích của các phân phối biên là $(x + \frac12)(y + \frac12)$, khác $x + y$ tại $(0, 0)$ và trong một lân cận của điểm này. Vậy $X$ và $Y$ phụ thuộc.
3. $f(x, y) = 2$ trên tam giác $0 \le x \le y \le 1$ (@ex:jd-min-max-density): các phân phối biên là $2(1 - x)$ và $2y$, và tích của chúng dương tại $(0.9, 0.1)$, nơi $f = 0$. Vậy giá trị nhỏ hơn và giá trị lớn hơn phụ thuộc nhau.
:::

Trường hợp thứ ba là một cái bẫy. Công thức “2” trông như một tích của các hằng số, nhưng mật độ là $2 \cdot \mathbf{1}\{x \le y\}$, và hàm chỉ thị của tam giác không phân tích được thành tích. @fig:jd-independent-dependent cho thấy sự khác biệt.

::: figure fig:jd-independent-dependent {fig=p1-independent-dependent width=1}
(a) 300 điểm $(U, V)$ độc lập, có phân phối đều trong hình vuông đơn vị: chúng lấp đầy hình vuông một cách đồng đều, và một dải đứng trông giống mọi dải khác. (b) Cùng các điểm đó với các tọa độ được sắp xếp, $(\min, \max)$: mọi điểm đều nằm trên đường chéo. Biết rằng $X = \min(U, V)$ gần 0.8 buộc $Y = \max(U, V)$ phải lớn hơn 0.8.
:::

## Hàm của các biến độc lập

Nếu $X$ và $Y$ độc lập thì $X^2$ và $e^Y$ cũng vậy: một biến cố về $X^2$ là một biến cố về $X$.

::: proposition prop:jd-functions-independent (Hàm của các biến độc lập)
Cho $X_1, \ldots, X_n$ độc lập, và cho $g_1, \ldots, g_n : \mathbb{R} \to \mathbb{R}$ là các hàm sao cho mỗi $g_i^{-1}(B)$ là một tập Borel khi $B$ là tập Borel, chẳng hạn khi $g_i$ liên tục hoặc đơn điệu. Khi đó $g_1(X_1), \ldots, g_n(X_n)$ độc lập. Nếu các biến là rời rạc thì ngoài ra, với $1 \le k < n$, mọi hàm của $(X_1, \ldots, X_k)$ độc lập với mọi hàm của $(X_{k+1}, \ldots, X_n)$.
:::

::: proof
Với các tập Borel $B_i$, $\{g_i(X_i) \in B_i\} = \{X_i \in g_i^{-1}(B_i)\}$, và các tập $g_i^{-1}(B_i)$ là tập Borel. Vậy công thức tích cho các $g_i(X_i)$ chính là công thức tích cho các $X_i$ với những tập khác. Với khẳng định thứ hai, đặt $V = (X_1, \ldots, X_k)$ và $W = (X_{k+1}, \ldots, X_n)$. Công thức tích với các tập một điểm cho $\mathbb{P}(V = v, W = w) = \mathbb{P}(V = v) \, \mathbb{P}(W = w)$ với mọi giá trị $v$ và $w$. Vậy $V$ và $W$ là các vectơ ngẫu nhiên rời rạc độc lập. Chứng minh của phần 1 của @thm:independence-product-density, với các điểm $v$ và $w$ thay cho $x$ và $y$, khi đó cho $\mathbb{P}(G(V) \in B, H(W) \in C) = \mathbb{P}(G(V) \in B) \, \mathbb{P}(H(W) \in C)$ với mọi hàm $G$ và $H$.
:::

Khẳng định về việc gộp nhóm cũng đúng khi bỏ chữ “rời rạc”, theo định lý duy nhất của N6. Ta chỉ dùng nó cho các biến rời rạc và cho các biến có mật độ đồng thời, khi đó nó suy ra từ việc mật độ phân tích được thành tích.

::: example ex:jd-geometric-gaps (Ví dụ mẫu: thời gian chờ giữa các lần thành công)
Trong Chương 5, lần thử $N_r$ của lần thành công thứ $r$ trong các phép thử độc lập với xác suất thành công $p$ được viết thành $N_r = G_1 + \cdots + G_r$ (@prop:dl-negative-binomial-sum). Ở đây $G_i$ là số phép thử sau lần thành công thứ $i - 1$ cho đến lần thành công thứ $i$. Ta chứng minh rằng $G_1, \ldots, G_r$ độc lập. Với các số tự nhiên $g_1, \ldots, g_r \ge 1$, biến cố $\{G_1 = g_1, \ldots, G_r = g_r\}$ cố định kết quả của $g_1 + \cdots + g_r$ phép thử đầu tiên: trong mỗi khối $g_i$ phép thử, có $g_i - 1$ thất bại rồi đến một thành công. Vậy
$$ \mathbb{P}(G_1 = g_1, \ldots, G_r = g_r) = \prod_{i=1}^r (1 - p)^{g_i - 1} p . $$
Lấy tổng theo mọi $g_j$ với $j \ne i$: mỗi thừa số $(1 - p)^{g_j - 1} p$ có tổng bằng 1, nên $\mathbb{P}(G_i = g_i) = (1 - p)^{g_i - 1} p$, phân phối hình học. Hàm khối xác suất đồng thời là tích của các phân phối biên này, nên các thời gian chờ độc lập, theo phần 1 của @thm:independence-product-density với $r$ biến.
:::

::: pitfall pit:jd-region-not-product (Một mật độ trông như một tích)
Một mật độ đồng thời chỉ phân tích được thành tích nếu nó là một tích trên toàn mặt phẳng, kể cả hàm chỉ thị của miền của nó. Nếu miền nơi $f > 0$ không phải là một hình chữ nhật (hay một tích của hai tập) thì các biến phụ thuộc nhau, dù công thức trên miền là gì. Có một điểm nằm ngoài miền mà tại đó cả hai phân phối biên đều dương.
:::

::: check chk:jd-independence
1. Trong bảng đồng xu của @fig:jd-joint-pmf-table, hãy tìm một ô chứng tỏ rằng $X$ và $Y$ phụ thuộc nhau.
2. $X$ và $Y$ có độc lập không khi $f(x, y) = 6 e^{-2x - 3y}$ với $x, y > 0$? Hãy tìm các mật độ biên.
3. Cho $X$, $Y$ độc lập và có phân phối đều trên $[0, 1]$. $X + Y$ và $X - Y$ có độc lập không? Hãy xét các điểm mà tại đó $X + Y$ gần 2.
:::
