---
title: "Các hình chữ nhật dưới một đường cong"
source: content/S24-precalculus/10-area-rectangles/01-are-rectangles.md
source_hash: "3e4ed818"
translator: agent
reviewed_by: ""
---

Ta biết diện tích của hình chữ nhật, tam giác và hình thang, và của mọi hình cắt được thành các hình ấy. Một miền có một cạnh cong thì không cắt được thành các mảnh như thế. Nhưng nó cắt được thành các dải mỏng, và một dải mỏng dưới một đường cong trông gần như một hình chữ nhật. Mục này biến nhận xét đó thành hai số kẹp diện tích ở giữa.

## Dải và tổng

Cho $f$ là một hàm số với $f(x) \ge 0$ trên một đoạn $[a, b]$. Miền dưới $f$ là tập các điểm $(x, y)$ với $a \le x \le b$ và $0 \le y \le f(x)$. Nó được giới hạn bởi đồ thị ở trên, trục $x$ ở dưới và hai đường thẳng đứng $x = a$ và $x = b$ ở hai bên. Ta thừa nhận rằng nó có một diện tích $A$, với hai quy tắc của S3. Một miền nằm trong một miền khác thì không có diện tích lớn hơn. Và khi một miền được cắt thành các mảnh, diện tích của chúng cộng lại thành diện tích của cả miền.

Cắt đoạn $[a, b]$ thành $n$ mảnh có độ rộng bằng nhau
$$ \Delta x = \frac{b - a}{n}. $$
Ký hiệu $\Delta x$, đọc là “đenta x”, là một cái tên, không phải một tích: nó chỉ một thay đổi nhỏ của $x$. Các điểm cắt là
$$ x_0 = a, \quad x_1 = a + \Delta x, \quad x_2 = a + 2\Delta x, \quad \dots, \quad x_n = a + n\Delta x = b, $$
tức là $x_k = a + k\,\Delta x$. Trên mỗi mảnh $[x_{k-1}, x_k]$ có một dải của miền. Ta thay dải đó bằng một hình chữ nhật có độ rộng $\Delta x$. Chiều cao của nó là độ cao của đồ thị tại một đầu mút của mảnh.

::: definition def:are-sums (Tổng trái và tổng phải)
**Tổng trái** của $f$ trên $[a, b]$ với $n$ dải là tổng diện tích của các hình chữ nhật có chiều cao là giá trị của $f$ tại các đầu mút trái của các mảnh:
$$ L_n = f(x_0)\,\Delta x + f(x_1)\,\Delta x + \dots + f(x_{n-1})\,\Delta x = \Delta x \sum_{k=0}^{n-1} f(x_k). $$
**Tổng phải** dùng các đầu mút phải:
$$ R_n = f(x_1)\,\Delta x + f(x_2)\,\Delta x + \dots + f(x_n)\,\Delta x = \Delta x \sum_{k=1}^{n} f(x_k). $$
:::

Hai tổng có chung các số hạng $f(x_1)\,\Delta x, \dots, f(x_{n-1})\,\Delta x$. Chúng khác nhau ở một số hạng tại mỗi đầu: tổng trái có $f(a)\,\Delta x$, còn tổng phải có $f(b)\,\Delta x$ thay vào đó. Vậy
$$ R_n - L_n = \big(f(b) - f(a)\big)\,\Delta x, $$
một sự kiện mà ta dùng ở dưới.

::: example ex:are-square-four (Bốn dải dưới parabol)
Lấy $f(x) = x^2$ trên $[0, 1]$ và $n = 4$, nên $\Delta x = \frac14$ và các điểm là $0, \frac14, \frac12, \frac34, 1$. Các độ cao là $0, \frac{1}{16}, \frac{4}{16}, \frac{9}{16}, 1$. Vậy
$$ L_4 = \frac14\left(0 + \frac{1}{16} + \frac{4}{16} + \frac{9}{16}\right) = \frac{14}{64} = 0.21875, \qquad R_4 = \frac14\left(\frac{1}{16} + \frac{4}{16} + \frac{9}{16} + \frac{16}{16}\right) = \frac{30}{64} = 0.46875. $$
:::

@fig:are-left-right thể hiện hai tổng của ví dụ. Các hình chữ nhật trái nằm dưới đường cong, nên chúng nằm gọn trong miền. Các hình chữ nhật phải nhô lên trên đường cong, nên gộp lại chúng phủ kín miền.

::: figure fig:are-left-right {fig=s24-are-left-right width=0.8}
Tổng trái và tổng phải của $x^2$ trên $[0, 1]$ với bốn dải. Mỗi hình chữ nhật trái lấy chiều cao tại đầu mút trái của dải và nằm dưới đường cong. Mỗi hình chữ nhật phải lấy chiều cao tại đầu mút phải và nhô lên trên đường cong.
:::

## Diện tích nằm giữa hai tổng

Hình ảnh của ví dụ đúng với mọi hàm đồng biến. Nếu $f$ đồng biến trên một mảnh $[x_{k-1}, x_k]$ thì giá trị nhỏ nhất của nó trên mảnh nằm ở đầu mút trái và giá trị lớn nhất nằm ở đầu mút phải.

::: proposition prop:are-between (Hai tổng kẹp diện tích)
Cho $f \ge 0$ đồng biến trên $[a, b]$, và cho $A$ là diện tích dưới $f$ từ $a$ đến $b$. Khi đó với mọi $n$,
$$ L_n \le A \le R_n. $$
Nếu $f \ge 0$ nghịch biến thì các bất đẳng thức đổi chiều: $R_n \le A \le L_n$.
:::

