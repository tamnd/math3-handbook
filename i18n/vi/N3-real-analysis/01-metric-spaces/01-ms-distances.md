---
title: Khoảng cách trên đường thẳng và trong mặt phẳng
source: content/N3-real-analysis/01-metric-spaces/01-ms-distances.md
source_hash: "bcdf82c0"
translator: agent
reviewed_by: ""
---

Trên đường thẳng thực, khoảng cách giữa hai số $x$ và $y$ là $|x - y|$, độ dài của khoảng nằm giữa chúng. N1 đã dùng khoảng cách này trong mỗi định nghĩa về giới hạn: $a_n \to L$ có nghĩa là $|a_n - L|$ trở nên nhỏ và giữ nguyên nhỏ (@def:sequence-limit). Ba sự kiện về nó đã làm phần lớn công việc. Với mọi số thực $x$, $y$ và $z$:

1. $|x - y| \ge 0$, và $|x - y| = 0$ chỉ khi $x = y$;
2. $|x - y| = |y - x|$;
3. $|x - z| \le |x - y| + |y - z|$.

Hai sự kiện đầu suy ra từ các quy tắc của giá trị tuyệt đối (@prop:reals-abs-rules). Sự kiện thứ ba là bất đẳng thức tam giác của N1 (@thm:reals-triangle) áp dụng cho hai số $x - y$ và $y - z$, có tổng bằng $x - z$. Nói bằng lời, quy tắc thứ ba nói rằng một đường vòng qua một điểm thứ ba $y$ không bao giờ ngắn hơn đường đi thẳng từ $x$ tới $z$ (@fig:ms-triangle).

::: figure fig:ms-triangle {fig=n3-ms-triangle width=0.9}
Bất đẳng thức tam giác $d(x, z) \le d(x, y) + d(y, z)$ như một đường vòng. (a) Đường đi từ $x$ tới $z$ qua $y$ dài hơn đường đi thẳng. (b) Khi $y$ nằm trên đoạn thẳng từ $x$ tới $z$, đường vòng không tốn thêm gì và hai vế bằng nhau.
:::

## Ba khoảng cách trong mặt phẳng

Một điểm của mặt phẳng là một cặp $x = (x_1, x_2)$ các số thực. Có nhiều cách tự nhiên để đo khoảng cách giữa hai điểm $x$ và $y$ của mặt phẳng. Mỗi cách kết hợp hai hiệu $|x_1 - y_1|$ và $|x_2 - y_2|$ của các tọa độ.

[Khoảng cách Euclid]{.idx} là độ dài của đoạn thẳng từ $x$ tới $y$, theo định lý Pythagore:
$$ d_2(x, y) = \sqrt{(x_1 - y_1)^2 + (x_2 - y_2)^2} . $$
[Khoảng cách taxi]{.idx} là độ dài của một đường đi ngắn nhất từ $x$ tới $y$ chỉ di chuyển song song với các trục, như một chiếc xe trong một thành phố có các khối nhà vuông:
$$ d_1(x, y) = |x_1 - y_1| + |x_2 - y_2| . $$
[Khoảng cách cực đại]{.idx} là số lớn hơn trong hai hiệu:
$$ d_\infty(x, y) = \max \big( |x_1 - y_1|, |x_2 - y_2| \big) . $$
Một quân vua trên bàn cờ cần $d_\infty(x, y)$ nước đi để đi từ ô $x$ tới ô $y$, vì một nước đi thay đổi mỗi tọa độ nhiều nhất là 1.

::: example ex:ms-three-distances (Ba khoảng cách giữa hai điểm)
Cho $x = (1, 2)$ và $y = (4, 6)$. Các hiệu của các tọa độ là $3$ và $4$. Vậy $d_2(x, y) = \sqrt{9 + 16} = 5$, $d_1(x, y) = 3 + 4 = 7$ và $d_\infty(x, y) = \max(3, 4) = 4$.
:::

