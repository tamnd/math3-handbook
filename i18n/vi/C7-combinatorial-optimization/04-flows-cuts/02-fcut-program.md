---
title: "Bài toán quy hoạch tuyến tính của luồng"
source: content/C7-combinatorial-optimization/04-flows-cuts/02-fcut-program.md
source_hash: "122fd796"
translator: agent
reviewed_by: ""
---

Đây là một mạng nhỏ có bốn đỉnh, và một danh sách độ cao.

| cung | $s \to a$ | $s \to b$ | $a \to b$ | $a \to t$ | $b \to t$ |
| --- | --- | --- | --- | --- | --- |
| khả năng thông qua | 4 | 2 | 2 | 1 | 3 |
| độ cao tăng thêm | $0.4$ | $0.7$ | $0.3$ | $0.6$ | $0.3$ |

Các độ cao là 0 tại $s$, $0.4$ tại $a$, $0.7$ tại $b$ và 1 tại $t$. Cho một luồng có giá trị $k$ đi từ $s$ đến $t$. Mỗi đơn vị leo từ độ cao 0 lên độ cao 1. Tổng cộng cả luồng leo được $k$. Nhưng cung $s \to a$ chỉ có thể nâng nhiều nhất 4 đơn vị, mỗi đơn vị lên thêm $0.4$, và cứ thế với các cung khác. Vậy
$$ k \le 4 \cdot 0.4 + 2 \cdot 0.7 + 2 \cdot 0.3 + 1 \cdot 0.6 + 3 \cdot 0.3 = 5.1 . $$
Các độ cao cho một cận của mọi luồng. Mục này hỏi những độ cao nào cho cận tốt nhất, và câu trả lời là: các độ cao chỉ gồm 0 và 1. Chúng chính là các lát cắt.

## Mạng có tên cho các cung

Trong chương này $D = (V, A)$ là một đồ thị có hướng hữu hạn có $n$ đỉnh và $m$ cung. Mỗi cung $a$ có một khả năng thông qua $u(a) \ge 0$. Từ @sec:fcut-costs trở đi, nó còn có một chi phí $c(a)$. D12 viết $c$ cho các khả năng thông qua (@def:flw-network). *Trong C7, chữ $c$ luôn chỉ chi phí, còn $u$ chỉ khả năng thông qua.* Đồ thị có thể có cung song song, khuyên, và các cung theo cả hai chiều giữa hai đỉnh. Ta đặt tên cho các cung chứ không cho các cặp đỉnh, vì hai cung song song có thể có chi phí khác nhau.

