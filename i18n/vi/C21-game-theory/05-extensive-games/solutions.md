---
title: "Lời giải"
source: content/C21-game-theory/05-extensive-games/solutions.md
source_hash: "3ff220a3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exgm-opening
1. Với mọi $q \ge \frac12$, vì khi đó $\mathrm{In}$ cho người gia nhập $1 - 2 q \le 0$. Người đương nhiệm nhận $2$ với mọi $q$, vì nút của nó không được đi đến.
2. Bây giờ người đương nhiệm chống trả sau $\mathrm{In}$, vì $3 > 1$, và người gia nhập đứng ngoài, vì $0 > -1$. Quy nạp lùi cho $(\mathrm{Out}, F)$.
:::

::: answer chk:exgm-trees
1. $Z = \{ (\mathrm{Out}), (\mathrm{In}, F), (\mathrm{In}, A) \}$, $H_1 = \{ \varnothing \}$ và $H_2 = \{ (\mathrm{In}) \}$. Mỗi người chơi có $2$ chiến lược thuần.
2. Người chơi 1 nói sau $0$, $2$ và $4$ lời, tại $1 + 4 + 16 = 21$ lịch sử, nên cô có $2^{21}$ chiến lược thuần. Người chơi 2 nói tại $2 + 8 + 32 = 42$ lịch sử và có $2^{42}$.
:::

::: answer chk:exgm-backward
1. Tại $(R, d)$, người chơi 1 chọn $x$, với giá trị $(3, 1)$. Tại $(R)$, người chơi 2 so sánh $3$ từ $c$ với $1$ từ $d$, và giá trị là $(1, 3)$. Tại $\varnothing$, người chơi 1 so sánh $2$ từ $L$ với $1$ từ $R$, và giá trị là $(2, 1)$.
2. Có. Ở nước đi 6, bây giờ người chơi 2 nhường, vì $1300 > 1280$. Khi đó ở mỗi nước đi trước đó, người đi so sánh một lần lấy với $2560$ hoặc $1300$, là số lớn hơn, và nhường. Bây giờ quy nạp lùi nhường ở mọi nước đi.
:::

::: answer chk:exgm-information
1. Người chơi 1 có $4$ chiến lược và người chơi 2 có $2$. Với các hàng $bb$, $bc$, $cb$, $cc$ (nước đi với $\mathsf{H}$ viết trước) và các cột bỏ và theo, các lợi ích của người chơi 1 là $(1, 0)$, $(0, \frac12)$, $(1, -\frac12)$ và $(0, 0)$.
2. Sự kiện thứ nhất: tập này chứa $\varnothing$ và phần kéo dài $(C)$ của nó. Khi đó sự kiện thứ hai cũng không đúng, vì cả hai nằm trên lịch sử $(C, C)$.
:::

::: answer chk:exgm-sequence-form
1. Các dãy là $\varnothing$, $(\mathsf{H}, b)$, $(\mathsf{H}, c)$, $(\mathsf{L}, b)$, $(\mathsf{L}, c)$. Các hàng của $E$ là $(1, 0, 0, 0, 0)$, $(-1, 1, 1, 0, 0)$ và $(-1, 0, 0, 1, 1)$, và $e = (1, 0, 0)$.
2. $x = (1, 1, 0, \frac13, \frac23)$.
:::

::: answer chk:exgm-bargaining
1. $1 - x_1^* = (1 - \delta_1 \delta_2 - 1 + \delta_2)/(1 - \delta_1 \delta_2) = \delta_2 (1 - \delta_1)/(1 - \delta_1 \delta_2) = \delta_2 x_2^*$.
2. $x_1^* = 0.5 / 0.75 = \frac23$, nên người chơi 1 đề nghị $(\frac23, \frac13)$. Trong kỳ $1$, người chơi 2 sẽ đề nghị $(\frac13, \frac23)$.
:::

::: answer chk:exgm-perfect
1. Chỉ có $(\mathrm{In}, A)$. Trong một cân bằng hoàn hảo, người đương nhiệm cho $F$ xác suất $0$, theo phần 2 của @thm:exgm-perfect-exists, và trước $A$, người gia nhập vào. Ngược lại, $(\mathrm{In}, A)$ là một phản ứng tốt nhất với mỗi bộ chiến lược hoàn toàn hỗn hợp gần nó.
2. Không có niềm tin nào: $F$ cho $-1$, và $A$ cho $\mu \cdot 1 + (1 - \mu) \cdot 0 = \mu \ge 0$.
:::

