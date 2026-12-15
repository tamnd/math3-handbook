---
title: "Đa thức"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/02-poly-polynomials.md
source_hash: "f6105e73"
translator: agent
reviewed_by: ""
---

Ta hãy quay lại chiếc hộp ở đầu chương. Thể tích của nó là $V = x(30 - 2x)(20 - 2x)$ cm³, và trong Mục 4 ta chứng minh rằng tích này bằng $4x^3 - 100x^2 + 600x$. Dạng thứ hai là một tổng của ba [[monomial|đơn thức]]. Với mỗi vết cắt $x$, ta có thể tính thể tích từ dạng nào cũng được. Bảng sau cho các thể tích với các số tự nhiên $x$ từ 0 đến 10.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $V$ | 0 | 504 | 832 | 1008 | 1056 | 1000 | 864 | 672 | 448 | 216 | 0 |

Thể tích tăng từ 0, đạt đỉnh gần $x = 4$, và giảm trở lại về 0 tại $x = 10$. @fig:poly-volume cho thấy các điểm của bảng và đường cong đi qua chúng. Vết cắt tốt nhất nhỏ hơn 4 cm một chút: với $x = 3.9$, thể tích khoảng $1056.3$ cm³, lớn hơn $1056$ một chút. Để tìm chính xác vết cắt tốt nhất ta cần đến giải tích, sẽ có ở một cuốn sau. Với các đa thức bậc 2, Chương 10 tìm giá trị lớn nhất chỉ bằng đại số.

::: figure fig:poly-volume {fig=s15-poly-volume width=0.85}
Thể tích $V = 4x^3 - 100x^2 + 600x$ của chiếc hộp với $0 \le x \le 10$. Các chấm là các giá trị của bảng. Chấm cao nhất ở $x = 4$, và đường cong đạt đỉnh hơi lệch về bên trái của nó, gần $x = 3.9$.
:::

## Đa thức

::: definition def:poly-polynomial (Đa thức)
Một **đa thức** theo chữ $x$ là một tổng của các đơn thức theo $x$. Các đơn thức là các *hạng tử* của đa thức. Một đơn thức riêng lẻ là một đa thức có một hạng tử.
:::

Vậy $4x^3 - 100x^2 + 600x$, $x^2 + 1$, $\frac{1}{2}x - 3$, $5x^4$ và số 7 là các đa thức. Một hiệu như $x^2 - 3x$ cũng là một tổng: $x^2 - 3x = x^2 + (-3x)$. Vậy dấu đứng trước một hạng tử thuộc về hạng tử đó. Các hạng tử của $x^2 - 3x + 2$ là $x^2$, $-3x$ và $2$.

::: example ex:poly-not-polynomial
Các biểu thức sau không phải là đa thức.

(a) $x^2 + \dfrac{1}{x}$. Hạng tử $\frac{1}{x} = x^{-1}$ không phải là một đơn thức.

(b) $\sqrt{x} + 1$. Hạng tử $\sqrt{x}$ không phải là một đơn thức (@ex:poly-not-monomial).

Nhưng $\frac{x^2 + 2x}{3} = \frac{1}{3}x^2 + \frac{2}{3}x$ là một đa thức. Chia cho một số là nhân với một số. Chỉ có chữ ở mẫu số là không được phép.
:::

@fig:poly-tiles biểu diễn một đa thức bằng các tấm ghép. Một hình vuông lớn có cạnh $x$ có diện tích $x^2$, một tấm dài $x$ nhân 1 có diện tích $x$, và một hình vuông nhỏ có diện tích 1. Hai hình vuông lớn, ba tấm dài và một hình vuông nhỏ biểu diễn $2x^2 + 3x + 1$.

::: figure fig:poly-tiles {fig=s15-poly-tiles width=0.8}
Các tấm ghép cho đa thức $2x^2 + 3x + 1$: hai hình vuông $x$ nhân $x$, ba tấm $x$ nhân 1 và một hình vuông 1 nhân 1. Các tấm cùng loại biểu thị các hạng tử đồng dạng.
:::

## Dạng chuẩn, bậc và hệ số cao nhất

Một đa thức có thể có nhiều dạng. Các dạng $3x + x^2 - x + 4$ và $x^2 + 2x + 4$ bằng nhau với mọi $x$, nhưng dạng thứ hai ngắn hơn và dễ đọc hơn. Ta thống nhất chọn một dạng.

