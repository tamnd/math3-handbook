---
title: "Một chương trình đọc các chứng minh"
source: content/F13-proof-theory/07-dialectica/09-dial-computing.md
source_hash: "8bc4a563"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:dial-soundness là một bảng có một dòng cho mỗi quy tắc. Một chương trình có thể làm việc theo bảng này. Ta đưa cho nó chứng minh thứ nhất của @sec:dial-opening. Sau đó ta dùng cũng hạng thức tìm được cho một câu hỏi về các dãy.

## Thuật toán

::: algorithm alg:dial-extract (Rút ra các hạng thức) {lean="none: chương trình trong examples/F13/extract kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một phép suy dẫn $d$ của $A$ trong $\mathsf{HA}^\omega$ không dùng quy tắc cho đẳng thức. Các lá của $d$ là các giả thiết, các công thức không có lượng từ mà $\mathsf{T}$ chứng minh, và các công thức $P \vee \neg P$ với $P$ không có lượng từ. Đầu ra: các hạng thức $t$ với $\mathsf{T} \vdash A_D(t, x)$. Hai thủ tục gọi lẫn nhau.

1. Thủ tục $\mathrm{Witnesses}(d)$ đi từ quy tắc cuối của $d$ đến các tiền đề của quy tắc ấy. Nó đưa ra nhân chứng $t(\vec{u})$ của kết luận, như trong chứng minh của @thm:dial-soundness.
2. Thủ tục $\mathrm{Challenges}(d, y)$ nhận một thách thức $y$ đối với kết luận của $d$ và với mỗi giả thiết mở $A_i$, đưa ra thách thức $s_i(\vec{u}, y)$.
3. Nếu hai tiền đề gửi thách thức đến cùng một giả thiết thì $\mathrm{Challenges}$ gộp chúng bằng hạng thức của @lem:dial-contraction.
4. Với quy tắc đưa vào $\rightarrow$, $\mathrm{Witnesses}$ hỏi $\mathrm{Challenges}$ để có hạng thức $X$. Với quy tắc loại bỏ $\rightarrow$, $\mathrm{Challenges}$ hỏi $\mathrm{Witnesses}$ để có các hạng thức $a$ và $X$.
:::

Cả hai thủ tục đều kết thúc, vì mỗi lời gọi đi đến một phép suy dẫn nhỏ hơn, và mỗi dòng lặp lại một trường hợp của chứng minh. Trong Go, thủ tục thứ nhất là một lệnh switch theo các quy tắc.

```go file=examples/F13/extract/extract.go region=witnesses
// Witnesses gives the witnesses of the conclusion of d. The context has the
// witnesses of the open assumptions.
func Witnesses(d *Deriv, c Context) []*Term {
    switch d.Rule {
    case Hyp:
        return c[d.L].W
    case AndI:
        return slices.Concat(Witnesses(d.P[0], c), Witnesses(d.P[1], c))
    case ImpI: // V = \v. t(v) and X = \v \y. p(v, y)
        wit, _ := Types(d.End.A)
        _, chal := Types(d.End.B)
        v, y := vars("v", wit), vars("y", chal)
        in := c.with(d.L, d.End.A, v)
        p := attack(d.P[0], in, y, d.L)
        return slices.Concat(lams(v, Witnesses(d.P[0], in)), lams(slices.Concat(v, y), p))
    case ImpE: // V a
        wit, _ := Types(d.End)
        return each(Witnesses(d.P[0], c)[:len(wit)], Witnesses(d.P[1], c)...)
    case AllI:
        return lams([]*Term{d.X}, Witnesses(d.P[0], c))
    case AllE:
        return each(Witnesses(d.P[0], c), d.T)
    case Ind: // U(0) = a and U(x + 1) = g(x, U(x))
        in, v := inductionStep(d, c)
        wit, _ := Types(d.End)
        return recursion(wit, Witnesses(d.P[0], c), d.X, v, Witnesses(d.P[1], in), d.T)
    }
    return otherWitnesses(d, c)
}
```

Ở đây `Types` cho ta các kiểu của những nhân chứng và những thách thức của một công thức. Hàm `lams` đặt $\lambda$ trước mỗi hạng thức của một danh sách, và `each` áp dụng từng hạng thức của một danh sách. Hàm `recursion` là phần 2 của @lem:dial-lists. Các quy tắc cho $\vee$, $\exists$ và $\bot$ nằm trong `otherWitnesses`. Với thủ tục thứ hai, ta chỉ đưa ra bước gộp hai thách thức.

```go file=examples/F13/extract/extract.go region=merge
// merge makes one challenge of two to the same assumption: s if the
// assumption fails at s, and t if not.
func merge(c Context, one, two map[string][]*Term) map[string][]*Term {
    for l, t := range two {
        if s, twice := one[l]; twice {
            _, chal := Types(c[l].F)
            one[l] = nil
            if len(chal) > 0 {
                one[l] = ifs(chal, Chi(Matrix(c[l].F, c[l].W, s)), s, t)
            }
        } else {
            one[l] = t
        }
    }
    return one
}
```

Chương trình biết các quy tắc cho các phép nối, cho các lượng từ và cho phép quy nạp. Nó không có quy tắc nào cho đẳng thức, và nó không biết ba nguyên lý của @eq:dial-principles. Các hàm dựng một phép suy dẫn so sánh các tiền đề của một quy tắc, và các giả thiết mà quy tắc rút bỏ, với các công thức mà quy tắc cần. Vì vậy một tiền đề sai trong modus ponens làm chương trình dừng lại. Hai công thức chỉ được xem là cùng một công thức khi chúng chỉ khác nhau ở tên của các biến bị ràng buộc, còn các công thức chuyển đổi được cho nhau thì không được xem là một.

Biến của một quy tắc nhận một tên mới trong phép suy dẫn ở phía trên quy tắc ấy. Nếu ở đó một giả thiết mở nói về biến này thì công thức của giả thiết cũng thay đổi, và chương trình dừng lại khi một quy tắc về sau rút bỏ giả thiết ấy. Với quy tắc loại bỏ $\exists$, chương trình còn kiểm tra ngay công thức tồn tại và kết luận. Một giả thiết không bao giờ được rút bỏ thì không bao giờ được so sánh. Vì vậy với một giả thiết như thế, người dùng phải tự kiểm tra điều kiện về các biến, và hai giả thiết khác nhau như thế phải có tên khác nhau. Các hàm không kiểm tra kiểu của các hạng thức. Chúng tin mỗi lá, và chúng không kiểm tra xem lá có chứa lượng từ và $\vee$ hay không. Các phép kiểm thử tính giá trị của mỗi lá trong bốn phép suy dẫn của ta tại 200 cách chọn ngẫu nhiên các giá trị nhỏ. Cách này tìm ra các lỗi, nhưng nó không phải là một chứng minh trong $\mathsf{T}$.

## Chứng minh thứ nhất cho ra đường đi

Trong chứng minh thứ nhất của @sec:dial-opening, ta đã nói “tập các giá trị có một phần tử nhỏ nhất”. Trong $\mathsf{PA}$, đây là một chứng minh bằng quy nạp. Sau phép dịch âm, chứng minh này như sau.

*Giả sử $h$: với mỗi $n$, không phải mọi $k$ đều thỏa mãn $f(n) \le f(k)$. Ta chỉ ra bằng quy nạp theo $m$ rằng không có $n$ nào thỏa mãn $f(n) \le m$. Nếu $f(n) \le 0$ thì $f(n) \le f(k)$ với mọi $k$, trái với $h$. Giả sử khẳng định đúng với $m$ và giả sử $f(n) \le m + 1$. Với mỗi $k$, khẳng định nói rằng $f(k) \le m$ sai. Vậy $f(n) \le m + 1 \le f(k)$ với mọi $k$, trái với $h$. Điều này chứng minh khẳng định với mọi $m$. Bây giờ lấy $n = 0$ và $m = f(0)$: ta có mâu thuẫn.*

Ta thu được những hạng thức nào? Theo @eq:dial-double-negation, một nhân chứng cho $h$ là một hàm $K$, và hàm này nêu ra với mỗi $n$ một chỗ $k = K n$ có $f(k) < f(n)$. Một thách thức đối với $h$ là một số $n$. Khẳng định cho $m$ không có nhân chứng, và thách thức của nó cũng là $n$. Trong bước quy nạp, một thách thức $n$ đi đến hai chỗ. Nó đi trực tiếp đến $h$, và dưới dạng $K n$ nó đi đến khẳng định cho $m$. Quy tắc quy nạp trong @eq:dial-induction-challenge gộp hai thách thức này. Nếu $f(n) \le f(K n)$ thì $h$ thất bại tại $n$, và $n$ là câu trả lời. Nếu $f(n) > f(K n)$ thì thách thức $K n$ đi tiếp đến khẳng định cho $m$. Vậy ta được
$$ s(0, n) = n , \qquad s(m + 1, n) = \begin{cases} n & \text{nếu } f(n) \le f(K n) , \\ s(m, K n) & \text{nếu không,} \end{cases} \qquad N(K) = s(f(0), 0) . $$ {#eq:dial-walk-term}
Đây là đường đi của @sec:dial-opening. Bắt đầu tại 0, và đi từ $n$ đến $K n$ chừng nào giá trị còn giảm. Số $f(0)$ là một cận cho số lần di chuyển.

Phần còn lại của chứng minh thứ nhất lấy chỗ $n$ của giá trị nhỏ nhất và dùng $f(n) \le f(k)$ với $k = n + 1$. Hạng thức của phần này là $K = \lambda n . \, S n$. Modus ponens đặt $K$ vào $N$. Với $f = 5, 3, 2, 2, \dots$, số $N(K)$ là 2, tức là câu trả lời của chứng minh thứ hai, kể cả khi $f(1000) = 0$. Hạng thức này không bao giờ nhìn xa đến thế.

Chương trình tìm ra các hạng thức này từ phép suy dẫn. Một phép kiểm thử đưa kết quả của chương trình và hạng thức @eq:dial-walk-term về dạng chuẩn bằng các bước β, các bước η và các bước của những hàm đệ quy nguyên thủy $R_\sigma$, và hai dạng chuẩn giống nhau, chỉ khác tên của các biến bị ràng buộc. Một phép kiểm thử khác so sánh $N(K)$ với một chương trình cho đường đi trên 300 cặp ngẫu nhiên $f$, $K$. Với chứng minh bằng quy nạp thông thường của câu $E$ trong @eq:dial-even, chương trình cho ta ba hàm. Với $x = 7$, các giá trị của chúng là 1, 0 và 3: vế được chọn là “lẻ”, nhân chứng cho vế kia có giá trị 0 không quan trọng, và $7 = 2 \cdot 3 + 1$.

## Không có phản ví dụ nào

Bảy năm trước bài báo của Gödel, Kreisel đi tìm ý nghĩa của các định lý có nhiều lượng từ. Ý tưởng của ông là một cuộc tranh luận. Bạn khẳng định $\exists y \, \forall z \, P(y, z)$. Nếu khẳng định này sai thì sẽ có một hàm $g$ đưa ra một phản ví dụ $z = g(y)$ với mỗi $y$. Vậy bạn thắng nếu bạn trả lời được mỗi $g$ bằng một $y$ mà tại đó $g$ thất bại.

::: definition def:dial-ncc (Phép diễn giải không phản ví dụ) {lean="none: dự kiến làm trong math3-lean trên kiểu các mã của Mathlib"}
Cho $A$ là câu $\forall x \, \exists y_1 \, \forall z_1 \cdots \exists y_k \, \forall z_k \, P(x, y_1, z_1, \dots, y_k, z_k)$ với $P$ không có lượng từ. **Phép diễn giải không phản ví dụ** của $A$ đòi hỏi các phiếm hàm $Y_1, \dots, Y_k$ của $x$ và của các hàm $g_1, \dots, g_k$ sao cho với mọi $x$ và mọi $g_i \colon \mathbb{N}^i \to \mathbb{N}$, các giá trị $y_i = Y_i(x, \vec{g})$ thỏa mãn
$$ P \bigl( x, \, y_1, \, g_1(y_1), \, y_2, \, g_2(y_1, y_2), \, \dots, \, y_k, \, g_k(y_1, \dots, y_k) \bigr) . $$
:::

::: proposition prop:dial-ncc (Các phiếm hàm từ những chứng minh trong số học Peano) {lean="none: Mathlib không có Hệ T"}
Nếu $\mathsf{PA}$ chứng minh câu $A$ của @def:dial-ncc thì có các hạng thức đóng của Hệ T thỏa mãn phép diễn giải không phản ví dụ của $A$.
:::

::: proof
Gọi $B(x, \vec{g})$ là công thức $\exists y_1 \cdots \exists y_k \, P(x, y_1, g_1 y_1, \dots, y_k, g_k y_1 \cdots y_k)$ của $\mathsf{HA}^\omega$ với các biến tự do $g_i$. Chỉ bằng logic, $A$ kéo theo $B$: lấy $y_1$ từ $A$, đặt $g_1 y_1$ vào chỗ của $z_1$, lấy $y_2$, và cứ tiếp tục như vậy. Vậy $\mathsf{HA}^\omega$ cùng với RAA chứng minh $B$. Chứng minh của @thm:dial-negative cũng dùng được theo cùng cách cho $\mathsf{HA}^\omega$, nên $\mathsf{HA}^\omega$ chứng minh $B^N$, và công thức này tương đương với $\neg \neg \exists \vec{y} \, P(\cdots)$. Như trong phần 2 của @cor:dial-peano, @thm:dial-soundness cho ta các hạng thức $Y_i(x, \vec{g})$ với $\mathsf{T} \vdash P(\cdots)$, trong đó $y_i = Y_i(x, \vec{g})$.
:::

Với $k = 1$, đây là công thức @eq:dial-three-quantifiers với $g$ ở chỗ của $Z$. Với nhiều lượng từ hơn, phép diễn giải của Gödel nói nhiều hơn, vì ở đó các thách thức có thể phụ thuộc vào toàn bộ các phiếm hàm. Đổi lại, định nghĩa của Kreisel không cần kiểu nào có bậc lớn hơn 2.

## Một dãy đi đến ổn định

Cho $1 \ge a_0 \ge a_1 \ge a_2 \ge \cdots \ge 0$ là một dãy giảm gồm các số hữu tỉ. Một dãy như vậy hội tụ. Với một dãy giảm, điều này có nghĩa là:
$$ \text{với mỗi } k \ge 1 \text{ có một } n \text{ sao cho } a_n - a_m < \tfrac{1}{k} \text{ với mọi } m \ge n . $$ {#eq:dial-cauchy}
Ta có thể tính $n$ từ $k$ không? Nói chung là không. Lấy $a_n = 1 - \sum 2^{-e-1}$, trong đó tổng lấy theo các số $e \le n$ sao cho chương trình $e$ dừng trên $e$ sau nhiều nhất $n$ bước. Dãy này tính được. Giả sử có một chương trình tìm được $n$ với $k = 2^{e+1}$. Một số $n$ lớn hơn cũng dùng được, nên ta có thể lấy $n \ge e$. Nếu chương trình $e$ dừng trên $e$ sau hơn $n$ bước thì số hạng $2^{-e-1}$ vào tổng sau chỗ $n$, và dãy vẫn còn giảm ít nhất $1/k$. Vậy $e$ dừng trên $e$ khi và chỉ khi nó dừng trong vòng $n$ bước, và ta sẽ quyết định được bài toán dừng.

Bây giờ hãy hỏi như Kreisel. Một phản ví dụ cho $n$ là một $m \ge n$ với $a_n - a_m \ge 1/k$. Vậy cho $g$ là một hàm nêu ra với mỗi $n$ chỗ $m = n + g(n)$ mà ta sẽ nhìn vào.

::: proposition prop:dial-metastable (Một cận không phụ thuộc vào dãy) {lean="none: dự kiến làm trong math3-lean"}
Cho $1 \ge a_0 \ge a_1 \ge \cdots \ge 0$ là các số hữu tỉ, $k \ge 1$ và $g \colon \mathbb{N} \to \mathbb{N}$. Đặt $h(n) = n + g(n)$. Khi đó một trong các số $n = 0, h(0), h(h(0)), \dots, h^k(0)$ thỏa mãn
$$ a_i - a_j < \tfrac{1}{k} \quad \text{với mọi } i, j \text{ có } n \le i \le j \le n + g(n) . $$
Nói riêng, có một $n \le h^k(0)$ như vậy, và cận này chỉ phụ thuộc vào $k$ và $g$.
:::

::: proof
Gọi $f(n)$ là số nguyên lớn nhất không vượt quá $k \, a_n$. Lấy đường đi của @eq:dial-walk-term cho $f$ và $K = h$. Đường đi bắt đầu tại 0 và đi từ $n$ đến $h(n)$ chừng nào $f$ còn giảm. Vì $f(0) \le k$, đường đi có nhiều nhất $k$ lần di chuyển, nên nó dừng tại một trong các số đã cho. Tại số $n$ ấy, ta có $f(n) \le f(h(n))$. Dãy đã cho giảm, nên ta cũng có $f(h(n)) \le f(n)$. Khi đó $k \, a_n$ và $k \, a_{h(n)}$ cùng nằm giữa một số nguyên $c$ và $c + 1$, trong đó không số nào đạt đến $c + 1$, và hiệu của chúng nhỏ hơn 1. Mọi $a_i$ và $a_j$ trong cửa sổ đều nằm giữa $a_{h(n)}$ và $a_n$. Các số $0, h(0), h(h(0)), \dots$ không giảm, và từ đó ta có cận.
:::

::: example ex:dial-tenths (Dãy có thể giảm một phần mười bao nhiêu lần?)
Một dãy giảm từ 1 đến 0 có thể giảm $1/10$ nhiều nhất mười lần. Vậy với $k = 10$ và mỗi $g$, có ít nhất một cửa sổ tốt trong mười một cửa sổ. Không thể thay số mười bằng một số nhỏ hơn. Cho $a_n = 1 - n/10$ với $n \le 10$ và $a_n = 0$ sau đó, và cho $g(n) = 1$. Trong mỗi cửa sổ từ $n$ đến $n + 1$ với $n < 10$, dãy giảm đúng $1/10$. Chỗ tốt đầu tiên là $n = 10 = h^{10}(0)$. Bây giờ lấy $g(n) = n + 1$ (@fig:dial-metastable). Ta có $h(n) = 2n + 1$, và đường đi qua các số $0, 1, 3, 7, 15$. Sau đó nó dừng, vì $a_{15} = a_{31} = 0$. Cận $h^{10}(0) = 1023$ lớn hơn nhiều so với 15. Cận này phải dùng được cho mọi dãy.
:::

::: figure fig:dial-metastable {fig=f13-dial-metastable width=0.95}
Dãy $a_n = 1 - n/10$, đến $n = 10$, và các cửa sổ từ $n$ đến $2n + 1$. Trong bốn cửa sổ đầu, dãy giảm $1/10$ hoặc nhiều hơn. Cửa sổ từ 15 đến 31 lặng.
:::

T. Tao gọi tính chất này là *tính giả ổn định* (metastability). Dãy không nhất thiết đã ổn định mãi mãi, nhưng nó lặng trong một cửa sổ dài bao nhiêu tùy bạn muốn.

Đây là chỗ bắt đầu của cuốn sách dự kiến F22, Khai thác chứng minh. Cuốn sách ấy đọc ra các cận từ những chứng minh trong giải tích dùng giới hạn và tính compact.

::: check chk:dial-computing

1. Trong hạng thức của đường đi, phần nào đến từ quy tắc quy nạp, phần nào từ @lem:dial-contraction, và phần nào từ modus ponens?
2. Cho $a_n = 1$ với $n < 20$ và $a_n = 0$ với $n \ge 20$, cùng với $k = 10$ và $g(n) = 5$. Đường đi tìm ra $n$ nào? Mệnh đề @eq:dial-cauchy có đúng với $n$ này không?
3. Viết phép diễn giải không phản ví dụ của $\exists y \, \forall z \, (f(y) \le f(z))$. Đó là công thức nào của @sec:dial-opening?
:::
