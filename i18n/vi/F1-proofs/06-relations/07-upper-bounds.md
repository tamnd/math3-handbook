---
title: Cận trên và cận trên nhỏ nhất
source: content/F1-proofs/06-relations/07-upper-bounds.md
source_hash: "31c7bf7a"
translator: agent
reviewed_by: ""
---

Số nào là phần tử lớn nhất của khoảng $[0, 1)$? Không có số nào: với mỗi $x < 1$, số $\frac{x + 1}{2}$ lớn hơn số đó mà vẫn nhỏ hơn 1. Nhưng số 1 là cận tốt nhất từ phía trên, dù nó không nằm trong tập. Mục này đặt tên cho những ý tưởng ấy trong một thứ tự bộ phận bất kỳ. Tập sách về giải tích bắt đầu từ chúng: nó mô tả các số thực bằng tính chất mọi tập khác rỗng bị chặn trên đều có cận trên nhỏ nhất. Trong mục này, $(A, \preceq)$ là một tập sắp thứ tự bộ phận.

## Phần tử lớn nhất và phần tử tối đại

::: definition def:maximal-element (Phần tử lớn nhất và phần tử tối đại)
Cho $S \subseteq A$.

1. Một phần tử $g \in S$ là **phần tử lớn nhất** của $S$ nếu $x \preceq g$ với mọi $x \in S$.
2. Một phần tử $m \in S$ là một **phần tử tối đại** của $S$ nếu không có $x \in S$ nào thỏa mãn $m \prec x$.

Phần tử nhỏ nhất và các phần tử tối tiểu được định nghĩa theo cùng cách, với thứ tự đảo ngược lại.
:::

::: lean def:maximal-element
:::

Hai ý tưởng nghe giống nhau, nhưng chúng khác nhau. Một phần tử lớn nhất nằm trên mọi phần tử của $S$. Một phần tử tối đại không có gì nằm trên nó, nhưng có thể có những phần tử không so sánh được với nó.

::: example ex:rel-maximal-not-greatest (Tối đại nhưng không lớn nhất)
Cho $S = \{2, 3, 4, 6\}$, sắp thứ tự theo quan hệ chia hết. Không có phần tử nào của $S$ là bội của 4 hay của 6, ngoài chính 4 và 6, nên 4 và 6 là các phần tử tối đại. Không số nào trong hai số đó là phần tử lớn nhất, vì 4 không chia hết 6 và 6 không chia hết 4. Vậy $S$ có hai phần tử tối đại và không có phần tử lớn nhất. Các phần tử tối tiểu của nó là 2 và 3. Thêm 12 vào: trong $\{2, 3, 4, 6, 12\}$, số 12 là phần tử lớn nhất và là phần tử tối đại duy nhất.
:::

::: proposition prop:rel-greatest-unique (Các tính chất của phần tử lớn nhất)
Cho $S \subseteq A$.

1. $S$ có nhiều nhất một phần tử lớn nhất.
2. Phần tử lớn nhất của $S$ là một phần tử tối đại của $S$, và nó là phần tử tối đại duy nhất.
3. Nếu $\preceq$ là một thứ tự toàn phần, thì một phần tử tối đại của $S$ là phần tử lớn nhất của $S$.
:::

::: proof
1. Giả sử $g$ và $g'$ là các phần tử lớn nhất. Khi đó $g \preceq g'$, vì $g'$ lớn nhất, và $g' \preceq g$, vì $g$ lớn nhất. Theo tính phản đối xứng, $g = g'$.

2. Gọi $g$ là phần tử lớn nhất và $m$ là một phần tử tối đại của $S$. Khi đó $m \preceq g$. Vì $m$ tối đại, không thể có $m \prec g$, nên $m = g$. Và bản thân $g$ là tối đại: nếu $g \prec x$ với $x \in S$, thì cũng có $x \preceq g$, nên $x = g$ theo tính phản đối xứng, mâu thuẫn với $g \neq x$.

3. Giả sử $m$ tối đại và $x \in S$. Thứ tự là toàn phần, nên $x \preceq m$ hoặc $m \preceq x$. Trong trường hợp thứ hai, $m = x$, vì không thể có $m \prec x$. Trong cả hai trường hợp, $x \preceq m$.
:::

::: lean prop:rel-greatest-unique
:::

## Cận trên

::: definition def:upper-bound (Cận trên và cận dưới)
Cho $S \subseteq A$. Một phần tử $u \in A$ là một **cận trên** của $S$ nếu $s \preceq u$ với mọi $s \in S$. Một phần tử $\ell \in A$ là một **cận dưới** của $S$ nếu $\ell \preceq s$ với mọi $s \in S$. Tập $S$ bị chặn trên nếu nó có một cận trên, và bị chặn dưới nếu nó có một cận dưới.
:::

::: lean def:upper-bound
:::

Một cận trên không nhất thiết nằm trong $S$. Phần tử lớn nhất của $S$, khi nó tồn tại, là một cận trên nằm trong $S$.

::: example ex:rel-upper-bounds-reals (Cận trên trong tập số thực)
Trong $(\mathbb{R}, \leq)$:

1. Các cận trên của $S = [0, 1)$ là các số $u \geq 1$. Mỗi $u \geq 1$ là một cận trên, vì $s < 1 \leq u$ với $s \in S$. Một số $u < 1$ thì không phải: nếu $u < 0$ thì $0 \in S$ lớn hơn nó, và nếu $0 \leq u < 1$ thì $\frac{u + 1}{2} \in S$ lớn hơn $u$.
2. Tập $\mathbb{N}$ không có cận trên trong $\mathbb{R}$. Các cận dưới của nó là các số $\ell \leq 0$.
3. Mọi số thực đều là một cận trên của tập rỗng, vì không có $s \in \varnothing$ nào cần kiểm tra.
:::

