---
title: Giao điểm của hai đường thẳng
source: content/S23-vectors-and-complex-numbers/04-lines/03-intersections.md
source_hash: "d1dc8c81"
translator: agent
reviewed_by: ""
---

Hai con đường cắt nhau tại một ngã tư, và người vẽ bản đồ cần biết vị trí của ngã tư đó. Hai đường ray chạy song song bên nhau và không bao giờ cắt nhau. Một con đường và một lối đi bộ có thể cùng chạy trên một dải đất trong một đoạn. Trong mặt phẳng, hai đường thẳng chỉ có ba trường hợp này: có một điểm chung, không có điểm chung nào, hoặc mọi điểm đều chung. Trong mục này, ta chứng minh điều đó bằng vectơ, và tìm điểm chung.

## Ba trường hợp

Một điểm nằm trên cả hai đường thẳng $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ và $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ khi vectơ vị trí của nó bằng $\mathbf{a} + t\mathbf{d}$ với một số $t$ nào đó, đồng thời bằng $\mathbf{b} + s\mathbf{e}$ với một số $s$ nào đó. Vậy ta phải giải
$$ \mathbf{a} + t\mathbf{d} = \mathbf{b} + s\mathbf{e} $$ {#eq:lines-meet}
để tìm hai số $t$ và $s$. Mỗi nghiệm cho một điểm chung.

::: theorem thm:lines-meet-plane (Hai đường thẳng trong mặt phẳng)
Cho $\ell$ là đường thẳng $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ và $m$ là đường thẳng $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ trong mặt phẳng.

(a) Nếu $\mathbf{d}$ và $\mathbf{e}$ không cùng phương thì hai đường thẳng cắt nhau tại đúng một điểm.

(b) Nếu $\mathbf{d}$ và $\mathbf{e}$ cùng phương thì hai đường thẳng trùng nhau hoặc không có điểm chung nào.
:::

::: proof
(a) Viết @eq:lines-meet dưới dạng $t\mathbf{d} + (-s)\mathbf{e} = \mathbf{b} - \mathbf{a}$. Theo @thm:two-directions, có duy nhất hai số $t$ và $-s$ thỏa mãn đẳng thức này, vì $\mathbf{d}$ và $\mathbf{e}$ không cùng phương. Vậy có đúng một nghiệm $(t, s)$, và hai đường thẳng có đúng một điểm chung.

(b) Nếu $B$ nằm trên $\ell$ thì hai đường thẳng trùng nhau theo @prop:line-same-line. Giả sử $B$ không nằm trên $\ell$, và $\mathbf{e} = k\mathbf{d}$. Nếu @eq:lines-meet có một nghiệm $(t, s)$ thì $\mathbf{b} = \mathbf{a} + t\mathbf{d} - sk\mathbf{d} = \mathbf{a} + (t - sk)\mathbf{d}$, và $B$ sẽ nằm trên $\ell$. Vậy phương trình không có nghiệm, và hai đường thẳng không có điểm chung nào.
:::

::: lean thm:lines-meet-plane
:::

Khung ở trên trình bày định lý theo cách trợ lý chứng minh Lean phát biểu nó, trong thư viện Lean của cuốn sách đã được máy tính kiểm tra. Bạn không cần đến nó để đọc tiếp.

@fig:line-three-cases cho thấy ba trường hợp. Trong trường hợp (b), ta gọi hai đường thẳng là song song, dù chúng trùng nhau hay không.

::: figure fig:line-three-cases {fig=s23-line-three-cases width=0.95}
Hai đường thẳng trong mặt phẳng. (a) Hai hướng không cùng phương, và hai đường thẳng cắt nhau tại một điểm. (b) Hai hướng cùng phương, và hai đường thẳng không có điểm chung nào. (c) Hai hướng cùng phương, và hai phương trình cho cùng một đường thẳng.
:::

## Tìm giao điểm

Theo thành phần, @eq:lines-meet gồm hai phương trình, một cho $x$ và một cho $y$, với hai ẩn $t$ và $s$. Hãy giải chúng như trong các tập đại số. Sau đó thay $t$ vào đường thẳng thứ nhất, và kiểm tra lại bằng $s$ ở đường thẳng thứ hai.

::: example ex:line-meet
Tìm giao điểm của hai đường thẳng $\ell_1$: $\mathbf{r} = (1, 1) + t(2, 1)$ và $\ell_2$: $\mathbf{r} = (7, 1) + s(-1, 1)$.

Hai hướng $(2, 1)$ và $(-1, 1)$ không cùng phương, nên hai đường thẳng cắt nhau tại một điểm. Theo thành phần, phương trình @eq:lines-meet là
$$ 1 + 2t = 7 - s, \qquad 1 + t = 1 + s. $$
Phương trình thứ hai cho $s = t$. Khi đó phương trình thứ nhất cho $1 + 2t = 7 - t$, nên $t = 2$ và $s = 2$. Giao điểm là $(1, 1) + 2(2, 1) = (5, 3)$. Kiểm tra: $(7, 1) + 2(-1, 1) = (5, 3)$. @fig:line-meet vẽ hai đường thẳng; cả hai đều đến giao điểm với giá trị tham số bằng 2.
:::

::: figure fig:line-meet {fig=s23-line-meet width=0.55}
Hai đường thẳng $\ell_1$ và $\ell_2$ cắt nhau tại $(5, 3)$. Mỗi đường thẳng đến điểm này với giá trị tham số $t = s = 2$.
:::

Khi một đường thẳng có phương trình vectơ còn đường thẳng kia có phương trình $n_1 x + n_2 y = c$, việc tính toán ngắn hơn. Thay các phương trình tham số của đường thẳng thứ nhất vào phương trình của đường thẳng thứ hai. Bạn được một phương trình một ẩn.

::: example ex:line-meet-normal
Đường đi của con tàu, $\mathbf{r} = (1, 1) + t(2, 1)$, cắt đường thẳng $3x + 4y = 12$ ở đâu? Thay $x = 1 + 2t$ và $y = 1 + t$ vào phương trình:
$$ 3(1 + 2t) + 4(1 + t) = 12, \qquad 7 + 10t = 12, \qquad t = \tfrac{1}{2}. $$
Giao điểm là $(1, 1) + \tfrac{1}{2}(2, 1) = (2, 1.5)$, chính là điểm trong @fig:line-normal-equation. Nếu tàu xuất phát lúc 12:00, nó cắt đường thẳng này lúc 12:05.

Nếu phương trình ẩn $t$ vô nghiệm thì hai đường thẳng không cắt nhau. Chẳng hạn, cùng đường đi đó và đường thẳng $x - 2y = 3$ cho $(1 + 2t) - 2(1 + t) = 3$, tức là $-1 = 3$. Không có giá trị nào của $t$ thỏa mãn, nên hai đường thẳng song song và phân biệt. Nếu phương trình đúng với mọi $t$ thì đường đi nằm trên đường thẳng.
:::

::: pitfall pit:line-same-parameter (Hai đường thẳng, hai chữ cái)
Hai đường thẳng cần hai tham số có tên khác nhau. Với hai đường thẳng của @ex:line-meet, nếu bạn viết cả hai với $t$, bạn phải giải $1 + 2t = 7 - t$ và $1 + t = 1 + t$. Phương trình thứ nhất cho $t = 2$, và ở đây bạn gặp may. Nếu thay bằng đường thẳng $\mathbf{r} = (7, 1) + t(-1, 2)$, cùng lỗi đó cho $1 + 2t = 7 - t$ và $1 + t = 1 + 2t$, nên $t = 2$ và $t = 0$, và bạn sẽ kết luận sai rằng hai đường thẳng không cắt nhau. Hai tham số thuộc về hai đường thẳng khác nhau và có thể có giá trị khác nhau tại điểm chung.
:::

Với hai con tàu, dùng cùng một chữ lại có nghĩa: khi đó $t$ là thời gian chung của cả hai tàu. Hai đường đi có thể cắt nhau mà hai tàu không bao giờ gặp nhau, vì chúng đi qua chỗ giao nhau vào những thời điểm khác nhau. @exr:line-two-ships yêu cầu tìm một trường hợp như vậy.

::: check chk:intersections
1. Tìm giao điểm của $\mathbf{r} = (0, 0) + t(1, 1)$ và $\mathbf{r} = (4, 0) + s(-1, 1)$.
2. Các đường thẳng $\mathbf{r} = (1, 0) + t(2, -1)$ và $\mathbf{r} = (0, 3) + s(-4, 2)$ có cắt nhau không?
3. Đường thẳng $\mathbf{r} = (0, 2) + t(1, 1)$ cắt đường thẳng $x + 3y = 10$ ở đâu?
:::
