---
title: "Tính toán"
source: content/F9-forcing/01-models-absoluteness/09-absm-computing.md
source_hash: "5ebaf4a7"
translator: agent
reviewed_by: ""
---

Một chương trình có thể tìm ra 16 tập biết những gì. Ta gán số cho các tập, tính giá trị các công thức trong chúng, và kiểm tra từng tiên đề.

## Các tập dưới dạng số

Mã Ackermann của F3 cho mỗi tập hữu hạn di truyền $x$ một số tự nhiên $c(x)$ (@thm:zfc-ackermann). Mã của $x$ là tổng các $2^{c(y)}$ với $y \in x$. Vậy $y \in x$ khi và chỉ khi bit $c(y)$ của $c(x)$ là 1. Các mã đầu tiên là
$$ c(0) = 0, \quad c(1) = 2^0 = 1, \quad c(\{1\}) = 2^1 = 2, \quad c(2) = 2^0 + 2^1 = 3 , $$
và các mã từ 0 đến 15 là 16 phần tử của $V_4$. Vậy $V_4$ có mã $2^{16} - 1 = 65535$. @fig:absm-codes cho thấy quan hệ $\in$ trên các mã này. Chẳng hạn, $13 = 8 + 4 + 1$, nên tập có mã 13 có các phần tử với các mã 0, 2 và 3. Đây là tập $\{0, \{1\}, 2\}$.

::: figure fig:absm-codes {fig=f9-absm-codes width=0.95}
Các mã của 16 phần tử của $V_4$, xếp thành hàng theo hạng. Một mũi tên đi từ $m$ đến $n$ nếu tập có mã $m$ là một phần tử của tập có mã $n$. Có 32 mũi tên, và mỗi mũi tên đi đến một hàng cao hơn. Ba mũi tên đi vào 13 được tô màu.
:::

Một tập $M$ các mã là bắc cầu nếu cùng với mỗi điểm, $M$ chứa mọi điểm mà từ đó có một mũi tên đi đến điểm ấy. Bản thân $M$ cũng được cho bởi một số, và các bit của số này là các phần tử của $M$. Chương trình duyệt mọi số nhỏ hơn $2^{16}$.

```go file=examples/F9/models/models.go region=transitive
var ts []uint64
size := uint64(1) << len(hfset.StageCodes(n)) // V_n has the codes 0, 1, 2, ... as members
for m := uint64(0); m < size; m++ {           // each subset of V_n
    if hfset.IsTransitive(m) {
        ts = append(ts, m)
    }
}
return ts
```

::: example ex:absm-transitive-subsets (Đếm các tập bắc cầu)
Số tập con bắc cầu của $V_1$, $V_2$, $V_3$ và $V_4$ lần lượt là 2, 3, 6 và 4131, kể cả tập rỗng. Với $V_3 = \{0, 1, \{1\}, 2\}$, ta dùng các mũi tên $0 \to 1$, $1 \to \{1\}$, $0 \to 2$ và $1 \to 2$. Các tập con bắc cầu là
$$ \emptyset, \quad \{0\}, \quad \{0, 1\}, \quad \{0, 1, \{1\}\}, \quad \{0, 1, 2\}, \quad V_3 . $$
Mã của chúng là 0, 1, 3, 7, 11 và 15. Trong $65536$ tập con của $V_4$, cứ khoảng mười sáu tập thì có một tập bắc cầu.
:::

## Một bộ tính giá trị cho các công thức

::: algorithm alg:absm-evaluate (Giá trị chân lý của một công thức trong một tập hữu hạn)
Đầu vào: một tập bắc cầu hữu hạn $M$, một công thức $\varphi$, và một bảng $a$ với một giá trị trong $M$ cho mỗi biến tự do của $\varphi$. Trong $\varphi$, không biến nào bị ràng buộc hai lần hoặc vừa tự do vừa bị ràng buộc. Đầu ra: giá trị chân lý của $\varphi^M$ tại $a$.