Một [[network-flow|luồng]] từ $s$ đến $t$ là một hàm $f$ trên các cung, có $0 \le f(a) \le u(a)$ và được bảo toàn tại mỗi đỉnh $v \ne s, t$. Với một hàm $f$ bất kỳ trên các cung, cho $f(B)$ là tổng của $f$ trên một tập cung $B$. *Lượng dư* (excess) của $v$ là phần đi vào trừ phần đi ra:
$$ \operatorname{ex}_f(v) = f(\delta^-(v)) - f(\delta^+(v)) . $$ {#eq:fcut-excess}
Điều kiện bảo toàn nói rằng $\operatorname{ex}_f(v) = 0$, và giá trị của một luồng là $-\operatorname{ex}_f(s) = \operatorname{ex}_f(t)$. Khả năng thông qua của một lát cắt $s$-$t$ $U$, với $s \in U$ và $t \notin U$, là $u(\delta^+(U))$. Nếu xóa các khuyên và cộng gộp các cung song song, bạn được một mạng của D12 có cùng các giá trị và cùng các lát cắt. Vậy các định lý của D12 đúng ở đây.

[[residual-network|Mạng thặng dư]] $D_f$ cũng dùng tên của các cung. Với mỗi cung $a = (v, w)$ có $f(a) < u(a)$, nó có *cung thuận* $a$ từ $v$ đến $w$ với phần còn trống $u(a) - f(a)$. Với mỗi cung $a$ có $f(a) > 0$, nó có *cung ngược* $\bar a$ từ $w$ đến $v$ với phần còn trống $f(a)$. Gửi $x$ đơn vị dọc theo một cung thuận nghĩa là tăng $f(a)$ thêm $x$, còn gửi chúng dọc theo $\bar a$ nghĩa là giảm $f(a)$ đi $x$. D12 cộng phần còn trống của mọi cung từ $v$ đến $w$ (@def:flw-residual). Ta giữ chúng riêng ra.

## Bài toán đối ngẫu

Hãy viết bài toán luồng lớn nhất thành một bài toán quy hoạch tuyến tính, với một ẩn $f(a)$ cho mỗi cung:
$$ \max\ f(\delta^+(s)) - f(\delta^-(s)) \quad \text{với ràng buộc} \quad \operatorname{ex}_f(v) = 0 \ (v \ne s, t), \quad 0 \le f \le u . $$ {#eq:fcut-primal}
Giả sử mọi khả năng thông qua đều hữu hạn. Các quy tắc của @prop:pldy-duality cho một ẩn $y(a) \ge 0$ ứng với mỗi khả năng thông qua và một ẩn tự do $p(v)$ ứng với mỗi đỉnh trong. Đặt $\pi(v) = 1 - p(v)$ với các đỉnh trong, $\pi(s) = 0$ và $\pi(t) = 1$. Khi đó ràng buộc cho cung $a = (v, w)$ là $\pi(w) - \pi(v) \le y(a)$, và bài toán đối ngẫu là
$$ \min\ \sum_{a \in A} u(a)\, y(a) \quad \text{với ràng buộc} \quad y \ge 0, \quad \pi(s) = 0, \ \pi(t) = 1, \quad \pi(w) - \pi(v) \le y(a) . $$ {#eq:fcut-dual}
Vậy $\pi$ là một thế chấp nhận được cho các độ dài $y$, và nó nâng $t$ lên cao hơn $s$ đúng 1. Theo @thm:spst-duality, ta cũng có thể nói điều này mà không cần $\pi$. *Hãy chọn các độ dài $y \ge 0$ sao cho mỗi đường đi từ $s$ đến $t$ có độ dài ít nhất là 1, và làm cho $\sum u(a) y(a)$ nhỏ*. Ta gọi một cặp $(\pi, y)$ chấp nhận được là một *lát cắt phân số*. Một lát cắt $s$-$t$ $U$ là một trường hợp riêng: đặt $\pi = 0$ trên $U$ và $\pi = 1$ ở ngoài $U$, và $y(a) = 1$ với các cung đi ra khỏi $U$.

Trong ví dụ, $y$ là độ cao tăng thêm, và giá trị là $5.1$. Bây giờ hãy cắt mạng ở một độ cao $\theta$. Bên dưới $\theta$ là tập $U_\theta$ gồm các đỉnh có $\pi(v) < \theta$.

| độ cao | tập $U_\theta$ | các cung đi ra khỏi nó | khả năng thông qua |
| --- | --- | --- | --- |
| $0 < \theta \le 0.4$ | $\{s\}$ | $sa$, $sb$ | 6 |
| $0.4 < \theta \le 0.7$ | $\{s, a\}$ | $sb$, $ab$, $at$ | 5 |
| $0.7 < \theta \le 1$ | $\{s, a, b\}$ | $at$, $bt$ | 4 |

Nếu $\theta$ là một độ cao ngẫu nhiên, phân bố đều giữa 0 và 1, thì khả năng thông qua kỳ vọng là $0.4 \cdot 6 + 0.3 \cdot 5 + 0.3 \cdot 4 = 5.1$. Đó chính là giá trị của lát cắt phân số. Ít nhất một trong ba lát cắt phải không đắt hơn trung bình. Ở đây có hai lát cắt như thế, với 5 và với 4. @fig:fcut-threshold cho thấy các độ cao.

::: figure fig:fcut-threshold {fig=c7-fcut-threshold width=0.75}
Lát cắt phân số của ví dụ. Vị trí theo chiều dọc của một đỉnh là độ cao $\pi(v)$ của nó, và con số ở một cung là khả năng thông qua của cung. Đường nét đứt ở độ cao $0.55$ tách $s$ và $a$ khỏi $b$ và $t$. Ba cung nét đậm đi lên qua đường này, và các khả năng thông qua của chúng có tổng bằng 5.
:::

::: theorem thm:fcut-lp-duality (Từ một lát cắt phân số đến một lát cắt) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $D$ là một đồ thị có hướng với các khả năng thông qua hữu hạn $u \ge 0$, và cho $s \ne t$. Cho $(\pi, y)$ là một lát cắt phân số, và cho $\theta$ phân bố đều trong $(0, 1]$. Khi đó $U_\theta = \{ v : \pi(v) < \theta \}$ luôn là một lát cắt $s$-$t$, và
$$ \mathbb{E}\, u(\delta^+(U_\theta)) \le \sum_{a \in A} u(a)\, y(a) . $$
Vậy với một $\theta$ nào đó, lát cắt $U_\theta$ không đắt hơn $(\pi, y)$. Bài toán đối ngẫu @eq:fcut-dual có một nghiệm tối ưu là một lát cắt, và giá trị của nó là giá trị lớn nhất của một luồng.
:::

::: proof
Vì $0 < \theta \le 1$, tập $U_\theta$ chứa $s$ và không chứa $t$. Cung $a = (v, w)$ đi ra khỏi $U_\theta$ khi và chỉ khi $\pi(v) < \theta \le \pi(w)$. Các số $\theta$ có tính chất này tạo thành một khoảng có độ dài nhiều nhất là $\max(0, \pi(w) - \pi(v)) \le y(a)$. Vậy $a$ đi ra khỏi $U_\theta$ với xác suất nhiều nhất là $y(a)$. Nhân với $u(a)$ rồi cộng trên mọi cung, ta được bất đẳng thức cần chứng minh. Một số ngẫu nhiên nhiều nhất bằng kỳ vọng của nó ở ít nhất một kết cục, nên có một lát cắt $U_\theta$ với $u(\delta^+(U_\theta)) \le \sum u(a) y(a)$.

Chỉ có hữu hạn lát cắt. Cho $U$ là một lát cắt rẻ nhất. Theo điều vừa chứng minh, không lát cắt phân số nào rẻ hơn $U$, nên $U$ là tối ưu cho bài toán đối ngẫu. Bài toán @eq:fcut-primal có nghiệm chấp nhận được, vì $f = 0$ là một luồng, và giá trị của nó nhiều nhất là $u(\delta^+(s))$. Theo @prop:pldy-duality, cả hai bài toán có nghiệm tối ưu với cùng một giá trị. Do đó giá trị lớn nhất của một luồng là $u(\delta^+(U))$.
:::

Đây là một chứng minh nữa của @thm:flw-max-flow-min-cut, bằng tính đối ngẫu và không cần đường tăng. Nó còn cho thấy rằng *mỗi* lát cắt phân số đều có thể làm tròn mà không mất gì. Điều này hiếm khi xảy ra. Trong Chương 3, bài toán nới lỏng theo lát cắt của cây khung có thể mất đến một hệ số 2 (@prop:spst-cut-gap).

Nếu không có đường đi nào từ $s$ đến $t$ thì sao? Khi đó giá trị lớn nhất là 0. Tập các đỉnh tới được từ $s$ là một lát cắt mà không cung nào đi ra, với khả năng thông qua 0. Còn nếu một số khả năng thông qua là vô hạn thì sao? Nếu mỗi đường đi từ $s$ đến $t$ có một cung với khả năng thông qua hữu hạn, thì có một lát cắt với khả năng thông qua hữu hạn $K$. Khi đó ta có thể thay $\infty$ bằng $K + 1$ mà luồng lớn nhất và lát cắt nhỏ nhất không thay đổi. Nếu không, có một đường đi chỉ gồm các khả năng thông qua vô hạn, và giá trị không có cận trên.

## Luồng được ghép từ các đường đi và chu trình

Một luồng là một danh sách các số trên các cung. Một người lái xe thì muốn một danh sách các đường đi. D12 có định lý sau dưới dạng một bài tập cho các mạng không có cung đi vào $s$ hay đi ra khỏi $t$ (@exr:flw-decomposition).

::: theorem thm:fcut-decomposition (Sự phân tích luồng) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $f \ge 0$ là một hàm trên các cung của $D$, có $\operatorname{ex}_f(v) = 0$ với mọi $v \ne s, t$ và có giá trị $k \ge 0$. Gọi $m'$ là số cung có $f(a) > 0$. Khi đó có nhiều nhất $m'$ đường đi từ $s$ đến $t$ và chu trình, mỗi cái với một lượng dương, sao cho $f(a)$ là tổng các lượng của những đường đi và chu trình chứa $a$. Các lượng của các đường đi có tổng bằng $k$. Nếu $f$ nguyên, có thể chọn các lượng là số nguyên. Nếu lượng dư bằng 0 tại mọi đỉnh, thì chỉ cần các chu trình.
:::

::: proof
Trong chứng minh này, một cung có $f(a) > 0$ được gọi là một cung có luồng. *Trước hết lấy các chu trình ra*. Chừng nào các cung có luồng còn chứa một chu trình $C$, cho $x$ là $f(a)$ nhỏ nhất trên $C$, ghi lại $C$ với lượng $x$, và trừ $x$ khỏi $f$ trên $C$. Mọi lượng dư giữ nguyên, nên giá trị vẫn là $k$. Ít nhất một cung có luồng của $C$ trở thành cung rỗng.

*Bây giờ các cung có luồng không chứa chu trình nào.* Nếu không còn cung có luồng nào, thì $k = 0$ và ta xong. Nếu còn, hãy bắt đầu với một cung có luồng bất kỳ và đi tiếp về phía trước. Tại một đỉnh $v \ne s, t$ có luồng đi vào, nên cũng có luồng đi ra, và ta có thể đi tiếp. Không đỉnh nào gặp lại lần thứ hai, vì không có chu trình. Vậy hành trình kết thúc ở $s$ hoặc ở $t$. Cũng như thế, ta đi ngược lại từ cung đầu tiên và kết thúc ở $s$ hoặc ở $t$. Hai điểm kết thúc này khác nhau, cũng vì không có chu trình. Vậy mỗi cung có luồng nằm trên một đường đi gồm các cung có luồng, từ $s$ đến $t$ hoặc từ $t$ đến $s$. Hai loại này không thể cùng có mặt, vì một đường đi từ $s$ đến $t$ và một đường đi từ $t$ đến $s$ chứa một chu trình.

Hãy lấy một đường đi $P$ như thế, cho $x$ là $f(a)$ nhỏ nhất trên nó, ghi lại, và trừ đi. Lại có một cung có luồng trở thành cung rỗng, và không có cung có luồng mới nào xuất hiện. Lặp lại cho đến khi $f = 0$. Mọi đường đi có cùng một chiều. Nếu chúng đi từ $t$ đến $s$, thì giá trị $k$ sẽ là số đối của tổng các lượng, một số âm. Vậy mọi đường đi đều đi từ $s$ đến $t$, và các lượng của chúng có tổng bằng $k$.

Mỗi bước làm rỗng ít nhất một trong $m'$ cung có luồng, nên có nhiều nhất $m'$ phần. Các lượng có được từ $f$ bằng các phép trừ, nên chúng là số nguyên nếu $f$ nguyên. Nếu mọi lượng dư bằng 0, thì $k = 0$, và sau khi lấy các chu trình ra thì không còn lại gì.
:::

Danh sách các đường đi và chu trình này là một **phân tích luồng** của $f$. Để tìm các phần cho nhanh, hãy đi dọc theo các cung có luồng, trước hết từ $s$, về sau, khi không còn luồng nào ra khỏi $s$, từ một đỉnh khác bất kỳ. Nếu gặp lại một đỉnh, hãy lấy chu trình đó ra. Nếu hành trình đang ở $t$ và không cung có luồng nào đi ra khỏi $t$, hãy lấy đường đi đó ra. Mỗi đỉnh nhớ cung đầu tiên còn luồng trong các cung đi ra khỏi nó. Khi đó tìm một chu trình hay một đường đi mất $O(n)$ bước, không kể các bước đi qua các cung rỗng. Một cung đã rỗng không bao giờ có luồng trở lại, nên các bước này tổng cộng là $O(m)$. Tất cả là $O(nm)$.

::: example ex:fcut-decomposition (Bốn phần cho chín cung)
Một luồng có giá trị 4 gồm các lượng $sa$ 3, $sb$ 1, $ac$ 2, $ad$ 1, $bc$ 2, $cd$ 1, $db$ 1, $ct$ 3 và $dt$ 1. Các cung $c \to d$, $d \to b$ và $b \to c$ tạo thành một chu trình. Hãy lấy nó ra với lượng 1. Phần còn lại là đường đi $s, a, c, t$ với lượng 2, đường đi $s, a, d, t$ với lượng 1 và đường đi $s, b, c, t$ với lượng 1. Các lượng của các đường đi có tổng bằng 4. @fig:fcut-decomposition cho thấy các phần. Cách phân tích không duy nhất. Cũng luồng ấy là tổng của các đường đi $s, a, d, b, c, t$ và $s, a, c, d, t$ và $s, a, c, t$ và $s, b, c, t$, mỗi đường với lượng 1, không có chu trình nào.
:::

::: figure fig:fcut-decomposition {fig=c7-fcut-decomposition width=0.95}
Bên trái: một luồng có giá trị 4. Con số trên một cung là luồng của cung đó. Bên phải: cũng luồng ấy, viết thành tổng của một chu trình, vẽ bằng nét chấm, với lượng 1, và ba đường đi. Đường đi $s, a, c, t$ nét liền đậm có lượng 2. Đường đi $s, a, d, t$ nét liền mảnh và đường đi $s, b, c, t$ nét đứt có lượng 1 mỗi đường.
:::

Trong @sec:fcut-costs, ta dùng định lý này cho *hiệu* của hai luồng.

::: check chk:fcut-program
1. Đổi độ cao của $b$ trong ví dụ thành $0.4$ và giữ nguyên các độ cao khác. Giá trị của lát cắt phân số là bao nhiêu, và nó chứa những lát cắt nào?
2. Chứng minh của @thm:fcut-lp-duality dùng ở đâu việc $\theta = 0$ không được phép?
3. Một luồng có giá trị 0 mà khác không. Cách phân tích của nó trông như thế nào?
:::
