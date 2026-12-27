---
title: Một nghiệm không phải là hàm của nhiễu
source: content/P6-stochastic-calculus/06-martingale-problem/01-wsol-opening.md
source_hash: "69cdb618"
translator: agent
reviewed_by: ""
---

Phương trình Tanaka trong trường hợp một chiều là
$$ dX_t = \operatorname{sgn}(X_t) \, dB_t , \qquad X_0 = 0 . $$ {#eq:wsol-tanaka}
Độ trôi của nó là $0$, và hệ số khuếch tán của nó có bước nhảy tại $0$, nên các định lý của Chương 5 không áp dụng được. Tuy vậy ta biết nhiều điều về một nghiệm trước khi tìm được nó. Nếu $X$ giải @eq:wsol-tanaka, thì $X$ là một martingale địa phương liên tục với $X_0 = 0$ và $\langle X \rangle_t = \int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$ (@prop:itoi-stopping). Theo đặc trưng Lévy (@thm:bdg-levy), mọi nghiệm đều là chuyển động Brown. Vậy phân phối của nghiệm đã xác định, trước khi ta biết rằng có nghiệm.

Cũng ý tưởng này cho một nghiệm nếu ta đọc phương trình theo chiều ngược lại. Bắt đầu với một chuyển động Brown $X$ và đặt
$$ B_t = \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
Quá trình $B$ này là một chuyển động Brown theo @ex:bdg-sgn-bm, và theo tính kết hợp của tích phân (@eq:itoi-associativity), $\int_0^t \operatorname{sgn}(X_s) \, dB_s = \int_0^t \operatorname{sgn}(X_s)^2 \, dX_s = X_t$. Vậy cặp $(X, B)$ thỏa mãn @eq:wsol-tanaka. Ở đây chuyển động Brown trong phương trình được dựng từ nghiệm, chứ không phải nghiệm được dựng từ chuyển động Brown.

::: example ex:wsol-tanaka-path (Phương trình Tanaka dọc theo một quỹ đạo)
Lấy một quỹ đạo của $X$ trên $[0, 1]$ với $2000$ bước, từ bộ sinh của `examples/P6/weaksolutions` với hạt giống $2027$, và lập các tổng trái $B_{t_{k+1}} = B_{t_k} + \operatorname{sgn}(X_{t_k}) (X_{t_{k+1}} - X_{t_k})$. Quỹ đạo này kết thúc tại $X_1 = 0.4349$, và $B$ kết thúc tại $B_1 = -0.3821$, với giá trị nhỏ nhất $-0.7990$ và giá trị lớn nhất $0.2856$. Tổng các bình phương của các bước của $B$ là $0.9780$, gần với $\langle B \rangle_1 = 1$. Mỗi bước của $B$ là một bước của $X$ kèm theo một dấu, nên các tổng trái của $\operatorname{sgn}(X) \, dB$ cho lại đúng $X_1$ (@fig:wsol-tanaka).
:::

::: figure fig:wsol-tanaka {fig=p6-wsol-tanaka width=0.95 panels=2}
(a) Quỹ đạo $X$ của @ex:wsol-tanaka-path trên $[0, 1]$, với $2000$ bước. (b) Quỹ đạo $B$ được dựng từ nó bằng các tổng trái của $\operatorname{sgn}(X) \, dX$. Nó chuyển động cùng chiều với $X$ khi $X > 0$ và ngược chiều với $X$ khi $X \le 0$, và nó kết thúc tại $-0.3821$.
:::

::: algorithm alg:wsol-tanaka (Chuyển động Brown của phương trình Tanaka)
Hàm `TanakaB` đọc một quỹ đạo $X$ trên một lưới và trả về các tổng trái tích lũy của $\operatorname{sgn}(X) \, dX$.

```go file=examples/P6/weaksolutions/weaksolutions.go region=tanaka
for k := 0; k+1 < len(x); k++ {
    b[k+1] = b[k] + Sgn(x[k])*(x[k+1]-x[k])
}
```
:::

Nghiệm này khác thường. Quỹ đạo $B$ trong @fig:wsol-tanaka là một hàm của $X$, nhưng Mục 6.8 chứng tỏ rằng $-X$ giải phương trình với cùng một $B$, nên theo cách dựng này không thể khôi phục $X$ từ $B$. Mục 9.7 chứng minh nhiều hơn: không nghiệm nào của @eq:wsol-tanaka là một hàm của $B$, trên bất kỳ không gian nào. Vậy nghiệm là gì, nếu nó không phải là một hàm của nhiễu? Mục 6.2 trả lời: một nghiệm gồm cả một không gian, một chuyển động Brown và một quá trình, và ta so sánh hai nghiệm qua phân phối của chúng.

::: check chk:wsol-opening
1. Vì sao mọi nghiệm của $dX_t = \operatorname{sgn}(X_t) \, dB_t$ xuất phát từ $x = 3$ đều là chuyển động Brown xuất phát từ $3$?
2. Trong @alg:wsol-tanaka, các bước đầu tiên của $B$ là gì khi ta thay $X$ bằng quỹ đạo $-X$, nếu $X_0 = 0$?
:::
