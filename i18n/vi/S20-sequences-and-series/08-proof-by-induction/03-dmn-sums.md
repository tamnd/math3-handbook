---
title: "Tính tổng bằng quy nạp"
source: content/S20-sequences-and-series/08-proof-by-induction/03-dmn-sums.md
source_hash: "24317f49"
translator: agent
reviewed_by: ""
---

Các công thức tính tổng là nơi quy nạp xuất hiện đầu tiên. Tổng đến $n + 1$ là tổng đến $n$ cộng thêm một số hạng nữa, nên giả thiết quy nạp luôn nằm gọn bên trong mục tiêu. Mục này chứng minh các công thức cũ theo một cách mới, rồi chứng minh các công thức mới mà ta đoán ra trước.

## Số lẻ và số chính phương

::: proposition prop:dmn-odd (Các số lẻ bằng quy nạp)
Với mọi số tự nhiên $n \ge 1$, $1 + 3 + 5 + \dots + (2n - 1) = n^2$.
:::

::: proof
Gọi $P(n)$ là mệnh đề trên.

Bước cơ sở. Với $n = 1$, cả hai vế đều bằng 1.

Bước quy nạp. Giả sử $1 + 3 + \dots + (2n - 1) = n^2$ với một $n \ge 1$ nào đó. Ta phải chứng minh $1 + 3 + \dots + (2n - 1) + (2n + 1) = (n + 1)^2$. Số hạng cuối ứng với $n + 1$ là $2(n + 1) - 1 = 2n + 1$. Theo giả thiết quy nạp, vế trái bằng $n^2 + (2n + 1) = (n + 1)^2$.

Theo quy nạp, $P(n)$ đúng với mọi $n \ge 1$.
:::

Trong bước quy nạp, số lẻ $2n + 1$ là dải hình chữ L biến một hình vuông cạnh $n$ thành một hình vuông cạnh $n + 1$, như trong @fig:dmn-odd-step. Chương 3 đã vẽ tất cả các dải cùng một lúc (@prop:gau-odd). Chứng minh quy nạp chỉ vẽ một dải, nhưng với mọi $n$.

::: figure fig:dmn-odd-step {fig=s20-dmn-odd-step width=0.32}
Bước quy nạp cho các số lẻ với $n = 4$. Hình vuông nhạt gồm $4^2 = 16$ ô là giả thiết quy nạp. Dải hình chữ L màu đậm có $2 \cdot 4 + 1 = 9$ ô vuông, và nó tạo nên hình vuông gồm $5^2 = 25$ ô.
:::

## Tổng của cấp số nhân bằng quy nạp

Chương 5 đã tìm ra [[geometric-sum]] bằng cách nhân với $r$ rồi trừ (@thm:gsm-sum). Quy nạp cho một chứng minh thứ hai.

::: proposition prop:dmn-geometric (Tổng của cấp số nhân bằng quy nạp)
Cho $r \ne 1$. Với mọi số tự nhiên $n \ge 1$,
$$ 1 + r + r^2 + \dots + r^{n - 1} = \frac{r^n - 1}{r - 1}. $$
:::

::: proof
Bước cơ sở. Với $n = 1$, vế trái là 1, và vế phải là $\frac{r - 1}{r - 1} = 1$.

Bước quy nạp. Giả sử công thức đúng với một $n \ge 1$ nào đó. Ta phải chứng minh $1 + r + \dots + r^{n - 1} + r^n = \frac{r^{n + 1} - 1}{r - 1}$. Theo giả thiết quy nạp, vế trái bằng
$$ \frac{r^n - 1}{r - 1} + r^n = \frac{r^n - 1 + r^n(r - 1)}{r - 1} = \frac{r^{n + 1} - 1}{r - 1}. $$
Theo quy nạp, công thức đúng với mọi $n \ge 1$.
:::

Với $r = 2$, công thức cho $1 + 2 + 4 + \dots + 2^{n - 1} = 2^n - 1$, tức là số hạt gạo trên bàn cờ ở S18 (@prop:dbl-sum).

## Các nửa của một dải

Cắt một dải dài 1 làm đôi, rồi cắt phần còn lại làm đôi, và cứ thế. @fig:dmn-halves cho thấy các mảnh $\frac12, \frac14, \frac18, \dots$ đặt cạnh nhau. Các tổng là
$$ \frac12,\quad \frac34,\quad \frac78,\quad \frac{15}{16},\quad \frac{31}{32}. $$
Mỗi lần, phần còn thiếu bằng mảnh cuối cùng. Vậy ta đoán rằng tổng của $n$ mảnh là $1 - \frac{1}{2^n}$.

::: figure fig:dmn-halves {fig=s20-dmn-halves width=1}
Một dải dài 1 được cắt thành các nửa. Các mảnh $\frac12, \frac14, \frac18, \frac1{16}$ lấp đầy cả dải trừ một khoảng trống dài $\frac1{16}$, bằng độ dài của mảnh cuối cùng.
:::

::: proposition prop:dmn-halves (Các nửa)
Với mọi số tự nhiên $n \ge 1$, $\frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n}$.
:::

::: proof
Bước cơ sở. Với $n = 1$, cả hai vế đều bằng $\frac12$.

