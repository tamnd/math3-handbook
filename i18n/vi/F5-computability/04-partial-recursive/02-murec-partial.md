---
title: "Hàm đệ quy bộ phận"
source: content/F5-computability/04-partial-recursive/02-murec-partial.md
source_hash: "afe8ccac"
translator: agent
reviewed_by: ""
---

Các quy tắc của Chương 3 áp dụng được cho các hàm bộ phận như chúng vốn có, khi ta nói các kết quả xác định ở đâu. Với ký hiệu $\simeq$ của @def:rgm-partial-function, phép hợp và phép đệ quy nguyên thủy có dạng
$$ h(x) \simeq g(f_1(x), \dots, f_l(x)), \qquad h(x, 0) \simeq f(x), \quad h(x, y + 1) \simeq g(x, y, h(x, y)). $$ {#eq:murec-rules}

::: proposition prop:murec-composition-partial (Miền xác định của các quy tắc)
Cho $f$, $g$, $f_1, \dots, f_l$ là các hàm bộ phận với số đối số thích hợp.

1. Hàm hợp $h = g \circ (f_1, \dots, f_l)$ xác định tại $x$ khi và chỉ khi mọi $f_i(x)$ đều xác định và $g$ xác định tại $(f_1(x), \dots, f_l(x))$.
2. Phép đệ quy $h = \operatorname{Rec}(f, g)$ xác định tại $(x, y)$ khi và chỉ khi $f(x)$ xác định và $g(x, z, h(x, z))$ xác định với mọi $z < y$. Khi đó $h(x, z)$ xác định với mọi $z \le y$: miền xác định của $h(x, \cdot)$ là một đoạn đầu của $\mathbb{N}$.
3. Phép cực tiểu hóa $h(x) = \mu y \, [\, f(x, y) = 0 \,]$ xác định tại $x$ khi và chỉ khi có một $y$ với $f(x, y) = 0$ và $f(x, z)$ xác định với mọi $z < y$.
:::

::: proof
Phần 1 là ý nghĩa của $\simeq$ cho một hàm hợp. Với phần 2, quy nạp theo $y$: $h(x, 0) \simeq f(x)$ xác định khi $f(x)$ xác định, và $h(x, y + 1)$ xác định khi $h(x, y)$ xác định và $g$ xác định tại $(x, y, h(x, y))$. Phần 3 là @def:murec-minimization.
:::

::: lean prop:murec-composition-partial
:::

Trong phần 1, hàm hợp không xác định khi một $f_i(x)$ nào đó không xác định, ngay cả khi $g$ không dùng đối số đó: $\operatorname{zero}(f(x))$ không xác định ở nơi $f$ không xác định. Đây là quy tắc mà một chương trình tuân theo. Nó tính mọi đối số trước khi gọi $g$, như macro của @prop:rgm-macro làm.

::: definition def:murec-partial-recursive (Hàm đệ quy bộ phận)
Các **hàm đệ quy bộ phận** là các hàm bộ phận $\mathbb{N}^k \rightharpoonup \mathbb{N}$, với $k \ge 1$, thuộc lớp nhỏ nhất chứa các hàm ban đầu $\operatorname{zero}$, $\operatorname{succ}$ và $\operatorname{proj}^k_i$ của @def:prec-initial và đóng dưới phép hợp, phép đệ quy nguyên thủy và phép cực tiểu hóa. Các miền xác định là các miền của @prop:murec-composition-partial.
:::

::: lean def:murec-partial-recursive
:::

Như ở Chương 3, một hàm là đệ quy bộ phận khi và chỉ khi có một hạng thức biểu thị nó. Các hạng thức là các hạng thức của Chương 3 cùng với một quy tắc nữa, $\operatorname{Mu}(f)$, cho $\mu y \, [\, f(x, y) = 0 \,]$, trong đó $f$ có $k + 1 \ge 2$ đối số. Phép đệ quy hằng $\operatorname{Rec}(a, g)$ của Chương 3 là không cần thiết. Vì $\operatorname{zero}$ và các phép chiếu nhận ít nhất một đối số, một phép đệ quy theo một đối số có thể mang thêm một đối số thứ nhất giả, như hạng thức cho $\operatorname{pred}$ trong gói `mu` làm.

::: definition def:murec-total-recursive (Hàm đệ quy toàn phần)
Một **hàm đệ quy toàn phần** là một hàm đệ quy bộ phận toàn phần. Một vị từ là *đệ quy* khi hàm chỉ thị của nó là đệ quy toàn phần.
:::

::: lean def:murec-total-recursive
:::

Nhiều sách nói *hàm đệ quy* thay cho hàm đệ quy toàn phần, và *tập đệ quy* cho một tập có hàm chỉ thị đệ quy. Mọi hàm đệ quy nguyên thủy đều là đệ quy toàn phần, vì các quy tắc của Chương 3 nằm trong các quy tắc ở đây. Hàm Ackermann-Péter là đệ quy toàn phần nhờ phép tìm kiếm ở cuối @sec:murec-minimization, và không đệ quy nguyên thủy. Vậy các hàm đệ quy toàn phần tạo thành một lớp lớn hơn.

## Ví dụ

::: proposition prop:murec-inverse (Hàm ngược của một hàm tăng)
Cho $f \colon \mathbb{N} \to \mathbb{N}$ là đệ quy toàn phần và tăng ngặt.

1. Hàm bộ phận $f^{-1}(y) = \mu x \, [\, f(x) = y \,]$ là đệ quy bộ phận. Nó xác định đúng trên tập giá trị của $f$, và ở đó $f(f^{-1}(y)) = y$.
2. Tập giá trị của $f$ là một tập đệ quy. Nếu $f$ đệ quy nguyên thủy thì tập giá trị là một tập đệ quy nguyên thủy.
:::

::: proof
1. Hàm $(y, x) \mapsto |f(x) - y|$ là đệ quy toàn phần, và $f^{-1}$ là phép cực tiểu hóa của nó. Một hàm $f$ tăng ngặt là đơn ánh, nên $f^{-1}(y)$ là số $x$ duy nhất với $f(x) = y$ khi có số đó, và không xác định trong trường hợp ngược lại.
2. Một hàm $f$ tăng ngặt thỏa mãn $f(x) \ge x$, bằng quy nạp theo $x$. Vậy $f(x) \ge y$ với $x = y$, và phép tìm kiếm $g(y) = \mu x \, [\, f(x) \ge y \,]$ dừng tại một $x \le y$ nào đó. Khi đó $y$ thuộc tập giá trị của $f$ khi và chỉ khi $f(g(y)) = y$, vì $f(x) < y$ với $x < g(y)$ và $f(x) > f(g(y))$ với $x > g(y)$. Phép tìm kiếm bị chặn bởi $y$, nên với $f$ đệ quy nguyên thủy nó là cực tiểu hóa bị chặn của @def:prec-bounded-minimization, và phép thử là đệ quy nguyên thủy.
:::

::: lean prop:murec-inverse
:::

Với $f(x) = x^2$ điều này cho căn bậc hai chính xác trên các số chính phương. Với $f(n) = p_n$, số nguyên tố thứ $n$ của @prop:prec-nth-prime, nó cho chỉ số của một số nguyên tố, $\mu n \, [\, p_n = y \,]$, xác định trên các số nguyên tố.

Ví dụ tiếp theo cho thấy một hàm đệ quy bộ phận mà chưa ai tính được bằng tay. Giả thuyết Goldbach nói rằng mọi số chẵn $2n \ge 4$ là tổng của hai số nguyên tố. Cho
$$ \gamma(x) = \mu n \, [\, n \ge 2 \text{ và } 2n \text{ không là tổng của hai số nguyên tố} \,]. $$ {#eq:murec-goldbach}
Vị từ trong ngoặc là đệ quy nguyên thủy, với các lượng từ bị chặn bởi $2n$. Vậy $\gamma$ là đệ quy bộ phận. Nó không phụ thuộc vào $x$: hoặc nó là hàm hằng có giá trị $n$, trong đó $2n$ là phản ví dụ nhỏ nhất, hoặc nó là hàm rỗng, như giả thuyết khẳng định. Cả hai đều đệ quy bộ phận, và không ai biết $\gamma$ là hàm nào. Một định nghĩa bằng một phép tìm kiếm cho ta biết rằng một hàm là đệ quy bộ phận. Nó không cho ta biết miền xác định của hàm.

## Tính giá trị với một ngân sách

Một hạng thức có $\mu$ không thể được tính giá trị chỉ bằng phép đệ quy của @alg:prec-eval, vì việc tính giá trị có thể chạy mãi. Bộ tính giá trị của gói mang theo một ngân sách các lời gọi. Khi hết ngân sách, nó báo “chưa xác định”: giá trị có thể không xác định, hoặc có thể cần một ngân sách lớn hơn, và không ngân sách nào phân biệt được hai trường hợp này.

::: algorithm alg:murec-eval (Tính giá trị một hạng thức đệ quy bộ phận với một ngân sách)
Đầu vào: một hạng thức $t$ có $k$ đối số, $x \in \mathbb{N}^k$ và một ngân sách $b$. Đầu ra: $t(x)$, hoặc “chưa xác định”.

1. nếu $b = 0$, báo “chưa xác định”; nếu không thì lấy $1$ khỏi $b$
2. với một hàm ban đầu, một phép hợp hay một phép đệ quy, làm như @alg:prec-eval, và chuyển “chưa xác định” lên ngay khi một phần báo nó
3. với $\operatorname{Mu}(f)$: với $y = 0, 1, 2, \dots$ tính $f(x, y)$ với phần còn lại của $b$; chuyển “chưa xác định” lên, và trả về số $y$ đầu tiên có giá trị $0$
:::

```go file=examples/F5/mu/mu.go region=eval
// Eval returns t(x) when the evaluation needs at most *budget calls, one
// for each application of an initial function or a rule, and takes the calls
// from *budget. It returns ok = false, "undefined so far", when the budget
// runs out; the value is then undefined or needs a larger budget.
func (t *Term) Eval(budget *int, x ...int) (v int, ok bool) {
    if *budget == 0 {
        return 0, false
    }
    *budget--
    switch t.Kind {
    case KZero:
        return 0, true
    case KSucc:
        return x[0] + 1, true
    case KProj:
        return x[t.I-1], true
    case KComp:
        ys := make([]int, len(t.Sub)-1)
        for j, f := range t.Sub[1:] {
            if ys[j], ok = f.Eval(budget, x...); !ok {
                return 0, false
            }
        }
        return t.Sub[0].Eval(budget, ys...)
    case KRec:
        k := len(x) - 1
        h, ok := t.Sub[0].Eval(budget, x[:k]...)
        for y := 0; ok && y < x[k]; y++ {
            h, ok = t.Sub[1].Eval(budget, append(append([]int{}, x[:k]...), y, h)...)
        }
        return h, ok
    default: // KMu: try y = 0, 1, 2, ... in turn
        for y := 0; ; y++ {
            v, ok := t.Sub[0].Eval(budget, append(append([]int{}, x...), y)...)
            if !ok {
                return 0, false
            }
            if v == 0 {
                return y, true
            }
        }
    }
}
```

Mỗi lời gọi lấy một đơn vị của ngân sách, nên vòng lặp của bước 3 kết thúc: hoặc một $f(x, y)$ nào đó bằng $0$, hoặc hết ngân sách. Nếu $t(x)$ xác định thì có một ngân sách đủ lớn, cụ thể là số lời gọi mà việc tính giá trị thực hiện. Nếu $t(x)$ không xác định thì mọi ngân sách đều cạn. Vậy tập các $(x, b)$ mà bộ tính giá trị trả về một giá trị là quyết định được, và $t(x)$ xác định khi và chỉ khi có một $b$ nào đó thuộc tập này. Chương 8 biến dạng này, “xác định khi một phép tìm kiếm nào đó thành công”, thành một lớp các tập.

Căn bậc hai nguyên của @fig:murec-search, $\operatorname{Mu}(\operatorname{sq})$ với $\operatorname{sq}(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$ được xây dựng từ phép cộng, phép nhân và $\mathbin{\dot -}$, cho $3$ tại $x = 10$ với một ngân sách $604$ lời gọi, và báo “chưa xác định” với $603$. Hạng thức $\operatorname{Mu}(\operatorname{succ} \circ \operatorname{proj}^2_1)$, cho $\mu y \, [\, x + 1 = 0 \,]$, báo “chưa xác định” với mọi ngân sách.

::: check chk:murec-partial
1. Cho $f$ không xác định ở mọi nơi. $\operatorname{proj}^2_1(x, f(x))$ và $\operatorname{Rec}(\operatorname{proj}^1_1, f')(x, y)$ xác định ở đâu, trong đó $f'(x, z, w) \simeq f(w)$?
2. Dùng @prop:murec-inverse để quyết định xem $50$ có phải là một giá trị của $x \mapsto x^2 + 1$ không.
3. Vì sao không ngân sách nào phân biệt được “không xác định” với “cần thêm lời gọi”?
:::
