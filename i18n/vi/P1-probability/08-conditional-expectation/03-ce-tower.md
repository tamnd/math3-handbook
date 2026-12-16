---
title: Kỳ vọng có điều kiện như một biến ngẫu nhiên
source: content/P1-probability/08-conditional-expectation/03-ce-tower.md
source_hash: "2461a8a1"
translator: agent
reviewed_by: ""
---

Hãy trở lại con xúc xắc và các đồng xu ở phần mở đầu. Khi biết $N = n$, số lần mặt ngửa trung bình là $g(n) = \frac{n}{2}$. Trước khi gieo con xúc xắc, ta không biết $n$, nên ta không biết trung bình nhóm nào được áp dụng. Nhưng ta biết quy tắc: dù con xúc xắc chỉ số nào, trung bình nhóm cũng bằng một nửa số đó. Biến ngẫu nhiên $g(N) = \frac{N}{2}$ nhận giá trị $\frac{n}{2}$ trên biến cố $\{N = n\}$.

Phép tính ở phần mở đầu là $\mathbb{E}[H] = \sum_n \frac{n}{2} \cdot \frac16 = \mathbb{E}\big[\frac{N}{2}\big]$. Vậy kỳ vọng của $H$ bằng kỳ vọng của biến ngẫu nhiên $g(N)$. Mục này đặt tên cho $g(N)$ và chứng minh rằng đẳng thức này luôn đúng.

## Định nghĩa

::: definition def:conditional-expectation (Kỳ vọng có điều kiện khi biết một biến ngẫu nhiên)
Cho $Y$ có kỳ vọng, và cho $X$ rời rạc, hoặc cho $(X, Y)$ có mật độ đồng thời. Đặt $g(x) = \mathbb{E}[Y \mid X = x]$ ở những chỗ @def:conditional-expectation-value hoặc @def:ce-value-density cho ra một số, và $g(x) = 0$ tại các điểm khác. **Kỳ vọng có điều kiện** của $Y$ khi biết $X$ là biến ngẫu nhiên
$$ \mathbb{E}[Y \mid X] = g(X) . $$
:::

Vậy $\mathbb{E}[Y \mid X]$ là một hàm của $X$: một khi bạn biết giá trị của $X$, bạn biết giá trị của $\mathbb{E}[Y \mid X]$. Các điểm mà ta đặt $g(x) = 0$ không quan trọng. Với $X$ rời rạc, chúng là các giá trị có $p_X(x) = 0$, mà $X$ không bao giờ nhận. Với mật độ, chúng tạo thành một tập mà $X$ rơi vào với xác suất 0; ta chỉ ra điều này trong chứng minh của @thm:tower-rule. Trong cả hai trường hợp, hàm $g$ là một hàm Borel trong mọi ví dụ của ta, nên $g(X)$ là một biến ngẫu nhiên theo @prop:rv-function-of-rv.

::: example ex:ce-rv-examples (Các kỳ vọng có điều kiện như những biến ngẫu nhiên)
1. Con xúc xắc và các đồng xu: $\mathbb{E}[H \mid N] = \frac{N}{2}$. Nó nhận các giá trị $\frac12, 1, \dots, 3$, mỗi giá trị với xác suất $\frac16$.
2. Bốn lần tung (Mục 1): $\mathbb{E}[Y \mid X] = X + 1$ và $\mathbb{E}[X \mid Y] = \frac{Y}{2}$.
3. Hai chiếc xe buýt (Mục 2): $\mathbb{E}[Y \mid X] = X + 1$ và $\mathbb{E}[X \mid Y] = \frac{Y}{2}$.
4. Hai con xúc xắc: nếu $X$ là con thứ nhất và $M$ là số lớn hơn thì $\mathbb{E}[M \mid X] = \frac{X^2 - X + 42}{12}$ theo @ex:ce-dice-max.
:::

## Quy tắc tháp

::: theorem thm:tower-rule (Quy tắc tháp)
Cho $Y$ có kỳ vọng, và cho $X$ rời rạc, hoặc cho $(X, Y)$ có mật độ đồng thời. Khi đó $\mathbb{E}[Y \mid X]$ có kỳ vọng, và
$$ \mathbb{E}\big[\mathbb{E}[Y \mid X]\big] = \mathbb{E}[Y] . $$
Tổng quát hơn, với mọi hàm bị chặn $h$ sao cho $h(X)$ là một biến ngẫu nhiên,
$$ \mathbb{E}\big[h(X) \, \mathbb{E}[Y \mid X]\big] = \mathbb{E}\big[h(X) \, Y\big] . $$
:::

::: proof
Công thức thứ nhất là công thức thứ hai với $h = 1$, nên ta chứng minh công thức thứ hai. Cho $|h| \le c$.

