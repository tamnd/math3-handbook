---
title: "Bài tập"
source: content/C21-game-theory/05-extensive-games/exercises.md
source_hash: "b78be145"
translator: agent
reviewed_by: ""
---

::: exercise exr:exgm-strategic-form-two {level=1}
Người chơi 1 chọn $U$ hoặc $D$. Sau $U$, người chơi 2 chọn $l$, với các lợi ích $(3, 1)$, hoặc $r$, với $(0, 0)$. Sau $D$, người chơi 2 chọn $l'$, với $(1, 2)$, hoặc $r'$, với $(2, 1)$. Viết dạng chiến lược, tìm mọi cân bằng Nash thuần, và tìm cân bằng hoàn hảo trò chơi con.
:::

::: exercise exr:exgm-three-players {level=1}
Ba người chơi, mỗi người đi một lần, theo thứ tự 1, 2, 3, và mỗi người thấy các nước đi trước đó. Người chơi 1 chọn $L$ hoặc $R$, người chơi 2 chọn $l$ hoặc $r$, và người chơi 3 chọn $u$ hoặc $d$. Các lợi ích là
$$ \begin{aligned} & L l u \colon (1, 2, 0) , \quad L l d \colon (0, 0, 1) , \quad L r u \colon (2, 1, 1) , \quad L r d \colon (3, 0, 0) , \\ & R l u \colon (0, 3, 2) , \quad R l d \colon (1, 1, 1) , \quad R r u \colon (2, 2, 0) , \quad R r d \colon (0, 1, 3) . \end{aligned} $$
Đếm các chiến lược thuần của mỗi người chơi, và tìm cân bằng hoàn hảo trò chơi con bằng quy nạp lùi.
:::

::: exercise exr:exgm-count-depth-four {level=1}
Trong một cây có độ sâu bốn, mỗi lịch sử có độ dài nhỏ hơn bốn có hai nước đi, và các người chơi đi theo thứ tự 1, 2, 1, 2. Đếm các chiến lược thuần của mỗi người chơi. Nếu người chơi 2 cố định một chiến lược, thì người chơi 1 có thể đi đến bao nhiêu lịch sử kết thúc khác nhau?
:::

::: exercise exr:exgm-ultimatum-cents {level=1}
Trong trò chơi tối hậu thư của @ex:exgm-ultimatum, cho các đề nghị là các số nguyên xu $y \in \{ 0, 1, \dots, 100 \}$. Tìm mọi cân bằng hoàn hảo trò chơi con trong các chiến lược thuần.
:::

::: exercise exr:exgm-depth-three-nash {level=2}
Tìm mọi cân bằng Nash thuần của trò chơi của @ex:exgm-depth-three. Với mỗi cân bằng không hoàn hảo trò chơi con, nêu nước đi mà một người chơi sẽ không thực hiện nếu ván đi đến nó.
:::

::: exercise exr:exgm-nim {level=2}
Trong trò chơi Nim, hai người chơi lần lượt đi. Một nước đi lấy đi một hoặc nhiều vật từ một đống, và người lấy vật cuối cùng thắng. Bắt đầu với các đống có $1$, $2$ và $3$ vật. Bằng quy nạp lùi, chứng minh rằng người chơi thứ hai có thể buộc được một trận thắng. Gợi ý: trước hết chứng minh rằng hai đống bằng nhau là một thế thua đối với người đi.
:::

::: exercise exr:exgm-forgetful {level=2}
Một người chơi chọn $L$ hoặc $R$. Sau đó cô chọn $l$ hoặc $r$, nhưng cô đã quên nước đi đầu tiên của mình, nên các lịch sử $(L)$ và $(R)$ tạo thành một tập thông tin. Cô nhận $1$ sau $(L, l)$ và sau $(R, r)$, và $0$ trong các trường hợp khác. Chứng minh rằng chiến lược hỗn hợp chơi $L l$ và $R r$, mỗi chiến lược với xác suất $\frac12$, không tương đương với chiến lược hành vi nào. Giả thiết nào của @thm:exgm-kuhn không thỏa mãn?
:::

::: exercise exr:exgm-driver {level=2}
Lấy người lái xe đãng trí của @ex:exgm-absent-minded, người dự định đi tiếp với xác suất $p$ tại mỗi ngã rẽ.

1. Cô đang ở một ngã rẽ. Chứng minh rằng xác suất có điều kiện để đó là ngã rẽ thứ nhất là $\alpha = 1/(1 + p)$, nếu cô cân hai ngã rẽ theo mức độ thường xuyên mà kế hoạch đi qua chúng.
2. Cho $p = \frac23$. Tại ngã rẽ, với niềm tin này, cô có thể chọn một xác suất mới $q$ để đi tiếp, tại đây và tại ngã rẽ sau nếu cô đến đó. Chứng minh rằng lợi ích kỳ vọng của cô là $(8 + 6 q - 9 q^2)/5$, nên cô muốn $q = \frac13$ chứ không phải $\frac23$.
3. Tìm $p$ mà với nó lựa chọn mới $q = p$ là tốt nhất khi niềm tin là $\alpha = 1/(1 + p)$.
4. Nếu cô chỉ có thể đổi nước đi của mình tại ngã rẽ nơi cô đang đứng, và dự tính theo $p$ ở ngã rẽ kia, chứng minh rằng $p = \frac23$ là tốt nhất cho cô.
:::

