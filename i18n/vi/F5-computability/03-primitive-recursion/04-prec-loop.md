---
title: "Các chương trình LOOP"
source: content/F5-computability/03-primitive-recursion/04-prec-loop.md
source_hash: "d8eb6570"
translator: agent
reviewed_by: ""
---

Vòng lặp của @alg:prec-eval thực hiện các lượt của nó với một số lần được cố định trước khi nó bắt đầu. Một ngôn ngữ lập trình chỉ có những vòng lặp như vậy làm rõ điều này. Các chương trình của nó không thể chạy mãi mãi, và chúng tính đúng các hàm đệ quy nguyên thủy.

::: definition def:prec-loop-program (Chương trình LOOP)
Một **chương trình LOOP** là một danh sách hữu hạn các lệnh trên các thanh ghi $R_0, R_1, R_2, \dots$, mỗi lệnh thuộc một trong bốn loại:

1. $R_i \leftarrow 0$;
2. $R_i \leftarrow R_i + 1$;
3. $R_i \leftarrow R_j$;
4. $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, trong đó $Q$ là một chương trình LOOP, gọi là *thân* của vòng lặp.

Chương trình chạy các lệnh của nó theo thứ tự. Một vòng lặp đọc số $n$ trong $R_i$ khi nó bắt đầu và chạy thân của nó $n$ lần. Một thay đổi của $R_i$ bên trong thân không làm thay đổi $n$. Chương trình *tính* $f \colon \mathbb{N}^k \to \mathbb{N}$ khi, nếu bắt đầu với $x_1, \dots, x_k$ trong $R_1, \dots, R_k$ và $0$ trong mọi thanh ghi khác, nó kết thúc với $f(x)$ trong $R_0$, với mọi $x \in \mathbb{N}^k$.
:::

::: lean def:prec-loop-program
:::

*Độ sâu* của một chương trình là số lớn nhất các vòng lặp lồng vào nhau, và bằng $0$ với một chương trình không có vòng lặp. Mọi chương trình LOOP đều dừng, theo quy nạp trên chương trình: một lệnh không có vòng lặp là một bước, và một vòng lặp chạy một chương trình dừng một số lần cố định. Vậy một chương trình LOOP tính một hàm toàn phần với số đối số $k \ge 1$ bất kỳ.

::: algorithm alg:prec-loop (Chạy một chương trình LOOP)
Đầu vào: một chương trình LOOP $p$ và các thanh ghi $r$. Đầu ra: các thanh ghi lúc kết thúc, và số lệnh đã thực hiện.

1. đặt $s \leftarrow 0$
2. với mỗi lệnh $I$ của $p$ theo thứ tự: đặt $s \leftarrow s + 1$, và
   - nếu $I$ là $R_i \leftarrow 0$, $R_i \leftarrow R_i + 1$ hoặc $R_i \leftarrow R_j$, thay đổi $r$ như lệnh nói;
   - nếu $I$ là $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, đặt $n \leftarrow r_i$, và $n$ lần chạy $Q$ trên $r$ bằng thuật toán này rồi cộng số đếm của nó vào $s$
3. trả về $r$ và $s$
:::

Hàm `RunLoop` của gói thực hiện điều này. Một vòng lặp được tính là một lệnh khi nó bắt đầu:

```go file=examples/F5/prec/loop.go region=loop
// RunLoop runs a LOOP program on the registers r and returns the number of
// instructions it executes, counting a loop once on entry. The number of
// passes of a loop is read once, when the loop starts, so changes to its
// register inside the body do not change it.
func RunLoop(p []LInstr, r []int) int {
    steps := 0
    for _, in := range p {
        steps++
        switch in.Op {
        case LZero:
            r[in.R] = 0
        case LInc:
            r[in.R]++
        case LCopy:
            r[in.R] = r[in.S]
        case LLoop:
            for n := r[in.R]; n > 0; n-- {
                steps += RunLoop(in.Body, r)
            }
        }
    }
    return steps
}
```

Chương trình AddL là $R_0 \leftarrow R_1$ theo sau bởi $\mathrm{LOOP}\ R_2\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$, có độ sâu $1$. MultL xóa $R_0$ và lồng một vòng lặp trên $R_1$ vào bên trong một vòng lặp trên $R_2$, có độ sâu $2$. @fig:prec-loop đặt chương trình FactL cho giai thừa bên cạnh phép đệ quy của @prop:prec-arithmetic. Vòng lặp ngoài của nó là phép đệ quy theo $y$, và hai vòng lặp trong là phép nhân. Trên đầu vào $4$ nó thực hiện $63$ lệnh: $4$ lệnh bên ngoài vòng lặp ngoài, và $4 + y\bigl(1 + (y - 1)!\bigr)$ lệnh trong lượt $y$, tức là $6$, $8$, $13$ và $32$ với $y = 1, 2, 3, 4$.

