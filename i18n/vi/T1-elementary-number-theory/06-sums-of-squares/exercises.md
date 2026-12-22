---
title: Bài tập
source: content/T1-elementary-number-theory/06-sums-of-squares/exercises.md
source_hash: "3a6b12b6"
translator: agent
reviewed_by: ""
---

::: exercise exr:sqs-write {level=1}
Viết 97, 221 và 1000 thành tổng hai bình phương, theo mọi cách với $x \geq y \geq 0$. Sau đó viết 31 và 60 thành tổng của bốn bình phương.
:::

::: exercise exr:sqs-criterion {level=1}
Dùng @thm:sqs-two-squares để xác định số nào trong các số 98, 99, 125, 147 và 1001 là tổng hai bình phương. Với mỗi số như vậy, hãy tìm một biểu diễn.
:::

::: exercise exr:sqs-factor {level=1}
Phân tích 2, 5, 13 và 65 thành tích các số nguyên tố Gauss. Dùng phân tích của 65 để tìm mọi biểu diễn của nó dưới dạng $x^2 + y^2$ với $x \geq y \geq 0$.
:::

::: exercise exr:sqs-r2-325 {level=2}
Tính $r_2(325)$ bằng @prop:sqs-r2. Sau đó liệt kê các biểu diễn $325 = x^2 + y^2$ với $x \geq y \geq 0$, và kiểm tra số lượng.
:::

::: exercise exr:sqs-gcd {level=2}
Tính một ước chung lớn nhất của $5 + 12i$ và $3 + 4i$ bằng @alg:sqs-gaussian-gcd. Giải thích kết quả bằng các phân tích $5 + 12i = (3 + 2i)^2$ và $3 + 4i = (2 + i)^2$.
:::

::: exercise exr:sqs-rational {level=2}
Cho $n$ là một số nguyên dương bằng tổng bình phương của hai số hữu tỉ. Chứng minh rằng $n$ là tổng bình phương của hai số nguyên.
:::

::: exercise exr:sqs-hypotenuse {level=2}
Cho $p \equiv 1 \pmod 4$ là số nguyên tố. Chứng minh rằng $p$ là cạnh huyền của một tam giác vuông có các cạnh là số nguyên. Tìm tam giác đó với $p = 13$ và $p = 29$. Số 7 có phải là cạnh huyền của một tam giác như vậy không?
:::

::: exercise exr:sqs-uniqueness {level=3}
Cho $p$ là số nguyên tố với $p = a^2 + b^2 = c^2 + d^2$. Chứng minh rằng $\{a^2, b^2\} = \{c^2, d^2\}$, do đó $r_2(p) = 8$ với $p \equiv 1 \pmod 4$. Hãy đưa ra hai chứng minh: một chứng minh dùng @thm:sqs-gaussian-primes, và một chứng minh bằng cách tính $(ac + bd)(ac - bd)$ theo modulo $p$.
:::

::: exercise exr:sqs-x2-2y2 {level=3}
Chứng minh rằng số nguyên tố lẻ $p$ có dạng $x^2 + 2y^2$ khi và chỉ khi $p \equiv 1$ hoặc $3 \pmod 8$. Dùng @thm:qres-supplements cho $\left(\frac{-2}{p}\right)$ và làm theo chứng minh của @thm:sqs-two-squares-prime với bổ đề Thue.
:::

::: exercise exr:sqs-sqrt-minus-5 {level=3}
Cho $\mathbb{Z}[\sqrt{-5}]$ là tập các số $a + b\sqrt{-5}$ với $a, b \in \mathbb{Z}$, với chuẩn $N(a + b\sqrt{-5}) = a^2 + 5b^2$. Chứng tỏ rằng $2$, $3$, $1 + \sqrt{-5}$ và $1 - \sqrt{-5}$ không có ước nào khác ngoài $\pm 1$ và $\pm$ chính chúng. Suy ra $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ là hai phân tích khác nhau, nên tính phân tích duy nhất không còn đúng. Bước nào của @prop:sqs-gaussian-division không thực hiện được ở đây?
:::

::: exercise exr:sqs-descent {level=3}
Chứng minh rằng $x^2 + y^2 + z^2 = 2xyz$ không có nghiệm nguyên nào khác ngoài $x = y = z = 0$. Hãy xét phương trình theo modulo 4, và dùng phương pháp xuống thang như trong chứng minh của @thm:sqs-four-squares.
:::

::: exercise exr:sqs-zagier {level=4 source=zagier1990}
Chứng minh rằng ánh xạ $\iota$ của Zagier trong @prop:sqs-zagier-involution biến trường hợp thứ nhất vào trường hợp thứ ba, trường hợp thứ ba vào trường hợp thứ nhất và trường hợp thứ hai vào chính nó, và $\iota(\iota(s)) = s$ với mọi $s \in S$. Sau đó vẽ các cối xay gió của $S$ với $p = 29$ và tìm điểm bất động của phép đổi chỗ.
:::

::: exercise exr:sqs-liouville {level=4 source=hardy2008}
Kiểm tra đẳng thức Liouville
$$
6 (a_1^2 + a_2^2 + a_3^2 + a_4^2)^2 = \sum_{1 \leq i < j \leq 4} \bigl( (a_i + a_j)^4 + (a_i - a_j)^4 \bigr) .
$$
Từ đẳng thức này và @thm:sqs-four-squares, suy ra mọi số nguyên dương là tổng của nhiều nhất 53 lũy thừa bậc bốn, do đó $g(4) \leq 53$. Viết $n = 6N + r$ với $0 \leq r \leq 5$.
:::

::: exercise exr:sqs-count {level=2 compute=true}
Đếm các $n \leq 10^6$ là tổng hai bình phương, theo hai cách: bằng cách đánh dấu mọi $x^2 + y^2 \leq 10^6$, và bằng tiêu chuẩn của @thm:sqs-two-squares cùng một cái sàng tìm ước nguyên tố nhỏ nhất. So sánh số đếm được với $x / \sqrt{\log x}$ tại $x = 10^6$.
:::
