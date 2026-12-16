---
title: "Ánh xạ không phải một đối một"
source: content/D11-olympiad-combinatorics/07-bijections/05-bij-many-to-one.md
source_hash: "5cae2827"
translator: agent
reviewed_by: ""
---

Một ánh xạ $f \colon A \to B$ là một đối một, tức là một đơn ánh, chứng minh $\lvert A \rvert \le \lvert B \rvert$. Nếu có phần tử nào của $B$ không phải là giá trị của $f$, thì $\lvert A \rvert < \lvert B \rvert$. Một ánh xạ $k$ đối 1 chứng minh $\lvert A \rvert = k \lvert B \rvert$, như trong Mục 1. Nhiều bài toán Olympic yêu cầu so sánh hai số đếm, hoặc đếm một tập là một phần cố định của một tập lớn hơn, và hai loại ánh xạ này rất hợp với chúng. Ánh xạ hiếm khi phải là một song ánh. Nó chỉ cần làm mất thông tin theo một cách mà ta kiểm soát được.

## Một đơn ánh

Bài toán của IMO 1989 so sánh hai tập hoán vị. Gọi hai số của $\{1, 2, \dots, 2n\}$ là bạn của nhau khi chúng hơn kém nhau $n$. Mỗi số có đúng một bạn: $i$ và $i + n$ là bạn của nhau với $i = 1, \dots, n$. Một hoán vị $(x_1, \dots, x_{2n})$ có tính chất P khi có hai số kề nhau $x_i$, $x_{i+1}$ là bạn của nhau.

::: proposition prop:bij-imo1989 (IMO 1989, Bài 6)
Với mỗi $n \ge 1$, số hoán vị của $\{1, 2, \dots, 2n\}$ có tính chất P nhiều hơn số hoán vị không có tính chất đó [@imo1989].
:::

::: proof
Cho $A$ là tập các hoán vị không có P, và cho $B$ là tập các hoán vị trong đó có đúng một cặp số kề nhau là bạn của nhau. Khi đó $B$ là một phần của tập các hoán vị có P. Vậy chỉ cần chứng minh $\lvert A \rvert \le \lvert B \rvert$, và tìm một hoán vị có P không nằm trong $B$.

Cho $x = (x_1, \dots, x_{2n})$ thuộc $A$, và cho $x_j$ là bạn của $x_1$. Khi đó $j \ge 3$, vì $x_2$ không phải là bạn của $x_1$. Cho $f(x)$ là hoán vị nhận được khi ta lấy $x_1$ ra khỏi vị trí đầu và đặt nó ngay trước $x_j$:
$$ f(x) = (x_2, \dots, x_{j-1}, x_1, x_j, \dots, x_{2n}) . $$
Các cặp kề nhau mới trong $f(x)$ là $x_{j-1}, x_1$ và $x_1, x_j$, và cặp $x_1, x_2$ không còn nữa. Bạn duy nhất của $x_1$ là $x_j$, nên $x_{j-1}$ và $x_1$ không phải là bạn của nhau. Mọi cặp kề nhau khác đều đã kề nhau trong $x$, và chúng không phải là bạn của nhau. Vậy $f(x)$ có đúng một cặp bạn đứng cạnh nhau, tại các vị trí $j - 2$ và $j - 1$. Tức là $f(x) \in B$.

Ánh xạ $f$ là một đối một, vì ta có thể hoàn tác nó. Trong $f(x)$, tìm cặp kề nhau duy nhất là bạn của nhau, lấy số bên trái của cặp, và chuyển nó lên đầu. Điều này cho lại $x$.

Vậy $\lvert A \rvert \le \lvert B \rvert$. Với $n = 1$, tập $A$ rỗng, và cả hai hoán vị của $\{1, 2\}$ đều có P. Với $n \ge 2$, hoán vị $(1, n + 1, 2, n + 2, \dots, n, 2n)$ có $n \ge 2$ cặp bạn đứng cạnh nhau, nên nó có P nhưng không nằm trong $B$. Trong cả hai trường hợp, số hoán vị thiếu P ít hơn số hoán vị có P.
:::

Với $n = 2$ có $24$ hoán vị của $\{1, 2, 3, 4\}$, với các cặp bạn $1, 3$ và $2, 4$. Đúng 8 hoán vị trong số đó không có cặp bạn nào đứng cạnh nhau, chẳng hạn $(1, 2, 3, 4)$, và 16 hoán vị có tính chất P. Trong 16 hoán vị này, đúng 8 hoán vị có cả hai cặp bạn đứng cạnh nhau, nên $B$ có 8 phần tử và $f$ là một song ánh từ $A$ lên $B$ trong trường hợp này. Các hoán vị có hai cặp tạo nên sự chênh lệch. @exr:bij-imo1989-bonferroni đưa ra một chứng minh thứ hai, bằng hai số hạng đầu tiên của bao hàm và loại trừ.

## Quỹ đạo của một phép dịch