::: figure fig:prec-loop {fig=f5-prec-loop width=1.0}
Bên trái, chương trình LOOP FactL, có độ sâu $3$. Trước lượt $y$ của vòng lặp ngoài, $R_0 = (y - 1)!$. Lượt đó cộng $1$ vào $R_2$, nên $R_2 = y$, lưu $R_0$ vào $R_3$, xóa $R_0$, và cộng $R_3$ vào $R_0$ $R_2$ lần, nên $R_0 = y \cdot (y - 1)! = y!$. Bên phải, phép đệ quy mà chương trình làm theo, và các thanh ghi $R_2$ và $R_0$ sau mỗi lượt trên đầu vào $4$. Lần chạy thực hiện $63$ lệnh.
:::

## LOOP tính các hàm đệ quy nguyên thủy

::: theorem thm:prec-loop (Các chương trình LOOP và đệ quy nguyên thủy) {lean="none: thư viện này chưa có các chương trình LOOP"}
Một hàm $f \colon \mathbb{N}^k \to \mathbb{N}$ là đệ quy nguyên thủy khi và chỉ khi có một chương trình LOOP tính nó.
:::

::: proof
*Các hàm đệ quy nguyên thủy có chương trình LOOP.* Bằng quy nạp theo hạng thức, ta xây dựng, với mỗi hạng thức $t$ có số ngôi $k$, một chương trình $P_t$ tính $t$ và, thêm vào đó, giữ nguyên $R_1, \dots, R_k$. Cho $P_t$ nêu tên các thanh ghi $R_0, \dots, R_{m_t}$.

- $\operatorname{zero}$ là $R_0 \leftarrow 0$; $\operatorname{succ}$ là $R_0 \leftarrow R_1$, $R_0 \leftarrow R_0 + 1$; $\operatorname{proj}^k_i$ là $R_0 \leftarrow R_i$.
- Để chạy một chương trình $P$ như một chương trình con trên các thanh ghi cho trước, đổi tên các thanh ghi của nó thành các thanh ghi mới và xóa tất cả chúng. Sao chép các đối số vào $R_1, \dots, R_k$ đã đổi tên, chạy chương trình, và sao chép $R_0$ đã đổi tên của nó tới nơi cần giá trị. Việc xóa làm cho chương trình con bắt đầu như một lần chạy theo @def:prec-loop-program, bất kể các lượt trước để lại gì trong các thanh ghi của nó.
- Với $g \circ (f_1, \dots, f_l)$: chạy $P_{f_1}, \dots, P_{f_l}$ như các chương trình con trên $R_1, \dots, R_k$ và lưu các giá trị của chúng vào các thanh ghi mới $S_1, \dots, S_l$; rồi chạy $P_g$ như một chương trình con trên $S_1, \dots, S_l$, với giá trị đi tới $R_0$.
- Với $\operatorname{Rec}(f, g)$ có số ngôi $k + 1$: chạy $P_f$ như một chương trình con trên $R_1, \dots, R_k$ với giá trị đi tới một thanh ghi mới $H$; đặt một thanh ghi mới $Y \leftarrow 0$; rồi
$$ \mathrm{LOOP}\ R_{k + 1}\ \mathrm{DO}\ \ H \leftarrow P_g(R_1, \dots, R_k, Y, H);\ \ Y \leftarrow Y + 1\ \ \mathrm{END}, $$
trong đó lệnh đầu tiên của thân chạy $P_g$ như một chương trình con; cuối cùng $R_0 \leftarrow H$. Vòng lặp thực hiện $y = x_{k + 1}$ lượt, và sau lượt $i$, theo quy nạp, $H = h(x, i)$ và $Y = i$. Dạng $\operatorname{Rec}(a, g)$ bắt đầu với $H \leftarrow 0$ và $a$ lệnh $H \leftarrow H + 1$.

Trong mỗi trường hợp, chương trình chỉ ghi vào $R_0$ và vào các thanh ghi mới, nên nó không thay đổi $R_1, \dots, R_k$.

