---
title: "Phép chia nhiều biến"
source: content/A7-commutative-algebra/13-groebner-bases/03-grob-division.md
source_hash: "4f2f0f56"
translator: agent
reviewed_by: ""
---

Cố định một thứ tự đơn thức trên $P$. Ví dụ mở đầu trở thành một định lý và một thuật toán.

::: theorem thm:grob-division (Phép chia nhiều biến)
Cho $f \in P$, và cho $f_1, \dots, f_s$ là các đa thức khác không trong $P$, với $s \ge 0$. Khi đó có $q_1, \dots, q_s, r \in P$ với
$$ f = q_1 f_1 + \dots + q_s f_s + r $$ {#eq:grob-division}
sao cho

1. không hạng tử nào của $r$ chia hết cho đơn thức nào trong $\mathrm{LM}(f_1), \dots, \mathrm{LM}(f_s)$;
2. $\mathrm{LM}(q_i f_i) \le \mathrm{LM}(f)$ với mọi $i$ mà $q_i \ne 0$, và $\mathrm{LM}(r) \le \mathrm{LM}(f)$ nếu $r \ne 0$.
:::

::: proof
Ta duy trì các đa thức $p, q_1, \dots, q_s, r$ với
$$ f = p + q_1 f_1 + \dots + q_s f_s + r . $$ {#eq:grob-invariant}
Lúc đầu $p = f$ và các đa thức khác bằng $0$. Chừng nào $p \ne 0$, ta thực hiện một bước.

- Nếu có một $\mathrm{LM}(f_i)$ chia hết $\mathrm{LM}(p)$, lấy $i$ đầu tiên như vậy và đặt $t = \mathrm{LT}(p)/\mathrm{LT}(f_i)$. Thay $p$ bằng $p - t f_i$ và $q_i$ bằng $q_i + t$.
- Nếu không, thay $p$ bằng $p - \mathrm{LT}(p)$ và $r$ bằng $r + \mathrm{LT}(p)$.

Cả hai loại bước đều bảo toàn @eq:grob-invariant. Trong loại thứ nhất, $\mathrm{LT}(t f_i) = \mathrm{LT}(p)$, nên các hạng tử cao nhất triệt tiêu nhau. Vậy trong cả hai trường hợp, $p$ mới bằng $0$ hoặc có đơn thức cao nhất nhỏ hơn. Theo @prop:grob-well-ordered, dãy giảm này dừng, và nó chỉ dừng khi $p = 0$. Điều này cho @eq:grob-division.

Tính chất 1 đúng vì mọi hạng tử được đưa vào $r$ đã qua phép kiểm tra. Với tính chất 2, ta luôn có $\mathrm{LM}(p) \le \mathrm{LM}(f)$. Vậy mọi hạng tử của $r$ có đơn thức không vượt quá $\mathrm{LM}(f)$. Ngoài ra, $q_i f_i$ là một tổng các đa thức $t f_i$ với $\mathrm{LM}(t f_i) = \mathrm{LM}(p) \le \mathrm{LM}(f)$, trong đó $p$ là đa thức ở bước ấy.
:::

::: lean thm:grob-division
:::

Thủ tục trong chứng minh là **thuật toán chia nhiều biến**. Ta gọi $q_1, \dots, q_s$ là các thương và $r$ là *phần dư* của phép chia cho danh sách $f_1, \dots, f_s$. Nếu $f = 0$, không có bước nào, và mọi thương cùng phần dư đều bằng $0$. Với $n = 1$ và $s = 1$, đây là phép chia thông thường.

Chẳng hạn, ta chia $f = x^3 + 2xy + y$ cho $f_1 = x^2 - y$ và $f_2 = xy - 1$ theo lex. @fig:grob-division cho thấy bốn bước. Kết quả là
$$ x^3 + 2xy + y = x(x^2 - y) + 3(xy - 1) + (y + 3) . $$ {#eq:grob-division-run}

::: figure fig:grob-division {fig=a7-grob-division width=0.9}
Phép chia $x^3 + 2xy + y$ cho $x^2 - y$ và $xy - 1$ theo lex. Mỗi hàng cho thấy phần còn lại, và mũi tên cho thấy hạng tử cao nhất của nó đi đâu: vào thương thứ nhất, vào thương thứ hai, hay vào phần dư.
:::

::: algorithm alg:grob-divide (Phép chia nhiều biến)
Đầu vào: một đa thức `f` và một danh sách `fs` các đa thức khác không với hệ số hữu tỉ, mỗi đa thức được sắp với đơn thức lớn nhất đứng đầu theo thứ tự `o`. Đầu ra: các thương và phần dư của @thm:grob-division.

```go file=examples/A7/groebner/groebner.go region=divide
// Divide returns the quotients and the remainder of f on division by fs.
// It tries the divisors in the order of the list, and none of them is 0.
func (o Order) Divide(f Poly, fs []Poly) (q []Poly, r Poly) {
    q = make([]Poly, len(fs))
    for len(f) > 0 {
        lead, i := f[0], 0
        for i < len(fs) && !divides(fs[i][0].E, lead.E) {
            i++
        }
        if i == len(fs) {
            r, f = append(r, lead), f[1:]
            continue
        }
        t := quo(lead, fs[i][0])
        q[i] = append(q[i], t)
        f = o.sub(f, t, fs[i])
    }
    return q, r
}
```
:::

Phần dư phụ thuộc vào thứ tự của các đa thức chia, như @eq:grob-first và @eq:grob-second cho thấy. Nó cũng không phải là một phép kiểm tra tính thuộc iđêan: $x - y$ nằm trong $(xy - 1, y^2 - 1)$ và là phần dư của chính nó. Chỉ một chiều là đúng. Nếu phần dư bằng $0$, thì @eq:grob-division cho thấy $f$ nằm trong $(f_1, \dots, f_s)$. Nó thậm chí còn cho nhiều hơn, đó là một cận cho các tích.

Một *biểu diễn chuẩn* của $f \ne 0$ theo các $g_1, \dots, g_s$ khác không là một đẳng thức $f = h_1 g_1 + \dots + h_s g_s$ với $\mathrm{LM}(h_i g_i) \le \mathrm{LM}(f)$ mỗi khi $h_i \ne 0$. Với $f = 0$, ta lấy mọi $h_i = 0$. Vậy phần dư $0$ cho một biểu diễn chuẩn. Trong @eq:grob-hidden, các tích có đơn thức cao nhất $xy^2 > x$, nên đẳng thức đó không phải là một biểu diễn chuẩn của $x - y$.

::: check chk:grob-division
1. Chia $x^3 + 2xy + y$ cho $xy - 1$ và $x^2 - y$, theo thứ tự này, với lex.
2. Chia $x^2$ cho $x - y$ và $x - z$ theo lex, với cả hai thứ tự của danh sách.
3. Nội dung của @thm:grob-division là gì khi $s = 0$, và khi một $f_i$ là hằng số?
:::
