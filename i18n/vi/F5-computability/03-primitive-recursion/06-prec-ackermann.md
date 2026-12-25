---
title: "Hàm Ackermann-Péter"
source: content/F5-computability/03-primitive-recursion/06-prec-ackermann.md
source_hash: "e1fed403"
translator: agent
reviewed_by: ""
---

Phép cộng lặp lại hàm kế tiếp, phép nhân lặp lại phép cộng, và lũy thừa lặp lại phép nhân. Mỗi bước lên bậc thang là một phép đệ quy nguyên thủy mới. Một hàm nhận bậc của bậc thang làm đối số sẽ leo mọi bậc cùng lúc, và nó không còn là đệ quy nguyên thủy. Đây là hàm của @fig:prec-opening.

::: definition def:prec-ackermann (Hàm Ackermann-Péter)
**Hàm Ackermann-Péter** $A \colon \mathbb{N}^2 \to \mathbb{N}$ được cho bởi
$$ A(0, n) = n + 1, \qquad A(m + 1, 0) = A(m, 1), \qquad A(m + 1, n + 1) = A(m, A(m + 1, n)). $$ {#eq:prec-ackermann}
:::

::: lean def:prec-ackermann
:::

Các đẳng thức này định nghĩa một hàm. Sắp thứ tự các cặp theo thứ tự từ điển: $(m', n') < (m, n)$ khi $m' < m$, hoặc $m' = m$ và $n' < n$. Mỗi đẳng thức cho $A(m, n)$ từ các giá trị tại các cặp nhỏ hơn: $(m, 1)$ và $(m, A(m + 1, n))$ nằm dưới $(m + 1, \cdot)$, và $(m + 1, n)$ nằm dưới $(m + 1, n + 1)$. Thứ tự từ điển trên $\mathbb{N}^2$ không có dãy giảm vô hạn, nên phép quy nạp dọc theo nó chứng minh rằng có đúng một hàm thỏa @eq:prec-ackermann. Phép đệ quy này là *lồng*: đối số thứ hai của lời gọi ngoài là một giá trị của hàm.

## Các hàng

Cố định $m$ và viết $A_m$ cho hàng $n \mapsto A(m, n)$. Theo hai đẳng thức cuối,
$$ A(m + 1, n) = A_m^{(n + 1)}(1), $$ {#eq:prec-ackermann-iterate}
tức là hàng $A_m$ áp dụng $n + 1$ lần vào $1$, theo quy nạp theo $n$. Vậy mỗi hàng lặp lại hàng trước nó. Từ $A_0(n) = n + 1$ ta có $A(1, n) = 1 + (n + 1) = n + 2$. Khi đó $A(2, n)$ là $1$ cộng thêm $2$ tất cả $n + 1$ lần, nên $A(2, n) = 2n + 3$. Tương tự, $A(3, n) = 2^{n + 3} - 3$, và $A(4, n)$ là một tháp gồm $n + 3$ số hai trừ đi $3$ (@exr:prec-row-three, @exr:prec-ackermann-rows). @fig:prec-growth vẽ các hàng theo thang $\log_2$.

::: figure fig:prec-growth {fig=f5-prec-growth width=1.0}
Các hàng $n \mapsto A(m, n)$ với $m = 0, 1, 2, 3$ và $n \le 12$, theo thang $\log_2 A(m, n)$. Ba hàng đầu tăng nhiều nhất $2$ ở mỗi bước, và chúng nằm dưới $2^5$. Hàng $m = 3$, $2^{n + 3} - 3$, gần với một đường thẳng. Hàng $m = 4$ có các điểm rỗng $A(4, 0) = 13$ và $A(4, 1) = 65\,533$; mũi tên chỉ tới giá trị tiếp theo của nó $2^{65\,536} - 3$, nằm rất xa bên ngoài trang.
:::

## Một chương trình với ngăn xếp

Các đẳng thức @eq:prec-ackermann có thể được chạy bởi một hàm đệ quy, như hàm Go `Ack` làm. Để thấy phép đệ quy lưu trữ những gì, ta thay nó bởi một ngăn xếp các số tường minh. Một cặp $m, n$ ở đỉnh ngăn xếp đại diện cho giá trị $A(m, n)$, giá trị còn phải tính.

::: algorithm alg:prec-ackermann (Hàm Ackermann-Péter bằng một ngăn xếp)
Đầu vào: $m, n \in \mathbb{N}$. Đầu ra: $A(m, n)$.

1. đặt ngăn xếp là $m, n$, với $n$ ở đỉnh
2. trong khi ngăn xếp chứa ít nhất hai số: lấy ra hai số ở đỉnh, $m'$ dưới $n'$, và
   - nếu $m' = 0$, đẩy vào $n' + 1$;
   - nếu $m' > 0$ và $n' = 0$, đẩy vào $m' - 1$ rồi $1$;
   - nếu $m' > 0$ và $n' > 0$, đẩy vào $m' - 1$, rồi $m'$, rồi $n' - 1$
3. trả về số duy nhất còn lại trên ngăn xếp
:::

Ba trường hợp là ba đẳng thức. Trường hợp cuối đẩy vào $m' - 1$ để chờ giá trị của $A(m', n' - 1)$, mà cặp $m', n' - 1$ phía trên nó tính. Hàm `AckStack` của gói thực hiện điều này:

```go file=examples/F5/prec/ackermann.go region=stack
// AckStack computes A(m, n) with an explicit stack (alg:prec-ackermann).
// The stack starts as m, n. Each step pops the top two numbers m', n' and
// pushes n' + 1 when m' = 0, the pair m' - 1, 1 when n' = 0, and the triple
// m' - 1, m', n' - 1 otherwise. The run ends when one number is left. If
// show is not nil, it is called with the stack before each step and at the end.
func AckStack(m, n int, show func([]int)) (value, steps, height int) {
    s := []int{m, n}
    for len(s) > 1 {
        if show != nil {
            show(s)
        }
        height = max(height, len(s))
        a, b := s[len(s)-2], s[len(s)-1]
        s = s[:len(s)-2]
        switch {
        case a == 0:
            s = append(s, b+1)
        case b == 0:
            s = append(s, a-1, 1)
        default:
            s = append(s, a-1, a, b-1)
        }
        steps++
    }
    if show != nil {
        show(s)
    }
    return s[0], steps, height
}
```

@fig:prec-ackermann-stack cho thấy lần chạy trên $2, 1$. Nó cần $14$ bước, và ngăn xếp lớn tới $5$ số.

::: figure fig:prec-ackermann-stack {fig=f5-prec-ackermann-stack width=1.0}
Ngăn xếp của @alg:prec-ackermann trên đầu vào $2, 1$, một cột cho mỗi bước $t = 0, \dots, 14$, với đáy ngăn xếp ở dưới và hai số mà bước tiếp theo lấy ra được tô màu. Các bước đầu tiên cho $1, 2, 0$ và $1, 1, 1$. Ngăn xếp cao nhất, $5$ số, tại các bước $9$ và $10$, và tại bước $14$ nó chỉ chứa $A(2, 1) = 5$.
:::

::: proposition prop:prec-ackermann-computable (Hàm Ackermann-Péter tính được)
1. Với mọi danh sách số $s$ và mọi $m, n$, lần chạy của @alg:prec-ackermann từ ngăn xếp $s, m, n$ đạt tới ngăn xếp $s, A(m, n)$, mà không thay đổi $s$ trên đường đi. Nói riêng, trên đầu vào $m, n$ nó dừng với $A(m, n)$.
2. $A$ là một hàm toàn phần tính được.
:::

::: proof
1. Bằng quy nạp theo $(m, n)$ trong thứ tự từ điển. Nếu $m = 0$, một bước cho $s, n + 1$. Nếu $m > 0$ và $n = 0$, một bước cho $s, m - 1, 1$, và theo quy nạp, vì $(m - 1, 1) < (m, 0)$, lần chạy sau đó đạt tới $s, A(m - 1, 1) = s, A(m, 0)$. Nếu $m, n > 0$, một bước cho $s, m - 1, m, n - 1$. Theo quy nạp cho cặp $(m, n - 1)$ với danh sách $s, m - 1$ bên dưới nó, lần chạy đạt tới $s, m - 1, A(m, n - 1)$. Theo quy nạp cho $(m - 1, A(m, n - 1))$, cặp nằm dưới $(m, n)$, lần chạy sau đó đạt tới $s, A(m - 1, A(m, n - 1)) = s, A(m, n)$. Trong mọi trường hợp lần chạy không chạm tới $s$, vì nó chỉ lấy ra các số mà nó đã đẩy vào phía trên $s$.
2. $A$ toàn phần theo định nghĩa của nó. Một chương trình thanh ghi có thể giữ ngăn xếp $a_1, \dots, a_k$, với $a_k$ ở đỉnh, trong một thanh ghi dưới dạng số $\operatorname{code}(a_k, \dots, a_1)$ của @prop:prec-coding, với đỉnh đứng đầu. Khi đó việc lấy ra là $\operatorname{hd}$ và $\operatorname{tl}$, việc đẩy $a$ vào là $z \mapsto \operatorname{cons}(a, z)$, và phép thử cho hai số là $\operatorname{lh}(z) \ge 2$. Các hàm này tính được theo @prop:prec-coding và @thm:prec-computable. Vậy @alg:prec-ackermann là một chương trình macro với một vòng lặp, và @prop:rgm-macro biến nó thành một chương trình thanh ghi. Theo phần 1, nó tính $A$.
:::

::: lean prop:prec-ackermann-computable
:::

Số lượt của vòng lặp của chương trình này không được biết trước, và nó tăng theo $A$. Một bước tăng số lớn nhất trên ngăn xếp nhiều nhất $1$, nên lần chạy cần ít nhất $A(m, n) - \max(m, n)$ bước (@exr:prec-compute). Cho $N(m, n)$ là số bước. Theo chứng minh của phần 1,
$$ N(0, n) = 1, \qquad N(m + 1, 0) = 1 + N(m, 1), \qquad N(m + 1, n + 1) = 1 + N(m + 1, n) + N(m, A(m + 1, n)). $$
Vậy $N(1, n) = 2n + 2$, và các hàng $m = 2$ và $m = 3$ bắt đầu bằng

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $N(2, n)$ | $5$ | $14$ | $27$ | $44$ | $65$ | $90$ |
| $N(3, n)$ | $15$ | $106$ | $541$ | $2432$ | $10\,307$ | $42\,438$ |

Trong các lần chạy này, ngăn xếp cao nhất chứa $A(m, n)$ số, chẳng hạn $5$ cho $A(2, 1)$ và $253$ cho $A(3, 5)$. Lần chạy cho $A(4, 1) = 65\,533$ cần $2\,862\,984\,010$ bước. Hàm `AckSteps` tính $N$ bằng phép đệ quy, và phép kiểm thử `TestAckermann` đối chiếu nó với `AckStack`.

## Sự tăng trưởng

Chứng minh rằng $A$ không là đệ quy nguyên thủy so sánh sự tăng trưởng. Nó cần một vài bất đẳng thức, mỗi bất đẳng thức là một phép quy nạp ngắn.

::: proposition prop:prec-ackermann-monotone (Tính đơn điệu)
Với mọi $m, n$:

1. $A(m, n) > n$;
2. $A(m, n + 1) > A(m, n)$;
3. $A(m + 1, n) \ge A(m, n + 1)$;
4. $A(m + 1, n) > A(m, n)$, và $A(m, 0) \ge m + 1$;
5. với mọi $m_1, m_2$, với $K = \max(m_1, m_2)$, $A(m_1, A(m_2, n)) < A(K + 2, n)$.

Theo các phần 2 và 4, $A(m, n) \le A(m', n')$ mỗi khi $m \le m'$ và $n \le n'$.
:::

::: proof
1. Bằng quy nạp theo $m$, và với mỗi $m$ theo $n$. $A(0, n) = n + 1 > n$. $A(m + 1, 0) = A(m, 1) > 1 > 0$. $A(m + 1, n + 1) = A(m, A(m + 1, n)) > A(m + 1, n) > n$, nên $A(m + 1, n + 1) \ge n + 2$.
2. $A(0, n + 1) = n + 2 > n + 1$. $A(m + 1, n + 1) = A(m, A(m + 1, n)) > A(m + 1, n)$ theo phần 1.
3. Bằng quy nạp theo $n$. Với $n = 0$ cả hai vế đều là $A(m, 1)$. Với $n + 1$: theo quy nạp $A(m + 1, n) \ge A(m, n + 1) > n + 1$, nên $A(m + 1, n) \ge n + 2$. Khi đó $A(m + 1, n + 1) = A(m, A(m + 1, n)) \ge A(m, n + 2)$, theo phần 2.
4. $A(m + 1, n) \ge A(m, n + 1) > A(m, n)$, theo các phần 3 và 2. Vậy $A(m, 0)$ tăng ngặt theo $m$ từ $A(0, 0) = 1$, và $A(m, 0) \ge m + 1$.
5. Theo nhận xét sau phát biểu, $A(m_1, A(m_2, n)) \le A(K, A(K, n))$. Theo phần 4, $A(K, n) < A(K + 1, n)$, nên theo phần 2, $A(K, A(K, n)) < A(K, A(K + 1, n)) = A(K + 1, n + 1)$. Theo phần 3, $A(K + 1, n + 1) \le A(K + 2, n)$.
:::

::: lean prop:prec-ackermann-monotone
:::

::: theorem thm:prec-ackermann-dominates (Hàm Ackermann-Péter trội hơn) {lean="none: Mathlib chỉ có chặn bởi hàm Ackermann-Péter cho các hàm một biến"}
Với mọi hàm đệ quy nguyên thủy $f \colon \mathbb{N}^k \to \mathbb{N}$ có một số $m$ sao cho $f(x) < A(m, \max x)$ với mọi $x \in \mathbb{N}^k$.
:::

::: proof
Bằng quy nạp theo hạng thức. Gọi $m$ là một *cận* cho $f$ khi $f(x) < A(m, \max x)$ với mọi $x$. Nếu $m$ là một cận, thì mọi $m' \ge m$ cũng vậy, theo phần 4 của @prop:prec-ackermann-monotone. Dưới đây, các phần là các phần của mệnh đề đó, và các hàng $A(1, n) = n + 2$ và $A(2, n) = 2n + 3$ là các hàng của @eq:prec-ackermann-iterate.

*Các hàm ban đầu.* $\operatorname{zero}(x) = 0 < A(0, x)$, $\operatorname{succ}(x) = x + 1 < x + 2 = A(1, x)$, và $\operatorname{proj}^k_i(x) = x_i \le \max x < A(0, \max x)$.

*Phép hợp.* Cho $h = g \circ (f_1, \dots, f_l)$, và cho $K$ ít nhất là một cận cho mỗi hàm $g, f_1, \dots, f_l$. Cho $y = (f_1(x), \dots, f_l(x))$. Khi đó $\max y < A(K, \max x)$, nên theo phần 2,
$$ h(x) = g(y) < A(K, \max y) < A(K, A(K, \max x)) < A(K + 2, \max x), $$
bước cuối theo phần 5. Vậy $K + 2$ là một cận cho $h$.

*Phép đệ quy.* Cho $h = \operatorname{Rec}(f, g)$, và cho $M$ ít nhất là một cận cho $f$ và cho $g$. Viết $s = \max x$. Ta chứng minh bằng quy nạp theo $y$ rằng
$$ h(x, y) < A(M + 1, s + y). $$ {#eq:prec-dominate-step}
Với $y = 0$, $h(x, 0) = f(x) < A(M, s) \le A(M + 1, s)$. Với bước quy nạp, các đối số $x$, $y$ và $h(x, y)$ của $g$ đều nhỏ hơn $A(M + 1, s + y)$: hai đối số đầu không vượt quá $s + y$, số này nhỏ hơn theo phần 1, và đối số thứ ba theo quy nạp. Vậy theo phần 2,
$$ \begin{aligned} h(x, y + 1) &= g(x, y, h(x, y)) < A(M, \max(s, y, h(x, y))) \\ &< A(M, A(M + 1, s + y)) = A(M + 1, s + y + 1). \end{aligned} $$
Bây giờ cho $t = \max(x, y) = \max(s, y)$. Khi đó $s + y \le 2t < A(2, t)$. Với $K = \max(M + 1, 2)$, @eq:prec-dominate-step và các phần 2 và 5 cho
$$ h(x, y) < A(M + 1, A(2, t)) \le A(K, A(K, t)) < A(K + 2, t). $$
Vậy $K + 2$ là một cận cho $h$.

Với $h = \operatorname{Rec}(a, g)$, cho $M$ ít nhất là một cận cho $g$ và ít nhất là $a$. Khi đó $h(y) < A(M + 1, y)$ với mọi $y$: với $y = 0$, $h(0) = a < a + 1 \le A(a, 0) \le A(M + 1, 0)$ theo phần 4; và $h(y + 1) = g(y, h(y)) < A(M, \max(y, h(y))) < A(M, A(M + 1, y)) = A(M + 1, y + 1)$, vì $y < A(M + 1, y)$ theo phần 1. Vậy $M + 1$ là một cận cho $h$.
:::

@fig:prec-domination cho thấy định lý hoạt động trên giai thừa. Hàng $m = 3$ nằm trên $n!$ chỉ tới $n = 5$, và hàng $m = 4$ nằm trên nó với mọi $n$.

::: figure fig:prec-domination {fig=f5-prec-domination width=1.0}
Giai thừa so với hai hàng của $A$, theo thang $\log_2$. Giai thừa nằm dưới hàng $A(3, n) = 2^{n + 3} - 3$ với $n \le 5$ và nằm trên nó từ $n = 6$ trở đi, nơi $6! = 720 > A(3, 6) = 509$. Hàng $m = 4$ bắt đầu tại $A(4, 0) = 13$ và $A(4, 1) = 65\,533$, và giá trị $A(4, 2) = 2^{65\,536} - 3$ của nó nằm trên $12!$ và còn xa hơn rất nhiều. @thm:prec-ackermann-dominates đảm bảo có một hàng nằm trên $n!$ với mọi $n$.
:::

::: theorem thm:prec-ackermann-not-pr (Hàm Ackermann-Péter không là đệ quy nguyên thủy)
Hàm $n \mapsto A(n, n)$ không là đệ quy nguyên thủy, và $A$ cũng vậy. Cả hai đều toàn phần và tính được.
:::

::: proof
Giả sử $d(n) = A(n, n)$ là đệ quy nguyên thủy. Theo @thm:prec-ackermann-dominates có một $m$ với $d(n) < A(m, n)$ với mọi $n$. Tại $n = m$ điều này nói $A(m, m) < A(m, m)$, một điều sai. Nếu $A$ là đệ quy nguyên thủy, thì $d = A \circ (\operatorname{proj}^1_1, \operatorname{proj}^1_1)$ cũng vậy. Cả hai đều tính được theo @prop:prec-ackermann-computable.
:::

::: lean thm:prec-ackermann-not-pr
:::

Vậy các hàm đệ quy nguyên thủy không phải là tất cả các hàm toàn phần tính được. Theo @thm:prec-loop, không chương trình LOOP nào tính $A$, bất kể độ sâu của nó: chương trình của @alg:prec-ackermann cần một vòng lặp mà số lượt của nó không được biết khi nó bắt đầu.

## Liên hệ: union-find trong D12

D12 đã phân tích cấu trúc union-find bằng một hàm riêng, $A_0(j) = j + 1$ và $A_k(j) = A_{k - 1}^{(j + 1)}(j)$ (@def:dsu-ackermann), và hứa rằng F5 sẽ chứng tỏ một hàm như vậy tính được nhưng không là đệ quy nguyên thủy. Phép đệ quy của nó có dạng của @eq:prec-ackermann-iterate, nhưng nó bắt đầu phép lặp từ $j$ thay vì từ $1$.

Hai hàm này gần nhau. Trong đoạn này, viết $A'_k$ cho hàm của D12. Ta khẳng định rằng $A(k, j) \le A'_k(j)$ với mọi $k$ và mọi $j \ge 1$. Với $k = 0$ cả hai đều là $j + 1$. Giả sử khẳng định đúng với $k$. D12 đã chứng minh rằng $A'_k$ tăng (@prop:dsu-ackermann-values), và hàng $A_k$ ở đây cũng vậy, theo @prop:prec-ackermann-monotone. Với $j \ge 1$,
$$ A(k + 1, j) = A_k^{(j + 1)}(1) \le A_k^{(j + 1)}(j) \le {A'_k}^{(j + 1)}(j) = A'_{k + 1}(j). $$
Bước đầu dùng việc $A_k$ tăng. Bước thứ hai so sánh các phép lặp, mỗi lần một lần áp dụng: nếu $a \le b$ và $a \ge 1$, thì $A_k(a) \le A'_k(a) \le A'_k(b)$.

Vậy $A'_k(k) \ge A(k, k)$ với $k \ge 1$, và đường chéo $k \mapsto A'_k(k)$ của D12 cũng không là đệ quy nguyên thủy. Nếu nó là đệ quy nguyên thủy, @thm:prec-ackermann-dominates sẽ cho một $m \ge 1$ với $A'_n(n) < A(m, n)$ với mọi $n$, và tại $n = m$, $A(m, m) \le A'_m(m) < A(m, m)$. Cùng lập luận đường chéo áp dụng cho mọi hàm tăng ít nhất nhanh bằng $A(n, n)$. Hàm ngược của nó tăng chậm vì cùng lý do như hàm ngược $\alpha$ của D12: vì $A(4, 4) \ge A(4, 2) = 2^{65\,536} - 3$, số $k$ nhỏ nhất với $A(k, k) \ge n$ nhiều nhất là $4$ với mọi $n \le 2^{65\,536} - 3$.

::: check chk:prec-ackermann
1. Tính $A(1, 2)$ và $A(2, 2)$ từ @eq:prec-ackermann, và đối chiếu chúng với các hàng.
2. Viết các ngăn xếp của @alg:prec-ackermann trên đầu vào $1, 2$. Lần chạy cần bao nhiêu bước?
3. Trong chứng minh của @thm:prec-ackermann-dominates, định lý cho cận nào cho $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$? Một cận nhỏ hơn có đúng không?
:::
