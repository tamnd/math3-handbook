---
title: Lấy điều kiện theo một biến rời rạc
source: content/P1-probability/08-conditional-expectation/01-ce-discrete.md
source_hash: "9920125a"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối bốn lần. Cho $X$ là số lần mặt ngửa trong hai lần tung đầu và $Y$ là số lần mặt ngửa trong cả bốn lần. Trước ván chơi, $Y$ có các xác suất nhị thức $\frac{1}{16}, \frac{4}{16}, \frac{6}{16}, \frac{4}{16}, \frac{1}{16}$ tại $0, 1, 2, 3, 4$. Giờ một người bạn xem hai lần tung đầu và cho bạn biết rằng $X = 1$. Bây giờ bạn biết gì về $Y$?

Giá trị $Y = 0$ giờ là không thể, và $Y = 4$ cũng vậy. Một lần mặt ngửa đã có, và hai lần tung cuối thêm 0, 1 hoặc 2 lần mặt ngửa với các xác suất $\frac14, \frac12, \frac14$. Vậy khi biết $X = 1$, biến $Y$ nhận các giá trị 1, 2, 3 với các xác suất $\frac14, \frac12, \frac14$. Ta có thể đọc cùng những số này từ hàm khối xác suất đồng thời của Chương 7. Trong 16 kết cục đồng khả năng, có 8 kết cục với $X = 1$. Trong 8 kết cục này, hai có $Y = 1$, bốn có $Y = 2$ và hai có $Y = 3$. Mỗi xác suất là một xác suất có điều kiện $\mathbb{P}(Y = y \mid X = 1)$ theo nghĩa của @def:conditional-probability.

@fig:ce-table cho thấy phép tính trên cả bảng. Hàng $X = 1$ chứa các xác suất $\frac{2}{16}, \frac{4}{16}, \frac{2}{16}$, và tổng của chúng là phân phối biên $p_X(1) = \frac{8}{16}$. Chia hàng cho tổng của nó, bạn được một hàm khối xác suất mới trên các giá trị của $Y$.

::: figure fig:ce-table {fig=p1-conditional-table width=1}
Một hàm khối xác suất có điều kiện từ một bảng. (a) Hàm khối xác suất đồng thời của $X$ (số lần mặt ngửa trong hai lần đầu của bốn lần tung) và $Y$ (số lần mặt ngửa trong cả bốn lần), theo đơn vị $\frac{1}{16}$, với các phân phối biên ở mép. (b) Hàng $X = 1$ chia cho tổng $p_X(1) = \frac12$ của nó: các xác suất có điều kiện $\frac14, \frac12, \frac14$, với kỳ vọng 2.
:::

## Định nghĩa

::: definition def:conditional-pmf (Hàm khối xác suất có điều kiện)
Cho $X$ và $Y$ là các biến ngẫu nhiên rời rạc trên cùng một không gian xác suất, với hàm khối xác suất đồng thời $p_{X,Y}$, và cho $x$ là một giá trị với $p_X(x) > 0$. **Hàm khối xác suất có điều kiện** của $Y$ khi biết $X = x$ là hàm
$$ p_{Y \mid X}(y \mid x) = \mathbb{P}(Y = y \mid X = x) = \frac{p_{X,Y}(x, y)}{p_X(x)} . $$
:::

Ta viết $p_{Y \mid X}(\cdot \mid x)$ khi ta coi nó là một hàm của $y$ với $x$ cố định.

::: proposition prop:ce-conditional-pmf (Một hàm khối xác suất có điều kiện là một hàm khối xác suất)
Cho $p_X(x) > 0$. Khi đó $p_{Y \mid X}(y \mid x) \ge 0$ với mọi $y$, và $\sum_y p_{Y \mid X}(y \mid x) = 1$, trong đó tổng chạy trên các giá trị của $Y$.
:::

::: proof
Mỗi số hạng là thương của một xác suất và một số dương, nên nó không âm. Các biến cố $\{X = x, Y = y\}$ với các giá trị $y$ của $Y$ rời nhau, và hợp của chúng là $\{X = x\}$. Theo tính cộng tính đếm được, $\sum_y p_{X,Y}(x, y) = p_X(x)$; đây là công thức của phân phối biên trong @def:marginal. Chia cho $p_X(x)$.
:::

::: lean prop:ce-conditional-pmf
:::

Cùng chứng minh đó cho thấy nhiều hơn. Theo @thm:conditional-is-probability, $A \mapsto \mathbb{P}(A \mid X = x)$ là một độ đo xác suất, và $p_{Y \mid X}(\cdot \mid x)$ là hàm khối xác suất của $Y$ theo độ đo đó. Vậy mọi quy tắc của Chương 3 và 4 đều đúng cho phân phối có điều kiện, với $\mathbb{P}(\cdot \mid X = x)$ thay cho $\mathbb{P}$.

