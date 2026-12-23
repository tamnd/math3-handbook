---
title: "Đệ quy nguyên thủy"
source: content/F5-computability/03-primitive-recursion/02-prec-recursion.md
source_hash: "59edc9a5"
translator: agent
reviewed_by: ""
---

F1 định nghĩa các dãy bằng một giá trị đầu và một quy tắc cho mỗi giá trị từ giá trị trước nó (@prop:recursion-unique). Đệ quy nguyên thủy là định nghĩa đó với một tham số $x$ được mang theo, và với giá trị đầu và quy tắc được lấy từ lớp.

::: definition def:prec-primitive-recursion (Đệ quy nguyên thủy)
Cho $k \ge 1$, $f \colon \mathbb{N}^k \to \mathbb{N}$ và $g \colon \mathbb{N}^{k + 2} \to \mathbb{N}$. Hàm $h = \operatorname{Rec}(f, g) \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ được định nghĩa bằng **đệ quy nguyên thủy** từ $f$ và $g$ được cho bởi
$$ h(x, 0) = f(x), \qquad h(x, y + 1) = g(x, y, h(x, y)). $$ {#eq:prec-schema}
Với một số $a$ và $g \colon \mathbb{N}^2 \to \mathbb{N}$, hàm $h = \operatorname{Rec}(a, g) \colon \mathbb{N} \to \mathbb{N}$ được cho bởi $h(0) = a$ và $h(y + 1) = g(y, h(y))$.
:::

::: lean def:prec-primitive-recursion
:::

Với mỗi $x$ cố định, dãy $y \mapsto h(x, y)$ được định nghĩa bằng một giá trị đầu và một quy tắc, nên @prop:recursion-unique cho thấy có nhiều nhất một hàm thỏa @eq:prec-schema. Có một hàm như vậy: tính $h(x, 0)$, rồi $h(x, 1)$, và cứ thế cho tới $h(x, y)$, và lấy giá trị cuối làm $h(x, y)$. Vòng lặp này là thuật toán của lược đồ. @fig:prec-schema chạy nó cho phép nhân được định nghĩa dưới đây.

::: figure fig:prec-schema {fig=f5-prec-schema width=1.0}
Lược đồ @eq:prec-schema dưới dạng một vòng lặp, với $h = \operatorname{mult}$ và $x = 3$. Giá trị đầu $f(x) = 0$ cho $h(3, 0)$, và mỗi mũi tên áp dụng bước $g(x, y, \cdot)$ một lần, tức là cộng thêm $x$. Sau $y = 4$ mũi tên, vòng lặp giữ $h(3, 4) = 12$. Số mũi tên là đối số cuối, đã biết trước khi vòng lặp bắt đầu.
:::

::: definition def:prec-primitive-recursive (Hàm đệ quy nguyên thủy)
**Các hàm đệ quy nguyên thủy** tạo thành lớp hàm nhỏ nhất chứa các hàm ban đầu của @def:prec-initial và đóng dưới phép hợp và dưới phép đệ quy nguyên thủy theo cả hai dạng của @def:prec-primitive-recursion.
:::

::: lean def:prec-primitive-recursive
:::

“Nhỏ nhất” có nghĩa là: một hàm là đệ quy nguyên thủy đúng khi có một hạng thức được xây dựng từ $\operatorname{zero}$, $\operatorname{succ}$, các phép chiếu, phép hợp và hai dạng của $\operatorname{Rec}$ biểu thị nó. Tập các hàm mà các hạng thức biểu thị chứa các hàm ban đầu và đóng dưới các quy tắc, và mọi lớp có các tính chất này đều chứa nó. Để chứng minh rằng mọi hàm đệ quy nguyên thủy có một tính chất, chỉ cần chứng tỏ rằng các hàm ban đầu có tính chất đó và các quy tắc giữ nó. Đây là *quy nạp theo hạng thức*, và phần lớn các chứng minh của chương này dùng nó.

## Số học

::: proposition prop:prec-arithmetic (Số học là đệ quy nguyên thủy)
Các hàm $x + y$, $x \cdot y$, $x^y$ với $x^0 = 1$, và $x!$ là đệ quy nguyên thủy. Hàm đứng trước $\operatorname{pred}(x) = x \mathbin{\dot -} 1$ và phép trừ cắt cụt $x \mathbin{\dot -} y$, bằng $x - y$ nếu $x \ge y$ và bằng $0$ trong trường hợp ngược lại, cũng là đệ quy nguyên thủy. Hàm dấu $\operatorname{sg}(x)$, bằng $0$ khi $x = 0$ và bằng $1$ trong trường hợp ngược lại, và các hàm $\overline{\operatorname{sg}}(x) = 1 \mathbin{\dot -} \operatorname{sg}(x)$, $|x - y|$, $\min(x, y)$ và $\max(x, y)$ cũng vậy.
:::

::: proof
Ta đưa ra một phép đệ quy cho mỗi hàm, với bước được viết qua các hàm đã xét. Các phép chiếu lấy ra các đối số được để ngầm, như đã quy ước trong @sec:prec-initial.

- $\operatorname{add}(x, 0) = x$ và $\operatorname{add}(x, y + 1) = \operatorname{succ}(\operatorname{add}(x, y))$. Dưới dạng hạng thức, $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$.
- $\operatorname{mult}(x, 0) = 0$ và $\operatorname{mult}(x, y + 1) = \operatorname{add}(\operatorname{mult}(x, y), x)$, nên $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$.
- $\operatorname{pow}(x, 0) = 1$ và $\operatorname{pow}(x, y + 1) = \operatorname{mult}(\operatorname{pow}(x, y), x)$.
- $0! = 1$ và $(y + 1)! = \operatorname{mult}(y + 1, y!)$, nên $y \mapsto y! = \operatorname{Rec}(1, \operatorname{mult} \circ (\operatorname{succ} \circ \operatorname{proj}^2_1, \operatorname{proj}^2_2))$.
- $\operatorname{pred}(0) = 0$ và $\operatorname{pred}(y + 1) = y$, nên $\operatorname{pred} = \operatorname{Rec}(0, \operatorname{proj}^2_1)$.
- $x \mathbin{\dot -} 0 = x$ và $x \mathbin{\dot -} (y + 1) = \operatorname{pred}(x \mathbin{\dot -} y)$.
- $\operatorname{sg}(0) = 0$ và $\operatorname{sg}(y + 1) = 1$, một phép đệ quy có bước là hằng $1$. Khi đó $\overline{\operatorname{sg}}(x) = 1 \mathbin{\dot -} \operatorname{sg}(x)$ là một hàm hợp.
- $|x - y| = (x \mathbin{\dot -} y) + (y \mathbin{\dot -} x)$, $\min(x, y) = x \mathbin{\dot -} (x \mathbin{\dot -} y)$ và $\max(x, y) = x + (y \mathbin{\dot -} x)$ là các hàm hợp.

Mỗi đẳng thức đúng theo định nghĩa của hàm ở vế trái, chẳng hạn $x \mathbin{\dot -} (y + 1) = (x \mathbin{\dot -} y) \mathbin{\dot -} 1$. Theo @prop:recursion-unique, phép đệ quy định nghĩa hàm đó.
:::

::: lean prop:prec-arithmetic
:::

Một hạng thức là một cây, và @fig:prec-tree vẽ hạng thức của $\operatorname{mult}$. Các nút trong của nó là các quy tắc, và các lá của nó là các hàm ban đầu. Cùng một hàm có các hạng thức khác; chẳng hạn $\operatorname{mult} \circ (\operatorname{proj}^2_2, \operatorname{proj}^2_1)$ cũng biểu thị $x \cdot y$, theo luật giao hoán, nhưng nó tính theo một cách khác.

::: figure fig:prec-tree {fig=f5-prec-tree width=1.0}
Hạng thức $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_1))$ dưới dạng một cây, với số ngôi của mỗi nút quy tắc trong ngoặc. Cây con $\operatorname{add} = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{succ} \circ \operatorname{proj}^3_3)$ có $5$ nút và cả cây có $10$ nút. Một nút hợp liệt kê $g$ trước rồi tới $f_1, \dots, f_l$.
:::

