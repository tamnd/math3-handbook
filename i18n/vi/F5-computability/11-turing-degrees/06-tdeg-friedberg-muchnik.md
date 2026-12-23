---
title: "Phương pháp ưu tiên"
source: content/F5-computability/11-turing-degrees/06-tdeg-friedberg-muchnik.md
source_hash: "2d8cbbe1"
translator: agent
reviewed_by: ""
---

Các tập của Kleene và Post cần $\emptyset'$ ở mỗi bước. Để làm cho $A$ và $B$ là c.e., cách dựng phải quyết định ở mỗi giai đoạn bằng những gì nó đã tính được cho tới lúc đó, và nó không bao giờ được lấy một số ra lại. Friedberg [@friedberg1957] và Muchnik [@muchnik1956] đã tìm ra, một cách độc lập, cách làm điều này.

::: theorem thm:tdeg-friedberg-muchnik (Friedberg và Muchnik) {lean="none: chứng minh dùng phương pháp ưu tiên, và chứng minh này dài"}
Có các tập c.e. $A$ và $B$ với $A \not\le_T B$ và $B \not\le_T A$. Vậy $\mathbf{0} < \deg(A) < \mathbf{0}'$, và điều này trả lời bài toán Post.
:::

::: definition def:tdeg-requirement (Yêu cầu và độ ưu tiên) {lean="none: thư viện này chưa có các cách dựng theo phương pháp ưu tiên"}
Các *yêu cầu* là $R_{2e}$: $\chi_A \ne \varphi^B_e$, và $R_{2e + 1}$: $\chi_B \ne \varphi^A_e$, với $e \in \mathbb{N}$. $R_i$ có *độ ưu tiên cao hơn* $R_j$ nếu $i < j$. Trong cách dựng dưới đây, $R_i$ giữ một *nhân chứng* $x_i$, một số mà trên đó nó cố làm cho $\chi \ne \varphi$. Khi $R_i$ hành động, nó ghi lại *sự kiềm giữ* $r_i$, tầm sử dụng của lần chạy của nó. Một yêu cầu *được khởi tạo lại* khi nó mất nhân chứng của mình. Nó *bị tổn thương* khi nó được khởi tạo lại sau khi đã hành động.
:::

Một **phương pháp ưu tiên** là một cách dựng giải quyết các xung đột giữa các yêu cầu bằng một thứ tự ưu tiên. @fig:tdeg-requirements liệt kê các yêu cầu đầu tiên.

::: figure fig:tdeg-requirements {fig=f5-tdeg-requirements width=0.95}
Tám yêu cầu đầu tiên, theo thứ tự ưu tiên từ trái sang phải. Mỗi yêu cầu đọc một tập làm lời sấm của nó và có thể đưa nhân chứng của nó vào tập kia. $R_i$ chỉ có thể làm tổn thương các yêu cầu ở bên phải nó.
:::

Ký hiệu $\varphi^{Y}_e(x)[s]$ là lần chạy của chương trình có lời sấm $e$ trên $x$ trong nhiều nhất $s$ bước, với lời sấm $Y$. Với $i = 2e$ chẵn, tập *của chính* $R_i$ là $A$ và tập lời sấm của nó là $B$; với $i = 2e + 1$ lẻ, chúng là $B$ và $A$. Một số là *mới* ở một giai đoạn nếu nó ít nhất bằng $1$ và lớn hơn mọi số đã được dùng cho tới lúc đó: mọi nhân chứng, mọi phần tử của $A$ hoặc $B$, và mọi sự kiềm giữ.

::: algorithm alg:tdeg-friedberg-muchnik (Cách dựng Friedberg-Muchnik)
Lúc đầu $A_0 = B_0 = \emptyset$, và không yêu cầu nào có nhân chứng. Ở giai đoạn $s = 1, 2, \dots$:

1. Mỗi $R_i$ với $i < s$ chưa có nhân chứng nhận một nhân chứng mới.
2. $R_i$ *cần được chú ý* nếu $i < s$, $R_i$ chưa hành động kể từ khi nhận nhân chứng $x_i$, và $\varphi^{Y}_e(x_i)[s]$ dừng với đầu ra $0$, trong đó $e = \lfloor i / 2 \rfloor$ và $Y$ là tập lời sấm của $R_i$ ở giai đoạn này.
3. Nếu có một $R_i$ cần được chú ý, cho $i$ là chỉ số nhỏ nhất như vậy. Đưa $x_i$ vào tập của chính $R_i$, cho $r_i$ là tầm sử dụng của lần chạy, và khởi tạo lại mọi $R_j$ với $j > i$.

$A$ là hợp của các $A_s$, và $B$ là hợp của các $B_s$.
:::

