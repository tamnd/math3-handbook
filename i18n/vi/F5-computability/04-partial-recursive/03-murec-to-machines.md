---
title: "Các hàm đệ quy đều tính được"
source: content/F5-computability/04-partial-recursive/03-murec-to-machines.md
source_hash: "653fbcdd"
translator: agent
reviewed_by: ""
---

Mỗi quy tắc của @def:murec-partial-recursive là một cách xây dựng một chương trình từ các chương trình. Phép hợp là một dãy các lời gọi, phép đệ quy nguyên thủy là một vòng lặp chạy $y$ lần, và phép cực tiểu hóa là một vòng lặp chạy cho tới khi một giá trị bằng $0$. Một trình biên dịch đi theo hạng thức làm phần còn lại.

::: algorithm alg:murec-compile (Dịch một hạng thức thành một chương trình thanh ghi)
Đầu vào: một hạng thức đệ quy bộ phận $t$ có $k$ đối số. Đầu ra: một chương trình thanh ghi tính hàm của $t$.

1. xây dựng một chương trình macro $M$ cho $t$, với các đối số trong $R_1, \dots, R_k$ và giá trị trong $R_0$, theo các trường hợp của quy tắc cuối cùng của $t$:
   - $\operatorname{zero}$: $\mathrm{halt}$; $\operatorname{succ}$: $\mathrm{copy}(1, 0)$, $\mathrm{inc}(0)$, $\mathrm{halt}$; $\operatorname{proj}^k_i$: $\mathrm{copy}(i, 0)$, $\mathrm{halt}$;
   - $g \circ (f_1, \dots, f_l)$: các lời gọi $R_{k + j} \leftarrow F_j(R_1, \dots, R_k)$ với $j = 1, \dots, l$, rồi $R_0 \leftarrow G(R_{k + 1}, \dots, R_{k + l})$ và $\mathrm{halt}$, trong đó $F_j$ và $G$ là các chương trình được dịch từ $f_j$ và $g$;
   - $\operatorname{Rec}(f, g)$, với $y$ trong $R_k$, một bộ đếm $c = k + 1$ và giá trị $h = k + 2$:
     1. $R_h \leftarrow F(R_1, \dots, R_{k - 1})$
     2. $\mathrm{dec}(k, 6)$
     3. $R_h \leftarrow G(R_1, \dots, R_{k - 1}, R_c, R_h)$
     4. $\mathrm{inc}(c)$
     5. đi tới 2
     6. $\mathrm{copy}(h, 0)$
     7. $\mathrm{halt}$
   - $\operatorname{Mu}(f)$, với ứng viên $y = k + 1$ và giá trị $v = k + 2$:
     1. $R_v \leftarrow F(R_1, \dots, R_k, R_y)$
     2. $\mathrm{dec}(v, 5)$
     3. $\mathrm{inc}(y)$
     4. đi tới 1
     5. $\mathrm{copy}(y, 0)$
     6. $\mathrm{halt}$
2. trả về phần khai triển của $M$ theo @alg:rgm-expand, với các thanh ghi mới được đánh số sau $R_k$ và sau mọi thanh ghi mà $M$ nêu tên
:::

