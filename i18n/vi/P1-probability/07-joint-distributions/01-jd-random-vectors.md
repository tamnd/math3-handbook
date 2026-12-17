---
title: Vectơ ngẫu nhiên và hàm phân phối đồng thời
source: content/P1-probability/07-joint-distributions/01-jd-random-vectors.md
source_hash: "755a59d4"
translator: agent
reviewed_by: ""
---

Một phi tiêu cắm vào tấm bảng. Gọi $X$ là tọa độ ngang và $Y$ là tọa độ dọc của nó, cả hai đều đo từ tâm. Câu hỏi “phi tiêu có trúng hồng tâm bán kính $r$ không?” là biến cố $\{X^2 + Y^2 \le r^2\}$. Để trả lời, phân phối của $X$ và phân phối của $Y$ là chưa đủ. Ta cần biết mỗi miền của mặt phẳng có khả năng chứa cặp $(X, Y)$ đến mức nào. Mục này biến cặp đó thành một đối tượng duy nhất, với một phân phối duy nhất.

## Vectơ ngẫu nhiên

::: definition def:random-vector (Vectơ ngẫu nhiên)
Cho $X_1, \ldots, X_n$ là các biến ngẫu nhiên trên cùng một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$. Ánh xạ
$$ \omega \mapsto \big(X_1(\omega), \ldots, X_n(\omega)\big) $$
từ $\Omega$ vào $\mathbb{R}^n$ là một **vectơ ngẫu nhiên**. Ta viết nó là $(X_1, \ldots, X_n)$, và với $n = 2$ ta viết $(X, Y)$ và gọi nó là một cặp ngẫu nhiên.
:::

Các ví dụ khác là các số trên hai con xúc xắc, hoặc chiều cao và cân nặng của một người. Các biến phải sống trên cùng một không gian xác suất, để mỗi kết cục $\omega$ cho đúng một điểm của $\mathbb{R}^n$.

Các biến cố về một biến ngẫu nhiên là các tập $\{X \in B\}$ với $B$ là các tập Borel của đường thẳng. Với một cặp, ta cần các tập Borel của mặt phẳng. Các hình chữ nhật $(a, b] \times (c, d]$ đóng vai trò của các khoảng: σ-đại số $\mathcal{B}(\mathbb{R}^2)$ các tập Borel của mặt phẳng là σ-đại số nhỏ nhất gồm các tập con của $\mathbb{R}^2$ chứa mọi hình chữ nhật. Mỗi tập mở của mặt phẳng là một hợp đếm được của các hình chữ nhật có đỉnh hữu tỉ, nên các tập mở, tập đóng, hình tròn, tam giác và nửa mặt phẳng đều là tập Borel. Cùng cách xây dựng đó với các hình hộp cho $\mathcal{B}(\mathbb{R}^n)$.

::: proposition prop:jd-vector-events (Các biến cố của một vectơ ngẫu nhiên)
Cho $(X, Y)$ là một vectơ ngẫu nhiên và $B \subseteq \mathbb{R}^2$ là một tập Borel. Khi đó $\{(X, Y) \in B\}$ là một biến cố. Hàm
$$ \mu_{X,Y}(B) = \mathbb{P}\big((X, Y) \in B\big) , \qquad B \in \mathcal{B}(\mathbb{R}^2) , $$
là một độ đo xác suất trên $(\mathbb{R}^2, \mathcal{B}(\mathbb{R}^2))$, gọi là phân phối đồng thời của $X$ và $Y$.
:::

::: proof
Gọi $\mathcal{G}$ là họ các tập $B \subseteq \mathbb{R}^2$ sao cho $\{(X, Y) \in B\}$ là một biến cố. [[preimage]] của một phần bù là phần bù của tạo ảnh, và tạo ảnh của một hợp đếm được là hợp của các tạo ảnh. Vậy $\mathcal{G}$ là một σ-đại số. Với một hình chữ nhật,
$$ \{(X, Y) \in (a, b] \times (c, d]\} = \{a < X \le b\} \cap \{c < Y \le d\} , $$
là giao của hai biến cố, nên $\mathcal{G}$ chứa mọi hình chữ nhật. Vì $\mathcal{B}(\mathbb{R}^2)$ là σ-đại số nhỏ nhất có tính chất này nên $\mathcal{B}(\mathbb{R}^2) \subseteq \mathcal{G}$. Hàm $\mu_{X,Y}$ là một xác suất: $\mu_{X,Y}(\mathbb{R}^2) = \mathbb{P}(\Omega) = 1$, và tạo ảnh của các tập rời nhau thì rời nhau, nên tính cộng tính đếm được chuyển từ $\mathbb{P}$ sang $\mu_{X,Y}$.
:::

::: lean prop:jd-vector-events
:::