::: proof
Cho $f$ đồng biến. Trên mảnh $[x_{k-1}, x_k]$, mọi độ cao $f(x)$ nằm giữa $f(x_{k-1})$ và $f(x_k)$. Vậy hình chữ nhật có chiều cao $f(x_{k-1})$ trên mảnh nằm trong dải của miền, và hình chữ nhật có chiều cao $f(x_k)$ chứa dải. Theo quy tắc thứ nhất của diện tích, diện tích của dải nằm giữa $f(x_{k-1})\,\Delta x$ và $f(x_k)\,\Delta x$. Theo quy tắc thứ hai, $A$ là tổng diện tích của $n$ dải. Cộng $n$ bất đẳng thức lại ta được $L_n \le A \le R_n$. Với $f$ nghịch biến, đầu mút trái cho giá trị lớn nhất, và cùng lập luận ấy cho $R_n \le A \le L_n$.
:::

Với $x^2$ trên $[0, 1]$, ví dụ cho $0.21875 \le A \le 0.46875$. Như vậy chưa được bao nhiêu, nhưng thêm dải thì có ích. Bảng liệt kê hai tổng với nhiều dải hơn. Các giá trị lấy từ những công thức mà ta chứng minh trong @sec:are-sums.

| $n$ | $L_n$ | $R_n$ | $R_n - L_n$ |
|---:|---:|---:|---:|
| 4 | 0.21875 | 0.46875 | 0.25 |
| 10 | 0.285 | 0.385 | 0.1 |
| 100 | 0.32835 | 0.33835 | 0.01 |
| 1000 | 0.332\,833\,5 | 0.333\,833\,5 | 0.001 |

Hai tổng khép lại từ hai phía quanh một số gần $0.333$. Khoảng cách ở cột cuối là $\frac1n$, và mệnh đề tiếp theo giải thích điều đó.

## Khoảng cách giữa hai tổng

::: proposition prop:are-gap (Khoảng cách giữa tổng trái và tổng phải)
Cho $f$ đồng biến trên $[a, b]$. Khi đó
$$ R_n - L_n = \frac{\big(f(b) - f(a)\big)(b - a)}{n}. $$
Vậy mỗi tổng $L_n$ và $R_n$ sai khác diện tích $A$ không quá lượng này.
:::

::: proof
Ở trên ta đã thấy $R_n - L_n = \big(f(b) - f(a)\big)\Delta x$, vì mọi số hạng khác triệt tiêu nhau. Với $\Delta x = \frac{b - a}{n}$, đây chính là công thức. Theo @prop:are-between, $A$ nằm giữa $L_n$ và $R_n$. Vậy khoảng cách từ $A$ đến mỗi tổng không vượt quá khoảng cách giữa hai tổng.
:::

@fig:are-slivers thể hiện sự triệt tiêu. Hiệu $R_n - L_n$ gồm các mẩu mỏng, mỗi mẩu nằm trên một hình chữ nhật trái. Trượt tất cả sang phải, vào dải cuối cùng. Chúng xếp chồng khít nhau thành một cột có độ rộng $\Delta x$, từ độ cao $f(a)$ đến độ cao $f(b)$.

::: figure fig:are-slivers {fig=s24-are-slivers width=0.75}
Bên trái, các mẩu mà tổng phải của $x^2$ trên $[0, 1]$ với sáu dải vượt tổng trái. Bên phải, cũng các mẩu ấy được trượt vào dải cuối cùng. Chúng lấp đầy một cột có độ rộng $\frac16$ và chiều cao $f(1) - f(0) = 1$.
:::

Khoảng cách co lại như $\frac1n$: gấp mười lần số dải thì khoảng cách nhỏ đi mười lần. Với $x^2$ trên $[0, 1]$, khoảng cách là $\frac1n$, như bảng đã cho thấy. Nếu chỉ dùng khoảng cách này, ta cần $n \ge 1000$ để chắc chắn có diện tích với sai số trong $0.001$. Một bảng tính cộng một nghìn số trong chớp mắt, nhưng làm bằng tay thì chậm. @sec:are-midpoint-trapezoid tìm ra những tổng tốt hơn nhiều.

::: pitfall pit:are-left-lower (Tổng trái không phải lúc nào cũng là tổng nhỏ hơn)
Với một hàm đồng biến, tổng trái quá nhỏ và tổng phải quá lớn. Với một hàm nghịch biến thì ngược lại: các hình chữ nhật trái nhô lên trên đường cong. Còn với một hàm lúc lên lúc xuống, như $\sin x$ trên $[0, \pi]$, nói chung không tổng nào là một cận. Khi đó hãy cắt đoạn tại đỉnh hay đáy của đồ thị, và xét riêng từng phần, nơi hàm số đồng biến hay nghịch biến.
:::

::: check chk:are-rectangles
1. Tính $L_4$ và $R_4$ của $f(x) = x$ trên $[0, 2]$. So sánh chúng với diện tích của tam giác dưới đường thẳng.
2. Tính $L_2$ và $R_2$ của $f(x) = 1 + x^3$ trên $[0, 2]$. Tổng nào lớn hơn diện tích?
3. Cần bao nhiêu dải để khoảng cách giữa $L_n$ và $R_n$ của $f(x) = x^3$ trên $[0, 2]$ không quá $0.01$?
4. Với $f(x) = \frac{1}{x}$ trên $[1, 3]$ và $n = 2$, tổng nào lớn hơn? Tính cả hai.
:::