Bước quy nạp. Giả sử công thức đúng với một $n \ge 1$ nào đó. Ta phải chứng minh $\frac12 + \dots + \frac1{2^n} + \frac1{2^{n + 1}} = 1 - \frac1{2^{n + 1}}$. Theo giả thiết quy nạp, vế trái bằng
$$ 1 - \frac1{2^n} + \frac1{2^{n + 1}} = 1 - \frac2{2^{n + 1}} + \frac1{2^{n + 1}} = 1 - \frac1{2^{n + 1}}. $$
Theo quy nạp, công thức đúng với mọi $n \ge 1$.
:::

## Đoán, rồi chứng minh

Quy nạp chứng minh một công thức. Nó không tìm ra công thức. Kế hoạch thường dùng là tính các giá trị đầu, đoán một công thức, rồi chứng minh phỏng đoán bằng quy nạp.

::: example ex:dmn-guess (Đoán và chứng minh một tổng các phân số)
Tìm một công thức cho $S_n = \frac1{1 \cdot 3} + \frac1{3 \cdot 5} + \frac1{5 \cdot 7} + \dots + \frac1{(2n - 1)(2n + 1)}$.

Các giá trị đầu là $S_1 = \frac13$, $S_2 = \frac13 + \frac1{15} = \frac25$, $S_3 = \frac25 + \frac1{35} = \frac37$ và $S_4 = \frac49$. Tử số là $n$, và mẫu số là số lẻ $2n + 1$. Phỏng đoán: $S_n = \frac{n}{2n + 1}$.

Bước cơ sở. $S_1 = \frac13 = \frac{1}{2 \cdot 1 + 1}$.

Bước quy nạp. Giả sử $S_n = \frac{n}{2n + 1}$ với một $n \ge 1$ nào đó. Ta phải chứng minh $S_{n + 1} = \frac{n + 1}{2n + 3}$. Số hạng cuối của $S_{n + 1}$ là $\frac1{(2n + 1)(2n + 3)}$. Theo giả thiết quy nạp,
$$ S_{n + 1} = \frac{n}{2n + 1} + \frac1{(2n + 1)(2n + 3)} = \frac{n(2n + 3) + 1}{(2n + 1)(2n + 3)} = \frac{2n^2 + 3n + 1}{(2n + 1)(2n + 3)}. $$
Tử số phân tích được thành $(2n + 1)(n + 1)$, nên $S_{n + 1} = \frac{n + 1}{2n + 3}$. Theo quy nạp, $S_n = \frac{n}{2n + 1}$ với mọi $n \ge 1$.
:::

Cùng tổng này cũng thu gọn được, vì mỗi số hạng bằng $\frac12\left(\frac1{2k - 1} - \frac1{2k + 1}\right)$ (@thm:sig-telescope). Phép kiểm tra một công thức đoán trước trong @prop:sig-guess là một phép quy nạp trá hình: nó kiểm tra một giá trị bắt đầu và một bước từ $k - 1$ sang $k$.

## Câu đố tòa tháp

Chương 7 đã tìm ra quy tắc $M_1 = 1$ và $M_{n + 1} = 2M_n + 1$ cho số nước đi ít nhất trong câu đố tòa tháp (@fig:rcs-hanoi). Chương đó đã chứng minh [[explicit-formula]] $M_n = 2^n - 1$ trong @ex:rcs-hanoi-proof. Theo ngôn ngữ của chương này, chứng minh đó là một phép quy nạp.

- Bước cơ sở: $M_1 = 1 = 2^1 - 1$.
- Bước quy nạp: nếu $M_n = 2^n - 1$ thì $M_{n + 1} = 2(2^n - 1) + 1 = 2^{n + 1} - 1$.

Sự kiện đứng sau @prop:rcs-same-start, rằng các số hạng bằng nhau truyền từ mỗi chỉ số sang chỉ số tiếp theo, chính là nguyên lý của @thm:dmn-principle.

Một tòa tháp 20 cái đĩa cần $2^{20} - 1 = 1\,048\,575$ nước đi. Với mỗi giây một nước đi, đó là hơn 12 ngày không nghỉ.

::: pitfall pit:dmn-last-term (Số hạng cuối sai)
Mai chứng minh $1 + 3 + \dots + (2n - 1) = n^2$. Trong bước quy nạp, bạn ấy cộng $2n - 1$ vào tổng đến $n$, và được $n^2 + 2n - 1$, không phải là $(n + 1)^2$. Số hạng mới là công thức của số hạng với $n + 1$ thay cho $n$, nên nó là $2(n + 1) - 1 = 2n + 1$. Hãy viết hai số hạng cuối của tổng đến $n + 1$ trước khi cộng.
:::

::: check chk:dmn-sums
1. Chứng minh bằng quy nạp rằng $2 + 4 + 8 + \dots + 2^n = 2^{n + 1} - 2$ với mọi $n \ge 1$.
2. Số hạng cuối của $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1)$ là gì khi thay $n$ bằng $n + 1$?
3. Tính $\frac1{1 \cdot 2} + \frac1{2 \cdot 3} + \frac1{3 \cdot 4}$ và so sánh với $\frac{n}{n + 1}$ khi $n = 3$.
4. Tính $M_5$ của câu đố tòa tháp theo hai cách: từ quy tắc bước và từ công thức.
:::