Một hệ quả: nếu $g : \mathbb{R}^2 \to \mathbb{R}$ liên tục thì $g(X, Y)$ là một biến ngẫu nhiên. Thật vậy, $\{g(X, Y) \le t\} = \{(X, Y) \in g^{-1}((-\infty, t])\}$, và $g^{-1}((-\infty, t])$ là một tập đóng của mặt phẳng. Vậy $X + Y$, $XY$, $X^2 + Y^2$ và $\max(X, Y)$ là các biến ngẫu nhiên, và câu hỏi về phi tiêu có câu trả lời: $\mathbb{P}(X^2 + Y^2 \le r^2) = \mu_{X,Y}(\text{hình tròn bán kính } r)$.

## Hàm phân phối đồng thời

Với một biến, xác suất của các nửa đường thẳng $(-\infty, x]$ xác định toàn bộ phân phối. Với một cặp, các góc phần tư $(-\infty, x] \times (-\infty, y]$ đóng vai trò tương tự.

::: definition def:joint-cdf (Hàm phân phối đồng thời)
**Hàm phân phối đồng thời** của một vectơ ngẫu nhiên $(X, Y)$ là hàm $F_{X,Y} : \mathbb{R}^2 \to [0, 1]$,
$$ F_{X,Y}(x, y) = \mathbb{P}(X \le x, \ Y \le y) . $$
Với một vectơ ngẫu nhiên $(X_1, \ldots, X_n)$, nó là $F(x_1, \ldots, x_n) = \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n)$.
:::

::: example ex:jd-two-dice-cdf (Hai con xúc xắc)
Gieo một con xúc xắc đỏ và một con xúc xắc xanh, và gọi $X$ và $Y$ là các số của chúng. 36 kết cục có khả năng như nhau. Với các số tự nhiên $1 \le i, j \le 6$, biến cố $\{X \le i, Y \le j\}$ có $ij$ kết cục, nên $F_{X,Y}(i, j) = ij / 36$. Giữa các số tự nhiên, hàm này là hằng số: $F_{X,Y}(2.5, 4) = F_{X,Y}(2, 4) = \frac{8}{36}$. Khi một trong hai tọa độ nhỏ hơn 1, nó bằng 0, và $F_{X,Y}(x, 7) = F_{X,Y}(x, 6)$ là hàm phân phối của $X$.
:::

::: theorem thm:jd-joint-cdf-properties (Các tính chất của hàm phân phối đồng thời)
Đặt $F = F_{X,Y}$. Khi đó:

1. với $a < b$ và $c < d$, $\mathbb{P}(a < X \le b, \ c < Y \le d) = F(b, d) - F(a, d) - F(b, c) + F(a, c)$, và số này không âm;
2. $F$ không giảm theo từng biến;
3. $F(x, y) \to 0$ khi $x \to -\infty$ (với $y$ cố định), và cả khi $y \to -\infty$ (với $x$ cố định);
4. $F(x, y) \to F_X(x)$ khi $y \to \infty$, và $F(x, y) \to F_Y(y)$ khi $x \to \infty$;
5. $F(x + h, y + k) \to F(x, y)$ khi $h, k \to 0$ với $h, k \ge 0$.
:::

::: proof
1. Biến cố $\{X \le b, Y \le d\}$ là hợp rời của ba biến cố: $\{a < X \le b, c < Y \le d\}$, $\{X \le a, Y \le d\}$ và $\{a < X \le b, Y \le c\}$. Tương tự, $\{X \le b, Y \le c\}$ là hợp rời của $\{X \le a, Y \le c\}$ và $\{a < X \le b, Y \le c\}$, nên biến cố cuối có xác suất $F(b, c) - F(a, c)$. Tính cộng tính cho
$$ F(b, d) = \mathbb{P}(a < X \le b, c < Y \le d) + F(a, d) + F(b, c) - F(a, c) . $$
Đây là công thức cần chứng minh, và một xác suất thì không âm.