```go file=examples/F5/priority/priority.go region=act
own, oracle := sets[i%2], sets[1-i%2]
r := hier.Run(opp[i/2], func(y int) bool { return oracle[y] }, s, wit[i])
if !r.Halted || r.Out != 0 {
    continue // R_i does not require attention
}
own[wit[i]] = true // now χ(x) = 1 ≠ 0 = φ(x) for x = wit[i]
ev := Event{Stage: s, Req: i, X: wit[i], Use: Use(r)}
fresh = max(fresh, ev.Use) // later witnesses lie above the use
// initialize the lower requirements
for j := i + 1; j < n; j++ {
    if run.Acted[j] {
        ev.Injured = append(ev.Injured, j) // R_j is injured
    }
    wit[j], run.Acted[j] = 0, false
}
```

Một hành động của $R_i$ giữ nguyên phép tính $\varphi^Y_e(x_i) = 0$: mọi nhân chứng về sau của các yêu cầu thấp hơn đều mới, nên chúng nằm trên $r_i$, và chỉ một yêu cầu cao hơn mới có thể đưa một số nhỏ hơn $r_i$ vào $Y$. Một số đã vào $A$ hoặc $B$ thì ở lại đó, ngay cả khi yêu cầu của nó bị tổn thương. Một cách dựng ưu tiên trong đó mỗi yêu cầu chỉ bị tổn thương hữu hạn lần dùng **tổn thương hữu hạn**, và kết quả tiếp theo cho thấy cách dựng này như vậy.

::: proposition prop:tdeg-finite-injury (Tổn thương hữu hạn) {lean="none: thư viện này chưa có các cách dựng theo phương pháp ưu tiên"}
Với mọi $i$, $R_i$ chỉ hành động ở hữu hạn giai đoạn, chỉ được khởi tạo lại ở hữu hạn giai đoạn, và được đáp ứng.
:::

::: proof
Bằng quy nạp theo $i$, ta chứng tỏ với mọi $i$: $R_i$ chỉ hành động ở hữu hạn giai đoạn. Cho $i \ge 0$, và giả sử điều này đúng với mọi $j < i$; với $i = 0$ không có $j$ nào như vậy. Lấy một giai đoạn $s_0 > i$ mà sau đó không $R_j$ nào với $j < i$ hành động. $R_i$ chỉ được khởi tạo lại khi một $R_j$ nào đó với $j < i$ hành động, nên nó không được khởi tạo lại sau $s_0$. Vậy nó giữ một nhân chứng $x$ từ giai đoạn $s_0 + 1$ trở đi, hành động thêm nhiều nhất một lần, và hành động hữu hạn lần. Nó cũng chỉ được khởi tạo lại hữu hạn lần.

Bây giờ cho $i = 2e$, với nhân chứng cuối cùng $x$; trường hợp lẻ cũng vậy. Vì $x$ là cuối cùng, không $R_j$ nào với $j < i$ hành động sau khi $R_i$ nhận $x$. Mỗi số là nhân chứng của chỉ một yêu cầu, vì các nhân chứng đều mới.

*Trường hợp 1: $R_i$ hành động với $x$*, ở giai đoạn $s_1$, với tầm sử dụng $r$. Khi đó $x \in A$, và $\varphi^{B_{s_1}}_e(x) = 0$. Sau $s_1$, các số được đưa vào $B$ là nhân chứng của các yêu cầu $R_j$ với $j > i$, được chọn sau $s_1$, nên chúng mới và lớn hơn $r$. Vậy $B$ và $B_{s_1}$ trùng nhau dưới $r$, và $\varphi^B_e(x) = 0 \ne 1 = \chi_A(x)$ theo @prop:ahier-use.

*Trường hợp 2: $R_i$ không bao giờ hành động với $x$.* Khi đó $x \notin A$, nên $\chi_A(x) = 0$. Giả sử $\varphi^B_e(x) = 0$. Lần chạy của nó hỏi hữu hạn câu hỏi, và $B_s$ trùng với $B$ trên các câu hỏi đó với mọi $s$ đủ lớn. Vậy với mọi $s$ đủ lớn, $\varphi^{B_s}_e(x)[s]$ dừng với đầu ra $0$, và $R_i$ cần được chú ý. Với $s$ đủ lớn, không $R_j$ nào với $j < i$ cần được chú ý. Nếu không, yêu cầu nhỏ nhất cần được chú ý, yêu cầu duy nhất hành động ở $s$, sẽ là một $R_k$ nào đó với $k < i$. Vậy $R_i$ hành động với $x$, mâu thuẫn. Do đó $\varphi^B_e(x)$ không xác định hoặc khác $0$, và trong cả hai trường hợp $\varphi^B_e(x) \ne \chi_A(x)$.
:::

