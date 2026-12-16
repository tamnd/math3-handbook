---
title: "Một số hạng của một khai triển"
source: content/S21-counting-and-probability/05-binomial-expansion/03-bnt-terms.md
source_hash: "91641513"
translator: agent
reviewed_by: ""
---

Khai triển của $(2x - 3)^8$ có 9 số hạng. Thường ta chỉ cần một trong số đó, chẳng hạn số hạng chứa $x^5$. Ta không phải viết tám số hạng còn lại.

## Số hạng tổng quát

::: definition def:bnt-general (Số hạng tổng quát)
Trong khai triển $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$, số hạng
$$ \binom{n}{k} a^{n-k} b^k, \qquad 0 \le k \le n, $$
là **số hạng tổng quát**. Với $k = 0, 1, 2, \dots, n$, nó cho tất cả các số hạng của khai triển, từ trái sang phải.
:::

Để tìm một số hạng, hãy viết số hạng tổng quát cho nhị thức của câu hỏi, thu gọn các lũy thừa của $x$, và tìm $k$ cho lũy thừa bạn muốn.

::: example ex:bnt-coefficient (Hệ số của $x^5$ trong $(2x - 3)^8$)
Đặt $a = 2x$ và $b = -3$. Số hạng tổng quát là
$$ \binom{8}{k} (2x)^{8-k} (-3)^k = \binom{8}{k} 2^{8-k} (-3)^k x^{8-k}. $$
Lũy thừa của $x$ bằng 5 khi $8 - k = 5$, nên $k = 3$. Số hạng đó là $\binom{8}{3} \cdot 2^5 \cdot (-3)^3 x^5 = 56 \cdot 32 \cdot (-27) x^5 = -48\,384 x^5$. Hệ số là $-48\,384$.
:::

::: example ex:bnt-constant (Số hạng không chứa $x$)
Tìm số hạng của $\left(x^2 - \frac{1}{x}\right)^9$ không chứa $x$. Đặt $a = x^2$ và $b = -\frac{1}{x} = -x^{-1}$. Số hạng tổng quát là
$$ \binom{9}{k} (x^2)^{9-k} (-x^{-1})^k = (-1)^k \binom{9}{k} x^{18 - 2k - k} = (-1)^k \binom{9}{k} x^{18 - 3k}. $$
Không có $x$ khi $18 - 3k = 0$, nên $k = 6$. Số hạng đó là $(-1)^6 \binom{9}{6} = 84$. Cùng phương pháp này cho thấy khai triển không có số hạng chứa $x^1$: phương trình $18 - 3k = 1$ không có nghiệm $k$ là số tự nhiên.
:::

::: pitfall pit:bnt-off-by-one (Số hạng thứ tư có $k = 3$)
Các số hạng bắt đầu với $k = 0$. Vậy số hạng thứ nhất có $k = 0$, và số hạng thứ tư có $k = 3$. Chẳng hạn, số hạng thứ tư của $(x + 2)^7$ là $\binom{7}{3} x^4 \cdot 2^3 = 280x^4$, không phải $\binom{7}{4} x^3 \cdot 2^4 = 560x^3$. Ở đây đáp án thứ hai là số hạng thứ năm.
:::

## Ước lượng bằng các số hạng đầu

Khi $b$ nhỏ, các lũy thừa $b^k$ nhỏ đi rất nhanh, và các số hạng đầu của khai triển cho một ước lượng tốt.

::: example ex:bnt-estimate (Ước lượng $1.02^{10}$)
Viết $1.02 = 1 + 0.02$ và dùng @cor:bnt-special:
$$ 1.02^{10} = 1 + \binom{10}{1} 0.02 + \binom{10}{2} 0.02^2 + \binom{10}{3} 0.02^3 + \dots = 1 + 0.2 + 0.018 + 0.00096 + \dots $$
Bốn số hạng đầu cho $1.21896$. Số hạng tiếp theo là $\binom{10}{4} 0.02^4 = 210 \cdot 0.00000016 \approx 0.00003$, và các số hạng sau nó còn nhỏ hơn nữa. Vậy $1.02^{10} \approx 1.2190$ với bốn chữ số thập phân. Máy tính cho $1.218994\dots$. Đây là sự tăng trưởng của một khoản tiền với lãi suất 2% trong 10 năm, từ S18: nó tăng khoảng 22%, không phải 20%.
:::

## Các hệ số lớn nhất ở đâu

@fig:bnt-row-ten vẽ hàng 10 của tam giác Pascal. Các hệ số tăng đến giữa rồi giảm, như một ảnh đối xứng. Một phép tính ngắn giải thích điều này, và nó cũng cho một cách nhanh để viết một hàng.

::: figure fig:bnt-row-ten {fig=s21-bnt-row-ten width=0.85}
Các hệ số $\binom{10}{k}$ của $(a + b)^{10}$ dưới dạng các cột. Chúng tăng từ 1 đến $\binom{10}{5} = 252$ ở giữa rồi giảm trở lại. Hai nửa là ảnh đối xứng của nhau, vì $\binom{10}{k} = \binom{10}{10 - k}$.
:::

::: proposition prop:bnt-rise (Từ một hệ số đến hệ số tiếp theo)
Với $0 \le k \le n - 1$,
$$ \binom{n}{k+1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}. $$
Vậy các số của hàng $n$ tăng khi $k < \frac{n - 1}{2}$ và giảm sau đó. Nếu $n$ chẵn, số lớn nhất của hàng $n$ là $\binom{n}{n/2}$. Nếu $n$ lẻ, hai số ở giữa $\binom{n}{(n-1)/2}$ và $\binom{n}{(n+1)/2}$ bằng nhau và lớn nhất.
:::

::: proof
Theo công thức của Chương 3,
$$ \binom{n}{k+1} = \frac{n!}{(k + 1)!\,(n - k - 1)!} = \frac{n!}{k!\,(n - k)!} \cdot \frac{n - k}{k + 1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}, $$
vì $(k + 1)! = k! \,(k + 1)$ và $(n - k)! = (n - k - 1)! \,(n - k)$. Thừa số $\frac{n - k}{k + 1}$ lớn hơn 1 khi $n - k > k + 1$, tức là khi $k < \frac{n - 1}{2}$. Nó bằng 1 khi $k = \frac{n - 1}{2}$, điều chỉ xảy ra khi $n$ lẻ, và nó nhỏ hơn 1 khi $k > \frac{n - 1}{2}$.
:::

Với mệnh đề này, ta có thể viết hàng 10 từ trái sang với một phép nhân và một phép chia ở mỗi bước:
$$ 1, \quad 1 \cdot \tfrac{10}{1} = 10, \quad 10 \cdot \tfrac{9}{2} = 45, \quad 45 \cdot \tfrac{8}{3} = 120, \quad 120 \cdot \tfrac{7}{4} = 210, \quad 210 \cdot \tfrac{6}{5} = 252, $$
và phần còn lại theo tính đối xứng.

::: check chk:bnt-terms
1. Tìm hệ số của $x^3$ trong $(x + 3)^6$ và hệ số của $x^2$ trong $(1 - 2x)^7$.
2. Tìm số hạng thứ năm của $(a - b)^9$.
3. Tìm số hạng không chứa $x$ trong $\left(x + \frac{2}{x}\right)^6$.
4. Ước lượng $1.01^{6}$ với bốn chữ số thập phân bằng ba số hạng đầu.
5. Viết hàng 8 của tam giác Pascal bằng @prop:bnt-rise, bắt đầu từ 1.
:::
