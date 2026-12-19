---
title: Mật độ có điều kiện
source: content/P1-probability/08-conditional-expectation/02-ce-densities.md
source_hash: "77d9841b"
translator: agent
reviewed_by: ""
---

Hai chiếc xe buýt đến một trạm. Chiếc thứ nhất đến vào thời điểm $X$, và chiếc thứ hai đến vào thời điểm $Y > X$. Giả sử $X$ và khoảng cách $Y - X$ là các thời gian mũ độc lập với cường độ 1 (@def:exponential-law). Khi đó tích các mật độ của chúng, $e^{-x} e^{-(y - x)}$, cho cặp $(X, Y)$ mật độ đồng thời
$$ f_{X,Y}(x, y) = e^{-y} \quad \text{với } 0 < x < y , $$
và bằng 0 ở những chỗ khác. Bạn thấy chiếc xe buýt thứ nhất vào thời điểm $X = 1$. Bây giờ phân phối của $Y$ là gì?

@def:conditional-pmf không áp dụng được. Biến cố $\{X = 1\}$ có xác suất 0, nên $\mathbb{P}(Y \le y \mid X = 1)$ là một thương $\frac00$. Nhưng một chiếc đồng hồ không bao giờ đo được một thời điểm chính xác. Giả sử bạn chỉ biết rằng $X$ nằm trong một khoảng ngắn $[x, x + h]$. Biến cố đó có xác suất dương, và với $y > x + h$, định nghĩa của Chương 2 cho
$$ \mathbb{P}(Y \le y \mid x \le X \le x + h) = \frac{\int_x^{x+h} \int_s^y e^{-t} \, dt \, ds}{\int_x^{x+h} \int_s^\infty e^{-t} \, dt \, ds} = \frac{e^{-x}(1 - e^{-h}) - h e^{-y}}{e^{-x}(1 - e^{-h})} = 1 - \frac{h}{1 - e^{-h}} \, e^{-(y - x)} . $$
Khi $h \to 0$, thừa số $\frac{h}{1 - e^{-h}}$ dần tới 1, và xác suất dần tới $1 - e^{-(y - x)}$. Giới hạn này là hàm phân phối của $x$ cộng một thời gian mũ với cường độ 1, như mô hình đã hứa. Mật độ của nó là $e^{-(y - x)}$ với $y > x$.

Hãy so sánh điều này với mật độ đồng thời trên đường thẳng $X = x$. Lát cắt $y \mapsto f_{X,Y}(x, y) = e^{-y}$ có hình dạng đúng, nhưng diện tích của nó là $\int_x^\infty e^{-y} \, dy = e^{-x}$, không phải 1. Diện tích này là mật độ biên $f_X(x)$ (@def:marginal). Chia lát cắt cho diện tích của nó, bạn được $e^{-y}/e^{-x} = e^{-(y - x)}$, giới hạn ở trên. @fig:ce-slice cho thấy nhát cắt và phép đổi tỉ lệ.

::: figure fig:ce-slice {fig=p1-conditional-slice width=1}
Một mật độ có điều kiện là một lát cắt được đổi tỉ lệ. (a) Mật độ đồng thời $e^{-y}$ trên miền $0 < x < y$, đậm hơn ở chỗ nó lớn hơn, và nhát cắt tại $x = 1$. (b) Lát cắt $e^{-y}$ với $y > 1$ (màu xám) có diện tích $f_X(1) = e^{-1}$. Chia cho diện tích này, nó trở thành mật độ có điều kiện $e^{-(y-1)}$ (tô màu), với diện tích 1.
:::

## Định nghĩa

::: definition def:conditional-density (Mật độ có điều kiện)
Cho $(X, Y)$ có mật độ đồng thời $f_{X,Y}$ (@def:joint-density), và cho $x$ là một điểm với $0 < f_X(x) < \infty$. **Mật độ có điều kiện** của $Y$ khi biết $X = x$ là hàm
$$ f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)} . $$
Với một tập $B$ của đường thẳng, ta viết $\mathbb{P}(Y \in B \mid X = x) = \int_B f_{Y \mid X}(y \mid x) \, dy$.
:::