*Các chương trình LOOP tính các hàm đệ quy nguyên thủy.* Cho $P$ tính $f$, và cho nó chỉ nêu tên các thanh ghi trong số $R_0, \dots, R_m$, với $m \ge k$. Viết một vectơ các giá trị thanh ghi $r = (r_0, \dots, r_m)$, và cho $P(r)$ là vectơ lúc kết thúc lần chạy của $P$ từ $r$. Ta chứng minh bằng quy nạp trên $P$ rằng mỗi thành phần $r \mapsto P(r)_j$, một hàm của $m + 1$ đối số, là đệ quy nguyên thủy.

- Ba lệnh đơn giản thay đổi một thành phần, thành $0$, thành $r_i + 1$ hoặc thành $r_j$, và giữ nguyên các thành phần khác: mỗi thành phần là một phép chiếu, một hằng hoặc hàm kế tiếp của một phép chiếu.
- Chương trình rỗng giữ nguyên mọi thành phần, nên mỗi thành phần là một phép chiếu.
- Một danh sách $I_1 \cdots I_n$ với $n \ge 2$ chạy $I_1$ rồi phần còn lại, nên mỗi thành phần của kết quả là một hàm hợp của các thành phần của các phần.
- Với $\mathrm{LOOP}\ R_i\ \mathrm{DO}\ Q\ \mathrm{END}$, cho $Q$ có các thành phần đệ quy nguyên thủy $q_0, \dots, q_m$. Mã hóa một vectơ thành một số bằng @prop:prec-coding, $c(r) = \operatorname{code}(r_0, \dots, r_m)$. Phép lặp $G(r, 0) = c(r)$ và
$$ G(r, t + 1) = \operatorname{code}\bigl(q_0(e_1, \dots, e_{m + 1}), \dots, q_m(e_1, \dots, e_{m + 1})\bigr), \quad e_j = \operatorname{entry}(G(r, t), j), $$
là một phép đệ quy nguyên thủy, và theo quy nạp theo $t$, $G(r, t)$ là mã của kết quả khi chạy $Q$ $t$ lần từ $r$. Vòng lặp chạy $Q$ đúng $r_i$ lần, nên kết quả của nó có các thành phần $\operatorname{entry}(G(r, r_i), j + 1)$, và chúng là đệ quy nguyên thủy.

Vậy $f(x) = P(0, x_1, \dots, x_k, 0, \dots, 0)_0$, một hàm hợp của một thành phần của $P$ với các phép chiếu và hằng $0$.
:::

Hai chiều là các phép dịch, và chúng giữ nguyên cấu trúc: một phép đệ quy trở thành một vòng lặp, và một vòng lặp trở thành một phép đệ quy. Một chương trình LOOP dễ viết hơn một hạng thức, và một hạng thức dễ lập luận bằng quy nạp hơn.

## Độ sâu

Một vòng lặp có độ sâu $1$ thực hiện phép cộng, như trong AddL. Độ sâu $2$ thực hiện phép nhân, như trong MultL, và nó đã cho $2^x$: chương trình Pow2L đặt $R_0 \leftarrow 1$ rồi, $x$ lần, sao chép $R_0$ sang $R_2$ và cộng $R_2$ vào $R_0$ bằng một vòng lặp trong. Độ sâu $3$ cho các tháp lũy thừa. Meyer và Ritchie đã phân loại các chương trình LOOP theo độ sâu và chứng minh rằng độ sâu của một chương trình chặn tốc độ tăng của các hàm mà nó tính, và thời gian chạy của nó [@meyer1967]. Độ sâu lớn hơn cho thực sự nhiều hàm hơn. @sec:prec-ackermann gặp cùng sự tăng trưởng đó từ phía bên kia, với một hàm tăng nhanh hơn mọi độ sâu cố định.

::: check chk:prec-loop
1. Chương trình $R_0 \leftarrow R_1$, $\mathrm{LOOP}\ R_1\ \mathrm{DO}\ R_0 \leftarrow R_0 + 1\ \mathrm{END}$ tính gì? Điều gì xảy ra nếu thân cũng chứa $R_1 \leftarrow R_1 + 1$?
2. Viết một chương trình LOOP có độ sâu $1$ cho $\operatorname{pred}(x)$. (Gợi ý: giữ hai giá trị cuối của một bộ đếm.)
3. Đếm số lệnh của FactL trên các đầu vào $0$, $1$ và $2$.
:::