```go file=examples/F5/mu/compile.go region=compile
// Macro returns the macro program of Chapter 1 that computes t, with the
// arguments in R1, ..., Rk and the value in R0 (alg:murec-compile). Each
// part of t is compiled first and called with a line R := f[...]; the
// registers past Rk hold the values of the parts, the counter of a
// recursion and the candidate y of a search.
func Macro(t *Term) regm.MacroProgram {
    k := t.Arity()
    L, H, I, D := regm.L, regm.H, regm.I, regm.D
    args := func(n int) []int { // the registers 1, ..., n
        a := make([]int, n)
        for i := range a {
            a[i] = i + 1
        }
        return a
    }
    switch t.Kind {
    case KZero: // R0 is 0 at the start
        return regm.MacroProgram{L(H())}
    case KSucc:
        return regm.MacroProgram{regm.CopyL(1, 0), L(I(0)), L(H())}
    case KProj:
        return regm.MacroProgram{regm.CopyL(t.I, 0), L(H())}
    case KComp: // R(k+j) := f_j(x), then R0 := g(R(k+1), ..., R(k+l))
        var m regm.MacroProgram
        var ys []int
        for j, f := range t.Sub[1:] {
            m = append(m, regm.CallL(k+1+j, Compile(f), args(k)...))
            ys = append(ys, k+1+j)
        }
        return append(m, regm.CallL(0, Compile(t.Sub[0]), ys...), L(H()))
    case KRec: // y in R(k), the counter c in R(k+1), h in R(k+2)
        c, h := k+1, k+2
        step := append(args(k-1), c, h)
        return regm.MacroProgram{
            regm.CallL(h, Compile(t.Sub[0]), args(k-1)...), // 1: h := f(x)
            L(D(k, 6)), // 2: if y = 0 go to 6, else y := y - 1
            regm.CallL(h, Compile(t.Sub[1]), step...), // 3: h := g(x, c, h)
            L(I(c)),          // 4: c := c + 1
            regm.GotoL(2),    // 5
            regm.CopyL(h, 0), // 6: R0 := h
            L(H()),           // 7
        }
    default: // KMu: the candidate y in R(k+1), the value v in R(k+2)
        y, v := k+1, k+2
        return regm.MacroProgram{
            regm.CallL(v, Compile(t.Sub[0]), append(args(k), y)...), // 1: v := f(x, y)
            L(D(v, 5)),       // 2: if v = 0 go to 5
            L(I(y)),          // 3: y := y + 1
            regm.GotoL(1),    // 4
            regm.CopyL(y, 0), // 5: R0 := y
            L(H()),           // 6
        }
    }
}

// Compile returns the register program of t: the expansion of Macro(t),
// with the fresh registers after the k arguments of t.
func Compile(t *Term) regm.Program {
    return regm.ExpandK(Macro(t), t.Arity())
}
```

Các thanh ghi mới của bước 2 phải đứng sau $R_k$ ngay cả khi $M$ nêu tên ít thanh ghi hơn. Chương trình $\mathrm{copy}(2, 0)$, $\mathrm{halt}$ cho $\operatorname{proj}^3_2$ chỉ nêu tên $R_0$ và $R_2$. Nếu phần khai triển của nó lấy $z = R_3$ làm thanh ghi không bao giờ được tăng, đối số thứ ba sẽ rơi vào $z$, và “đi tới” sẽ hỏng. Hàm `ExpandK` của gói `regm` tính đến số đối số.

::: theorem thm:murec-recursive-computable (Các hàm đệ quy bộ phận đều tính được) {lean="none: chứng minh cần các chương trình thanh ghi cho phép cực tiểu hóa và phép hợp, mà thư viện này chưa phát biểu"}
Mọi hàm đệ quy bộ phận đều tính được theo nghĩa của @def:rgm-computable. Chương trình của @alg:murec-compile tính nó.
:::

::: proof
Quy nạp theo hạng thức $t$; cho $k$ là số đối số của nó. Ta chứng tỏ rằng chương trình macro $M$ của bước 1 tính hàm của $t$; khi đó @prop:rgm-macro, với các thanh ghi mới sau $R_k$, cho cùng kết quả cho phần khai triển của nó. Giả thiết quy nạp nói rằng các chương trình $F$, $G$, $F_j$ được dịch từ các phần tính các hàm của các phần. Một lời gọi $R_s \leftarrow F(\dots)$ chạy mãi khi $F$ không dừng, và trong trường hợp ngược lại đặt $R_s$ bằng giá trị và không đổi thanh ghi nào khác của $M$.

Các hàm ban đầu: $R_0$ bằng $0$ lúc bắt đầu, $\mathrm{copy}(i, 0)$ đặt $x_i$ vào $R_0$, và $\mathrm{copy}(1, 0)$, $\mathrm{inc}(0)$ đặt $x_1 + 1$ vào đó. Hàm hợp: đây là chương trình macro của @prop:rgm-macro, phần 2, chương trình dừng khi và chỉ khi mọi $f_j(x)$ rồi $g$ đều xác định, như phần 1 của @prop:murec-composition-partial đòi hỏi.

Phép đệ quy: cho $x = (x_1, \dots, x_{k - 1})$ và $y = x_k$. Nếu $f(x)$ không xác định thì dòng 1 chạy mãi, và $h(x, y)$ không xác định theo phần 2 của @prop:murec-composition-partial. Trong trường hợp ngược lại, sau dòng 1 ta có $R_h = h(x, 0)$ và $R_c = 0$. Giả sử vòng lặp gồm các dòng 2 tới 5 đã chạy $i < y$ lượt, với $R_c = i$, $R_h = h(x, i)$ và $R_k = y - i$. Dòng 2 trừ $1$ khỏi $R_k$, và dòng 3 kết thúc với $R_h = g(x, i, h(x, i)) = h(x, i + 1)$ khi giá trị đó xác định, và chạy mãi khi nó không xác định. Vậy bằng quy nạp theo $i$, chương trình tới dòng 2 với $R_k = 0$ và $R_h = h(x, y)$ khi $h(x, y)$ xác định, và chạy mãi trong trường hợp ngược lại. Với $R_k = 0$, dòng 2 nhảy tới dòng 6, dòng đặt $h(x, y)$ vào $R_0$.