::: answer chk:exgm-paradoxes
1. Khoảng $0.53 \cdot 205 \approx 109$ ván, tức là $39$ phần trăm. McKelvey và Palfrey cho $0.384$ [@mckelveypalfrey1992, Table IIA]; sự chênh lệch đến từ việc làm tròn $0.53$.
2. Nó đi sau một lần gia nhập ở thị trấn 1, tại một lịch sử, và sau một lần gia nhập ở thị trấn 2, tại ba lịch sử, một lịch sử cho mỗi kết cục ở thị trấn 1. Vậy nó có $2^4 = 16$ chiến lược thuần.
:::

::: answer chk:exgm-next
1. Nguyên lý lệch một bước, @prop:exgm-one-shot. Nó chứng minh @thm:exgm-rubinstein, và Chương 7 dùng nó cho các trò chơi lặp.
2. Nhớ hoàn hảo.
:::

## Bài tập

::: solution exr:exgm-strategic-form-two
Người chơi 2 có các chiến lược $l l'$, $l r'$, $r l'$, $r r'$, với nước đi sau $U$ viết trước. Trước các chiến lược này, $U$ cho $(3, 1)$, $(3, 1)$, $(0, 0)$, $(0, 0)$, và $D$ cho $(1, 2)$, $(2, 1)$, $(1, 2)$, $(2, 1)$. Các cân bằng thuần là $(U, l l')$, $(U, l r')$ và $(D, r l')$. Trong cân bằng cuối, người chơi 2 đe dọa chơi $r$ sau $U$. Quy nạp lùi cho $l$ sau $U$, $l'$ sau $D$, vì $2 > 1$, và $U$, vì $3 > 1$. Cân bằng hoàn hảo trò chơi con là $(U, l l')$.
:::

::: solution exr:exgm-three-players
Người chơi 1 đi tại $1$ lịch sử, người chơi 2 tại $2$ và người chơi 3 tại $4$, nên họ có $2$, $4$ và $16$ chiến lược thuần. Người chơi 3 chọn $d$ sau $L l$ ($1 > 0$), $u$ sau $L r$ ($1 > 0$), $u$ sau $R l$ ($2 > 1$) và $d$ sau $R r$ ($3 > 0$). Khi đó người chơi 2 chọn $r$ sau $L$ ($1 > 0$) và $l$ sau $R$ ($3 > 1$). Người chơi 1 so sánh $2$ từ $L$ với $0$ từ $R$ và chọn $L$. Ván là $L r u$ với các lợi ích $(2, 1, 1)$. Không người đi nào từng bàng quan, nên đây là cân bằng hoàn hảo trò chơi con duy nhất.
:::

::: solution exr:exgm-count-depth-four
Người chơi 1 đi tại $1$ lịch sử có độ dài $0$ và $4$ lịch sử có độ dài $2$, nên cô có $2^5 = 32$ chiến lược thuần. Người chơi 2 đi tại $2$ lịch sử có độ dài $1$ và $8$ lịch sử có độ dài $3$, nên anh có $2^{10} = 1024$. Khi chiến lược của người chơi 2 cố định, người chơi 1 chọn một trong $2$ nước đi tại gốc và một trong $2$ nước đi tại lịch sử duy nhất có độ dài $2$ theo sau. Vậy cô có thể đi đến $4$ trong $16$ lịch sử kết thúc. Mỗi lịch sử này đến từ $2^3 = 8$ chiến lược của cô.
:::

::: solution exr:exgm-ultimatum-cents
Trong một cân bằng hoàn hảo trò chơi con, người chơi 2 chấp nhận mỗi đề nghị $y \ge 1$, vì $y > 0$. Tại $y = 0$, cả hai câu trả lời đều cho cô $0$. Nếu cô chấp nhận $0$, người chơi 1 đề nghị $0$ và giữ $100$. Nếu cô từ chối $0$, đề nghị $0$ không cho người chơi 1 gì và đề nghị $1$ cho cô $99$, nhiều nhất, nên cô đề nghị $1$. Vậy có đúng hai cân bằng: đề nghị $0$ và chấp nhận mọi đề nghị; đề nghị $1$, chấp nhận mọi $y \ge 1$ và từ chối $0$.
:::

::: solution exr:exgm-depth-three-nash
Với các hàng $L x$, $L y$, $R x$, $R y$ và các cột $a c$, $a d$, $b c$, $b d$, dạng chiến lược là
$$ \begin{array}{c|cccc} & a c & a d & b c & b d \\ \hline L x & (2, 1) & (2, 1) & (0, 0) & (0, 0) \\ L y & (2, 1) & (2, 1) & (0, 0) & (0, 0) \\ R x & (1, 3) & (3, 1) & (1, 3) & (3, 1) \\ R y & (1, 3) & (0, 2) & (1, 3) & (0, 2) \end{array} $$
Kiểm tra mười sáu ô cho bốn cân bằng thuần: $(L x, a c)$, $(L y, a c)$, $(R x, b c)$ và $(R y, b c)$. Chẳng hạn, tại $(L x, a d)$, người chơi 1 được lợi bằng $R x$, và tại $(R x, a d)$, người chơi 2 được lợi bằng $a c$. Chỉ có $(L x, a c)$ là hoàn hảo trò chơi con. Trong $(L y, a c)$, người chơi 1 sẽ không chơi $y$ tại $(R, d)$, vì $3 > 0$. Trong $(R x, b c)$, người chơi 2 sẽ không chơi $b$ sau $L$, vì $1 > 0$. Trong $(R y, b c)$, cả hai nước đi đều sai.
:::

::: solution exr:exgm-nim
Gọi một thế là thế thua nếu người đi tại đó thua trước lối chơi tốt. Với hai đống bằng nhau $(a, a)$, người chơi thứ hai bắt chước: nếu người thứ nhất lấy $k$ vật từ một đống, cô lấy $k$ vật từ đống kia. Điều này giữ hai đống bằng nhau, nên cô lấy vật cuối cùng, và $(a, a)$ là một thế thua. Từ $(1, 2, 3)$, mọi nước đi dẫn đến một thế mà từ đó người đi có thể đưa về hai đống bằng nhau: $(0, 2, 3) \to (0, 2, 2)$, $(1, 1, 3) \to (1, 1, 0)$, $(1, 0, 3) \to (1, 0, 1)$, $(1, 2, 2) \to (0, 2, 2)$, $(1, 2, 1) \to (1, 0, 1)$ và $(1, 2, 0) \to (1, 1, 0)$. Vậy người chơi thứ hai trả lời mỗi nước đi đầu tiên theo cách này rồi bắt chước, và cô thắng. Đây là quy nạp lùi (@thm:exgm-zermelo) trong một trò chơi thắng và thua hữu hạn. Tập D11 nghiên cứu sâu các trò chơi như vậy.
:::

::: solution exr:exgm-forgetful
Một chiến lược hành vi chơi $L$ với một xác suất $a$ nào đó và $l$ với một xác suất $b$ nào đó, một cách độc lập. Nó đi đến $(L, l)$ với xác suất $a b$ và đến $(R, r)$ với xác suất $(1 - a)(1 - b)$. Để khớp với chiến lược hỗn hợp, ta cần $a b = \frac12$ và $(1 - a)(1 - b) = \frac12$. Khi đó $1 - a - b + a b = \frac12$ cho $a + b = 1$, và $a b \le \frac14 (a + b)^2 = \frac14 < \frac12$, mâu thuẫn. Nhớ hoàn hảo không thỏa mãn: các lịch sử $(L)$ và $(R)$ có các kinh nghiệm $((I_0, L))$ và $((I_0, R))$, trong đó $I_0$ là tập thông tin thứ nhất.
:::

::: solution exr:exgm-driver
1. Kế hoạch đi qua ngã rẽ thứ nhất với xác suất $1$ và ngã rẽ thứ hai với xác suất $p$, nên $\alpha = 1/(1 + p)$.
2. Tại ngã rẽ thứ nhất, đi tiếp với $q$ tại cả hai ngã rẽ cho $4 q (1 - q) + q^2 = 4 q - 3 q^2$. Tại ngã rẽ thứ hai, nó cho $q + 4 (1 - q) = 4 - 3 q$. Với $\alpha = \frac35$, lợi ích kỳ vọng là $\frac35 (4 q - 3 q^2) + \frac25 (4 - 3 q) = (8 + 6 q - 9 q^2)/5$. Đạo hàm $(6 - 18 q)/5$ của nó bằng $0$ tại $q = \frac13$.
3. Lợi ích là $\alpha (4 q - 3 q^2) + (1 - \alpha)(4 - 3 q)$, với đạo hàm $\alpha (4 - 6 q) - 3 (1 - \alpha)$. Đạo hàm bằng $0$ tại $q = (7 \alpha - 3)/(6 \alpha)$. Với $q = p$ và $\alpha = 1/(1 + p)$, điều này thành $7 - 3 (1 + p) = 6 p$, nên $p = \frac49$, và cô rẽ ra với xác suất $\frac59$.
4. Bây giờ lợi ích là $\alpha q \bigl( 4 (1 - p) + p \bigr) + (1 - \alpha)\bigl( q + 4 (1 - q) \bigr)$, tuyến tính theo $q$ với hệ số góc $\alpha (4 - 3 p) - 3 (1 - \alpha)$. Với $\alpha = 1/(1 + p)$, hệ số góc là $(4 - 6 p)/(1 + p)$, bằng $0$ tại $p = \frac23$. Vậy tại $p = \frac23$, mọi $q$ đều tốt nhất, kể cả $q = \frac23$, và kế hoạch qua được phép thử này.
:::

::: solution exr:exgm-finite-horizon
Ta chứng minh một khẳng định bằng quy nạp theo $T$, với $x(0) = 0$. Trong mọi cân bằng hoàn hảo trò chơi con của một trò chơi còn $T$ kỳ, người đề nghị của kỳ đầu tiên nhận $x(T)$. Người trả lời chấp nhận một đề nghị khi và chỉ khi nó cho cô ít nhất $\delta x(T - 1)$. Với $T = 1$, đây là trò chơi tối hậu thư: người trả lời chấp nhận mọi phần $y > 0$, và như trong @ex:exgm-ultimatum, cô cũng phải chấp nhận $0$, vì nếu không thì người đề nghị không có đề nghị tốt nhất. Vậy $x(1) = 1$. Với $T > 1$, một lần từ chối dẫn đến một trò chơi có $T - 1$ kỳ, trong đó theo giả thiết quy nạp, người trả lời nhận $x(T - 1)$, đáng giá $\delta x(T - 1)$ ở hiện tại. Vậy cô chấp nhận mọi phần lớn hơn $\delta x(T - 1)$ và từ chối mọi phần nhỏ hơn nó, và như trước, cô chấp nhận đúng phần đó. Người đề nghị đề nghị đúng phần này, vì một phần lớn hơn cho cô ít hơn và một phần nhỏ hơn cho cô nhiều nhất $\delta (1 - x(T - 1))$, kết cục sau một lần từ chối, và $\delta (1 - x(T - 1)) < 1 - \delta x(T - 1)$ vì $\delta < 1$. Vậy $x(T) = 1 - \delta x(T - 1)$. Công thức đúng với $T = 1$, và
$$ 1 - \delta \cdot \frac{1 - (-\delta)^{T - 1}}{1 + \delta} = \frac{1 + \delta - \delta - (-\delta)^T}{1 + \delta} = \frac{1 - (-\delta)^T}{1 + \delta} . $$
Khi $T \to \infty$, $(-\delta)^T \to 0$ và $x(T) \to 1/(1 + \delta)$, phần $x_1^*$ của @eq:exgm-rubinstein-shares với $\delta_1 = \delta_2 = \delta$.
:::

::: solution exr:exgm-breakdown
Một thỏa thuận về $(x_1, x_2)$ trong kỳ $t$ chỉ đạt được nếu cuộc đàm phán không đổ vỡ sau $t$ lần từ chối trước nó, điều này có xác suất $(1 - q)^t$. Vậy với mỗi bộ chiến lược thuần, lợi ích kỳ vọng của người chơi $i$ là $(1 - q)^t x_i$ nếu bộ chiến lược dẫn đến một thỏa thuận trong kỳ $t$ khi không có đổ vỡ, và $0$ nếu nó không bao giờ dẫn đến một thỏa thuận. Đây là các lợi ích của trò chơi của Rubinstein với $\delta_1 = \delta_2 = 1 - q$. Các lịch sử mà sau đó một người chơi đi là như nhau trong cả hai trò chơi, và một lần đổ vỡ kết thúc trò chơi. Một trò chơi con bắt đầu bằng nước đi may rủi sau một lần từ chối không thêm điều kiện nào. Các lợi ích kỳ vọng của nó bằng $1 - q$ lần các lợi ích kỳ vọng của trò chơi con sau khi cuộc đàm phán tiếp tục, và một thay đổi chiến lược chỉ thay đổi cách chơi trong trò chơi con đó. Vậy hai trò chơi có cùng các chiến lược, cùng các lợi ích kỳ vọng trong mỗi trò chơi con, và cùng các cân bằng hoàn hảo trò chơi con. Theo @thm:exgm-rubinstein, người chơi 1 nhận $x_1^* = (1 - \delta)/(1 - \delta^2) = 1/(1 + \delta) = 1/(2 - q)$.
:::

::: solution exr:exgm-kuhn-compute
`Solve` in ra giá trị $-\frac{1}{18}$ và các chiến lược hành vi của @ex:exgm-kuhn-poker. Người chơi 1 luôn xem trước; sau một lần xem rồi một lần cược, cô bỏ với J, theo với xác suất $\frac13$ với Q, và theo với K. Sau một lần xem, người chơi 2 cược với xác suất $\frac13$ với J, không bao giờ cược với Q và luôn cược với K. Sau một lần cược, anh bỏ với J, theo với xác suất $\frac13$ với Q, và theo với K. Dạng chiến lược là một ma trận $64 \times 64$, và giá trị của nó một lần nữa là $-\frac{1}{18}$. `BestResponse` trước chiến lược của người chơi 1 cho $-\frac{1}{18}$ là lợi ích nhỏ nhất mà người chơi 2 có thể ép được. Trước chiến lược của người chơi 2, nó cho $-\frac{1}{18}$ là lợi ích lớn nhất mà người chơi 1 có thể nhận được. Phép kiểm thử `TestKuhnPoker` của gói thực hiện các kiểm tra này bằng số học hữu tỉ chính xác.
:::

::: solution exr:exgm-never-stop
Mỗi lịch sử mà tại đó cô đi là một danh sách gồm $t$ nước đi "tiếp tục". Cho $s$ dừng tại mọi thời điểm. Tại một lịch sử như vậy, $s$ dừng ngay và cho $0$. Một thay đổi chỉ tại lịch sử này tiếp tục một lần rồi dừng, và cũng cho $0$. Vậy không thay đổi đơn lẻ nào có ích. Nhưng $s$ không là một phản ứng tốt nhất trong trò chơi con tại lịch sử này: chiến lược "không bao giờ dừng" cho $1$. Vậy $s$ không hoàn hảo trò chơi con. Trò chơi không liên tục tại vô cùng: ván dừng tại thời điểm $T$ và ván không bao giờ dừng trùng nhau ở $T$ nước đi đầu tiên của chúng, và các lợi ích của chúng chênh nhau $1$. Vậy $w(T) = 1$ với mọi $T$.
:::

::: solution exr:exgm-undominated
Tại $(B, L, l)$, người chơi 1 nhận $0$, và $T$ cũng cho cô $0$, nên cô không thể được lợi; những người chơi khác luôn nhận $0$. Người chơi 2 và 3 có các lợi ích hằng, nên không chiến lược nào của họ bị trội yếu. Một chiến lược hỗn hợp của người chơi 1 chơi $T$ với xác suất $\lambda > 0$ cho $-\lambda < 0$ trước $(R, r)$, nên nó không trội yếu $B$. Một chiến lược hỗn hợp chơi $T$ với xác suất $\lambda < 1$ cho $\lambda < 1$ trước $(L, r)$, nơi $T$ cho $1$, nên nó cũng không trội yếu $T$.

Cho $\sigma^k \to (B, L, l)$ là hoàn toàn hỗn hợp, và đặt $a = \sigma^k_2(R)$ và $b = \sigma^k_3(r)$. Khi đó $a, b \in (0, 1)$, và trước $\sigma^k_{-1}$, chiến lược $T$ cho
$$ (1 - a) b + a (1 - b) - a b = a + b - 3 a b . $$
Với $k$ lớn, ta có $b < \frac13$, và khi đó $a + b - 3 a b = a (1 - 3 b) + b > 0$. Vậy $T$ tốt hơn $B$, và $B$ không là một phản ứng tốt nhất với $\sigma^k_{-1}$. Do đó $(B, L, l)$ không hoàn hảo.
:::

::: solution exr:exgm-signal
Với người đương nhiệm, $F$ cho $-\mu + (1 - \mu) = 1 - 2 \mu$ và $A$ cho $\mu$, nên $F$ là tốt nhất khi và chỉ khi $\mu \le \frac13$. Với người gia nhập, $\mathrm{In}_1$ cho $2 - 3 \varphi$, $\mathrm{In}_2$ cho $1 - 2 \varphi$ và $\mathrm{Out}$ cho $0$. Vì $(2 - 3 \varphi) - (1 - 2 \varphi) = 1 - \varphi$, nước đi $\mathrm{In}_2$ tệ hơn $\mathrm{In}_1$ nếu $\varphi < 1$, và tệ hơn $\mathrm{Out}$ nếu $\varphi = 1$. Vậy không cân bằng tuần tự nào dùng $\mathrm{In}_2$.

Nếu người gia nhập vào với xác suất dương, nó chỉ dùng $\mathrm{In}_1$, nên tính nhất quán cho $\mu = 1$, người đương nhiệm chơi $A$, và khi đó $\mathrm{In}_1$ cho $2 > 0$. Đây là cân bằng $(\mathrm{In}_1, A)$ với $\mu = 1$.

Nếu người gia nhập đứng ngoài, nó cần $2 - 3 \varphi \le 0$, tức là $\varphi \ge \frac23$; khi đó cũng có $1 - 2 \varphi < 0$. Tập thông tin của người đương nhiệm không được đi đến, và mọi $\mu \in [0, 1]$ đều nhất quán. Để thấy điều này, cho người gia nhập chơi $\mathrm{In}_1$ với xác suất $\mu / k$ và $\mathrm{In}_2$ với xác suất $(1 - \mu)/k$ nếu $0 < \mu < 1$, và dùng $1 / k^2$ và $1 / k$ (hoặc ngược lại) cho $\mu = 0$ (hoặc $\mu = 1$). Tính hợp lý tuần tự đòi hỏi $\mu \le \frac13$ nếu $\varphi = 1$, và $\mu = \frac13$ nếu $\frac23 \le \varphi < 1$. Vậy các cân bằng tuần tự là: $(\mathrm{In}_1, A)$ với $\mu = 1$; $(\mathrm{Out}, F)$ với $\mu \le \frac13$ bất kỳ; và $\mathrm{Out}$ với $\varphi \in [\frac23, 1)$ và $\mu = \frac13$.
:::

::: solution exr:exgm-agent-signal
Dạng tác nhân có hai tác nhân, người gia nhập và người đương nhiệm. Cho $\sigma^k$ là hoàn toàn hỗn hợp, cho người gia nhập chơi $\mathrm{In}_1$ và $\mathrm{In}_2$ với các xác suất $e_1^k$ và $e_2^k$, và cho $\varphi^k \in (0, 1)$ là xác suất của $F$. Trước $\varphi^k < 1$, $\mathrm{In}_2$ tệ hơn $\mathrm{In}_1$ một lượng $1 - \varphi^k > 0$, nên một cân bằng hoàn hảo cho $\mathrm{In}_2$ xác suất $0$. Lợi ích của người đương nhiệm là $2 (1 - e_1^k - e_2^k) + e_1^k (-1) + e_2^k$ với $F$ và $2 (1 - e_1^k - e_2^k) + e_1^k$ với $A$. Vậy $F$ là một phản ứng tốt nhất khi và chỉ khi $e_2^k \ge 2 e_1^k$, tức là khi $\mu^k = e_1^k / (e_1^k + e_2^k) \le \frac13$, và $A$ là một phản ứng tốt nhất khi và chỉ khi $\mu^k \ge \frac13$.

Nếu trong giới hạn người gia nhập chơi $\mathrm{In}_1$ với xác suất dương, thì $\mu^k \to 1$, người đương nhiệm chơi $A$, và người gia nhập chơi $\mathrm{In}_1$. Các dãy run tay $e_1^k = 1 - 2 / k$, $e_2^k = 1 / k$, $\varphi^k = 1 / k$ với $k \ge 3$ cho thấy $(\mathrm{In}_1, A)$ hoàn hảo, với niềm tin giới hạn $1$. Nếu người gia nhập chơi $\mathrm{Out}$, nó cần $2 - 3 \varphi^k \le 0$ với mọi $k$, nên $\varphi = \lim \varphi^k \ge \frac23$. Nếu $\varphi = 1$, người đương nhiệm cần $\mu^k \le \frac13$, và các dãy run tay $e_1^k = \mu / k$, $e_2^k = (1 - \mu)/k$ (với $1 / k^2$ và $1 / k$ cho $\mu = 0$) và $\varphi^k = 1 - 1 / k$ với $k \ge 3$ cho mỗi niềm tin giới hạn $\mu \le \frac13$. Nếu $\frac23 \le \varphi < 1$, người đương nhiệm cần $\mu^k = \frac13$, và $e_1^k = 1 / (3 k)$, $e_2^k = 2 / (3 k)$, $\varphi^k = \varphi$ thỏa mãn điều này. Đây đúng là các cân bằng tuần tự của @exr:exgm-signal, với cùng các niềm tin.
:::

::: solution exr:exgm-lean-zermelo
Quan hệ `CanWin p t` có ba trường hợp. Thứ nhất, `p` thắng tại một lá nêu tên `p`. Thứ hai, tại một nút của `p`, chỉ cần một con mà tại đó `p` có thể thắng. Thứ ba, tại một nút của người chơi kia, `p` phải có thể thắng tại mọi con. Giá trị `GTree.value` là quy nạp lùi: người đi thắng nếu một con nào đó có cô là giá trị của nó. Quy nạp theo cây cho thấy giá trị có thể buộc được một trận thắng, và quy nạp theo `CanWin` cho thấy hai người chơi cùng có thể buộc được một trận thắng trong một cây thì bằng nhau.

Lean 4 với Mathlib chấp nhận tệp này.

```lean
import Mathlib

/-- Finite trees of win and loss for the two players `true` and `false`. A leaf names the winner;
a node names the player who moves and has finitely many children. -/
inductive GTree where
  | leaf (winner : Bool) : GTree
  | node (mover : Bool) (n : ℕ) (kids : Fin n → GTree) : GTree

/-- `CanWin p t`: player `p` has a strategy in `t` that wins against every play of the other. -/
inductive CanWin (p : Bool) : GTree → Prop where
  | leaf : CanWin p (GTree.leaf p)
  | mine {m : Bool} {n : ℕ} {kids : Fin n → GTree} (hm : m = p) (i : Fin n)
      (h : CanWin p (kids i)) : CanWin p (GTree.node m n kids)
  | theirs {m : Bool} {n : ℕ} {kids : Fin n → GTree} (hm : m ≠ p)
      (h : ∀ i, CanWin p (kids i)) : CanWin p (GTree.node m n kids)

/-- The backward induction value: the mover wins if some child has the value `mover`. -/
def GTree.value : GTree → Bool
  | leaf w => w
  | node m _ kids => if ∃ i, (kids i).value = m then m else !m

theorem CanWin.unique {p : Bool} {t : GTree} (hp : CanWin p t) :
    ∀ q, CanWin q t → p = q := by
  induction hp with
  | leaf => intro q hq; cases hq; rfl
  | mine hm i h ih =>
    intro q hq
    cases hq with
    | mine hm' j h' => exact hm.symm.trans hm'
    | theirs hm' h' => exact ih q (h' i)
  | theirs hm h ih =>
    intro q hq
    cases hq with
    | mine hm' j h' => exact ih j q h'
    | theirs hm' h' =>
      revert hm hm'
      cases p <;> cases q <;> simp

theorem canWin_value (t : GTree) : CanWin t.value t := by
  induction t with
  | leaf w => exact CanWin.leaf
  | node m n kids ih =>
    show CanWin (if ∃ i, (kids i).value = m then m else !m) (GTree.node m n kids)
    split_ifs with h
    · obtain ⟨i, hi⟩ := h
      exact CanWin.mine rfl i (hi ▸ ih i)
    · refine CanWin.theirs (by cases m <;> decide) fun i => ?_
      have e : (kids i).value = !m := by
        have hne : (kids i).value ≠ m := fun e => h ⟨i, e⟩
        cases hv : (kids i).value <;> cases m <;> simp_all
      rw [← e]
      exact ih i

/-- Zermelo's theorem for trees of win and loss: exactly one player can force a win. -/
theorem zermelo (t : GTree) :
    (CanWin true t ∨ CanWin false t) ∧ ¬ (CanWin true t ∧ CanWin false t) := by
  refine ⟨?_, fun ⟨a, b⟩ => absurd (a.unique false b) (by decide)⟩
  have h := canWin_value t
  cases hv : t.value
  · exact Or.inr (hv ▸ h)
  · exact Or.inl (hv ▸ h)
```
:::