Trong ví dụ này $d_\infty \le d_2 \le d_1$, và điều này đúng với mọi cặp điểm. Đặt $a = |x_1 - y_1|$ và $b = |x_2 - y_2|$. Khi đó $\max(a, b)^2 \le a^2 + b^2 \le (a + b)^2$, và phép lấy căn bậc hai giữ nguyên thứ tự của các số không âm. Ngoài ra $a + b \le 2 \max(a, b)$. Vậy
$$ d_\infty(x, y) \le d_2(x, y) \le d_1(x, y) \le 2\, d_\infty(x, y) . $$ {#eq:ms-plane-comparison}
Các bất đẳng thức này giải thích @fig:ms-opening. Tập các điểm có $d_1$-khoảng cách tới gốc tọa độ không quá 1 nằm trong hình tròn, và hình tròn nằm trong hình vuông gồm các điểm có $d_\infty$-khoảng cách không quá 1.

Khoảng cách taxi có nhiều đường đi ngắn nhất giữa hai điểm, như @fig:ms-taxicab-paths cho thấy, còn khoảng cách Euclid chỉ có một, là đoạn thẳng.

::: figure fig:ms-taxicab-paths {fig=n3-ms-taxicab-paths width=0.6}
Bốn trong số các đường đi ngắn nhất dọc theo các con phố từ $p = (0, 0)$ tới $q = (4, 3)$. Mỗi đường đi 4 khối nhà sang phải và 3 khối nhà lên trên, theo một thứ tự nào đó, nên có độ dài $7 = d_1(p, q)$. Có $\binom{7}{3} = 35$ đường đi như vậy. Đoạn thẳng nét đứt có độ dài $5 = d_2(p, q)$, nhưng nó cắt ngang các khối nhà.
:::

## Bất đẳng thức tam giác trong mặt phẳng

Mỗi khoảng cách trong ba khoảng cách trên thỏa mãn ba quy tắc của khoảng cách trên đường thẳng. Hai quy tắc đầu thấy rõ từ công thức của cả ba. Với bất đẳng thức tam giác, trường hợp $d_1$ và $d_\infty$ suy ra từ đường thẳng. Lấy ba điểm $x$, $y$ và $z$ của mặt phẳng, và áp dụng bất đẳng thức tam giác của đường thẳng cho mỗi tọa độ:
$$ |x_i - z_i| \le |x_i - y_i| + |y_i - z_i| \qquad (i = 1, 2) . $$
Cộng hai bất đẳng thức lại ta được $d_1(x, z) \le d_1(x, y) + d_1(y, z)$. Với $d_\infty$, mỗi vế phải không quá $d_\infty(x, y) + d_\infty(y, z)$, nên vế trái lớn hơn trong hai vế trái cũng không quá tổng này.

Với $d_2$, các tọa độ trộn lẫn dưới dấu căn, và ta cần thêm một bất đẳng thức. Ta phát biểu nó cho các danh sách có độ dài $n$ bất kỳ, vì @sec:ms-function-spaces cần nó ở dạng đó.

::: lemma lem:ms-cauchy-schwarz-sums (Bất đẳng thức Cauchy-Schwarz cho tổng)
Với các số thực $a_1, \dots, a_n$ và $b_1, \dots, b_n$,
$$ \Big| \sum_{k=1}^n a_k b_k \Big| \le \Big( \sum_{k=1}^n a_k^2 \Big)^{1/2} \Big( \sum_{k=1}^n b_k^2 \Big)^{1/2} . $$
:::

::: proof
Đặt $A = \sum a_k^2$, $B = \sum b_k^2$ và $C = \sum a_k b_k$. Nếu $A = 0$ thì mỗi $a_k$ bằng 0 và cả hai vế bằng 0. Cho $A > 0$. Với mỗi số thực $t$, tổng các bình phương
$$ q(t) = \sum_{k=1}^n (t a_k + b_k)^2 = A t^2 + 2 C t + B $$
không nhỏ hơn 0. Lấy $t = -C/A$, nơi tam thức bậc hai $q$ đạt giá trị nhỏ nhất. Khi đó $q(-C/A) = B - C^2/A \ge 0$, nên $C^2 \le AB$. Lấy căn bậc hai ta được $|C| \le \sqrt{A}\sqrt{B}$.
:::

::: lean lem:ms-cauchy-schwarz-sums
:::

::: proposition prop:ms-euclidean-triangle (Bất đẳng thức tam giác cho khoảng cách Euclid)
Với mọi điểm $x$, $y$ và $z$ của $\mathbb{R}^n$, với $d_2(x, y) = \big( \sum_{k=1}^n (x_k - y_k)^2 \big)^{1/2}$,
$$ d_2(x, z) \le d_2(x, y) + d_2(y, z) . $$
:::

::: proof
Đặt $a_k = x_k - y_k$ và $b_k = y_k - z_k$, sao cho $a_k + b_k = x_k - z_k$. Theo @lem:ms-cauchy-schwarz-sums,
$$ \sum (a_k + b_k)^2 = \sum a_k^2 + 2 \sum a_k b_k + \sum b_k^2 \le \sum a_k^2 + 2 \Big(\sum a_k^2\Big)^{1/2} \Big(\sum b_k^2\Big)^{1/2} + \sum b_k^2 . $$
Vế phải là bình phương của $(\sum a_k^2)^{1/2} + (\sum b_k^2)^{1/2}$. Vậy $d_2(x, z)^2 \le \big(d_2(x, y) + d_2(y, z)\big)^2$, và lấy căn bậc hai hai vế ta được khẳng định.
:::

::: lean prop:ms-euclidean-triangle
:::

Các công thức đó định nghĩa $d_1$, $d_2$ và $d_\infty$ trên $\mathbb{R}^n$ với mỗi $n$, với tổng và giá trị lớn nhất lấy trên $n$ tọa độ. Các chứng minh ở trên vẫn đúng với mỗi $n$ mà không cần thay đổi. Thay cho @eq:ms-plane-comparison ta có $d_\infty \le d_2 \le d_1 \le n\, d_\infty$, vì một tổng của $n$ số hạng không quá $n$ lần số hạng lớn nhất.

## Ba quy tắc

Mọi khoảng cách cho tới giờ đều tuân theo cùng ba quy tắc. Ngoài ba quy tắc đó, không có gì khác về đường thẳng hay mặt phẳng tham gia vào các chứng minh trong N1 rằng giới hạn là duy nhất hay rằng một dãy hội tụ thì bị chặn. Vì vậy mục tiếp theo lấy ba quy tắc làm định nghĩa của một khoảng cách trên một tập bất kỳ, rồi tìm các ví dụ ở xa mặt phẳng.

::: check chk:ms-distances
1. Tính $d_1$, $d_2$ và $d_\infty$ cho các điểm $(-1, 3)$ và $(2, -1)$ của mặt phẳng.
2. Tìm mọi điểm $x$ của mặt phẳng với $d_1(x, 0) = d_\infty(x, 0)$.
3. Kiểm tra @eq:ms-plane-comparison cho các điểm $(0, 0)$ và $(1, 1)$, và tìm khi nào $d_1(x, y) = 2\, d_\infty(x, y)$.
:::

## Chuẩn trên R^n {#sec:ms-norms-link link=N2}

N2 gặp ba khoảng cách này dưới dạng các chuẩn. [[norm|Chuẩn]] của một vectơ đo độ dài của nó, và khoảng cách giữa hai điểm là chuẩn của hiệu của chúng. [[euclidean-norm|Chuẩn Euclid]] cho $d_2$, [[one-norm]] cho $d_1$, và [[max-norm]] cho $d_\infty$. Trong N2, các chuẩn này là [[equivalent-norms]]: mỗi chuẩn không quá một hằng số nhân với mỗi chuẩn khác, như trong @eq:ms-plane-comparison. Chương 7 nghiên cứu các chuẩn trên các không gian có số chiều bất kỳ, và chỉ ra rằng trên các không gian hàm, hai chuẩn không nhất thiết tương đương.
