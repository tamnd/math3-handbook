---
title: Nguyên lý sắp thứ tự tốt
source: content/F1-proofs/07-induction/04-well-ordering.md
source_hash: "e65209e5"
translator: agent
reviewed_by: ""
---

Hãy lấy một tập số tự nhiên bất kỳ có ít nhất một phần tử. Chẳng hạn tập các năm mà bạn đã thấy tuyết, tập các số chẵn lớn hơn 1000, và tập $\{14, 9, 3, 10, 6, 5\}$. Mỗi tập này đều có một phần tử bé nhất. Với tập cuối cùng, đó là 3. Điều này có vẻ hiển nhiên đến mức không cần chứng minh, nhưng nó không đúng với các hệ số khác: các số hữu tỉ dương không có phần tử bé nhất, vì $q / 2$ nhỏ hơn $q$. Mục này chứng minh rằng mỗi tập số tự nhiên khác rỗng đều có một phần tử nhỏ nhất, và cho thấy sự kiện này là quy nạp dưới một dạng khác.

## Phần tử nhỏ nhất

::: definition def:least-element
Cho $S$ là một tập con của $\mathbb{N}$. Một phần tử $m \in S$ là một **phần tử nhỏ nhất** của $S$ nếu $m \leq s$ với mỗi $s \in S$.
:::

Một tập có nhiều nhất một phần tử nhỏ nhất: nếu $m$ và $m'$ đều là phần tử nhỏ nhất thì $m \leq m'$ và $m' \leq m$, nên $m = m'$. Ta viết $\min S$ cho phần tử nhỏ nhất khi nó tồn tại.

::: example ex:ind-least-elements
1. Tập $\{14, 9, 3, 10, 6, 5\}$ có phần tử nhỏ nhất là 3.
2. Tập các số nguyên tố có phần tử nhỏ nhất là 2.
3. Tập $\{n \in \mathbb{N} : n^2 > 50\}$ có phần tử nhỏ nhất là 8, vì $7^2 = 49$ và $8^2 = 64$.
4. Tập rỗng không có phần tử nhỏ nhất, vì nó không có phần tử nào cả.
:::

@fig:least-element cho thấy một tập có phần tử nhỏ nhất, và một tập số hữu tỉ không có phần tử nhỏ nhất.

::: figure fig:least-element {fig=f1-least-element width=1.0}
(a) Một tập số tự nhiên khác rỗng có một phần tử nhỏ nhất. (b) Tập $\{1, \tfrac12, \tfrac13, \dots\}$ gồm các số hữu tỉ không có phần tử nhỏ nhất: các phần tử của nó dồn về phía 0, mà 0 không thuộc tập.
:::

Tập ở @fig:least-element (b) là một ví dụ không có tính chất này. Nó là một tập các số hữu tỉ dương, nó khác rỗng, và với mỗi phần tử $1/n$, phần tử $1/(n + 1)$ nhỏ hơn. Tập các số nguyên $\mathbb{Z}$ cũng không có phần tử nhỏ nhất, vì $z - 1 < z$.

::: theorem thm:well-ordering (Nguyên lý sắp thứ tự tốt)
Mỗi tập con khác rỗng của $\mathbb{N}$ đều có một phần tử nhỏ nhất.
:::

::: proof
Cho $S \subseteq \mathbb{N}$, và giả sử $S$ không có phần tử nhỏ nhất. Ta chứng minh $S$ là tập rỗng. Gọi $P(n)$ là mệnh đề “$n \notin S$”. Ta chứng minh $P(n)$ với mỗi $n$ bằng quy nạp mạnh (@thm:strong-induction).

Bước cơ sở. Nếu $0 \in S$ thì 0 là một phần tử nhỏ nhất của $S$, vì $0 \leq s$ với mỗi $s \in \mathbb{N}$. Vậy $0 \notin S$.

Bước quy nạp. Cho $k \in \mathbb{N}$, và giả sử $0, 1, \dots, k$ không thuộc $S$. Nếu $k + 1 \in S$ thì mỗi phần tử của $S$ đều không nhỏ hơn $k + 1$, nên $k + 1$ là một phần tử nhỏ nhất của $S$. Điều đó không thể xảy ra, nên $k + 1 \notin S$.

Vậy không số tự nhiên nào thuộc $S$, và $S$ là tập rỗng. Đây là mệnh đề phản đảo của định lý.
:::

::: lean thm:well-ordering
:::

Tên của định lý đến từ lý thuyết thứ tự: một thứ tự là một thứ tự tốt khi mỗi tập con khác rỗng đều có một phần tử nhỏ nhất. **Nguyên lý sắp thứ tự tốt** nói rằng thứ tự $\leq$ trên $\mathbb{N}$ là một thứ tự tốt.

## Sắp thứ tự tốt cho ta quy nạp

Ta đã chứng minh nguyên lý sắp thứ tự tốt từ quy nạp. Chứng minh cũng đi được theo chiều ngược lại, nên hai nguyên lý nói cùng một điều về $\mathbb{N}$.

::: proposition prop:well-ordering-gives-induction (Sắp thứ tự tốt cho ta quy nạp)
Giả sử mỗi tập con khác rỗng của $\mathbb{N}$ đều có một phần tử nhỏ nhất. Cho $P(n)$ là một mệnh đề với $P(0)$ đúng, và với $P(k) \Rightarrow P(k + 1)$ với mỗi $k \in \mathbb{N}$. Khi đó $P(n)$ đúng với mỗi $n \in \mathbb{N}$.
:::

