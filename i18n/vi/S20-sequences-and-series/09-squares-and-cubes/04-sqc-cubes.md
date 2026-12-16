---
title: "Tổng các lập phương"
source: content/S20-sequences-and-series/09-squares-and-cubes/04-sqc-cubes.md
source_hash: "9569e909"
translator: agent
reviewed_by: ""
---

Bây giờ ta cộng các lập phương. Viết $C_n = 1^3 + 2^3 + \dots + n^3$ cho tổng của $n$ lập phương đầu tiên. Các tổng đầu tiên là
$$ C_1 = 1, \quad C_2 = 9, \quad C_3 = 36, \quad C_4 = 100, \quad C_5 = 225. $$
Đây là các số chính phương $1^2, 3^2, 6^2, 10^2, 15^2$, và $1, 3, 6, 10, 15$ là các số tam giác. Vì vậy, ta đoán rằng $C_n = T_n^2$. Vì $T_n = 1 + 2 + \dots + n$, dự đoán nói rằng: tổng của $n$ lập phương đầu tiên bằng bình phương của tổng $n$ số tự nhiên đầu tiên. Ta chứng minh nó theo ba cách.

## Các hàng số lẻ

Viết các số lẻ $1, 3, 5, 7, \dots$ thành các hàng gồm 1, 2, 3, 4, ... số, như trong @fig:sqc-nicomachus. Cộng mỗi hàng. Các tổng là các lập phương.

::: figure fig:sqc-nicomachus {fig=s20-sqc-nicomachus width=0.6}
Các số lẻ trong các hàng gồm $1, 2, 3, 4, 5$ số. Tổng của các hàng là $1, 8, 27, 64, 125$, các lập phương của $1$ đến $5$.
:::

::: proposition prop:sqc-odd-rows (Một hàng số lẻ)
Với mọi số tự nhiên $k \ge 1$, $k$ số lẻ từ $k^2 - k + 1$ đến $k^2 + k - 1$ có tổng bằng $k^3$.
:::

::: proof
Các số $k^2 - k + 1, k^2 - k + 3, \dots, k^2 + k - 1$ tạo thành một [[arithmetic-sequence]] với công sai 2. Từ số đầu đến số cuối có $\frac{(k^2 + k - 1) - (k^2 - k + 1)}{2} + 1 = k$ số hạng. Theo @thm:gau-sum, tổng của chúng bằng số các số hạng nhân với trung bình của số hạng đầu và số hạng cuối: $k \cdot \frac{2k^2}{2} = k^3$.
:::

Các hàng nối tiếp nhau mà không có khoảng trống. Số cuối cùng của hàng $k$ là $k^2 + k - 1$, và số đầu tiên của hàng $k + 1$ là $(k + 1)^2 - (k + 1) + 1 = k^2 + k + 1$, số lẻ tiếp theo. Hàng 1 bắt đầu từ 1.

::: theorem thm:sqc-cubes (Tổng của n lập phương đầu tiên)
Với mọi số tự nhiên $n \ge 1$,
$$ 1^3 + 2^3 + \dots + n^3 = \left(\frac{n(n + 1)}{2}\right)^2 = T_n^2. $$
:::

::: proof
Theo @prop:sqc-odd-rows, $1^3 + 2^3 + \dots + n^3$ là tổng của $n$ hàng số lẻ đầu tiên. Các hàng này chứa $1 + 2 + \dots + n = T_n$ số, và chúng là $T_n$ số lẻ đầu tiên, vì các hàng nối tiếp nhau mà không có khoảng trống. Theo @prop:gau-odd, tổng của $m$ số lẻ đầu tiên là $m^2$. Với $m = T_n$, tổng là $T_n^2$.
:::

::: example ex:sqc-cubes-ten (Mười lập phương)
$1^3 + 2^3 + \dots + 10^3 = T_{10}^2 = 55^2 = 3025$. Các lập phương từ 11 đến 20 có tổng bằng $T_{20}^2 - T_{10}^2 = 210^2 - 55^2 = 44\,100 - 3025 = 41\,075$.
:::

## Một chứng minh bằng quy nạp

Bước quy nạp cho các lập phương ngắn, vì hai số tam giác liền nhau có tổng là một số chính phương.