2. Nếu $x \le x'$ thì $\{X \le x, Y \le y\} \subseteq \{X \le x', Y \le y\}$, nên $F(x, y) \le F(x', y)$. Điều tương tự đúng theo $y$.

3. đến 5. Do tính đơn điệu, chỉ cần lấy $x = -n$, $y = n$ hoặc $h = k = 1/n$. Các biến cố $\{X \le -n, Y \le y\}$ giảm về tập rỗng, các biến cố $\{X \le x, Y \le n\}$ tăng lên $\{X \le x\}$, và các biến cố $\{X \le x + 1/n, Y \le y + 1/n\}$ giảm về $\{X \le x, Y \le y\}$. Tính liên tục của xác suất (@thm:continuity-of-probability) cho các giới hạn.
:::

Phần 1 là điều mới so với trường hợp một biến: tính đơn điệu theo từng biến là chưa đủ. Lấy $F(x, y) = 1$ khi $x + y \ge 0$ và $F(x, y) = 0$ trong trường hợp còn lại. Hàm $F$ này không giảm theo từng biến và có các giới hạn 0 và 1. Nhưng với hình vuông $(-1, 1] \times (-1, 1]$, phần 1 sẽ cho $F(1, 1) - F(-1, 1) - F(1, -1) + F(-1, -1) = 1 - 1 - 1 + 0 = -1$. Vậy $F$ này không phải là hàm phân phối đồng thời của bất kỳ vectơ ngẫu nhiên nào.

Như với một biến, hàm phân phối đồng thời xác định phân phối đồng thời. Họ các hình chữ nhật đóng với phép giao và sinh ra $\mathcal{B}(\mathbb{R}^2)$, nên tính duy nhất của độ đo mà ta đã dùng cho @thm:rv-uniqueness áp dụng được. N6 chứng minh điều này.

::: theorem thm:jd-joint-cdf-determines (Hàm phân phối đồng thời xác định phân phối đồng thời)
Nếu hai vectơ ngẫu nhiên $(X, Y)$ và $(X', Y')$ có cùng hàm phân phối đồng thời thì $\mathbb{P}((X, Y) \in B) = \mathbb{P}((X', Y') \in B)$ với mọi tập Borel $B \subseteq \mathbb{R}^2$. (Chứng minh trong N6.)
:::

## Một ví dụ mẫu

::: example ex:jd-min-max-cdf (Ví dụ mẫu: điểm nhỏ hơn và điểm lớn hơn trong hai điểm)
Chọn một điểm $(U, V)$ theo phân phối đều trong hình vuông đơn vị $[0, 1]^2$: mỗi hình chữ nhật trong hình vuông có xác suất bằng diện tích của nó. Điểm như vậy tồn tại theo định lý của N6 đứng sau @thm:uniform-interval-exists. Vậy $F_{U,V}(s, t) = st$ với $s, t \in [0, 1]$. Đặt $X = \min(U, V)$ và $Y = \max(U, V)$. Ta tìm $F_{X,Y}$.

Cho $0 \le x \le y \le 1$. Giá trị lớn hơn không vượt quá $y$ khi và chỉ khi cả hai giá trị không vượt quá $y$, nên $\mathbb{P}(Y \le y) = y^2$. Biến cố $\{X \le x, Y \le y\}$ là $\{Y \le y\}$ bỏ đi biến cố $\{X > x, Y \le y\} = \{x < U \le y, x < V \le y\}$, một hình vuông cạnh $y - x$. Do đó
$$ F_{X,Y}(x, y) = y^2 - (y - x)^2 = 2xy - x^2 , \qquad 0 \le x \le y \le 1 . $$
Nếu $x > y$ thì $X \le Y \le y < x$, nên $F_{X,Y}(x, y) = \mathbb{P}(Y \le y) = y^2$. Phần 4 của @thm:jd-joint-cdf-properties cho hai phân phối: $F_X(x) = F_{X,Y}(x, 1) = 2x - x^2$ và $F_Y(y) = F_{X,Y}(1, y) = y^2$.
:::

::: pitfall pit:jd-marginals-not-enough (Phân phối của X và của Y không xác định phân phối của cặp)
Cho $X$ bằng 0 hoặc 1, mỗi giá trị với xác suất $\frac12$. Xét ba cặp: $Y = X$; $Y = 1 - X$; và $Y$ là một đồng xu cân đối độc lập. Trong cả ba trường hợp, $X$ và $Y$ có cùng phân phối. Nhưng $\mathbb{P}(X \le 0, Y \le 0)$ lần lượt bằng $\frac12$, $0$ và $\frac14$. Vậy phân phối đồng thời chứa nhiều thông tin hơn hai phân phối của các tọa độ.
:::

::: check chk:jd-random-vectors
1. Với hai con xúc xắc của @ex:jd-two-dice-cdf, tìm $F_{X,Y}(3.5, 2)$ và $\mathbb{P}(2 < X \le 4, \ 1 < Y \le 3)$ bằng phần 1 của @thm:jd-joint-cdf-properties.
2. Cho $Y = X$ với $X$ là một con xúc xắc cân đối. Biểu diễn $F_{X,Y}(x, y)$ qua $F_X$.
3. Một vectơ ngẫu nhiên có $F(x, y) = (1 - e^{-x})(1 - e^{-2y})$ với $x, y \ge 0$, và bằng 0 trong trường hợp còn lại. Tìm $F_X$, $F_Y$ và $\mathbb{P}(X \le 1, Y > 1)$.
:::
