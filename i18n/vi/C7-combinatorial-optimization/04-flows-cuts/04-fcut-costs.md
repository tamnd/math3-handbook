---
title: "Luồng có chi phí"
source: content/C7-combinatorial-optimization/04-flows-cuts/04-fcut-costs.md
source_hash: "ac380cce"
translator: agent
reviewed_by: ""
---

Hai nhà máy P và Q cung cấp hàng cho ba cửa hàng X, Y và Z. P có 5 tấn và Q có 4 tấn. Các cửa hàng cần 3, 2 và 4 tấn. Bảng sau cho chi phí của một tấn trên mỗi tuyến. Xe tải từ Q đến Z chỉ chở được 3 tấn.

| | X (3) | Y (2) | Z (4) |
| --- | --- | --- | --- |
| P (5) | 2 | 3 | 6 |
| Q (4) | 4 | 1 | 2 |

Một kế hoạch đầu tiên gửi 3 tấn từ P đến X, 2 tấn từ P đến Z, 2 tấn từ Q đến Y và 2 tấn từ Q đến Z. Nó tốn $6 + 12 + 2 + 4 = 24$. Bạn có cải thiện được nó không? Tuyến đắt là PZ. Hãy gửi bớt một tấn ở đó, và thêm một tấn từ Q đến Z. Khi đó Q thiếu một tấn cho Y, và P có thể gửi tấn ấy. Thay đổi này tốn $-6 + 2 - 1 + 3 = -2$. Kế hoạch mới tốn 22. Còn lại hai câu hỏi. Có phải mọi cải thiện đều thuộc loại này, một thay đổi đi theo vòng tròn? Và làm sao biết 22 là tốt nhất?

## Bài toán

