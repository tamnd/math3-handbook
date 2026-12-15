---
title: Một điểm và hệ số góc
source: content/S14-linear-functions/04-two-points/01-tpt-point-slope.md
source_hash: "457a70df"
translator: agent
reviewed_by: ""
---

Một đường dốc cho xe lăn bắt đầu từ bậc cửa. Trên một bản vẽ có đơn vị là 1 m, đỉnh của đường dốc nằm tại điểm $(2, 1)$, và đường dốc đi xuống về phía đường phố với hệ số góc $-\tfrac{1}{12}$. Một người thợ xây muốn có phương trình của đường thẳng chứa đường dốc, để tìm chiều cao của nó tại bất kỳ chỗ nào. Anh ấy biết một điểm của đường thẳng và hệ số góc của nó, nhưng không biết đường thẳng cắt trục thẳng đứng ở đâu. Trong mục này, ta viết phương trình của một đường thẳng từ một điểm và hệ số góc.

## Phương trình từ phép thử của Chương 2

Xét đường thẳng $L$ qua điểm $(2, 1)$ với hệ số góc $\tfrac{3}{2}$. @fig:tpt-point-slope vẽ đường thẳng này. Những điểm $(x, y)$ nào nằm trên $L$?

::: figure fig:tpt-point-slope {fig=s14-tpt-point-slope width=0.6}
Đường thẳng qua $(2, 1)$ với hệ số góc $\tfrac{3}{2}$. Từ $(2, 1)$ đến một điểm $(x, y)$ của đường thẳng, độ dời ngang là $x - 2$ và độ dời dọc là $y - 1$. Thương của chúng luôn bằng $\tfrac{3}{2}$.
:::

Chương 2 đã cho một phép thử. Một điểm $(x, y)$ với $x \neq 2$ nằm trên $L$ khi và chỉ khi hệ số góc từ $(2, 1)$ đến $(x, y)$ bằng $\tfrac{3}{2}$:
$$\frac{y - 1}{x - 2} = \frac{3}{2}.$$
Ta nhân hai vế với $x - 2$, vốn khác 0, và được
$$y - 1 = \tfrac{3}{2}(x - 2).$$
Bản thân điểm $(2, 1)$ cũng thỏa mãn phương trình này, vì $1 - 1 = 0$ và $\tfrac{3}{2} \times (2 - 2) = 0$. Vậy chỉ một phương trình này mô tả cả đường thẳng. Các số trong nó là hệ số góc $\tfrac{3}{2}$ và hai tọa độ của điểm $(2, 1)$. Điều này cho ta dạng của định nghĩa sau.

::: definition def:tpt-point-slope (Dạng điểm và hệ số góc) {lean="none: the school name for the equation y minus y1 equals m times x minus x1 of the line through one point with the slope m"}
Cho $m$, $x_1$ và $y_1$ là các số. Một phương trình
$$y - y_1 = m(x - x_1)$$
ở **dạng điểm và hệ số góc**. Nó ứng với điểm $(x_1, y_1)$ và hệ số góc $m$.
:::

Các số 1 nhỏ dưới $x$ và $y$ là một phần của tên. Các chữ $x_1$ và $y_1$ là hai số cố định, các tọa độ của một điểm đã biết. Các chữ $x$ và $y$ không có số nhỏ chỉ các tọa độ của một điểm bất kỳ. Một vài ví dụ về dạng này:

1. $y - 5 = 2(x - 3)$ ứng với điểm $(3, 5)$ và hệ số góc 2.
2. $y - 1 = -4(x - 6)$ ứng với điểm $(6, 1)$ và hệ số góc $-4$.
3. $y + 2 = \tfrac{1}{3}(x - 9)$ ứng với điểm $(9, -2)$ và hệ số góc $\tfrac{1}{3}$, vì $y + 2 = y - (-2)$.
4. $y - 7 = 5(x + 1)$ ứng với điểm $(-1, 7)$ và hệ số góc 5, vì $x + 1 = x - (-1)$.

## Định lý

Bây giờ ta chứng minh rằng dạng điểm và hệ số góc luôn cho đúng đường thẳng, với mọi điểm và mọi hệ số góc.

