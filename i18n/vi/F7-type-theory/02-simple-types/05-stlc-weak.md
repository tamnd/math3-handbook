---
title: Chuẩn hóa yếu
source: content/F7-type-theory/02-simple-types/05-stlc-weak.md
source_hash: "d4ea2e71"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mọi hạng thức có kiểu đều có một dạng chuẩn tắc. Chứng minh cho mỗi redex một bậc, kích thước của kiểu của hàm của nó, và co một redex có bậc lớn nhất. Một bước có thể sao chép các redex và tạo ra các redex mới, nhưng chứng minh chỉ ra rằng các redex mà nó tạo ra có bậc nhỏ hơn. Mục này kết thúc với cái giá của tính chuẩn hóa: số bước có thể là một tháp lũy thừa.

Các hạng thức trong mục này và mục sau là các hạng thức phong cách Church với mũi tên là phép dựng kiểu duy nhất, được định kiểu trong một ngữ cảnh $\Gamma$. Theo @thm:stlc-subject-reduction mọi kết quả rút gọn của một hạng thức có kiểu đều có kiểu, với cùng kiểu đó, nên mọi hạng thức con của mọi kết quả rút gọn cũng có một kiểu.

## Bậc

::: definition def:stlc-degree (Bậc)
Bậc $\delta(A)$ của một kiểu $A$ là chiều cao của nó như một cây: $\delta(A) = 1$ với một nguyên tử, và $\delta(A \to B) = 1 + \max(\delta(A), \delta(B))$. Bậc của một redex $(\lambda x{:}A.P) Q$ là bậc $\delta(A \to B)$ của kiểu $A \to B$ của hàm $\lambda x{:}A.P$ của nó. Bậc của một hạng thức là bậc lớn nhất trong các bậc của các redex của nó, và là $0$ nếu nó không có redex nào.
:::

::: lean def:stlc-degree
:::

Vậy $\delta(o \to o) = 2$ và $\delta((o \to o) \to o \to o) = 3$, và mọi redex có bậc ít nhất $2$. Viết $N_A$ cho kiểu $(A \to A) \to A \to A$, $N$ cho $N_o$, và $2_A = \lambda f{:}A \to A.\lambda x{:}A.f(f x)$ cho số Church $2$ tại kiểu $A$, có kiểu $N_A$. Hạng thức $2_{o \to o}\,2_o$ áp dụng hàm “áp dụng hai lần” tại kiểu $N_{o \to o}$ cho cùng hàm đó tại $N$. Hàm của nó có kiểu $N_{o \to o} = ((o \to o) \to o \to o) \to (o \to o) \to o \to o$, bậc $4$, nên redex duy nhất của nó có bậc $4$.

Chứng minh cần biết các redex của một hạng thức đến từ đâu sau một bước. Cho $M \to_\beta M'$ co redex $R = (\lambda x{:}A.P) Q$, trong đó $P$ có kiểu $B$. Một redex của $M'$ là một phần dư của một redex $R'$ của $M$ nếu nó là cái mà $R'$ trở thành, và có năm trường hợp. Bản thân redex $R$ không có phần dư. Nếu $R'$ nằm ngoài $R$, nó có một phần dư, ở cùng chỗ. Nếu $R'$ chứa $R$, nó có một phần dư, ở cùng chỗ, với contractum của $R$ thay cho $R$. Nếu $R'$ nằm trong $P$, nó có một phần dư trong $P[x := Q]$, với $Q$ đặt vào chỗ $x$ trong nó. Nếu $R'$ nằm trong $Q$, nó có một phần dư trong mỗi bản sao của $Q$, một cho mỗi lần xuất hiện tự do của $x$ trong $P$, nên có thể không có và có thể có nhiều. Một phần dư có cùng bậc với redex mà nó đến từ đó. Lý do là phép thế một hạng thức kiểu $A$ cho một biến kiểu $A$ không thay đổi kiểu của một hạng thức con (@prop:stlc-substitution).