::: definition def:poly-standard-form (Dạng chuẩn)
Một đa thức theo $x$ ở **dạng chuẩn** khi nó có nhiều nhất một hạng tử cho mỗi lũy thừa của $x$ và không có hạng tử nào có hệ số 0. Ngoài ra, các hạng tử của nó được xếp theo thứ tự lũy thừa của $x$ giảm dần. Vậy một đa thức ở dạng chuẩn có dạng
$$ a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0, $$
với $a_n \ne 0$, trong đó một số hệ số khác $a_{n-1}, \ldots, a_0$ có thể bằng 0 và khi đó được bỏ đi.
:::

Để đưa một đa thức về dạng chuẩn, hãy thu gọn các hạng tử đồng dạng, bỏ đi các hạng tử có hệ số 0, và sắp xếp các hạng tử theo thứ tự. Các số nhỏ trong $a_n, \ldots, a_0$ là các nhãn: $a_k$ là hệ số của $x^k$.

::: example ex:poly-standard-form
(a) $3x + x^2 - x + 4 = x^2 + (3 - 1)x + 4 = x^2 + 2x + 4$.

(b) $5 - 2x^3 + 7x - x^2 + 2x^3 = -x^2 + 7x + 5$. Các hạng tử $-2x^3$ và $2x^3$ có tổng bằng 0, nên dạng chuẩn không có $x^3$.

(c) $x^4 - 1$ ở dạng chuẩn. Các hệ số của $x^3$, $x^2$ và $x$ của nó bằng 0, nên ta không viết các hạng tử này.

(d) $2x - x^2$ không ở dạng chuẩn, vì các lũy thừa không giảm dần. Dạng chuẩn của nó là $-x^2 + 2x$.
:::

::: definition def:poly-degree (Bậc của đa thức)
Cho $p$ là một đa thức khác 0. Viết $p$ ở dạng chuẩn $a_nx^n + \cdots + a_1x + a_0$ với $a_n \ne 0$. **Bậc của đa thức** $p$ là $n$, số mũ lớn nhất của các hạng tử của nó. Hạng tử $a_nx^n$ là *hạng tử cao nhất*, số $a_n$ là **hệ số cao nhất**, và $a_0$ là *hạng tử tự do*. Đa thức 0 không có bậc.
:::

Với $V = 4x^3 - 100x^2 + 600x$, bậc là 3, hạng tử cao nhất là $4x^3$, hệ số cao nhất là 4, và hạng tử tự do là 0. Với $-x^2 + 7x + 5$, bậc là 2 và hệ số cao nhất là $-1$.

::: pitfall pit:poly-degree-first
Chỉ tìm bậc sau khi bạn đã viết đa thức ở dạng chuẩn. Đa thức $x^3 + 2x - x^3$ có vẻ có bậc 3, nhưng dạng chuẩn của nó là $2x$, nên bậc của nó là 1. Đa thức $(x + 1) - (x - 1)$ là số 2, nên bậc của nó là 0.
:::

Các đa thức bậc nhỏ có tên gọi. Một đa thức bậc 0 là một số khác 0, một *hằng số*. Một đa thức bậc 1, $ax + b$ với $a \ne 0$, là đa thức *bậc nhất*. Một đa thức bậc 3 là đa thức *bậc ba*. Bậc 2 là bậc chính của cuốn sách này.

::: definition def:poly-quadratic (Đa thức bậc hai)
Một **đa thức bậc hai** theo $x$ là một đa thức bậc 2. Ở dạng chuẩn nó có dạng
$$ ax^2 + bx + c, \qquad a \ne 0. $$
:::

Vậy $x^2$, $2x^2 - 3x + 1$, $-x^2 + 4$ và $\frac{1}{2}x^2 + x$ là các đa thức bậc hai. Đa thức $0x^2 + 3x + 1 = 3x + 1$ không phải là đa thức bậc hai: nó là đa thức bậc nhất. Đây là lí do điều kiện $a \ne 0$ có trong định nghĩa. Từ tiếng Anh “quadratic” bắt nguồn từ từ Latin quadratus, nghĩa là “hình vuông”, vì $x^2$ là diện tích của một hình vuông cạnh $x$.

::: example ex:poly-names
| Đa thức | Dạng chuẩn | Bậc | Hệ số cao nhất | Hạng tử tự do | Tên gọi |
| --- | --- | --- | --- | --- | --- |
| $5 - 2x$ | $-2x + 5$ | 1 | $-2$ | 5 | bậc nhất |
| $x(x + 3)$ | $x^2 + 3x$ | 2 | 1 | 0 | bậc hai |
| $3 - x^2 + x^3$ | $x^3 - x^2 + 3$ | 3 | 1 | 3 | bậc ba |
| $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | $\frac{1}{2}$ | $\frac{1}{2}$ | hằng số |

