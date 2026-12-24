---
title: "Các đồ thị Ramsey viết ra được"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/06-ldim-ramsey.md
source_hash: "af7219ce"
translator: agent
reviewed_by: ""
---

## Bài toán

Số Ramsey $R(t, t)$ là số $N$ nhỏ nhất sao cho mỗi đồ thị có $N$ đỉnh có một [[clique]] hoặc một [[independent-set|tập độc lập]] gồm $t$ đỉnh. Một đồ thị ngẫu nhiên cho thấy $R(t, t) > 2^{t/2}$ với mỗi $t \ge 3$ (@thm:erdos-lower-bound). Chứng minh đó cho thấy các đồ thị như vậy tồn tại, nhưng không cho quy tắc nào về các cạnh. Ta có thể viết ra một đồ thị có nhiều đỉnh mà chỉ có các clique nhỏ và các tập độc lập nhỏ không?

Cách thử đầu tiên là lấy một hợp rời của $t - 1$ clique, mỗi clique có $t - 1$ đỉnh. Đồ thị này có $(t-1)^2$ đỉnh, và không có clique nào cũng như tập độc lập nào gồm $t$ đỉnh. Có được nhiều hơn một lũy thừa của $t$ là việc khó. Định lý Frankl-Wilson làm được điều đó.

::: theorem thm:ldim-ramsey (Một đồ thị Ramsey tường minh)
Cho $p$ là một số nguyên tố. Gọi $G_p$ là đồ thị có các đỉnh là các tập con của $[p^3]$ có $p^2 - 1$ phần tử, trong đó hai tập khác nhau $A$ và $B$ kề nhau đúng khi $\lvert A \cap B \rvert \equiv -1 \pmod p$. Khi đó $G_p$ có $\binom{p^3}{p^2-1}$ đỉnh, và mỗi clique cũng như mỗi tập độc lập của $G_p$ có không quá $\binom{p^3}{p-1}$ đỉnh.
:::

::: proof
Đặt $k = p^2 - 1$. Với hai tập $k$ phần tử khác nhau, kích thước của giao là một trong các số $0, 1, \dots, p^2 - 2$.

*Clique.* Trong một clique, các kích thước xuất hiện đồng dư với $-1$ modulo $p$. Trong khoảng từ 0 đến $p^2 - 2$, đó là các số $p - 1, 2p - 1, \dots, (p-1)p - 1$, nên có $p - 1$ số. Mọi số này đều nhỏ hơn $k$. Theo @thm:ldim-ray-chaudhuri-wilson với $s = p - 1$, một clique có không quá $\binom{p^3}{p-1}$ đỉnh.

*Tập độc lập.* Trong một tập độc lập, các kích thước xuất hiện không đồng dư với $-1$ modulo $p$. Vậy các lớp của chúng thuộc $L = \{0, 1, \dots, p - 2\}$, một tập gồm $p - 1$ lớp. Kích thước $k = p^2 - 1$ đồng dư với $-1$, nên lớp của nó không thuộc $L$. Ngoài ra $p - 1 \le k$. Theo @thm:ldim-frankl-wilson, một tập độc lập có không quá $\binom{p^3}{p-1}$ đỉnh.
:::

Hai nửa của chứng minh dùng hai định lý của mục trước. Trong một clique có ít kích thước, còn trong một tập độc lập có nhiều kích thước nằm trong ít lớp. @fig:ldim-ramsey cho thấy cách chia này với $p = 3$.

::: figure fig:ldim-ramsey {fig=d7-ldim-ramsey width=1}
Trường hợp $p = 3$: các tập 8 phần tử trong $[27]$. Thang số cho thấy các kích thước có thể có của một giao, và 8 là kích thước của các tập. Hai kích thước 2 và 5 cho một cạnh. Chúng $\equiv -1 \pmod 3$, cũng như 8. Sáu kích thước khác không cho cạnh, và chúng nằm trong hai lớp 0 và 1. Vậy mỗi định lý trong hai định lý áp dụng được với $s = 2$, và cả hai cận là $\binom{27}{2} = 351$.
:::