Một ánh xạ từ một tập vào chính nó có thể chia tập đó thành các lớp. Cho $g$ là một song ánh từ một tập hữu hạn $X$ lên chính nó. Quỹ đạo của $x$ là tập $\{x, g(x), g(g(x)), \dots\}$. Hai quỹ đạo hoặc bằng nhau hoặc rời nhau, nên các quỹ đạo chia $X$ thành các phần, và ánh xạ $g$ di chuyển mỗi quỹ đạo theo một vòng. Khi các quỹ đạo có kích thước đã biết và mỗi quỹ đạo chứa một số đã biết các đối tượng ta cần, phép đếm là một phép chia.

Bài toán của IMO 1995 yêu cầu đếm các tập con với một điều kiện về tổng của chúng. Một phép dịch một phần của mỗi tập làm được việc này.

::: proposition prop:bij-imo1995 (IMO 1995, Bài 6)
Cho $p$ là một số nguyên tố lẻ. Số tập con $p$ phần tử của $\{1, 2, \dots, 2p\}$ có tổng chia hết cho $p$ là
$$ \frac{1}{p} \left( \binom{2p}{p} - 2 \right) + 2 $$
[@imo1995].
:::

::: proof
Chia $\{1, \dots, 2p\}$ thành $L = \{1, \dots, p\}$ và $R = \{p + 1, \dots, 2p\}$. Với một tập $p$ phần tử $A$, cho $g(A)$ là tập nhận được khi ta cộng 1 vào mỗi phần tử của $A \cap L$, với $p + 1$ được đọc là 1, và giữ nguyên $A \cap R$. Khi đó $g$ là một song ánh của các tập $p$ phần tử, và áp dụng nó $p$ lần cho lại mỗi tập.

Các tập $A = L$ và $A = R$ được giữ cố định bởi $g$. Tổng của chúng là $1 + \dots + p = p(p + 1)/2$ và $p^2 + p(p + 1)/2$. Cả hai đều chia hết cho $p$, vì $p + 1$ chẵn.

Bây giờ cho $A$ là một tập $p$ phần tử bất kỳ khác, để $B = A \cap L$ có $t$ phần tử với $0 < t < p$. Mỗi lần áp dụng $g$ thay đổi tổng của $A$ đi $t$ theo môđun $p$: mỗi phần tử trong $t$ phần tử của $B$ tăng thêm 1, trừ việc $p$ trở thành 1, là một thay đổi $1 - p \equiv 1$. Vậy các tổng của $A, g(A), \dots, g^{p-1}(A)$ là $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$ theo môđun $p$, trong đó $\sigma$ là tổng của $A$. Vì $p$ là số nguyên tố và $0 < t < p$, $p$ số này có các số dư khác nhau theo môđun $p$. Vậy $p$ tập đều khác nhau, quỹ đạo của $A$ có đúng $p$ phần tử, và đúng một trong số đó có tổng chia hết cho $p$.

Vậy $\binom{2p}{p} - 2$ tập khác $L$ và $R$ chia thành các quỹ đạo gồm $p$ tập, với một tập tốt trong mỗi quỹ đạo, và hai tập cố định đều tốt. Điều này cho công thức.
:::

@fig:bij-rotation cho thấy trường hợp $p = 3$. $\binom{6}{3} = 20$ tập tạo thành 6 quỹ đạo gồm 3 tập và hai tập cố định, và $8$ tập có tổng chia hết cho 3.

::: figure fig:bij-rotation {fig=d11-bij-rotation}
Các tập con 3 phần tử của $\{1, \dots, 6\}$ dưới phép dịch $g$ cộng 1 vào các phần tử trong $\{1, 2, 3\}$, với 4 được đọc là 1. Mỗi hàng trong sáu hàng đầu là một quỹ đạo, $A$, $g(A)$, $g(g(A))$, với tổng của mỗi tập theo môđun 3. Mỗi quỹ đạo có đúng một tập tô bóng, có tổng chia hết cho 3. Hàng cuối chứa hai tập cố định, cả hai đều được tô bóng.
:::

Chứng minh chỉ cần $p$ là số nguyên tố một lần: để làm cho $\sigma, \sigma + t, \dots, \sigma + (p - 1) t$ khác nhau theo môđun $p$. Với $p = 4$ và một tập có $t = 2$, phép dịch thay đổi tổng đi 2, và các tổng chỉ chạy qua hai số dư. @exr:bij-subset-sums-p và @exr:bij-k-subsets-shift dùng cùng phép dịch này trong các bối cảnh khác.

::: check chk:bij-many-to-one
1. Với $n = 2$, tìm $f(x)$ với $x = (1, 2, 3, 4)$ trong chứng minh của @prop:bij-imo1989, và kiểm tra rằng nó có đúng một cặp bạn đứng cạnh nhau.
2. Trong chứng minh của @prop:bij-imo1995 với $p = 5$, tìm quỹ đạo của $A = \{1, 2, 6, 7, 8\}$ và các tổng của nó theo môđun 5.
3. Tính đáp số của IMO 1995 với $p = 5$.
:::