Định nghĩa cho ta ba công thức mà ta dùng suốt. Chúng là các quy tắc của Chương 2 cho phân hoạch của $\Omega$ thành các biến cố $\{X = x\}$. Thứ nhất, quy tắc nhân:
$$ p_{X,Y}(x, y) = p_X(x) \, p_{Y \mid X}(y \mid x) . $$
Thứ hai, công thức xác suất toàn phần (@thm:total-probability):
$$ p_Y(y) = \sum_x p_{Y \mid X}(y \mid x) \, p_X(x) . $$
Thứ ba, công thức Bayes (@thm:bayes), biến phân phối có điều kiện của $Y$ khi biết $X$ thành phân phối có điều kiện của $X$ khi biết $Y$:
$$ p_{X \mid Y}(x \mid y) = \frac{p_{Y \mid X}(y \mid x) \, p_X(x)}{\sum_{x'} p_{Y \mid X}(y \mid x') \, p_X(x')} \quad \text{khi } p_Y(y) > 0 . $$
Trong nhiều mô hình, ta biết phân phối có điều kiện và phân phối của $X$ trước, và phân phối đồng thời đến từ quy tắc nhân.

::: example ex:ce-pmf-examples (Các hàm khối xác suất có điều kiện)
1. Trong bốn lần tung, cột $Y = 2$ của @fig:ce-table chứa $\frac{1}{16}, \frac{4}{16}, \frac{1}{16}$ với $X = 0, 1, 2$, có tổng $\frac{6}{16}$. Vậy khi biết $Y = 2$, biến $X$ nhận các giá trị 0, 1, 2 với các xác suất $\frac16, \frac23, \frac16$. Hai lần mặt ngửa trong bốn lần tung thường rơi mỗi nửa một lần nhất.
2. Gieo hai con xúc xắc cân đối, và cho $X$ là con xúc xắc thứ nhất và $S$ là tổng. Khi biết $S = 4$, còn lại các kết cục $(1, 3)$, $(2, 2)$ và $(3, 1)$, mỗi kết cục có xác suất $\frac{1}{36}$. Vậy $p_{X \mid S}(x \mid 4) = \frac13$ với $x = 1, 2, 3$, và bằng 0 trong các trường hợp khác.
3. Cho $X$ và $Y$ độc lập (@def:independent-random-variables). Khi đó $p_{X,Y}(x, y) = p_X(x) \, p_Y(y)$, nên $p_{Y \mid X}(y \mid x) = p_Y(y)$: tin tức về $X$ không làm thay đổi phân phối của $Y$.
:::

Một phản ví dụ cho thấy giới hạn của định nghĩa. Cho $X$ là số trên một con xúc xắc cân đối. Khi đó $p_{Y \mid X}(\cdot \mid 7)$ không có nghĩa: biến cố $\{X = 7\}$ có xác suất 0, và phép chia cho 0 không được định nghĩa. Với $X$ rời rạc, điều này không gây tổn thất gì, vì những giá trị như vậy không bao giờ xảy ra. Mục 2 cho thấy vấn đề trở nên nghiêm trọng khi $X$ có mật độ.

## Kỳ vọng có điều kiện khi biết một giá trị

Một khi có phân phối có điều kiện, ta có thể lấy kỳ vọng của nó. Trong bốn lần tung, phân phối có điều kiện của $Y$ khi biết $X = 1$ có kỳ vọng $1 \cdot \frac14 + 2 \cdot \frac12 + 3 \cdot \frac14 = 2$. Tương tự, kỳ vọng khi biết $X = 0$ là 1 và kỳ vọng khi biết $X = 2$ là 3.

::: definition def:conditional-expectation-value (Kỳ vọng có điều kiện khi biết một giá trị)
Cho $X$ và $Y$ rời rạc, và cho $p_X(x) > 0$. Nếu $\sum_y |y| \, p_{Y \mid X}(y \mid x) < \infty$, kỳ vọng có điều kiện của $Y$ khi biết $X = x$ là số
$$ \mathbb{E}[Y \mid X = x] = \sum_y y \, p_{Y \mid X}(y \mid x) . $$
:::

Nó là kỳ vọng của @def:expectation-discrete đối với xác suất $\mathbb{P}(\cdot \mid X = x)$. Vậy nó tuyến tính theo $Y$, và luật của nhà thống kê vô thức đúng: $\mathbb{E}[h(Y) \mid X = x] = \sum_y h(y) \, p_{Y \mid X}(y \mid x)$ khi chuỗi này hội tụ tuyệt đối. Nếu $Y$ có kỳ vọng thì mọi $\mathbb{E}[Y \mid X = x]$ đều tồn tại, vì $|y| \, p_{Y \mid X}(y \mid x) \le |y| \, p_Y(y) / p_X(x)$.

Sự thay đổi góc nhìn quan trọng là thế này. Với mỗi giá trị $x$ có $p_X(x) > 0$, ta được một số, nên kết quả là một hàm của $x$:
$$ g(x) = \mathbb{E}[Y \mid X = x] . $$
Các nhà thống kê gọi $g$ là [hàm hồi quy]{.idx} của $Y$ theo $X$, theo tên Francis Galton, người năm 1886 đã vẽ chiều cao trung bình của các con trai theo chiều cao của cha họ [@galton1886]. Trong bốn lần tung, $g(x) = x + 1$: bạn giữ các lần mặt ngửa đã thấy, và bạn chờ thêm một lần nữa từ hai lần tung chưa thấy. Hàm theo chiều ngược lại là $\mathbb{E}[X \mid Y = y] = \frac{y}{2}$, không phải là hàm ngược của $g$. Hai câu hỏi là khác nhau, như $\mathbb{P}(A \mid B)$ và $\mathbb{P}(B \mid A)$ ở Chương 2.

::: example ex:ce-dice-max (Số lớn nhất của hai con xúc xắc khi biết con thứ nhất)
Gieo hai con xúc xắc cân đối, cho $X$ là con thứ nhất và $M$ là số lớn hơn trong hai số. Khi biết $X = x$, con thứ hai nhỏ hơn $x$ với xác suất $\frac{x - 1}{6}$, và khi đó $M = x$; nó bằng $x$ với xác suất $\frac16$; và nó bằng một số $y > x$ nào đó với xác suất $\frac16$ cho mỗi số. Vậy
$$ \mathbb{E}[M \mid X = x] = x \cdot \frac{x}{6} + \sum_{y=x+1}^{6} \frac{y}{6} = \frac{x^2}{6} + \frac{42 - x(x + 1)}{12} = \frac{x^2 - x + 42}{12} . $$
Công thức cho $\frac{42}{12} = 3.5$ khi $x = 1$, như phải thế: khi đó $M$ là con xúc xắc thứ hai. Với $x = 6$, nó cho $6$.
:::

## Ví dụ mẫu: phân tích bước đầu

Nhiều kỳ vọng dễ tìm hơn khi lấy điều kiện theo bước đầu tiên của một phép thử ngẫu nhiên. Tung một đồng xu cân đối cho đến lần mặt ngửa đầu tiên, và cho $T$ là số lần tung. Cho $X$ là kết quả của lần tung đầu. Khi biết $X = \text{mặt ngửa}$, $T = 1$. Khi biết $X = \text{mặt sấp}$, trò chơi bắt đầu lại sau một lần tung mất đi, nên $T$ có phân phối của $1 + T'$, trong đó $T'$ là một bản sao mới của $T$. Với $m = \mathbb{E}[T]$, điều này cho
$$ \mathbb{E}[T \mid X = \text{mặt ngửa}] = 1, \qquad \mathbb{E}[T \mid X = \text{mặt sấp}] = 1 + m . $$
Mục 3 chứng minh rằng $\mathbb{E}[T]$ là trung bình của hai số này với các trọng số $\mathbb{P}(X = \text{mặt ngửa}) = \mathbb{P}(X = \text{mặt sấp}) = \frac12$. Vậy $m = \frac12 \cdot 1 + \frac12 (1 + m)$, và $m = 2$. Ta đã biết điều này từ Chương 4. Phương pháp không cần chuỗi, và nó hiệu quả ở những chỗ chuỗi khó tính, như trong @exr:ce-two-heads. Có một điều kiện ẩn trong nó: phương trình $m = 1 + \frac{m}{2}$ cho ra $m$ chỉ khi $m < \infty$. Ở đây $T$ có đuôi $\mathbb{P}(T > n) = 2^{-n}$, nên $m$ hữu hạn theo @prop:tail-formula.

::: pitfall pit:ce-row-not-column (Chia cho đúng phân phối biên)
Để lấy điều kiện theo $X = x$, hãy chia hàng của $x$ cho tổng hàng $p_X(x)$, không chia cho $p_Y(y)$ và không chia cho tổng của cả bảng. Một phép thử nhanh: các số bạn nhận được phải có tổng bằng 1 dọc theo hàng. Và $p_{Y \mid X}(y \mid x)$ là một hàm của $y$ với mỗi $x$ cố định; như một hàm của $x$ với $y$ cố định, chẳng có lý do gì để tổng của nó bằng 1.
:::

::: check chk:ce-discrete
1. Trong bốn lần tung của mục này, hãy tìm phân phối có điều kiện của $Y$ khi biết $X = 0$ và của $X$ khi biết $Y = 3$.
2. Hai con xúc xắc chỉ $X$ và $X'$, và $S = X + X'$. Hãy tìm $p_{X \mid S}(\cdot \mid 7)$ và $\mathbb{E}[X \mid S = 7]$.
3. Tổng $\sum_x p_{Y \mid X}(y \mid x)$ có bằng 1 không? Hãy thử trên @fig:ce-table.
:::