Trường hợp rời rạc. Cho $x$ là một giá trị với $p_X(x) > 0$. Theo bất đẳng thức tam giác và định nghĩa của $p_{Y \mid X}$,
$$ |g(x)| \le \sum_y |y| \, p_{Y \mid X}(y \mid x) = \frac{1}{p_X(x)} \sum_y |y| \, p_{X,Y}(x, y) . $$
Nhân với $|h(x)| \, p_X(x)$ và cộng theo $x$. Chuỗi kép $\sum_x \sum_y |h(x)| \, |y| \, p_{X,Y}(x, y)$ không vượt quá $c \sum_y |y| \, p_Y(y) = c \, \mathbb{E}[|Y|] < \infty$. Vậy chuỗi $\sum_x h(x) g(x) p_X(x)$ hội tụ tuyệt đối, và $h(X) g(X)$ có kỳ vọng theo @thm:lotus. Sự hội tụ tuyệt đối cũng cho phép ta cộng chuỗi kép theo thứ tự bất kỳ (@prop:ser-rearrange-absolute). Vậy
$$ \mathbb{E}[h(X) g(X)] = \sum_x h(x) \, p_X(x) \sum_y y \, \frac{p_{X,Y}(x, y)}{p_X(x)} = \sum_x \sum_y h(x) \, y \, p_{X,Y}(x, y) = \mathbb{E}[h(X) \, Y] , $$
trong đó bước cuối là luật của nhà thống kê vô thức cho cặp $(X, Y)$ (Chương 7).

Trường hợp có mật độ. Cùng phép tính chạy được với tích phân thay cho tổng:
$$ \int |h(x)| \, f_X(x) \int |y| \, f_{Y \mid X}(y \mid x) \, dy \, dx \le c \int \!\! \int |y| \, f_{X,Y}(x, y) \, dy \, dx = c \, \mathbb{E}[|Y|] < \infty . $$
Lấy $h = 1$ ở đây. Tích phân ngoài hữu hạn, nên tích phân trong hữu hạn với mọi $x$ có $f_X(x) > 0$, trừ một tập các $x$ mà trên đó $f_X$ có tích phân bằng 0. Tập này là tập mà tại đó $g$ được đặt bằng 0, và $X$ nằm trong nó với xác suất 0. Giờ các tích phân lặp của Chương 7 có thể lấy theo thứ tự nào cũng được khi tích phân của giá trị tuyệt đối hữu hạn, và
$$ \mathbb{E}[h(X) g(X)] = \int h(x) \, f_X(x) \int y \, \frac{f_{X,Y}(x, y)}{f_X(x)} \, dy \, dx = \int \!\! \int h(x) \, y \, f_{X,Y}(x, y) \, dy \, dx = \mathbb{E}[h(X) \, Y] . $$
:::

::: lean thm:tower-rule
:::

Viết ra cho $X$ rời rạc, quy tắc tháp là công thức kỳ vọng toàn phần,
$$ \mathbb{E}[Y] = \sum_x \mathbb{E}[Y \mid X = x] \, \mathbb{P}(X = x) , $$
và với mật độ, nó là $\mathbb{E}[Y] = \int \mathbb{E}[Y \mid X = x] \, f_X(x) \, dx$. Nó là công thức xác suất toàn phần của Chương 2 cho các kỳ vọng: với $Y = \mathbf{1}_A$, nó nói rằng $\mathbb{P}(A) = \sum_x \mathbb{P}(A \mid X = x) \, \mathbb{P}(X = x)$. @fig:ce-tower minh họa nó cho con xúc xắc và các đồng xu. Cái tên đến từ một chồng hai kỳ vọng: kỳ vọng trong lấy trung bình theo $Y$ bên trong mỗi nhóm, và kỳ vọng ngoài lấy trung bình các kết quả trên các nhóm.

## Thêm hai quy tắc

::: proposition prop:ce-take-out (Đưa ra ngoài những gì đã biết)
Cho $X$ và $Y$ như trong @thm:tower-rule, và cho $h$ là một hàm bị chặn sao cho $h(X)$ là một biến ngẫu nhiên. Khi đó $\mathbb{E}[h(X) \, Y \mid X] = h(X) \, \mathbb{E}[Y \mid X]$. Đặc biệt, $\mathbb{E}[h(X) \mid X] = h(X)$.
:::

::: proof
Khi biết $X = x$, thừa số $h(X)$ là hằng số $h(x)$. Trong trường hợp rời rạc, $\mathbb{E}[h(X) Y \mid X = x] = \sum_y h(x) \, y \, p_{Y \mid X}(y \mid x) = h(x) \, g(x)$. Trường hợp có mật độ cũng vậy với một tích phân; với $\mathbb{E}[h(X) \mid X]$, hãy dùng biến $Y = 1$. Giờ đặt $X$ vào chỗ của $x$.
:::