::: proof
Đây là một chứng minh thứ hai của @thm:sqc-cubes. [[induction-base|Bước cơ sở]]: $1^3 = 1 = T_1^2$. [[induction-step|Bước quy nạp]]: giả sử $C_n = T_n^2$ với một $n \ge 1$ nào đó. Khi đó $C_{n+1} = T_n^2 + (n + 1)^3$, và ta phải chứng minh rằng số này bằng $T_{n+1}^2$. Theo hiệu hai bình phương,
$$ T_{n+1}^2 - T_n^2 = \left(T_{n+1} - T_n\right)\left(T_{n+1} + T_n\right) = (n + 1) \cdot (n + 1)^2 = (n + 1)^3. $$
Ở đây, $T_{n+1} - T_n = n + 1$ là hàng mới của bậc thang, và $T_n + T_{n+1} = (n + 1)^2$ theo @prop:gau-neighbours. Vậy $C_{n+1} = T_{n+1}^2$, và theo nguyên lý quy nạp, định lý đúng với mọi $n \ge 1$.
:::

## Một bình phương của các tích

Chứng minh thứ ba dùng bảng nhân. Nhân $T_n$ với chính nó và khai triển các dấu ngoặc:
$$ T_n^2 = (1 + 2 + \dots + n)(1 + 2 + \dots + n) = \sum_{i=1}^{n} \sum_{j=1}^{n} i\,j. $$
Vậy $T_n^2$ là tổng của tất cả các số trong bảng các tích $i \cdot j$ với $i, j$ từ 1 đến $n$. Cắt bảng thành các hình chữ L, như trong @fig:sqc-times-table. Hình chữ L thứ $k$ chứa hàng $k$ đến cột $k$, và cột $k$ ở phía trên hàng $k$.

::: figure fig:sqc-times-table {fig=s20-sqc-times-table width=0.42}
Bảng các tích của 1 đến 5, được cắt thành năm hình chữ L. Hình chữ L của 3 chứa $3, 6, 9$ và $6, 3$, với tổng bằng 27.
:::

Hình chữ L thứ $k$ chứa phần hàng $k \cdot 1 + k \cdot 2 + \dots + k \cdot k = k\,T_k$ và phần cột $1 \cdot k + 2 \cdot k + \dots + (k - 1) \cdot k = k\,T_{k-1}$. Theo @prop:gau-neighbours, tổng của nó là $k\left(T_k + T_{k-1}\right) = k \cdot k^2 = k^3$. Cả bảng là tổng của $n$ hình chữ L, nên $T_n^2 = 1^3 + 2^3 + \dots + n^3$.

Cách cắt này cũng dùng được với diện tích. Trong @fig:sqc-gnomon-square, một hình vuông cạnh $T_4 = 10$ được cắt thành bốn hình chữ L, hình chữ L thứ $k$ có bề rộng $k$. Hình chữ L thứ $k$ gồm $k$ hình vuông cạnh $k$, nên diện tích của nó là $k \cdot k^2 = k^3$. Với $k$ chẵn, một trong $k$ hình vuông bị cắt thành hai nửa, hai nửa này gặp nhau ở chỗ gấp khúc của chữ L.

::: figure fig:sqc-gnomon-square {fig=s20-sqc-gnomon-square width=0.42}
Một hình vuông cạnh $1 + 2 + 3 + 4 = 10$ được cắt thành các hình chữ L có bề rộng 1, 2, 3, 4. Hình chữ L có bề rộng $k$ chứa $k$ hình vuông cạnh $k$. Vậy $10^2 = 1^3 + 2^3 + 3^3 + 4^3$.
:::

## Các lập phương và bình phương của các tổng

Định lý nói rằng tổng các lập phương của $1, 2, \dots, n$ bằng bình phương của tổng của chúng. Đây là một sự kiện về các số $1, 2, \dots, n$. Nó không phải là một quy tắc cho các tổng.

::: pitfall pit:sqc-cube-rule (Quy tắc của các lập phương không phải là một quy tắc tính tổng)
Tom tính $2^3 + 3^3 + 4^3$ thành $(2 + 3 + 4)^2 = 81$. Nhưng $8 + 27 + 64 = 99$. Quy tắc $\sum k^3 = \left(\sum k\right)^2$ đúng khi tổng bắt đầu từ 1 và lấy mọi số tự nhiên đến $n$. Với những số khác, nó sai, cũng như tổng các tích trong @pit:sig-product sai. Tom có thể viết tổng này thành $C_4 - C_1 = 100 - 1 = 99$.
:::

::: check chk:sqc-cubes
1. Tính $1^3 + 2^3 + \dots + 20^3$.
2. Những số lẻ nào tạo thành hàng 7 của @fig:sqc-nicomachus? Kiểm tra rằng tổng của chúng là $7^3$.
3. Tính $\sum_{k=6}^{10} k^3$.
4. $C_n$ có phải là một số chính phương với mọi $n$ không? Còn $P_n$ thì sao?
:::