Phép cực tiểu hóa: trước lượt $i$ của vòng lặp gồm các dòng 1 tới 4, $R_y = i$. Dòng 1 chạy mãi nếu $f(x, i)$ không xác định, và trong trường hợp ngược lại đặt $R_v = f(x, i)$. Dòng 2 nhảy tới dòng 5 khi $f(x, i) = 0$, và trong trường hợp ngược lại các dòng 3 và 4 tiếp tục với $i + 1$. Vậy chương trình dừng khi và chỉ khi có một $y$ với $f(x, y) = 0$ và $f(x, i)$ xác định và khác không với $i < y$, và khi đó với số $y$ nhỏ nhất như vậy trong $R_0$. Đây là @def:murec-minimization.
:::

@fig:murec-compile cho thấy chương trình cho phép nhân, $\operatorname{mult} = \operatorname{Rec}(\operatorname{zero}, \operatorname{add} \circ (\operatorname{proj}^3_1, \operatorname{proj}^3_3))$, từng khối một. Các chương trình được dịch ra đều dài. Mỗi lời gọi xóa một khối thanh ghi và sao chép các đối số của nó, và các lời gọi lồng nhau sâu như hạng thức. Bảng liệt kê, với năm hạng thức, số dòng của chương trình macro cùng số lệnh và số thanh ghi của phần khai triển. Nó cũng liệt kê số bước của lần chạy của nó trên các đối số đã cho, và số lời gọi của @alg:murec-eval trên cùng các đối số.

::: figure fig:murec-compile {fig=f5-murec-compile width=1.0}
Chương trình thanh ghi được dịch từ hạng thức cho $x \cdot y$. Chương trình macro có bảy dòng; mỗi dòng khai triển thành một khối các lệnh thường. Dòng 1, $R_4 \leftarrow \operatorname{zero}(R_1)$, là các lệnh $1$ tới $23$. Dòng 3, lời gọi $R_4 \leftarrow G(R_1, R_3, R_4)$ của bước $G = \operatorname{add}(\operatorname{proj}^3_1, \operatorname{proj}^3_3)$, là các lệnh $25$ tới $571$. Phép thử $\mathrm{dec}(2, 6)$ là lệnh $24$, bộ đếm là $572$, bước nhảy quay lại là $573$, phép sao chép cuối là $574$ tới $582$, và $\mathrm{halt}$ là $583$.
:::

| hạng thức | đối số | giá trị | dòng | lệnh | thanh ghi | bước | lời gọi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{add}$ | $3, 2$ | $5$ | $7$ | $215$ | $28$ | $846$ | $8$ |
| $\operatorname{mult}$ | $3, 2$ | $6$ | $7$ | $583$ | $57$ | $2\,440$ | $21$ |
| $\operatorname{pred}$ | $3$ | $2$ | $4$ | $224$ | $29$ | $509$ | $8$ |
| $\dot -$ | $3, 2$ | $1$ | $7$ | $528$ | $53$ | $1\,591$ | $21$ |
| $\lfloor \sqrt{\cdot} \rfloor$ | $10$ | $3$ | $6$ | $2\,406$ | $175$ | $126\,673$ | $604$ |

Chương trình cho $\operatorname{add}$ có $215$ lệnh trong khi chương trình Add của Chương 1 có $7$, và nó cần $846$ bước trong khi Add cần $3 \cdot 3 + 3 \cdot 2 + 2 = 17$ bước trên $3, 2$ (@prop:rgm-add). Một trình biên dịch đi theo hạng thức thì dễ chứng minh là đúng và tốn kém khi chạy. Định lý chỉ cần rằng có một chương trình nào đó.

::: check chk:murec-compile
1. Viết chương trình macro của @alg:murec-compile cho $\operatorname{Mu}(\operatorname{proj}^2_2)$. Nó tính gì?
2. Trong chương trình cho $\operatorname{Rec}(f, g)$, vì sao bộ đếm $R_c$ bắt đầu ở $0$ mà không cần một $\mathrm{clear}$?
3. Vì sao dòng 1 của chương trình cho $\operatorname{Mu}(f)$ không cần $R_v$ bằng $0$?
:::