::: theorem thm:tpt-point-slope (Đường thẳng qua một điểm với một hệ số góc cho trước)
Cho $L$ là đường thẳng qua điểm $P = (x_1, y_1)$ với hệ số góc $m$. Khi đó $L$ là đồ thị của phương trình
$$y - y_1 = m(x - x_1).$$
Ở dạng hệ số góc và tung độ gốc, đây là đường thẳng $y = mx + (y_1 - m x_1)$. Vậy tung độ gốc của $L$ là $y_1 - m x_1$.
:::

::: proof
Ta chứng minh rằng một điểm $C = (x, y)$ nằm trên $L$ khi và chỉ khi các tọa độ của nó thỏa mãn phương trình. Có hai trường hợp.

Trường hợp 1: $x \neq x_1$. Theo phép thử của Chương 2, $C$ nằm trên $L$ khi và chỉ khi hệ số góc từ $P$ đến $C$ bằng $m$, tức là khi
$$\frac{y - y_1}{x - x_1} = m.$$
Số $x - x_1$ khác 0. Vậy ta có thể nhân hai vế với nó, và có thể chia ngược trở lại. Vậy điều kiện này nói cùng một điều với $y - y_1 = m(x - x_1)$.

Trường hợp 2: $x = x_1$. Khi đó vế phải của phương trình là $m \times 0 = 0$, nên phương trình nói $y = y_1$, tức là $C = P$. Và $P$ là điểm duy nhất của $L$ có tọa độ thứ nhất là $x_1$. Thật vậy, nếu một điểm thứ hai của $L$ có tọa độ thứ nhất này, thì $L$ đi qua hai điểm nằm điểm này trên điểm kia, và $L$ sẽ là đường thẳng đứng. Nhưng $L$ có hệ số góc, nên nó không thẳng đứng. Vậy cả trong trường hợp này, $C$ nằm trên $L$ khi và chỉ khi $C$ thỏa mãn phương trình.

Cuối cùng, ta khai triển phương trình: $y - y_1 = mx - m x_1$, nên $y = mx + (y_1 - m x_1)$. Đây là dạng hệ số góc và tung độ gốc, và tung độ gốc của nó là $y_1 - m x_1$.
:::

Dòng cuối cho ta cách thứ hai để tìm $b$. Thay điểm đã biết vào $y = mx + b$ và giải tìm $b$: $y_1 = m x_1 + b$, nên $b = y_1 - m x_1$. Hai cách cho cùng một số, vì cả hai đều đến từ cùng một phương trình.

## Dùng dạng điểm và hệ số góc

::: example ex:tpt-use (Từ một điểm và một hệ số góc đến một phương trình)
Viết phương trình của đường thẳng qua $(-3, 4)$ với hệ số góc $-2$, ở dạng điểm và hệ số góc và ở dạng hệ số góc và tung độ gốc.

Bước 1. Đọc các số: $x_1 = -3$, $y_1 = 4$ và $m = -2$.

Bước 2. Thay chúng vào dạng: $y - 4 = (-2)(x - (-3))$, tức là $y - 4 = -2(x + 3)$.

Bước 3. Khai triển ngoặc: $y - 4 = -2x - 6$.

Bước 4. Cộng 4 vào hai vế: $y = -2x - 2$.

Bước 5. Kiểm tra bằng điểm đã cho: $(-2) \times (-3) - 2 = 6 - 2 = 4$. Điểm $(-3, 4)$ nằm trên đường thẳng.
:::

::: example ex:tpt-ramp (Đường dốc)
Đường dốc ở đầu mục đi qua $(2, 1)$ với hệ số góc $-\tfrac{1}{12}$. Phương trình của nó là $y - 1 = -\tfrac{1}{12}(x - 2)$. Tại $x = 8$, tức là cách bậc cửa 6 m, chiều cao là
$$y = 1 - \tfrac{1}{12} \times 6 = 1 - \tfrac{1}{2} = \tfrac{1}{2}.$$
Vậy ở đó đường dốc cao $\tfrac{1}{2}$ m. Nó chạm tới đường phố, ở độ cao 0, khi $-\tfrac{1}{12}(x - 2) = -1$, tức là $x - 2 = 12$ và $x = 14$. Trên bản vẽ, đường dốc dài 12 m.
:::

## Một đường thẳng, nhiều phương trình