::: exercise exr:exgm-finite-horizon {level=2}
Trong trò chơi mặc cả của @sec:exgm-bargaining, cho $\delta_1 = \delta_2 = \delta$, và cho cả hai người chơi nhận $0$ nếu không có thỏa thuận trong các kỳ $0, 1, \dots, T - 1$. Chứng minh rằng trò chơi có đúng một cân bằng hoàn hảo trò chơi con, trong đó người chơi 1 nhận
$$ x(T) = \frac{1 - (-\delta)^T}{1 + \delta} , $$
và tìm giới hạn của $x(T)$ khi $T \to \infty$.
:::

::: exercise exr:exgm-breakdown {level=2}
Đổi trò chơi mặc cả: không có chiết khấu, nhưng sau mỗi lần từ chối, cuộc đàm phán đổ vỡ với xác suất $q \in (0, 1)$, do may rủi rút ra, và khi đó cả hai người chơi nhận $0$. Trò chơi này vô hạn và có các nước đi may rủi, nên nó nằm ngoài @def:exgm-extensive-game. Lấy @eq:exgm-expected-payoff làm các lợi ích kỳ vọng của nó: với mỗi bộ chiến lược thuần, tổng có nhiều nhất đếm được số hạng khác $0$. Chứng minh rằng trò chơi này có cùng cân bằng hoàn hảo trò chơi con như trò chơi của @thm:exgm-rubinstein với $\delta_1 = \delta_2 = 1 - q$, và người chơi 1 nhận $1/(2 - q)$.
:::

::: exercise exr:exgm-kuhn-compute {level=2 compute=true}
Với gói `examples/C21/extensive`, dựng poker của Kuhn bằng `KuhnPoker`, giải nó bằng `Solve`, và in ra giá trị và các chiến lược hành vi. Sau đó kiểm tra giá trị bằng dạng chiến lược, qua `StrategicForm` và bộ giải trò chơi ma trận của `examples/C21/zerosum`, và kiểm tra bằng `BestResponse` rằng mỗi chiến lược tính được bảo đảm giá trị.
:::

::: exercise exr:exgm-never-stop {level=3}
Một người chơi chọn, tại mỗi thời điểm $t = 0, 1, 2, \dots$, dừng hoặc tiếp tục, cho đến khi cô dừng. Cô nhận $1$ nếu cô không bao giờ dừng và $0$ nếu cô dừng tại một thời điểm nào đó. Chứng minh rằng chiến lược "dừng tại mọi thời điểm" qua được phép thử của @prop:exgm-one-shot tại mọi lịch sử, nhưng nó không hoàn hảo trò chơi con. Giả thiết nào của mệnh đề không thỏa mãn?
:::

::: exercise exr:exgm-undominated {level=3}
Trong một trò chơi ba người chơi, người chơi 2 và 3 luôn nhận $0$. Người chơi 1 chọn $T$ hoặc $B$, người chơi 2 chọn $L$ hoặc $R$, và người chơi 3 chọn $l$ hoặc $r$. Người chơi 1 nhận $0$ sau $B$, và sau $T$ cô nhận $0$, $1$, $1$ và $-1$ trước $(L, l)$, $(L, r)$, $(R, l)$ và $(R, r)$. Chứng minh rằng $(B, L, l)$ là một cân bằng Nash trong đó không người chơi nào dùng một chiến lược bị trội yếu, nhưng nó không hoàn hảo. Vậy chiều đảo của phần 2 của @thm:exgm-perfect-exists không đúng.
:::

::: exercise exr:exgm-signal {level=3}
Người gia nhập chọn $\mathrm{Out}$, với các lợi ích $(0, 2)$, hoặc vào bằng $\mathrm{In}_1$ hoặc $\mathrm{In}_2$. Người đương nhiệm thấy rằng người gia nhập đã vào nhưng không thấy bằng đường nào, và chọn $F$ hoặc $A$. Các lợi ích là $(-1, -1)$ sau $(\mathrm{In}_1, F)$, $(2, 1)$ sau $(\mathrm{In}_1, A)$, $(-1, 1)$ sau $(\mathrm{In}_2, F)$ và $(1, 0)$ sau $(\mathrm{In}_2, A)$. Cho $\mu$ là niềm tin của người đương nhiệm rằng người gia nhập đã vào bằng $\mathrm{In}_1$, và cho $\varphi$ là xác suất của $F$. Tìm mọi cân bằng tuần tự.
:::

::: exercise exr:exgm-agent-signal {level=3}
Với trò chơi của @exr:exgm-signal, tìm mọi cân bằng hoàn hảo của dạng tác nhân, và các giới hạn của các niềm tin $\mathbb{P}_{\beta^k}(\mathrm{In}_1) / \mathbb{P}_{\beta^k}(\{ \mathrm{In}_1, \mathrm{In}_2 \})$ dọc theo các dãy run tay của chúng. Kiểm tra rằng chúng cho đúng các cân bằng tuần tự.
:::

::: exercise exr:exgm-lean-zermelo {level=2 lean=true}
Trong Lean với Mathlib, định nghĩa một kiểu quy nạp gồm các cây thắng và thua hữu hạn với hai người chơi. Một lá nêu tên người thắng, và một nút nêu tên người chơi đi và có các con `Fin n → GTree`. Định nghĩa bằng quy nạp khi nào người chơi `p` có thể buộc được một trận thắng trong một cây, và chứng minh rằng trong mọi cây, đúng một trong hai người chơi có thể buộc được một trận thắng.
:::