Quy tắc nói rằng một hàm của $X$ hoạt động như một hằng số bên trong $\mathbb{E}[\,\cdot \mid X]$.

::: proposition prop:independent-conditioning (Lấy điều kiện theo một biến độc lập)
Cho $X$ và $Y$ độc lập, với $X$ rời rạc hoặc với $(X, Y)$ có mật độ đồng thời, và cho $Y$ có kỳ vọng. Khi đó $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$, một hằng số.
:::

::: proof
Theo phần 3 của @ex:ce-pmf-examples, hoặc của @ex:ce-density-examples, phân phối có điều kiện của $Y$ khi biết $X = x$ là phân phối của $Y$ với mọi $x$ có $p_X(x) > 0$ hoặc $f_X(x) > 0$. Vậy $g(x) = \mathbb{E}[Y]$ với các $x$ này, và $\mathbb{E}[Y \mid X] = g(X) = \mathbb{E}[Y]$ với xác suất 1.
:::

Chiều ngược lại không đúng: $\mathbb{E}[Y \mid X]$ có thể là hằng số khi $X$ và $Y$ phụ thuộc nhau. Cho $X$ đều trên $\{-1, 0, 1\}$, và cho $Y = 0$ khi $X = 0$, và $Y = \pm 1$ với xác suất $\frac12$ mỗi giá trị khi $X = \pm 1$. Khi đó $\mathbb{E}[Y \mid X] = 0 = \mathbb{E}[Y]$, nhưng $|Y| = |X|$, nên $Y$ phụ thuộc vào $X$. @exr:ce-mean-independence đặt tính chất này vào giữa tính độc lập và hiệp phương sai bằng không.

## Ví dụ mẫu: một rô bốt trong mê cung

Một rô bốt đứng trong một căn phòng có ba cửa, và mỗi lần nó chọn ngẫu nhiên một cửa. Cửa 1 dẫn ra ngoài trong 2 phút. Cửa 2 dẫn trở lại căn phòng sau 3 phút, và cửa 3 dẫn trở lại sau 5 phút. Rô bốt không có trí nhớ, nên nó có thể thử lại một cửa tồi. Hãy tìm thời gian trung bình $T$ cho đến khi nó ra ngoài.

Cho $D$ là cửa đầu tiên mà rô bốt chọn. Nếu $D = 1$ thì $T = 2$. Nếu $D = 2$, rô bốt trở lại căn phòng sau 3 phút và bắt đầu lại từ đầu, nên $T$ có phân phối của $3 + T'$, trong đó $T'$ có phân phối của $T$. Tương tự, khi biết $D = 3$, $T$ có phân phối của $5 + T'$. Với $m = \mathbb{E}[T]$, công thức kỳ vọng toàn phần cho
$$ m = \frac13 \cdot 2 + \frac13 (3 + m) + \frac13 (5 + m) = \frac{10}{3} + \frac23 m , $$
nên $m = 10$ phút. Như ở Mục 1, phương trình cần $m < \infty$. Rô bốt rời đi sau $k$ lần chọn hoặc nhiều hơn với xác suất $(\frac23)^{k-1}$, và mỗi lần chọn mất nhiều nhất 5 phút, nên $\mathbb{E}[T] \le 5 \sum_k (\frac23)^{k-1} = 15$ theo @prop:tail-formula.

::: pitfall pit:ce-random-not-number (Một biến ngẫu nhiên, không phải một số)
$\mathbb{E}[Y \mid X]$ là một biến ngẫu nhiên, còn $\mathbb{E}[Y \mid X = x]$ là một số. Để có cái thứ nhất từ cái thứ hai, hãy tính hàm $g(x)$ rồi đặt $X$ vào chỗ của $x$. Đừng đặt $x$ vào chỗ của $X$ bên trong $Y$ quá sớm: trong bốn lần tung, $\mathbb{E}[XY \mid X] = X \, \mathbb{E}[Y \mid X] = X(X + 1)$, không phải $\mathbb{E}[X] \, \mathbb{E}[Y \mid X]$.
:::

::: check chk:ce-tower
1. Trong bốn lần tung, hãy tính $\mathbb{E}[XY]$ bằng @prop:ce-take-out và quy tắc tháp.
2. Một cửa hàng có $N$ khách hàng trong một ngày, với $\mathbb{E}[N] = 50$. Mỗi khách chi trung bình 20 euro, bất kể $N$ là bao nhiêu. Kỳ vọng của tổng doanh thu là bao nhiêu?
3. Hãy chứng minh rằng $\mathbb{E}[Y - \mathbb{E}[Y \mid X]] = 0$.
:::