Đường thẳng của @fig:tpt-point-slope đi qua $(2, 1)$ và cũng đi qua $(6, 7)$. Vậy nó có hai phương trình ở dạng điểm và hệ số góc:
$$y - 1 = \tfrac{3}{2}(x - 2) \quad \text{và} \quad y - 7 = \tfrac{3}{2}(x - 6).$$
Trông chúng khác nhau. Nhưng hãy khai triển cả hai. Phương trình thứ nhất cho $y = \tfrac{3}{2}x - 3 + 1 = \tfrac{3}{2}x - 2$. Phương trình thứ hai cho $y = \tfrac{3}{2}x - 9 + 7 = \tfrac{3}{2}x - 2$. Chúng là cùng một phương trình ở dạng hệ số góc và tung độ gốc, nên chúng có cùng một đường thẳng. Điều này luôn xảy ra. Theo định lý của Chương 3, một đường thẳng không thẳng đứng chỉ có một phương trình ở dạng hệ số góc và tung độ gốc. Vậy mọi phương trình dạng điểm và hệ số góc của một đường thẳng, mỗi phương trình ứng với một điểm của nó, đều trở thành cùng một phương trình $y = mx + b$ khi ta khai triển chúng.

Vậy một đường thẳng có nhiều phương trình ở dạng điểm và hệ số góc, nhưng chỉ có một phương trình ở dạng hệ số góc và tung độ gốc. Dạng điểm và hệ số góc viết nhanh. Dạng hệ số góc và tung độ gốc là dạng để so sánh các đường thẳng và để ghi đáp số.

::: example ex:tpt-not-form (Một phản ví dụ)
Phương trình $2(y - 1) = x - 4$ không ở dạng điểm và hệ số góc, vì $y - 1$ có thừa số 2 đứng trước. Nó vẫn mô tả một đường thẳng. Chia hai vế cho 2: $y - 1 = \tfrac{1}{2}(x - 4)$. Bây giờ nó ở dạng điểm và hệ số góc, với điểm $(4, 1)$ và hệ số góc $\tfrac{1}{2}$.

Phương trình $y - 3 = 2(x^{2} - 1)$ cũng không ở dạng điểm và hệ số góc, và không thể đưa về dạng đó. Trong ngoặc là $x^{2}$, không phải $x$. Đồ thị của nó không phải là một đường thẳng: hệ số góc từ $(0, 1)$ đến $(1, 3)$ là 2, và hệ số góc từ $(1, 3)$ đến $(2, 9)$ là 6.
:::

## Đường thẳng đứng

Dạng điểm và hệ số góc cần một hệ số góc. Một đường thẳng đứng không có hệ số góc, nên nó không có phương trình ở dạng điểm và hệ số góc. Phương trình của nó là $x = x_1$, trong đó $x_1$ là tọa độ thứ nhất của một điểm bất kỳ của nó, như ở Chương 3. Chẳng hạn, đường thẳng đứng qua $(5, -2)$ là $x = 5$.

::: pitfall pit:tpt-sign (Dấu của điểm)
Minh đọc điểm của $y - 4 = 2(x + 3)$ là $(3, 4)$. Nhưng dạng này có các dấu trừ: $y - y_1$ và $x - x_1$. Vì $x + 3 = x - (-3)$, điểm đó là $(-3, 4)$. Hãy kiểm tra: với $x = -3$, vế phải là $2 \times 0 = 0$, nên $y = 4$. Với $x = 3$, vế phải là 12, và $y = 16$, không phải 4. Một phép kiểm tra nhanh bằng điểm phát hiện ra lỗi này.
:::

::: check chk:tpt-point-slope
1. Cho biết điểm và hệ số góc của $y - 6 = 3(x - 2)$, $y + 1 = -\tfrac{1}{2}(x - 4)$ và $y = 5(x + 2)$.
2. Viết phương trình của đường thẳng qua $(1, -5)$ với hệ số góc 4, ở dạng điểm và hệ số góc và ở dạng hệ số góc và tung độ gốc.
3. Chứng tỏ rằng $y - 2 = -3(x - 1)$ và $y + 4 = -3(x - 3)$ mô tả cùng một đường thẳng.
4. Bạn có thể viết đường thẳng qua $(-2, 7)$ và $(-2, 1)$ ở dạng điểm và hệ số góc không? Viết phương trình của nó.
:::