::: proof (Chứng minh @thm:tdeg-friedberg-muchnik)
Mỗi giai đoạn là một phép tính hữu hạn, vì mọi lần chạy đều dừng lại sau $s$ bước. Vậy $A$ và $B$ là c.e. Theo @prop:tdeg-finite-injury mọi yêu cầu đều được đáp ứng, nên $\chi_A \ne \varphi^B_e$ và $\chi_B \ne \varphi^A_e$ với mọi $e$. Do đó $A \not\le_T B$ và $B \not\le_T A$. Nếu $A$ quyết định được, thì $A \le_T B$. Nếu $K \le_T A$, thì $B \le_T K \le_T A$, vì $B$ là c.e. Cả hai đều sai, nên $\mathbf{0} < \deg(A) < \mathbf{0}'$.
:::

## Một lần chạy

`FriedbergMuchnik` chạy cách dựng với bốn chương trình của `Opponents` thay cho $\varphi_0, \dots, \varphi_3$, tức là với các yêu cầu $R_0, \dots, R_7$. @fig:tdeg-run cho thấy $12$ giai đoạn, và @fig:tdeg-injury cho thấy vòng đời của mỗi nhân chứng.

- Giai đoạn $1$ và $2$: $R_0$ nhận nhân chứng $1$ và $R_1$ nhận $2$, các số mới nhỏ nhất, vì các số mới ít nhất bằng $1$. `Wait` không tìm thấy phần tử nào của lời sấm rỗng và không dừng.
- Giai đoạn $3$ và $4$: `Zero` dừng ngay, nên $R_2$ đưa nhân chứng $3$ của nó vào $A$ và $R_3$ đưa $4$ vào $B$, với tầm sử dụng $0$.
- Giai đoạn $5$: `Wait` trên $2$ với lời sấm $A = \{ 3 \}$ hỏi về $2$ và $3$ rồi dừng. $R_1$ đưa $2$ vào $B$ với sự kiềm giữ $4$, và nó làm tổn thương $R_2$ và $R_3$. Các số $3$ và $4$ ở lại trong $A$ và $B$.
- Giai đoạn $6$: `Wait` trên $1$ với $B = \{ 2, 4 \}$ dừng với tầm sử dụng $3$. $R_0$ đưa $1$ vào $A$, dưới sự kiềm giữ $4$, và làm tổn thương $R_1$.
- Giai đoạn $7$ tới $10$: $R_2$ hành động với nhân chứng $11$, $R_1$ với $10$ và tầm sử dụng $12$, làm tổn thương $R_2$ lần nữa, rồi $R_2$ với $21$ và $R_3$ với $27$.

`NextIn` xuất ra một số $y \ge x \ge 1$, không bao giờ là $0$, nên $R_4$ và $R_5$ không bao giờ hành động. Chúng được đáp ứng với nhân chứng nằm ngoài tập. `Loop` không bao giờ dừng, nên $R_6$ và $R_7$ cũng không bao giờ hành động. Cuối cùng $A = \{ 1, 3, 11, 21 \}$ và $B = \{ 2, 4, 10, 27 \}$. $R_1$ bị tổn thương một lần, $R_2$ hai lần và $R_3$ một lần.

::: figure fig:tdeg-run {fig=f5-tdeg-run width=1.0}
Lần chạy của `FriedbergMuchnik` chống lại `Opponents` trong $12$ giai đoạn. Mỗi hàng là một giai đoạn có một hành động: yêu cầu hành động, số mà nó đưa vào $A$ hoặc $B$, và tầm sử dụng của lần chạy của nó. Cột cuối liệt kê các yêu cầu mà nó làm tổn thương.
:::

::: figure fig:tdeg-injury {fig=f5-tdeg-injury width=1.0}
Cùng lần chạy đó dưới dạng một trục thời gian, với một hàng cho mỗi $R_0, \dots, R_3$. Một thanh cho biết một nhân chứng được giữ bao lâu, một chấm đánh dấu một hành động, và một dấu chéo đánh dấu một tổn thương. Nhân chứng mà $R_2$ giữ lúc cuối là nhân chứng thứ tư của nó.
:::

::: check chk:tdeg-friedberg-muchnik
1. Ở giai đoạn $6$, lần chạy của `Wait` trên $2$ vẫn cho $0$ với $A = \{ 1, 3 \}$ mới. Vì sao $R_1$ vẫn được khởi tạo lại?
2. Vì sao nhân chứng của $R_i$ phải là số mới, chứ không phải một số bất kỳ nằm ngoài $A$?
3. Yêu cầu nào không bao giờ bị tổn thương?
:::