::: lemma lem:stlc-created (Các redex được tạo ra) {lean="none: chứng minh cần các phần dư của redex, mà Lean chưa định nghĩa"}
Cho $M \to_\beta M'$ co redex $R = (\lambda x{:}A.P) Q$ có bậc $\delta(A \to B)$. Mọi redex của $M'$ không phải là phần dư của một redex của $M$ có bậc $\delta(A)$ hoặc $\delta(B)$, nên bậc của nó nhỏ hơn bậc của $R$.
:::

::: proof
Một redex của $M'$ là một phép áp dụng có hàm là một $\lambda$. Bước rút gọn chỉ thay đổi $M$ tại $R$. Vậy một redex của $M'$ không phải là phần dư là một phép áp dụng không phải redex trong $M$ và đã trở thành redex. Hàm của nó hoặc chính phép áp dụng nằm ở chỗ contractum $P[x := Q]$ được đặt vào hoặc ở chỗ một bản sao của $Q$ được đặt vào. Có ba cách.

1. $R$ là hàm của một phép áp dụng $R\,Q'$ trong $M$, và $P$ là một phép trừu tượng hóa $\lambda y{:}B_1.P'$. Khi đó $R\,Q'$ trở thành redex $(\lambda y{:}B_1.P'[x := Q])\,Q'$, có hàm mang kiểu $B$ của $P$.
2. $R$ là hàm của một phép áp dụng $R\,Q'$ trong $M$, $P = x$ và $Q$ là một phép trừu tượng hóa. Khi đó $R\,Q'$ trở thành $Q\,Q'$, có hàm $Q$ mang kiểu $A$.
3. $P$ có một hạng thức con $x\,P'$ và $Q$ là một phép trừu tượng hóa. Khi đó bản sao của $Q$ cho $x$ này là hàm của redex $Q\,P'[x := Q]$, và $Q$ có kiểu $A$.

Trong trường hợp thứ nhất redex mới có bậc $\delta(B)$, và trong hai trường hợp kia là $\delta(A)$. Cả hai đều nhỏ hơn $\delta(A \to B) = 1 + \max(\delta(A), \delta(B))$.
:::

## Chứng minh

Turing đã viết chứng minh này trong một ghi chú mà ông không công bố, và Gandy công bố nó năm 1980 [@gandy1980turing]. Nó chọn mỗi bước một cách cẩn thận.

::: theorem thm:stlc-weak-normalization (Chuẩn hóa yếu)
Mọi hạng thức của phép tính λ có kiểu đơn giản đều có một dạng chuẩn tắc. Chiến lược co, trong các redex có bậc lớn nhất, redex bắt đầu xa nhất về bên phải đạt tới dạng chuẩn tắc đó.
:::

::: proof
Cho $M$ là một hạng thức có kiểu. Gán cho mỗi hạng thức cặp $(d, n)$, trong đó $d$ là bậc của nó và $n$ là số redex bậc $d$ của nó; một hạng thức chuẩn tắc có cặp $(0, 0)$. Cho $M$ có cặp $(d, n)$ với $d > 0$, và cho $R = (\lambda x{:}A.P) Q$ là redex bậc $d$ bắt đầu xa nhất về bên phải. Mọi redex bên trong $R$, trong $P$ hoặc trong $Q$, bắt đầu ở bên phải điểm bắt đầu của $R$, nên nó có bậc nhỏ hơn $d$. Hãy co $R$, và xem các redex bậc $d$ trong hạng thức mới $M'$. Theo @lem:stlc-created chúng là phần dư của các redex bậc $d$ trong $M$, khác $R$, redex đã mất. Không redex nào trong số này nằm trong $Q$, nên mỗi redex có đúng một phần dư. Vậy $M'$ có $n - 1$ redex bậc $d$, và không có redex nào có bậc lớn hơn. Cặp của nó là $(d, n - 1)$ nếu $n > 1$, và là một cặp $(d', n')$ với $d' < d$ nếu $n = 1$.