1. Nếu $\varphi$ là $x \in y$ hoặc $x = y$: tra $a(x)$ và $a(y)$ trong bảng, rồi so sánh.
2. Nếu $\varphi$ là $\neg \psi$ hoặc $\psi \wedge \chi$: tính giá trị của các phần và kết hợp các kết quả.
3. Nếu $\varphi$ là $\exists x \in y\ \psi$: đặt $S = a(y)$. Nếu $\varphi$ là $\exists x\, \psi$: đặt $S = M$.
4. Với mỗi $s \in S$:
   1. đặt $a(x) = s$, và tính giá trị của $\psi$;
   2. nếu kết quả là đúng, dừng với câu trả lời đúng.
5. Dừng với câu trả lời sai.
:::

Các phép nối khác và $\forall$ là các cách viết tắt. Trong chương trình, `m` là mã của $M$.

```go file=examples/F9/models/models.go region=evaluate
switch g := f.(type) {
case Member:
    *steps++
    return hfset.In(a[g.Left], a[g.Right])
case Equal:
    *steps++
    return a[g.Left] == a[g.Right]
case Not:
    return !Eval(m, g.F, a, steps)
case And:
    return Eval(m, g.F, a, steps) && Eval(m, g.G, a, steps)
case ExistsIn: // the values are the members of a[g.Bound] that are in m
    return search(m, a[g.Bound]&m, g.Var, g.F, a, steps)
case Exists: // the values are all members of m
    return search(m, m, g.Var, g.F, a, steps)
}
```

Dòng cho `ExistsIn` cho thấy @thm:absm-delta-zero hoạt động như thế nào. Nếu `m` là bắc cầu thì `a[g.Bound]&m` bằng `a[g.Bound]`. Vậy mô hình `m` không xuất hiện trong việc tính giá trị của một công thức $\Delta_0$.

::: example ex:absm-evaluate (Những tập nào trong 16 tập là cặp có thứ tự?)
Ta tính giá trị của công thức “$z$ là một cặp có thứ tự” cho từng phần tử trong 16 phần tử của $V_4$. Câu trả lời là đúng với các mã 2, 4, 10 và 12. Đó là các tập
$$ (0, 0) = \{1\}, \quad (1, 1) = \{\{1\}\}, \quad (0, 1) = \{1, 2\}, \quad (1, 0) = \{\{1\}, 2\} . $$
Chương trình tính hai lần, trong $V_4$ và trong tập bắc cầu nhỏ nhất chứa $z$, và nhận được cùng các câu trả lời. Chương trình dùng công thức bị chặn
$$ \exists u \in z\ \exists x \in u\ \exists v \in z\ \exists y \in v\ \exists p \in z\ \bigl( p = \{x\} \wedge \exists q \in z\ (q = \{x, y\} \wedge z = \{p, q\}) \bigr) . $$
Nó xét 1251 công thức nguyên tử trong cả 16 trường hợp gộp lại. Nếu ta thay bốn lượng từ đầu bằng $\exists x\, \exists y$, trong đó $x$ và $y$ chạy trên toàn bộ $V_4$, thì nó xét 8850 công thức nguyên tử.
:::

## Các tiên đề trong các tập hữu hạn

Chương trình tính giá trị chân lý của những tiên đề chỉ gồm một câu. Các tiên đề tách và thay thế có vô hạn trường hợp. Với một tập bắc cầu hữu hạn, ta vẫn quyết định được chúng.

::: proposition prop:absm-finite-models (Các tiên đề trong một tập bắc cầu hữu hạn)
Cho $M$ là một tập bắc cầu hữu hạn khác rỗng.

1. Với mỗi $x \in M$, có một công thức $\delta_x(v)$ không có tham số sao cho $x$ là phần tử $v$ duy nhất của $M$ với $\delta_x^M(v)$.
2. Tiên đề tách đúng trong $M$ khi và chỉ khi mỗi tập con của mỗi phần tử của $M$ thuộc $M$.
3. Các tiên đề cặp, tập lũy thừa và vô hạn sai trong $M$. Tiên đề thay thế chỉ đúng trong $M$ khi $M = \{0\}$.
:::