## Cận trên nhỏ nhất

Tập $[0, 1)$ có nhiều cận trên, và trong số đó có một cận trên nhỏ nhất, là số 1. @fig:upper-bounds vẽ hình ảnh này.

::: figure fig:upper-bounds {fig=f1-upper-bounds width=0.55}
Tập $S = [0, 1)$ trên trục số thực. Các cận trên của nó tạo thành tia được tô màu đi từ 1 sang phải. Cận trên nhỏ nhất trong số đó là 1, và 1 không nằm trong $S$.
:::

::: definition def:least-upper-bound (Cận trên nhỏ nhất)
Cho $S \subseteq A$. Một phần tử $b \in A$ là một **cận trên nhỏ nhất** của $S$ nếu

1. $b$ là một cận trên của $S$, và
2. $b \preceq u$ với mọi cận trên $u$ của $S$.

Nói cách khác, $b$ là phần tử nhỏ nhất của tập các cận trên của $S$. Một **cận dưới lớn nhất** được định nghĩa theo cùng cách: đó là một cận dưới nằm trên mọi cận dưới.
:::

::: lean def:least-upper-bound
:::

Cận trên nhỏ nhất còn được gọi là cận trên đúng (supremum), và được viết là $\sup S$. Cận dưới lớn nhất được gọi là cận dưới đúng (infimum), viết là $\inf S$. Mệnh đề sau cho phép ta nói “cận trên nhỏ nhất” như một đối tượng xác định và dùng một ký hiệu cho nó.

::: proposition prop:lub-unique (Cận trên nhỏ nhất là duy nhất)
Một tập $S \subseteq A$ có nhiều nhất một cận trên nhỏ nhất.
:::

::: proof
Giả sử $b$ và $b'$ là các cận trên nhỏ nhất của $S$. Khi đó $b'$ là một cận trên và $b$ là nhỏ nhất, nên $b \preceq b'$. Tương tự, $b' \preceq b$. Theo tính phản đối xứng, $b = b'$.
:::

::: lean prop:lub-unique
:::

Chứng minh này chính là chứng minh phần 1 của @prop:rel-greatest-unique, áp dụng cho tập các cận trên. Nếu $S$ có một phần tử lớn nhất $g$, thì $g$ là cận trên nhỏ nhất của $S$: nó là một cận trên, và mọi cận trên $u$ đều thỏa mãn $g \preceq u$, vì $g \in S$.

::: example ex:rel-lub-examples (Cận trên nhỏ nhất trong ba thứ tự)
1. Trong $(\mathbb{R}, \leq)$, $\sup [0, 1) = 1$, theo @ex:rel-upper-bounds-reals. Tập $\mathbb{N}$ không có cận trên nhỏ nhất, vì nó không có cận trên nào cả.
2. Trong $(\mathcal{P}(X), \subseteq)$, cận trên nhỏ nhất của hai tập $S$ và $T$ là $S \cup T$. Nó chứa cả hai tập, và mọi tập chứa $S$ và $T$ đều chứa $S \cup T$. Cận dưới lớn nhất là $S \cap T$.
3. Sắp thứ tự các số nguyên dương theo quan hệ chia hết. Các cận trên của $\{4, 6\}$ là các bội chung của 4 và 6, chẳng hạn 12, 24 và 36. Cận trên nhỏ nhất là 12, bội chung nhỏ nhất. Cận dưới lớn nhất là 2, ước chung lớn nhất. Trong biểu đồ Hasse ở @fig:hasse-divisors-12, bạn thấy 12 là phần tử thấp nhất nằm trên cả 4 và 6.
:::

## Một lỗ hổng trong tập số hữu tỉ

Trong $(\mathbb{Q}, \leq)$, một tập có thể bị chặn trên mà vẫn không có cận trên nhỏ nhất. Đặt
$$ S = \{x \in \mathbb{Q} : x \leq 0 \text{ hoặc } x^2 < 2\} . $$
Số hữu tỉ 2 là một cận trên của $S$, số $1.5$ cũng vậy, và số $1.42$ cũng vậy. Nhưng không có cận trên hữu tỉ nhỏ nhất. Một cận trên nhỏ nhất $b$ sẽ thỏa mãn $b^2 = 2$, và Chương 3 chứng minh rằng không có số hữu tỉ nào có tính chất này. Tập sách về giải tích chứng minh các chi tiết. Nó bắt đầu từ lỗ hổng này, và mô tả các số thực như một trường sắp thứ tự trong đó mọi tập khác rỗng bị chặn trên đều có cận trên nhỏ nhất.

::: check chk:rel-bounds
1. Trong $(\mathbb{R}, \leq)$, hãy tìm các cận trên và cận trên nhỏ nhất của $\{1 - \frac{1}{n} : n = 1, 2, 3, \dots\}$. Tập này có phần tử lớn nhất không?
2. Trong tập các ước của 12 sắp thứ tự theo quan hệ chia hết, hãy tìm cận trên nhỏ nhất và cận dưới lớn nhất của $\{2, 3\}$.
3. Hãy tìm một tập số thực có cận trên nhỏ nhất nằm trong tập, và một tập số thực có cận trên nhỏ nhất không nằm trong tập.
:::