Dòng cuối là một định nghĩa, không phải một định lý: vế trái không có nghĩa theo Chương 2. Phép tính với các khoảng ngắn là lý do của định nghĩa, và cùng phép tính đó dùng được mỗi khi $f_{X,Y}$ liên tục gần đường thẳng $X = x$ (@exr:ce-slice-limit). Mục 6 cho thấy vì sao cụm từ “khi biết $X = x$” cần sự cẩn thận này.

::: proposition prop:ce-conditional-density (Một mật độ có điều kiện là một mật độ)
Cho $0 < f_X(x) < \infty$, trong đó $f_X(x) = \int f_{X,Y}(x, y) \, dy$. Khi đó $f_{Y \mid X}(\cdot \mid x) \ge 0$ và $\int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x) \, dy = 1$.
:::

::: proof
Thương của một số không âm cho một số dương là không âm, và $\int f_{Y \mid X}(y \mid x) \, dy = \frac{1}{f_X(x)} \int f_{X,Y}(x, y) \, dy = \frac{f_X(x)}{f_X(x)} = 1$.
:::

::: lean prop:ce-conditional-density
:::

Các công thức của Mục 1 đúng với tích phân thay cho tổng. Quy tắc nhân là $f_{X,Y}(x, y) = f_X(x) \, f_{Y \mid X}(y \mid x)$. Lấy tích phân theo $x$ để được công thức xác suất toàn phần cho mật độ,
$$ f_Y(y) = \int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x) \, f_X(x) \, dx , $$
và chia để được công thức Bayes, $f_{X \mid Y}(x \mid y) = f_{Y \mid X}(y \mid x) \, f_X(x) / f_Y(y)$ với $f_Y(y) > 0$. Một lần nữa, một mô hình thường cho $f_X$ và $f_{Y \mid X}$ trước, và quy tắc nhân dựng nên mật độ đồng thời.

::: example ex:ce-density-examples (Các mật độ có điều kiện)
1. Hai chiếc xe buýt: $f_X(x) = e^{-x}$ với $x > 0$ và $f_{Y \mid X}(y \mid x) = e^{-(y - x)}$ với $y > x$. Theo chiều ngược lại, $f_Y(y) = \int_0^y e^{-y} \, dx = y e^{-y}$ với $y > 0$, nên $f_{X \mid Y}(x \mid y) = \frac{e^{-y}}{y e^{-y}} = \frac1y$ với $0 < x < y$. Khi biết chiếc xe buýt thứ hai đến vào thời điểm $y$, chiếc thứ nhất đã đến vào một thời điểm đều trong $(0, y)$.
2. Một điểm đều trong hình tròn đơn vị có mật độ $\frac1\pi$ trên hình tròn. Cho $X$ là tọa độ thứ nhất của nó. Khi đó $f_X(x) = \frac2\pi \sqrt{1 - x^2}$ trên $(-1, 1)$, và khi biết $X = x$, tọa độ thứ hai phân phối đều trên dây cung $\big(-\sqrt{1 - x^2}, \sqrt{1 - x^2}\big)$.
3. Nếu $X$ và $Y$ độc lập và có mật độ thì $f_{X,Y}(x, y) = f_X(x) f_Y(y)$ (@thm:independence-product-density) và $f_{Y \mid X}(y \mid x) = f_Y(y)$.
:::

Đây là một phản ví dụ. Cho $X$ đều trên $(0, 1)$ và $Y = X$. Toàn bộ khối lượng của cặp nằm trên đường chéo của hình vuông, một tập có diện tích 0, nên cặp không có mật độ đồng thời, và @def:conditional-density không áp dụng được. Thế nhưng câu trả lời rất rõ: khi biết $X = x$, biến $Y$ là số $x$. Mục 6 đưa ra một định nghĩa bao gồm cả trường hợp này.

## Cặp hỗn hợp và công thức Bayes

