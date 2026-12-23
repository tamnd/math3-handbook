---
title: "Các hệ số ở hai đầu"
source: content/T5-local-fields/03-hensels-lemma/03-lhen-ends.md
source_hash: "d1ef59ed"
translator: agent
reviewed_by: ""
---

Nếu một đa thức trên một trường đầy đủ có hệ số ở giữa lớn hơn các hệ số ở hai đầu thì nó phải phân tích được. Đây là một hệ quả trực tiếp của @thm:lhen-factorization, và Chương 5 dựa vào nó để thác triển các giá trị tuyệt đối.

::: corollary cor:lhen-ends (Hệ số lớn nhất nằm ở một đầu) {lean="none: chứng minh cần bổ đề Hensel cho phân tích nhân tử, mà Mathlib không có"}
Cho $K$ là trường đầy đủ, và cho $f(x) = a_nx^n + \dots + a_1x + a_0 \in K[x]$ là một đa thức bất khả quy bậc $n \geq 1$.

1. $\lVert f \rVert = \max(\lvert a_0 \rvert, \lvert a_n \rvert)$.
2. Nếu $a_n = 1$ và $a_0 \in \mathcal{O}$ thì $f(x) \in \mathcal{O}[x]$.
:::

::: proof
1. Ta chia $f(x)$ cho một hệ số có giá trị tuyệt đối lớn nhất và giả sử $\lVert f \rVert = 1$. Giả sử ngược lại rằng $\lvert a_0 \rvert < 1$ và $\lvert a_n \rvert < 1$. Gọi $r$ là chỉ số nhỏ nhất với $\lvert a_r \rvert = 1$. Khi đó $0 < r < n$, và
$$ \bar f = x^r \cdot (\bar a_nx^{n - r} + \dots + \bar a_{r + 1}x + \bar a_r) , \qquad \bar a_r \neq 0 . $$ {#eq:lhen-ends}
Hai nhân tử này nguyên tố cùng nhau, vì $0$ không phải là nghiệm của nhân tử thứ hai. Theo @thm:lhen-factorization, $f(x)$ có một nhân tử bậc $r$ trong $K[x]$. Điều này mâu thuẫn với tính bất khả quy.
2. Theo phần 1, mọi hệ số đều thỏa mãn $\lvert a_i \rvert \leq \max(\lvert a_0 \rvert, 1) = 1$.
:::

@fig:lhen-ends so sánh độ lớn của các hệ số trong hai trường hợp.

::: figure fig:lhen-ends {fig=t5-lhen-ends width=0.95}
Cấp của các hệ số của hai đa thức trên $\mathbb{Q}_3$, cấp nhỏ được vẽ ở trên cao. Bên trái: $x^4 + 3x^3 + 9x^2 + 3x + 3$ bất khả quy, và không có hệ số nào nằm cao hơn cả hai đầu. Bên phải: $3x^4 + 9x^3 + x^2 + 3x + 9$ cao hơn ở giữa, nên nó phân tích được.
:::

Đa thức bên trái bất khả quy theo lập luận của Eisenstein. Rút gọn của nó là $x^4$. Nếu nó là tích của hai nhân tử có hệ số cao nhất 1 và có bậc nhỏ hơn thì cả hai đều nằm trong $\mathbb{Z}_3[x]$, do chuẩn Gauss có tính nhân. Cả hai rút gọn thành các lũy thừa của $x$, và hạng tử tự do chia hết cho $9$. Nhưng hạng tử tự do là $3$. Mệnh đề đảo của hệ quả không đúng: $x^2 - 1$ có các hệ số lớn nhất ở hai đầu và phân tích được.

::: example ex:lhen-middle (Một đa thức bậc hai có hệ số lớn ở giữa)
Xét $f(x) = 5x^2 + x + 5$. Trên $\mathbb{Q}$, nó bất khả quy, vì biệt thức $-99$ của nó là số âm. Trên $\mathbb{Q}_5$, hệ số ở giữa là lớn nhất, nên $f(x)$ có một nghiệm $\xi \in \mathbb{Q}_5$. Tích của hai nghiệm là $1$ và tổng của chúng là $-\frac15$. Vậy một nghiệm có giá trị tuyệt đối $5$ và nghiệm kia có giá trị tuyệt đối $\frac15$. Quả thật, $-99 \equiv 1 \pmod 5$ là một bình phương trong $\mathbb{Z}_5$. Phần 1 của @cor:lhen-ends không đúng với $\mathbb{Q}$ và giá trị tuyệt đối $5$-adic, nên hệ quả này cần một giả thiết như tính đầy đủ.
:::

Tổng quát, xét $f(x) = ax^2 + bx + c$ với $\lvert b \rvert > \max(\lvert a \rvert, \lvert c \rvert)$ và $ac \neq 0$. Theo hệ quả, $f(x)$ phân tích được trên $K$. Hai nghiệm có các giá trị tuyệt đối $\lvert c/b \rvert$ và $\lvert b/a \rvert$, và hai giá trị này khác nhau. Điều này cũng đúng khi trường thặng dư có đặc số $2$, trường hợp mà căn bậc hai của $b^2 - 4ac$ không phải là một cách tốt để thấy điều đó. Đa giác Newton ở Chương 5 mở rộng quy tắc này cho mọi bậc.

::: pitfall pit:lhen-ends-monic (Hạng tử tự do nguyên chưa đủ để đa thức có hệ số nguyên)
Phần 2 cần một đa thức bất khả quy. Đa thức $(x - \frac15)(x - 5) = x^2 - \frac{26}{5}x + 1$ có hệ số cao nhất 1 và hạng tử tự do $1$, nhưng nó không nằm trong $\mathbb{Z}_5[x]$.
:::

::: check chk:lhen-ends
1. Chứng tỏ rằng $7x^2 + 3x + 14$ có hai nghiệm khác nhau trong $\mathbb{Q}_7$ mà không dùng biệt thức. Giá trị tuyệt đối của chúng bằng bao nhiêu?
2. Cho $f(x)$ là đa thức bất khả quy có hệ số cao nhất 1 trên một trường đầy đủ $K$, và giả sử một hệ số có giá trị tuyệt đối lớn hơn $1$. Bạn biết gì về $f(0)$?
3. $x^3 + \frac13x + 3$ có bất khả quy trên $\mathbb{Q}_3$ hay không?
:::