::: proof
Đặt $C = \{n \in \mathbb{N} : P(n) \text{ sai}\}$, tập các phản ví dụ. Giả sử $C$ khác rỗng. Khi đó $C$ có một phần tử nhỏ nhất $m$. Vì $P(0)$ đúng nên $m \neq 0$, do đó $m = k + 1$ với một $k \in \mathbb{N}$ nào đó. Vì $k < m$ và $m$ là phản ví dụ nhỏ nhất nên $k \notin C$, do đó $P(k)$ đúng. Khi đó $P(k + 1) = P(m)$ đúng, nên $m \notin C$. Đây là một mâu thuẫn, nên $C$ là tập rỗng.
:::

## Phản ví dụ nhỏ nhất

Chứng minh của @prop:well-ordering-gives-induction cho ta một phương pháp chứng minh. Để chứng minh $P(n)$ đúng với mỗi $n$, hãy giả sử nó sai, lấy $n$ nhỏ nhất mà tại đó nó sai, và tìm một $n$ nhỏ hơn mà tại đó nó cũng sai. Mâu thuẫn này cho thấy không có phản ví dụ nào. Đây là phương pháp phản ví dụ nhỏ nhất. Nó là quy nạp mạnh khoác một chiếc áo khác, và một số chứng minh đọc tự nhiên hơn khi viết theo cách này.

::: example ex:ind-sqrt-two (Căn bậc hai của 2)
Ta chứng minh rằng $\sqrt{2}$ không phải là một số hữu tỉ. Giả sử nó là số hữu tỉ. Khi đó tập
$$ D = \{ b \in \mathbb{N} : b \geq 1 \text{ và } b\sqrt{2} \in \mathbb{N} \} $$
gồm các mẫu số có thể có là khác rỗng. Gọi $b$ là phần tử nhỏ nhất của nó, và đặt $a = b\sqrt{2}$, để $\sqrt{2} = a / b$ với $a \in \mathbb{N}$.

Vì $1 < \sqrt{2} < 2$, ta có $b < a < 2b$. Đặt $b' = a - b$. Khi đó $0 < b' < b$. Ta tính
$$ b' \sqrt{2} = a\sqrt{2} - b\sqrt{2} = \frac{a^2}{b} - a = 2b - a , $$
vì $a^2 = 2b^2$. Số $2b - a$ là một số nguyên dương, vì $a < 2b$. Vậy $b' \in D$ và $b' < b$, điều này mâu thuẫn với việc chọn $b$ là phần tử nhỏ nhất của $D$. Vậy $\sqrt{2}$ không phải là số hữu tỉ.
:::

Chứng minh của @thm:no-rational-square-two ở Chương 3 dùng các số chẵn và số lẻ. Nó cũng viết $\sqrt{2} = p/q$ với $p$ và $q$ không cùng chẵn, bằng cách giản ước 2 cho đến khi không giản ước được nữa; nguyên lý sắp thứ tự tốt là lý do việc giản ước dừng lại. Chứng minh ở đây không hề dùng số chẵn và số lẻ. Nó lấy một phân số bằng $\sqrt{2}$ và tạo ra một phân số có mẫu số nhỏ hơn, và nguyên lý sắp thứ tự tốt ngăn việc này kéo dài mãi mãi. @exr:ind-sqrt-three dùng cùng ý tưởng đó cho $\sqrt{3}$.

::: example ex:ind-prime-divisor (Một ước nguyên tố)
Ta chứng minh rằng mỗi $n \geq 2$ đều có một ước nguyên tố. Giả sử không phải vậy, và gọi $n$ là phản ví dụ nhỏ nhất. Khi đó $n$ không là số nguyên tố, vì một số nguyên tố chia hết chính nó. Vậy $n = ab$ với $2 \leq a < n$. Vì $a < n$, số $a$ không phải là một phản ví dụ, nên $a$ có một ước nguyên tố $p$. Khi đó $p$ chia hết $a$, và $a$ chia hết $n$, nên $p$ chia hết $n$. Điều này mâu thuẫn với việc chọn $n$.
:::

::: pitfall pit:ind-not-well-ordered
Nguyên lý sắp thứ tự tốt là một sự kiện về $\mathbb{N}$, và về các tập số nguyên bị chặn dưới, chẳng hạn $\{n \in \mathbb{Z} : n \geq -5\}$. Nó sai với $\mathbb{Z}$, và với các số hữu tỉ dương hay các số thực dương. Một lập luận phản ví dụ nhỏ nhất trên các tập này không chứng minh được gì, vì phản ví dụ nhỏ nhất có thể không tồn tại. Trước khi viết “gọi $n$ là phản ví dụ nhỏ nhất”, hãy kiểm tra rằng các phản ví dụ tạo thành một tập số tự nhiên khác rỗng, hoặc một tập số nguyên lớn hơn một chặn cố định.
:::

::: check chk:ind-well-ordering
1. Hãy tìm phần tử nhỏ nhất của $\{n \in \mathbb{N} : 2^n > 1000\}$.
2. Tập $\{x \in \mathbb{R} : x > 0\}$ có phần tử nhỏ nhất không? Còn tập $\{x \in \mathbb{R} : x \geq 0\}$ thì sao?
3. Trong @ex:ind-sqrt-two, hãy lấy $\sqrt{2} \approx 1.4 = 7/5$. Khi đó $b'$ và $2b - a$ bằng bao nhiêu, và vì sao chúng không mâu thuẫn với chứng minh?
:::