::: example ex:ldim-ramsey-three (Các số với $p = 2$ và $p = 3$)
Với $p = 3$, đồ thị có $\binom{27}{8} = 2\,220\,075$ đỉnh, và không clique nào cũng như không tập độc lập nào có nhiều hơn 351 đỉnh. Hợp các clique với cùng cận này chỉ có $351^2 = 123\,201$ đỉnh.

Với $p = 2$, các đỉnh là 56 bộ ba trong $[8]$, và hai bộ ba kề nhau nếu chúng có đúng một phần tử chung. Cận là 8. Chương trình của @sec:ldim-computing tìm được rằng clique lớn nhất có 7 đỉnh, và tập độc lập lớn nhất có 8 đỉnh. Bảy đường thẳng của một mặt phẳng Fano là một clique như vậy. Bốn bộ ba trong $\{1, 2, 3, 4\}$ và bốn bộ ba trong $\{5, 6, 7, 8\}$ là một tập độc lập như vậy: hai bộ ba có 2 hoặc 0 phần tử chung.
:::

## Số đỉnh tăng nhanh đến đâu?

Đặt $t = \binom{p^3}{p-1}$ và $N = \binom{p^3}{p^2-1}$. Với $1 \le b \le a$, ta có $(a/b)^b \le \binom{a}{b} \le (e a/b)^b$. Vậy khi $p \to \infty$,

$$ \log t = (2 + o(1)) \, p \log p, \qquad \log N = (1 + o(1)) \, p^2 \log p . $$ {#eq:ldim-growth}

Từ công thức thứ nhất, ta có $\log \log t = (1 + o(1)) \log p$, nên $p = (\frac12 + o(1)) \log t / \log \log t$. Thay vào công thức thứ hai:

$$ \log N = \Bigl( \tfrac14 + o(1) \Bigr) \frac{(\log t)^2}{\log \log t} . $$ {#eq:ldim-ramsey-growth}

Vậy $N$ tăng nhanh hơn mỗi lũy thừa cố định của $t$. Điều này bác bỏ phỏng đoán rằng một đồ thị có $t^2$ hoặc $t^3$ đỉnh là tốt nhất mà một quy tắc có thể cho. Nhưng đồ thị ngẫu nhiên vẫn tốt hơn nhiều. Với đồ thị ngẫu nhiên, $\log N$ tăng như một hằng số nhân với $t$, còn ở đây $\log N$ vào khoảng bình phương của $\log t$. Các cách dựng về sau của khoa học máy tính tiến gần đồ thị ngẫu nhiên hơn, và ta không trình bày chúng.

::: pitfall pit:ldim-explicit (Từ tường minh nghĩa là gì)
Định lý này không phải là một cận mới cho $R(t, t)$, vì đồ thị ngẫu nhiên cho một cận lớn hơn. Giá trị của nó nằm ở quy tắc. Khi cho hai tập, ta có thể quyết định trong không quá $p^3$ bước xem chúng có kề nhau hay không, mà không cần bảng của đồ thị. Một danh sách mọi đồ thị trên $N$ đỉnh theo một thứ tự nào đó cũng cho một đồ thị tốt sau một thời gian tìm kiếm dài, nhưng không cho một quy tắc thuộc loại này.
:::

::: check chk:ldim-ramsey
1. Với $p = 5$, những kích thước nào của giao cho một cạnh, và một clique có thể có nhiều nhất bao nhiêu đỉnh theo cận này?
2. Tại sao @thm:ldim-ray-chaudhuri-wilson cho một cận kém đối với các tập độc lập nếu ta dùng nó trực tiếp?
3. Trong $G_2$, bảy đường thẳng của một mặt phẳng Fano trong $[7]$ là một clique. Có thể thêm một bộ ba thứ tám trong $[8]$ không?
:::