Với $x(x + 3)$ ta đã dùng tính chất phân phối để có dạng chuẩn. Mục 4 cho thấy cách nhân hai đa thức bất kì.
:::

## Giá trị của một đa thức

Ta thường đặt tên cho một đa thức, như $p$, và viết $p(x)$ để chỉ chữ của nó. Với một số $r$, số $p(r)$ là *giá trị* của $p$ tại $r$: hãy đặt $r$ vào chỗ của mỗi $x$ và tính. Với $p(x) = x^2 - 3x + 2$,
$$ p(0) = 2, \quad p(1) = 1 - 3 + 2 = 0, \quad p(-2) = 4 + 6 + 2 = 12, \quad p\!\left(\tfrac{1}{2}\right) = \tfrac{1}{4} - \tfrac{3}{2} + 2 = \tfrac{3}{4}. $$
Hạng tử tự do luôn là giá trị tại 0: $p(0) = a_0$, vì mọi hạng tử khác đều có một thừa số $x$.

Với một đa thức dài, có một cách nhanh để tính giá trị. Hãy đưa $x$ ra khỏi các hạng tử hết lần này đến lần khác:
$$ 4x^3 - 100x^2 + 600x = \left((4x - 100)x + 600\right)x. $$
Để tìm $V(3)$, hãy bắt đầu với 4, nhân với 3 và cộng $-100$, nhân với 3 và cộng 600, rồi nhân với 3:
$$ 4 \cdot 3 - 100 = -88, \quad -88 \cdot 3 + 600 = 336, \quad 336 \cdot 3 = 1008. $$
Cách này chỉ cần ba phép nhân. Nó được gọi là sơ đồ Horner, và máy tính dùng nó cho các đa thức bậc cao.

::: example ex:poly-value
Cho $p(x) = 2x^3 - 5x^2 + x - 4$. Để tìm $p(3)$ với dạng lồng nhau $\left((2x - 5)x + 1\right)x - 4$:
$$ 2 \cdot 3 - 5 = 1, \quad 1 \cdot 3 + 1 = 4, \quad 4 \cdot 3 - 4 = 8. $$
Vậy $p(3) = 8$. Cách thông thường cũng cho cùng kết quả: $54 - 45 + 3 - 4 = 8$.
:::

::: pitfall pit:poly-negative-value
Khi bạn thay một số âm vào một đa thức, hãy dùng dấu ngoặc. Với $p(x) = x^2 - 3x + 2$ và $x = -2$, hãy viết $p(-2) = (-2)^2 - 3(-2) + 2 = 4 + 6 + 2 = 12$. Không có dấu ngoặc thì $-2^2$ có nghĩa là $-(2^2) = -4$, và điều đó sai ở đây.
:::

## Các đa thức bằng nhau

Hai đa thức ở dạng chuẩn có cùng các hệ số thì có cùng giá trị tại mọi số. Chiều ngược lại có đúng không? Nếu hai đa thức có cùng giá trị tại mọi số, chúng có cùng các hệ số không?

Với các đa thức bậc nhất, câu trả lời là có. Giả sử $ax + b$ và $cx + d$ có cùng giá trị với mọi $x$. Tại $x = 0$ ta được $b = d$. Tại $x = 1$ ta được $a + b = c + d$, và do đó $a = c$. Trong Chương 6 ta chứng minh rằng một phương trình bậc hai có nhiều nhất hai nghiệm, và từ đó câu trả lời cũng là có với các đa thức bậc hai (@exr:poly-equal-quadratic). Câu trả lời là có với mọi đa thức, nhưng ta không chứng minh trường hợp tổng quát trong cuốn sách này.

Vậy ta có thể so sánh các hệ số. Nếu $ax^2 + bx + c = 2x^2 - 5$ với mọi $x$, thì $a = 2$, $b = 0$ và $c = -5$.

::: check chk:poly-polynomials
1. Viết $4 - x + 3x^2 - 2x^2 + x$ ở dạng chuẩn. Hãy cho biết bậc, hệ số cao nhất và hạng tử tự do của nó.
2. $\frac{x^2 - 4}{2}$ có phải là một đa thức không? $\frac{2}{x^2 - 4}$ có phải là một đa thức không?
3. Với những số $k$ nào thì $(k - 1)x^2 + 3x - 2$ là một đa thức bậc hai?
4. Cho $p(x) = x^3 - 2x + 5$. Tìm $p(0)$, $p(2)$ và $p(-1)$.
:::