Vậy cặp giảm theo thứ tự từ điển ở mỗi bước. Không có dãy giảm ngặt vô hạn các cặp số tự nhiên theo thứ tự này. Các thành phần thứ nhất chỉ có thể giảm hữu hạn lần, và giữa hai lần giảm của thành phần thứ nhất, thành phần thứ hai giảm ở mỗi bước. Vậy chiến lược dừng sau hữu hạn bước, tại một hạng thức có cặp $(0, 0)$, đó là một dạng chuẩn tắc của $M$.
:::

::: lean thm:stlc-weak-normalization
:::

Việc chọn redex là quan trọng. Một redex bậc $d$ bên trong $Q$ sẽ bị bước rút gọn sao chép, một lần cho mỗi lần xuất hiện của $x$ trong $P$, và số đếm $n$ có thể tăng lên. Chọn redex phải nhất có bậc lớn nhất tránh được điều này, và chứng minh chỉ ra rằng một bước của chiến lược này bỏ đi một redex có bậc lớn nhất và không tạo ra redex nào có bậc đó. Chứng minh cho một thuật toán.

::: algorithm alg:stlc-normalize (Chuẩn hóa theo bậc) {lean="none: thuật toán cần bậc của mỗi redex và vết của các cặp, mà Lean chưa định nghĩa"}
Đầu vào: một hạng thức $M$ với mũi tên là phép dựng kiểu duy nhất, được định kiểu trong một ngữ cảnh $\Gamma$. Đầu ra: dạng chuẩn tắc của $M$, với một vết của các cặp $(d, n)$.

1. Liệt kê các redex của $M$ từ trái sang phải, theo vị trí ký hiệu đầu tiên của chúng, mỗi redex với bậc của nó, được tính từ kiểu của hàm của nó.
2. Nếu không có redex nào, dừng: $M$ là chuẩn tắc.
3. Cho $d$ là bậc lớn nhất và $n$ là số redex bậc $d$. In ra $(d, n)$.
4. Co redex bậc $d$ cuối cùng trong danh sách, và quay lại bước 1 với hạng thức mới.
:::

`Redexes` liệt kê các redex với các đường đi của chúng và với bậc của chúng. Một đường đi được viết theo ký hiệu của Chương 1: `b` cho thân của một $\lambda$, `f` cho hàm và `a` cho đối số của một phép áp dụng. `Pick` lấy redex cuối cùng có bậc lớn nhất, và `WeakNormalize` lặp lại.

```go file=examples/F7/stlc/normalize.go region=stlc-weak
// Pick chooses the redex that the proof of weak normalization contracts: of
// the redexes of the largest degree, the one that starts furthest to the
// right. No redex of that degree lies inside it.
func Pick(rs []Redex) (Redex, bool) {
    d, _ := Measure(rs)
    for k := len(rs) - 1; k >= 0; k-- {
        if rs[k].Degree == d {
            return rs[k], true
        }
    }
    return Redex{}, false
}

// Step is one line of a trace of WeakNormalize.
type Step struct {
    Term     *Tm
    D, N     int   // the measure of Term
    Contract Redex // the redex contracted next, if Term is not normal
}

// WeakNormalize contracts the redex that Pick chooses until the term is
// normal or limit steps are done.
func WeakNormalize(g Context, m *Tm, limit int) ([]Step, bool) {
    var steps []Step
    for k := 0; ; k++ {
        rs := Redexes(g, m)
        d, n := Measure(rs)
        r, ok := Pick(rs)
        steps = append(steps, Step{Term: m, D: d, N: n, Contract: r})
        if !ok {
            return steps, true
        }
        if k == limit {
            return steps, false
        }
        m = Contract(m, r.Path)
    }
}

```

## Một vết

Lấy hạng thức $2_{o \to o}\,2_o$ ở đầu mục này, với redex duy nhất bậc $4$ của nó. `ExampleWeakNormalize` in ra vết, với số bước, cặp $(d, n)$, redex được co tiếp theo, và hạng thức với các kiểu bị xóa. Sau đó nó in ra dòng `true`, dòng nói rằng dạng chuẩn tắc đã đạt tới. Phần còn lại của đầu ra được cho thấy dưới tiêu đề tiếp theo:

```text
0   (4,1)  contract degree 4 at ""  (λf.λx.f(fx))(λf.λx.f(fx))
1   (3,2)  contract degree 3 at "ba"  λx.(λf.λx.f(fx))((λf.λx.f(fx))x)
2   (3,1)  contract degree 3 at "b"  λx.(λf.λx.f(fx))(λx'.x(xx'))
3   (2,2)  contract degree 2 at "bba"  λx.λx'.(λx'.x(xx'))((λx'.x(xx'))x')
4   (2,1)  contract degree 2 at "bb"  λx.λx'.(λx'.x(xx'))(x(xx'))
5   (0,0)  normal  λx.λx'.x(x(x(xx')))
```

Bước đầu tiên co redex bậc $4$ và tạo ra hai redex bậc $3$, theo trường hợp 3 của @lem:stlc-created. Thân $f(f x)$ có hai lần xuất hiện của $f$ ở vị trí hàm, và đối số là một phép trừu tượng hóa. Trong hạng thức của bước 1 cả hai redex có hàm $2_o$, kiểu $N$ bậc $3$. Redex tại `ba` bắt đầu ở bên phải redex tại `b` và nằm trong đối số của nó, và chiến lược co nó trước. Co redex tại `b` trước sẽ sao chép redex tại `ba` hai lần. @fig:stlc-degrees cho thấy hạng thức của bước 1 như một cây. Các cặp đi $(4,1)$, $(3,2)$, $(3,1)$, $(2,2)$, $(2,1)$, $(0,0)$, giảm ở mỗi bước, và dạng chuẩn tắc là $\lambda x.\lambda x'.x(x(x(x x')))$, số $4$ với $x$ là biến ràng buộc đầu tiên của nó.

::: figure fig:stlc-degrees {fig=f7-stlc-degrees width=1.0}
Hạng thức $\lambda x.2_o\,(2_o\,x)$ của bước 1 của vết, như một cây. Hai redex được đánh dấu với bậc $3$ của chúng, tại các đường đi `b` và `ba`. Chiến lược co redex tại `ba`, redex có bậc lớn nhất bắt đầu xa nhất về bên phải, redex nằm trong đối số của redex kia.
:::

Lệnh `go run ./F7/stlc/cmd/stlc -weak '(λf:N.λx:o->o.f(fx))(λf:o->o.λx:o.f(fx))'` in ra vết này. Bộ phân tích cú pháp đọc `N` là $N_o = (o\to o)\to o\to o$, cũng là $A\to A$ với $A = o\to o$, nên phép trừu tượng hóa thứ nhất là $2_{o\to o}$.

## Độ dài của phép chuẩn hóa

Chứng minh chặn số bước, và cận này lớn. Một bước thay $(\lambda x.P) Q$ bằng $P[x := Q]$, đặt một bản sao của $Q$ vào mỗi chỗ trong nhiều nhất $|P|$ lần xuất hiện của $x$, nên một hạng thức kích thước $s \ge 2$ trở thành một hạng thức kích thước nhiều nhất $s^2$. Trong một vòng của chiến lược, các bước mà tại đó bậc vẫn là $d$, số đếm $n$ giảm đi một ở mỗi bước. Vậy một vòng bắt đầu ở kích thước $s$ có nhiều nhất $s$ bước và kết thúc ở kích thước nhiều nhất $s^{2^s} \le 2^{2^{2s}}$. Một hạng thức bậc $d$ cần nhiều nhất $d - 1$ vòng, vì mọi redex có bậc ít nhất $2$. Vậy số bước nhiều nhất là tổng của $d - 1$ kích thước, mỗi kích thước là một lũy thừa kép của kích thước trước: một tháp lũy thừa có chiều cao tăng theo $d$.