::: definition def:fcut-min-cost (Luồng có chi phí nhỏ nhất)
Cho $D = (V, A)$ là một đồ thị có hướng với các khả năng thông qua $0 \le u(a) \le \infty$ và các chi phí thực $c(a)$. Cho $b(v)$ là các số thực có $\sum_{v \in V} b(v) = 0$, gọi là các *lượng cung cấp* (supply). Một *luồng chấp nhận được* là một hàm $f$ trên các cung, có $0 \le f \le u$ và
$$ f(\delta^+(v)) - f(\delta^-(v)) = b(v) \quad \text{với mỗi } v \in V . $$ {#eq:fcut-supply}
Chi phí của nó là $c(f) = \sum_{a \in A} c(a) f(a)$. Một **luồng có chi phí nhỏ nhất** là một luồng chấp nhận được với chi phí nhỏ nhất.
:::

Một đỉnh có $b(v) < 0$ là một khách hàng. [[transportation-problem|Bài toán vận tải]] của C4 (@def:lpsx-transportation) là trường hợp của ví dụ, với một cung cho mỗi tuyến. Nếu $b(s) = k$, $b(t) = -k$ và mọi lượng cung cấp khác bằng 0, thì các luồng chấp nhận được là các luồng có giá trị $k$ từ $s$ đến $t$. Nếu mọi lượng cung cấp bằng 0, ta gọi một luồng chấp nhận được là một *lưu thông*. Trong D12, các số $-b(v)$ được gọi là nhu cầu, và một lần tính luồng lớn nhất quyết định xem có luồng chấp nhận được hay không (@prop:flw-circulation). Nếu các dữ liệu là số nguyên và có một luồng chấp nhận được, thì lần tính ấy còn cho một luồng nguyên.

Mạng thặng dư $D_f$ cũng có chi phí. Cung thuận $a$ tốn $c(a)$. Cung ngược $\bar a$ tốn $-c(a)$, vì gửi trả lại một đơn vị tiết kiệm được $c(a)$. Nếu $C$ là một chu trình trong $D_f$, ta có thể gửi $x$ đơn vị đi một vòng theo nó, miễn là $x$ nhiều nhất bằng phần còn trống nhỏ nhất trên $C$. Các lượng dư giữ nguyên, và chi phí thay đổi một lượng $x \cdot c(C)$. Với kế hoạch đầu tiên, chu trình P, Y, Q, Z, P có chi phí $3 - 1 + 2 - 6 = -2$. @fig:fcut-residual vẽ nó.

::: figure fig:fcut-residual {fig=c7-fcut-residual width=0.95}
Bên trái: kế hoạch đầu tiên với chi phí 24. Con số trên một cung là luồng của cung đó, và các cung nét đứt không chở gì. Bên phải: mạng thặng dư của kế hoạch này. Con số trên một cung là chi phí của cung. Các cung nét liền là cung thuận, các cung nét đứt là cung ngược. Các cung nét đậm tạo thành chu trình P, Y, Q, Z, P với chi phí $3 - 1 + 2 - 6 = -2$.
:::

::: pitfall pit:fcut-two-arcs (Hai cung ngược chiều nhau)
Cho $a$ là một cung từ $v$ đến $w$ với chi phí 2, và $a'$ là một cung từ $w$ đến $v$ với chi phí 5 và đang có luồng. Khi đó $D_f$ có hai cung từ $v$ đến $w$: cung $a$ với chi phí 2, và $\bar a'$ với chi phí $-5$. Một con số cho cặp $(v, w)$ không thể mô tả cả hai. Đó là lý do ta đặt tên cho các cung.
:::

## Hiệu của hai luồng

Mọi cải thiện đều được ghép từ các chu trình.

::: lemma lem:fcut-difference (Hiệu của hai luồng) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $f$ và $f'$ là hai luồng chấp nhận được. Khi đó có nhiều nhất $m$ chu trình $C_1, \dots, C_r$ trong $D_f$ và các lượng dương $x_1, \dots, x_r$ sao cho $f$ trở thành $f'$ nếu ta gửi $x_i$ đơn vị đi một vòng theo $C_i$ với mỗi $i$. Không cung nào được một chu trình dùng theo chiều thuận còn một chu trình khác dùng theo chiều ngược. Nếu $f'(a) > f(a)$, thì một $C_i$ nào đó chứa $a$, và nếu $f'(a) < f(a)$, thì một $C_i$ nào đó chứa $\bar a$. Hơn nữa
$$ c(f') - c(f) = \sum_{i=1}^{r} x_i\, c(C_i) . $$ {#eq:fcut-difference}
:::

::: proof
Định nghĩa một hàm $g$ trên các cung thuận và cung ngược. Nếu $f'(a) > f(a)$, đặt $g(a) = f'(a) - f(a)$. Nếu $f'(a) < f(a)$, đặt $g(\bar a) = f(a) - f'(a)$. Ở mọi chỗ khác, $g$ bằng 0. Các giá trị của $g$ nhiều nhất bằng phần còn trống trong $D_f$, vì $0 \le f' \le u$. Với mỗi đỉnh $v$, lượng dư của $g$ là $\operatorname{ex}_{f'}(v) - \operatorname{ex}_f(v) = -b(v) + b(v) = 0$. Vậy theo @thm:fcut-decomposition, $g$ là tổng của nhiều nhất $m$ chu trình với các lượng dương. Chúng chỉ dùng các cung có $g > 0$. Trong $a$ và $\bar a$ chỉ có một cung như thế. Chi phí là tuyến tính, và từ đó có @eq:fcut-difference.
:::

Khi nào có một luồng có chi phí nhỏ nhất? Phải có một luồng chấp nhận được. Và không được có chu trình nào của $D$ có chi phí âm mà chỉ gồm các cung có khả năng thông qua vô hạn, vì nếu có, ta cứ gửi thêm mãi theo chu trình ấy. Hai điều kiện này là đủ. Để thấy điều đó, hãy cố định một luồng chấp nhận được $f$. Một chu trình của $D_f$ có chi phí âm thì có một cung với phần còn trống hữu hạn, vì các cung ngược luôn có phần còn trống hữu hạn. Vậy trong @eq:fcut-difference, lượng $x_i$ của mỗi chu trình âm nhiều nhất bằng một cận $M$ chỉ phụ thuộc vào $f$. Chỉ có hữu hạn chu trình. Vậy $c(f') - c(f)$ bị chặn dưới với mọi $f'$ chấp nhận được. Một bài toán quy hoạch tuyến tính có nghiệm chấp nhận được và bị chặn thì có nghiệm tối ưu (@cor:lpsx-three-outcomes).

## Các giá

Bây giờ đến câu hỏi thứ hai: điều gì chứng minh rằng một kế hoạch là tốt nhất? Giả sử một tấn hàng có một giá ở mỗi nơi. Một nhà buôn mua một tấn tại $v$ với giá $\pi(v)$, trả $c(a)$ cho việc vận chuyển, và bán nó tại $w$ với giá $\pi(w)$. Cô ấy lỗ $c(a) + \pi(v) - \pi(w)$. Đó chính là [[reduced-cost|chi phí rút gọn]] $c_\pi(a)$ của @def:spst-potential. Nếu các giá đều đúng, thì không chuyến buôn nào còn làm được mà có lãi.

::: theorem thm:fcut-optimality (Ba dấu hiệu của một luồng rẻ nhất) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Với một luồng chấp nhận được $f$, các điều sau tương đương.

1. $f$ là một luồng có chi phí nhỏ nhất.
2. $D_f$ không có chu trình âm.
3. Có các số $\pi(v)$, mỗi đỉnh một số, sao cho
$$ c_\pi(a) \ge 0 \ \text{ nếu } f(a) < u(a) \quad \text{và} \quad c_\pi(a) \le 0 \ \text{ nếu } f(a) > 0 . $$ {#eq:fcut-slack}
:::

::: proof
*1 kéo theo 2.* Nếu $D_f$ có một chu trình âm, hãy gửi một lượng dương đi một vòng theo nó. Việc này làm luồng rẻ hơn.

*2 kéo theo 3.* Theo @sec:spst-potentials, một đồ thị có hướng không có chu trình âm thì có một thế chấp nhận được. Cho $\pi$ là một thế như vậy cho $D_f$ với các chi phí của nó. Với một cung thuận $a = (v, w)$, tức là khi $f(a) < u(a)$, nó nói rằng $c_\pi(a) \ge 0$. Với một cung ngược $\bar a$ từ $w$ đến $v$, tức là khi $f(a) > 0$, nó nói rằng $-c(a) + \pi(w) - \pi(v) \ge 0$. Đó là $c_\pi(a) \le 0$.

*3 kéo theo 1.* Điều kiện nói rằng mọi cung của $D_f$ có chi phí rút gọn không âm. Cho $f'$ là một luồng chấp nhận được, và lấy các chu trình $C_i$ của @lem:fcut-difference. Theo @eq:spst-telescope, một chu trình có cùng chi phí với $c$ và với $c_\pi$. Vậy mỗi $c(C_i) = c_\pi(C_i) \ge 0$, và theo @eq:fcut-difference, $c(f') \ge c(f)$.
:::

Hãy đọc @eq:fcut-slack như một quy tắc cho ba loại cung. *Một cung lỗ không chở gì. Một cung có lãi thì đầy. Một cung chỉ được dùng một phần thì hòa vốn.* Đó là các điều kiện bù của bài toán quy hoạch tuyến tính (@prop:pldy-slackness). Các giá là các ẩn của bài toán đối ngẫu. Trong C4, trường hợp không có khả năng thông qua chỉ có hai loại tuyến (@prop:lpsx-transport-dual).

::: example ex:fcut-transport (Các giá cho các cửa hàng)
Kế hoạch thứ hai gửi 3 tấn từ P đến X, 1 tấn từ P đến Y, 1 tấn từ P đến Z, 1 tấn từ Q đến Y và 3 tấn từ Q đến Z. Nó tốn $6 + 3 + 6 + 1 + 6 = 22$. Hãy lấy các giá $\pi = 0, 2$ tại P và Q và $2, 3, 6$ tại X, Y và Z. Các chi phí rút gọn như sau.

| | X | Y | Z |
| --- | --- | --- | --- |
| P | $2 + 0 - 2 = 0$ | $3 + 0 - 3 = 0$ | $6 + 0 - 6 = 0$ |
| Q | $4 + 2 - 2 = 4$ | $1 + 2 - 3 = 0$ | $2 + 2 - 6 = -2$ |

Tuyến QX lỗ 4, và nó không chở gì. Tuyến QZ lãi 2, và nó đầy với 3 tấn. Mọi tuyến khác có chi phí rút gọn 0. Vậy 22 là chi phí nhỏ nhất, và năm con số chứng minh điều đó.

Khoản lãi có một ý nghĩa riêng. Nếu xe tải trên QZ chở được tấn thứ tư, chi phí sẽ giảm 2. Với khả năng thông qua 4, kế hoạch tốt nhất gửi 3 và 2 tấn từ P đến X và Y, và 4 tấn từ Q đến Z, và nó tốn $6 + 6 + 8 = 20$.
:::

::: pitfall pit:fcut-price-signs (Giá tăng theo chiều nào?)
Dọc theo một cung được dùng, giá tăng ít nhất bằng chi phí vận chuyển: $\pi(w) \ge \pi(v) + c(a)$. Đó là dấu của Chương 3 (@pit:spst-sign). Trong những cuốn sách dùng dấu kia, giá giảm dần. Hãy thử công thức của bạn với một cung đầy, cung này không được lỗ.
:::

::: check chk:fcut-costs
1. Cửa hàng X cần 2 tấn và cửa hàng Z cần 5 tấn. Có kế hoạch nào chấp nhận được không? Kế hoạch tốt nhất tốn bao nhiêu, và các giá của @ex:fcut-transport có còn chứng minh được điều đó không?
2. Một kế hoạch gửi 1 tấn từ P đến X, 4 tấn từ P đến Z, 2 tấn từ Q đến X và 2 tấn từ Q đến Y. Tìm một chu trình âm trong mạng thặng dư của nó.
3. Mọi chi phí tăng thêm 1. Bây giờ những kế hoạch nào là tốt nhất? Điều này có đúng với mọi mạng khác không?
:::