## Tính giá trị

Một hạng thức là một chương trình, và việc tính giá trị của nó là một phép duyệt đệ quy trên cây.

::: algorithm alg:prec-eval (Tính giá trị một hạng thức)
Đầu vào: một hạng thức đúng dạng $t$ có số ngôi $k$, và $x \in \mathbb{N}^k$. Đầu ra: giá trị $t(x)$.

1. nếu $t = \operatorname{zero}$, trả về $0$; nếu $t = \operatorname{succ}$, trả về $x_1 + 1$; nếu $t = \operatorname{proj}^k_i$, trả về $x_i$
2. nếu $t = g \circ (f_1, \dots, f_l)$: với $j = 1, \dots, l$ đặt $y_j \leftarrow \operatorname{Eval}(f_j, x)$; trả về $\operatorname{Eval}(g, y_1, \dots, y_l)$
3. nếu $t = \operatorname{Rec}(f, g)$ và $x = (x', y)$: đặt $v \leftarrow \operatorname{Eval}(f, x')$; với $i = 0, 1, \dots, y - 1$ đặt $v \leftarrow \operatorname{Eval}(g, x', i, v)$; trả về $v$
4. nếu $t = \operatorname{Rec}(a, g)$ và $x = (y)$: đặt $v \leftarrow a$; với $i = 0, 1, \dots, y - 1$ đặt $v \leftarrow \operatorname{Eval}(g, i, v)$; trả về $v$
:::

Phương thức `Eval` của gói thực hiện điều này. Nó đếm các lời gọi của chính nó, mỗi lời gọi cho một nút mà nó thăm, để đo được chi phí của một hạng thức:

```go file=examples/F5/prec/prec.go region=eval
// Eval returns t(x) and adds to *calls the number of applications of
// initial functions and of rules that the evaluation makes, one for each
// call of eval. The recursion runs as a loop that counts y up from 0.
func (t *Term) Eval(calls *int, x ...int) int {
    *calls++
    switch t.Kind {
    case KZero:
        return 0
    case KSucc:
        return x[0] + 1
    case KProj:
        return x[t.I-1]
    case KComp:
        ys := make([]int, len(t.Sub)-1)
        for j, f := range t.Sub[1:] {
            ys[j] = f.Eval(calls, x...)
        }
        return t.Sub[0].Eval(calls, ys...)
    case KRec:
        k := len(x) - 1
        h := t.Sub[0].Eval(calls, x[:k]...)
        for y := 0; y < x[k]; y++ {
            h = t.Sub[1].Eval(calls, append(append([]int{}, x[:k]...), y, h)...)
        }
        return h
    default: // KRec0
        h := t.A
        for y := 0; y < x[0]; y++ {
            h = t.Sub[0].Eval(calls, y, h)
        }
        return h
    }
}
```

Trên $\operatorname{add}(x, y)$, phép duyệt thực hiện $3y + 2$ lời gọi: một cho gốc, một cho $\operatorname{proj}^1_1$, và ba cho mỗi lượt của vòng lặp, cho phép hợp, phép chiếu và hàm kế tiếp. Trên $\operatorname{mult}(x, y)$ nó thực hiện $2 + y(3x + 5)$ lời gọi, vì lượt $i$ tốn ba lời gọi rồi một phép cộng với đối số cuối $x$. Vậy $\operatorname{mult}(3, 4)$ tốn $58$ lời gọi và $\operatorname{mult}(2, 3)$ tốn $35$. Giai thừa $4! = 24$ tốn $178$ lời gọi. Các hạng thức của mục này tính bằng cách đếm từng đơn vị, như các chương trình thanh ghi, và chi phí tăng theo các giá trị.

::: theorem thm:prec-computable (Các hàm đệ quy nguyên thủy tính được) {lean="none: chứng minh cần các chương trình thanh ghi cho các hàm cơ sở và các quy tắc, mà thư viện này chưa phát biểu"}
Mọi hàm đệ quy nguyên thủy đều toàn phần và tính được bởi một chương trình thanh ghi.
:::

::: proof
Bằng quy nạp theo hạng thức. Các hàm ban đầu là toàn phần, và mỗi hàm được tính bởi một chương trình thanh ghi ngắn. Chương trình cho $\operatorname{zero}$ dừng ngay, một chương trình cho $\operatorname{succ}$ chuyển $R_1$ vào $R_0$ và cộng thêm $1$, và một chương trình cho $\operatorname{proj}^k_i$ chuyển $R_i$ vào $R_0$.

Một hàm hợp $g \circ (f_1, \dots, f_l)$ của các hàm toàn phần tính được là toàn phần, và nó tính được theo @prop:rgm-macro.

Cho $h = \operatorname{Rec}(f, g)$ với $f$ và $g$ toàn phần và được tính bởi các chương trình $F$ và $G$. Hàm $h$ là toàn phần: với mỗi $x$, quy nạp theo $y$ cho thấy $h(x, y)$ được xác định. Lấy ba thanh ghi mới $c$, $d$ và $e$. Chương trình macro trước hết đặt $R_c \leftarrow F(R_1, \dots, R_k)$, $R_d \leftarrow 0$ và $R_e \leftarrow R_{k + 1}$. Rồi nó chạy một vòng lặp: nếu $R_e = 0$ thì rời vòng lặp; ngược lại trừ $1$ khỏi $R_e$, đặt $R_c \leftarrow G(R_1, \dots, R_k, R_d, R_c)$, cộng $1$ vào $R_d$, và quay lại. Sau vòng lặp nó đặt $R_0 \leftarrow R_c$ và dừng. Phép thử và phép trừ là một lệnh $\mathrm{dec}(e, \cdot)$. Bằng quy nạp theo các lượt, sau lượt $i$ thanh ghi $R_c$ chứa $h(x, i)$ và $R_d$ chứa $i$, và vòng lặp chạy $y$ lượt. Vậy chương trình dừng với $h(x, y)$ trong $R_0$, và @prop:rgm-macro biến nó thành một chương trình thanh ghi. Dạng $\operatorname{Rec}(a, g)$ cũng vậy, với $R_c \leftarrow a$ lúc bắt đầu.
:::

Mọi hàm đệ quy nguyên thủy đều toàn phần vì số lượt của vòng lặp của một phép đệ quy đã biết khi nó bắt đầu. Đây là tính chất mà các chương trình thanh ghi của Chương 1 không có: một vòng lặp với $\mathrm{dec}$ và một bước nhảy có thể chạy mãi mãi.

::: check chk:prec-recursion
1. Viết $\operatorname{pow}$ dưới dạng một hạng thức, theo kiểu của hạng thức cho $\operatorname{mult}$.
2. Cho $h = \operatorname{Rec}(\operatorname{proj}^1_1, \operatorname{mult} \circ (\operatorname{proj}^3_3, \operatorname{proj}^3_3))$. Tính $h(2, 0)$, $h(2, 1)$, $h(2, 2)$ và $h(2, 3)$, và đưa ra một công thức cho $h(x, y)$.
3. @alg:prec-eval thực hiện bao nhiêu lời gọi trên $\operatorname{add}(5, 4)$, và trên $\operatorname{add}(4, 5)$?
:::