Không chiến lược nào làm tốt hơn nhiều trên một số hạng thức. Viết $2 \uparrow\uparrow k$ cho tháp gồm $k$ số hai, với $2 \uparrow\uparrow 0 = 1$ và $2 \uparrow\uparrow (k + 1) = 2^{2 \uparrow\uparrow k}$. Hạng thức $T_k$ là $2\,2 \cdots 2$, với $k$ số, với phép áp dụng kết hợp về bên trái, mỗi số ở kiểu làm cho số tiếp theo khớp. Số cuối là $2_o$, và mỗi số khác là $2_A$ trong đó $A \to A$ là kiểu của số đứng sau nó. Khi đó $T_k$ có kiểu $N$ và kích thước $8k - 1$, và theo phép tính của Chương 1, trong đó $\overline{m}\,\overline{n}$ rút gọn về $\overline{n^m}$, dạng chuẩn tắc của nó là số của $2 \uparrow\uparrow k$, với $2 \cdot (2 \uparrow\uparrow k) + 3$ nút. Vì mỗi bước nhiều nhất bình phương kích thước, $t$ bước đạt tới kích thước nhiều nhất $(8k)^{2^t}$, nên mọi chiến lược cần
$$ t \ge 2 \uparrow\uparrow (k - 2) - \log_2 \log_2 (8k) $$ {#eq:stlc-tower-lower}
bước để đạt tới dạng chuẩn tắc. Hàm `Twos` của gói dựng $T_k$.

`ExampleWeakNormalize` chạy chiến lược của @alg:stlc-normalize và thứ tự chuẩn tắc trên $T_1$, $T_2$ và $T_3$. Nó in ra kiểu, kích thước, bậc, các bước của mỗi chiến lược, kích thước của dạng chuẩn tắc và số mà nó là số Church của:

```text
1 (o → o) → o → o 7 0 0 true 0 true 7 2
2 (o → o) → o → o 15 4 5 true 6 true 11 4
3 (o → o) → o → o 23 5 24 true 42 true 35 16
```

Bậc của $T_k$ là $k + 2$ với $k \ge 2$. Chiến lược của chứng minh mất $5$ và $24$ bước trên $T_2$ và $T_3$, và thứ tự chuẩn tắc mất $6$ và $42$. Hạng thức $T_4$ có dạng chuẩn tắc $\overline{65536}$, gồm $131075$ nút, mà chương trình không đạt tới trong giới hạn bộ nhớ của nó. Dạng chuẩn tắc của $T_5$ là số Church của $2^{65536}$, một số có $19729$ chữ số thập phân. @fig:stlc-tower vẽ sự tăng trưởng này.

::: figure fig:stlc-tower {fig=f7-stlc-tower width=0.9}
Các hạng thức $T_k = 2\,2 \cdots 2$ với $k$ số, cho $k = 1, \dots, 5$. Các cột cho thấy số chữ số thập phân của $2 \uparrow\uparrow k$, số mà $T_k$ rút gọn về, trên một thang lôgarit: $1, 1, 2, 5, 19729$. Hạng thức tăng thêm $8$ nút từ một $k$ sang giá trị tiếp theo. Các nhãn cho số bước của chiến lược của chứng minh và của thứ tự chuẩn tắc ở những chỗ chương trình đã tính được chúng.
:::

Vậy tính chuẩn hóa đúng, và nó không chỉ dẫn gì về chi phí của một phép tính. Hạng thức $T_6$ có $47$ nút, và dạng chuẩn tắc của nó, số Church của $2 \uparrow\uparrow 6 = 2^{2^{65536}}$, có nhiều nút hơn số nguyên tử trong vũ trụ quan sát được, khoảng $10^{80}$. Cận của @eq:stlc-tower-lower chỉ dùng kích thước của dạng chuẩn tắc, nên nó đúng với mọi chiến lược, và với tính chuẩn hóa mạnh của @sec:stlc-tait cũng vậy.

::: check chk:stlc-weak
1. Hãy tính bậc của các kiểu $o \to o \to o$, $(o \to o) \to o$ và $N_{o \to o}$.
2. Trong hạng thức $(\lambda x{:}o \to o.x\,y)(\lambda z{:}o.z)$, với $y : o$ trong ngữ cảnh, bước rút gọn tạo ra redex nào, và theo trường hợp nào của @lem:stlc-created? Bậc của nó là bao nhiêu?
3. Vì sao chứng minh của @thm:stlc-weak-normalization không chọn redex trái nhất có bậc lớn nhất?
:::