::: proof
*Phần 1.* Ta dùng đệ quy theo $\in$. Đặt $\delta_x(v)$ là công thức
$$ \forall u\ \Bigl( u \in v \leftrightarrow \bigvee_{y \in x} \delta_y(u) \Bigr) . $$
Phép tuyển này hữu hạn, vì $x$ hữu hạn. Trong $M$, công thức này nói rằng các phần tử của $v$ là các phần tử của $x$, nên $v = x$ theo tiên đề ngoại diên.

*Phần 2.* Một chiều nằm trong @prop:absm-axiom-tests. Với chiều kia, cho $s \subseteq A \in M$. Công thức $\bigvee_{y \in s} \delta_y(v)$ chọn ra $s$ từ $A$. Vậy $s \in M$ theo tiên đề tách.

*Phần 3.* Cho $a \in M$ có hạng lớn nhất. Không phần tử nào của $M$ chứa $a$, vì nếu có thì nó có hạng lớn hơn. Điều này bác bỏ tiên đề cặp cho $a, a$. Nó bác bỏ tiên đề tập lũy thừa cho $a$, vì tập $p$ của tiên đề này phải chứa chính $a$. Một tập quy nạp trong $M$ sẽ phải vô hạn. Nếu $M \ne \{0\}$, ta xét một phần tử của $M$ có hạng nhỏ nhất trong các phần tử khác rỗng. Nó chỉ có phần tử $0$, nên $1 \in M$. Trường hợp của tiên đề thay thế cho tập $1 = \{0\}$ và công thức $\delta_a(y)$ đòi hỏi một $B \in M$ với $a \in B$, và nó sai. Trong $M = \{0\}$ không có $x \in A$ nào để thay, và tiên đề thay thế đúng.
:::

Bảng sau cho thấy các tiên đề khác với các tập con bắc cầu khác rỗng của $V_3$, và với $V_4$. Dấu $\bullet$ nghĩa là đúng, và dấu gạch nghĩa là sai.

| $M$ | mã | tách | hợp | thay thế | chọn |
|---|---|---|---|---|---|
| $\{0\}$ | 1 | $\bullet$ | $\bullet$ | $\bullet$ | $\bullet$ |
| $\{0, 1\}$ | 3 | $\bullet$ | $\bullet$ | - | $\bullet$ |
| $\{0, 1, \{1\}\}$ | 7 | $\bullet$ | $\bullet$ | - | - |
| $\{0, 1, 2\}$ | 11 | - | $\bullet$ | - | $\bullet$ |
| $V_3$ | 15 | $\bullet$ | $\bullet$ | - | - |
| $V_4$ | 65535 | $\bullet$ | $\bullet$ | - | - |

Trong $\{0, 1, 2\}$, tiên đề tách sai, vì thiếu tập con $\{1\}$ của $2$. Tiên đề chọn đúng ở đó: tập duy nhất gồm các tập khác rỗng trong $M$ này là $0$, và nó có hàm chọn rỗng. Trong $\{0, 1, \{1\}\}$, tiên đề chọn sai: họ $\{1\}$ cần hàm chọn $\{(1, 0)\}$. Trong 4130 tập con bắc cầu khác rỗng của $V_4$, tiên đề tách đúng trong 91 tập, và tiên đề hợp đúng trong 4126 tập.

Không tập hữu hạn nào là mô hình của tiên đề cặp, nên chương trình sẽ không bao giờ tìm được một mô hình mà phương pháp forcing cần.

::: check chk:absm-computing
1. Tập nào có mã 9? Tập đó có bắc cầu không?
2. Tính bằng tay giá trị của câu “mỗi tập khác rỗng có một phần tử là tập rỗng” trong $V_3$. Câu đó có đúng không? Nó có đúng trong $\{0, 1\}$ không?
3. Vì sao $1 \in M$ với mỗi tập bắc cầu hữu hạn $M$ có nhiều hơn một phần tử?
:::