Biến mà ta lấy điều kiện theo có thể liên tục trong khi biến kia rời rạc, và cùng các quy tắc vẫn đúng với một tổng ở một phía và một tích phân ở phía kia. Đây là một trường hợp kinh điển. Một đồng xu có xác suất mặt ngửa $P$ chưa biết, và ta mô hình hóa sự không biết của mình bằng một $P$ đều trên $(0, 1)$. Khi biết $P = p$, ta tung đồng xu $n$ lần, và số lần mặt ngửa $K$ có phân phối nhị thức với $n$ phép thử và xác suất $p$. Giả sử cả $n$ lần tung đều ra mặt ngửa. Theo công thức xác suất toàn phần,
$$ \mathbb{P}(K = n) = \int_0^1 p^n \, dp = \frac{1}{n + 1} , $$
và theo công thức Bayes, mật độ có điều kiện của $P$ khi biết $K = n$ là $p^n \cdot 1 / \frac{1}{n+1} = (n + 1) p^n$ trên $(0, 1)$. Lần tung tiếp theo ra mặt ngửa với xác suất có điều kiện
$$ \int_0^1 p \, (n + 1) p^n \, dp = \frac{n + 1}{n + 2} . $$
Sau mười lần mặt ngửa liên tiếp, một đồng xu mà ta không biết gì về nó cho mặt ngửa với xác suất $\frac{11}{12}$.

## Kỳ vọng có điều kiện khi biết một giá trị

::: definition def:ce-value-density (Kỳ vọng có điều kiện khi biết một giá trị, với mật độ)
Cho $(X, Y)$ có mật độ đồng thời, và cho $0 < f_X(x) < \infty$. Nếu $\int |y| \, f_{Y \mid X}(y \mid x) \, dy < \infty$, kỳ vọng có điều kiện của $Y$ khi biết $X = x$ là
$$ \mathbb{E}[Y \mid X = x] = \int_{-\infty}^{\infty} y \, f_{Y \mid X}(y \mid x) \, dy . $$
:::

Như ở Mục 1, kết quả là một hàm $g(x) = \mathbb{E}[Y \mid X = x]$ của $x$, hàm hồi quy của $Y$ theo $X$. Với hai chiếc xe buýt, $\mathbb{E}[Y \mid X = x] = \int_x^\infty y e^{-(y - x)} \, dy = x + 1$: trung bình chiếc xe buýt thứ hai đến sau chiếc thứ nhất một đơn vị, bất kể chiếc thứ nhất đến lúc nào. Và $\mathbb{E}[X \mid Y = y] = \frac{y}{2}$, trung điểm của $(0, y)$.

::: example ex:ce-disc-regression (Độ cao so với trục trong một hình tròn)
Lấy điểm $(X, Z)$ đều trong hình tròn đơn vị, và cho $Y = |Z|$ là khoảng cách của nó đến trục hoành. Khi biết $X = x$, biến $Z$ phân phối đều trên dây cung, nên $Y$ phân phối đều trên $\big[0, \sqrt{1 - x^2}\big]$. Do đó
$$ \mathbb{E}[Y \mid X = x] = \frac{\sqrt{1 - x^2}}{2} \quad \text{với } -1 < x < 1 . $$
Hàm hồi quy là một nửa hình elip với chiều cao $\frac12$, như @fig:ce-regression cho thấy.
:::

Làm sao bạn thấy được hàm hồi quy trong dữ liệu? Một đám mây điểm $(x_i, y_i)$ không có hai điểm nào cùng $x$, nên bạn không thể lấy trung bình các $y_i$ tại một $x$. Nhưng bạn có thể lấy trung bình các $y_i$ trên những điểm có $x_i$ rơi vào một khoảng ngắn, một ngăn. Với nhiều điểm và các ngăn ngắn, các trung bình ngăn vạch ra đường cong. Gói Go `examples/P1/condmean` làm việc này cho hình tròn. Nó cắt $[-1, 1]$ thành $k$ ngăn, và với mỗi mẫu, nó cộng $y$ vào tổng của ngăn chứa $x$:

