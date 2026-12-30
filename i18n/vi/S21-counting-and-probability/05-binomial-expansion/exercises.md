---
title: Bài tập
source: content/S21-counting-and-probability/05-binomial-expansion/exercises.md
source_hash: "4cbfd5f4"
translator: agent
reviewed_by: ""
---

::: exercise exr:bnt-expand {level=1}
Khai triển (a) $(x + 1)^4$, (b) $(x - 2)^4$, (c) $(2 + y)^5$.
:::

::: exercise exr:bnt-six {level=1}
Viết hàng 6 của tam giác Pascal, rồi khai triển $(a + b)^6$ và $(a - b)^6$.
:::

::: exercise exr:bnt-coefficients {level=1}
Tìm (a) hệ số của $x^4$ trong $(x + 3)^7$, (b) hệ số của $x^2$ trong $(1 - 2x)^6$.
:::

::: exercise exr:bnt-third {level=1}
Tìm số hạng thứ ba của $(x - 2)^{10}$.
:::

::: exercise exr:bnt-estimate-two {level=1}
Ước lượng $1.01^8$ và $0.98^5$ với bốn chữ số thập phân bằng các số hạng đầu của một khai triển. Sau đó kiểm tra bằng máy tính.
:::

::: exercise exr:bnt-hundred-one {level=1}
Tính $101^4$ và $1001^3$ bằng định lý nhị thức, không dùng máy tính.
:::

::: exercise exr:bnt-no-x {level=2}
Tìm số hạng không chứa $x$ trong (a) $\left(x + \frac{1}{x}\right)^8$, (b) $\left(2x - \frac{1}{x^2}\right)^6$.
:::

::: exercise exr:bnt-plus-minus {level=2}
Rút gọn $(a + b)^4 + (a - b)^4$. Sau đó tính $\left(\sqrt{2} + 1\right)^4 + \left(\sqrt{2} - 1\right)^4$ mà không dùng máy tính.
:::

::: exercise exr:bnt-find-n {level=2}
(a) Trong $(1 + x)^n$, hệ số của $x^2$ là 45. Tìm $n$. (b) Trong $(1 + 2x)^n$, hệ số của $x$ là 24. Tìm $n$ và hệ số của $x^2$.
:::

::: exercise exr:bnt-middle {level=2}
Tìm số hạng ở giữa của $\left(x - \frac{1}{x}\right)^{10}$.
:::

::: exercise exr:bnt-largest {level=2}
Những hệ số nào của $(1 + x)^{15}$ là lớn nhất? Tìm giá trị của chúng.
:::

::: exercise exr:bnt-three {level=2}
Chứng minh rằng $\sum_{k=0}^{n} \binom{n}{k} 2^k = 3^n$ bằng định lý nhị thức. Sau đó chứng minh điều này bằng cách đếm số cách phát cho mỗi học sinh trong $n$ học sinh một huy hiệu đỏ, trắng hoặc xanh.
:::

::: exercise exr:bnt-odd-committee {level=2}
Một câu lạc bộ có 10 thành viên. Câu lạc bộ có thể lập bao nhiêu ban có số thành viên lẻ?
:::

::: exercise exr:bnt-two-chairs {level=3}
Chứng minh rằng $\sum_{k=2}^{n} k(k - 1) \binom{n}{k} = n(n - 1) 2^{n-2}$ với mọi $n \ge 2$, bằng một phép đếm.
:::

::: exercise exr:bnt-thousand {level=3}
$1.01^{1000}$ có lớn hơn 1000 không? Hãy quyết định mà không dùng máy tính.
:::

::: exercise exr:bnt-divisible {level=3}
Dùng định lý nhị thức để chứng minh rằng $6^n - 1$ chia hết cho 5 và $9^n - 1$ chia hết cho 8, với mọi số tự nhiên $n \ge 1$.
:::

::: exercise exr:bnt-last-digits {level=3}
Tìm hai chữ số cuối của $11^{10}$ và của $9^{10}$ mà không dùng máy tính.
:::

::: exercise exr:bnt-vandermonde {level=4}
Cho $m, n, r$ là các số tự nhiên với $r \le m$ và $r \le n$. So sánh hệ số của $x^r$ ở hai vế của $(1 + x)^m (1 + x)^n = (1 + x)^{m+n}$, và chứng minh rằng
$$ \sum_{k=0}^{r} \binom{m}{k} \binom{n}{r - k} = \binom{m + n}{r}. $$
Đưa ra một chứng minh thứ hai với một ban gồm $r$ người chọn từ $m$ nữ và $n$ nam. Sau đó chứng tỏ rằng $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$.
:::

::: exercise exr:bnt-root-three {level=4}
Chứng minh rằng $\left(2 + \sqrt{3}\right)^n + \left(2 - \sqrt{3}\right)^n$ là một số tự nhiên chẵn với mọi $n \ge 1$. Suy ra rằng $\left(2 + \sqrt{3}\right)^n$ nhỏ hơn một số tự nhiên một chút, và tìm số tự nhiên đó với $n = 5$.
:::

## Cùng trao đổi

1. Các lũy thừa của 11 cho thấy các hàng của tam giác Pascal đến hàng 4. Các lũy thừa của 101 cho thấy chúng dưới dạng các khối hai chữ số, chẳng hạn $101^2 = 10201$. Cách này đúng đến hàng nào? Tại sao?
2. Chương này chứng minh định lý nhị thức hai lần, bằng cách đếm các xâu và bằng quy nạp. Chứng minh nào giúp bạn nhớ công thức tốt hơn? Hãy giải thích chứng minh bằng cách đếm cho một người bạn với các xâu độ dài 3.
3. Một người bạn viết $(a + b)^2 = a^2 + b^2$ “vì số mũ đi vào trong ngoặc”. Bạn sẽ dùng ví dụ bằng số nào, và hình vẽ nào, để thuyết phục người bạn đó?

Dự án: Ước lượng $1.05^n \approx 1 + 0.05n + \frac{n(n - 1)}{2} 0.05^2$ dùng ba số hạng đầu của định lý nhị thức. Hãy lập một bảng với $n = 1, 2, \dots, 20$, ước lượng và giá trị từ máy tính. Từ $n$ nào trở đi thì ước lượng sai lệch nhiều hơn 1%? Giải thích tại sao ước lượng quá nhỏ với mọi $n \ge 3$.