```go file=examples/P1/condmean/condmean.go region=binning
sum := make([]float64, k)
cnt := make([]int, k)
for i := 0; i < n; i++ {
    x, y := Sample(rng)
    j := int((x + 1) / 2 * float64(k)) // the bin of x
    if j == k {
        j = k - 1 // x = 1 goes to the last bin
    }
    sum[j] += y
    cnt[j]++
}
```

Trung bình chính xác của $Y$ trên một ngăn $[a, b)$ là $\mathbb{E}[Y \mid a \le X < b] = \int_a^b (1 - x^2) \, dx \big/ \big(2 \int_a^b \sqrt{1 - x^2} \, dx\big)$, theo @exr:ce-binning-sim. Với $10^5$ điểm, 10 ngăn và một hạt giống cố định, chương trình in ra kết quả sau cho nửa bên phải của hình tròn; nửa bên trái cũng tương tự.

| ngăn | số điểm | trung bình ngăn | trung bình ngăn chính xác | $g$ tại tâm ngăn |
| --- | --- | --- | --- | --- |
| $[0, 0.2)$ | 12536 | 0.4957 | 0.4967 | 0.4975 |
| $[0.2, 0.4)$ | 12189 | 0.4780 | 0.4762 | 0.4770 |
| $[0.4, 0.6)$ | 11060 | 0.4320 | 0.4324 | 0.4330 |
| $[0.6, 0.8)$ | 8959 | 0.3577 | 0.3571 | 0.3571 |
| $[0.8, 1)$ | 5185 | 0.2277 | 0.2283 | 0.2179 |

Các trung bình ngăn khớp với các trung bình ngăn chính xác đến khoảng $0.002$, cỡ của sai số ngẫu nhiên của một trung bình của 10000 điểm. Ở ngăn cuối, trung bình ngăn chính xác khác $g$ tại tâm ngăn $0.01$, vì $g$ cong nhanh gần $x = 1$. Vậy các ngăn phải ngắn ở chỗ $g$ thay đổi nhanh, và đủ dài để chứa nhiều điểm.

::: figure fig:ce-regression {fig=p1-regression-curve width=1}
Hàm hồi quy đi qua một đám mây điểm. 600 điểm $(X, Y)$, trong đó $(X, \pm Y)$ đều trong hình tròn đơn vị. Đường cong $\mathbb{E}[Y \mid X = x] = \frac12 \sqrt{1 - x^2}$ (tô màu) và các trung bình của $Y$ trên 10 ngăn của $X$ (các hình vuông). Khi biết $X = x$, các điểm trải đều từ 0 lên đến đường tròn.
:::

::: pitfall pit:ce-density-not-probability (Một mật độ có điều kiện không phải là một xác suất)
$f_{Y \mid X}(y \mid x)$ là một mật độ theo $y$, không phải xác suất của $\{Y = y\}$, vốn bằng 0. Nó có thể lớn hơn 1: khi biết $X = 0.99$ trong hình tròn, phân phối đều trên $\big[0, \sqrt{1 - 0.99^2}\big] \approx [0, 0.14]$ có mật độ khoảng 7. Cũng hãy để ý đến giá. Trong ví dụ xe buýt, $f_{Y \mid X}(y \mid x)$ bằng 0 với $y < x$, và $f_X(x)$ là tích phân chỉ trên $y > x$, không phải trên mọi $y > 0$.
:::

::: check chk:ce-densities
1. Cho $f_{X,Y}(x, y) = 2$ với $0 < y < x < 1$. Hãy tìm $f_X$, $f_{Y \mid X}(\cdot \mid x)$ và $\mathbb{E}[Y \mid X = x]$.
2. Cho $X$ đều trên $(0, 1)$, và khi biết $X = x$, cho $Y$ đều trên $(0, x)$. Hãy viết ra $f_{X,Y}$, và tìm $f_Y$.
3. Với đồng xu có xác suất mặt ngửa đều, hãy tìm $\mathbb{P}(K = k)$ với $n = 1$ và $k = 0, 1$.
:::
