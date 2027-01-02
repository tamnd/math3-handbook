---
title: "Lời giải"
source: content/C21-game-theory/07-repeated-games/solutions.md
source_hash: "0d95f10c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rpgm-opening
1. Anh nhận $5$ trong kỳ $0$ và $1$ sau đó, nên $(1 - 0.4) \cdot 5 + 0.4 \cdot 1 = 3.4 > 3$. Với $\delta = 0.4$, chiến lược trừng phạt vĩnh viễn không phải là một cân bằng.
2. Dòng lợi ích là $3 \sum_t \delta^{2 t} + \delta \sum_t \delta^{2 t} = (3 + \delta)/(1 - \delta^2)$ trước thừa số $1 - \delta$. Nhân với $1 - \delta$ và dùng $1 - \delta^2 = (1 - \delta)(1 + \delta)$.
:::

::: answer chk:rpgm-model
1. Cả hai người chơi nhận dòng lợi ích $3, 1, 3, 1, \dots$, nên lợi ích là $\frac{3 + \delta}{1 + \delta} (1, 1) = \frac{1}{1 + \delta} (3, 3) + \frac{\delta}{1 + \delta} (1, 1)$. Đây là một tổ hợp lồi của hai vectơ lợi ích của trò chơi, nên nó nằm trong $V$.
2. Có, vì $1 > \frac23$. Nhưng nó không phải là lợi ích của một bộ hỗn hợp. Với $p = \alpha_1(O)$ và $q = \alpha_2(O)$, ta có $u_1 - u_2 = p q - (1 - p)(1 - q) = p + q - 1$, nên $u_1 = u_2$ buộc $q = 1 - p$. Khi đó $u_1 = 3 p (1 - p) \le \frac34 < 1$.
:::

::: answer chk:rpgm-finite
1. Nó chơi $(D, D)$ ba lần, nên mỗi người chơi nhận $3$.
2. Theo @lem:rpgm-stage-nash, chơi $(O, O)$ trong cả hai kỳ sau mọi lịch sử; hoặc chơi $(O, O)$ trong kỳ $0$ và $(F, F)$ trong kỳ $1$ sau mọi lịch sử.
:::

::: answer chk:rpgm-automata
1. $Q = \{ q \}$, $f(q) = (D, D)$ và $\phi(q, a) = q$, nên $V(q) = (1, 1)$. Phép thử cho người chơi 1 là $(1 - \delta) \cdot 1 + \delta \ge (1 - \delta) \cdot 0 + \delta$, bất đẳng thức này đúng với mọi $\delta$, và người chơi 2 cũng vậy.
2. Trong trạng thái $R$, mỗi người chơi có lợi khi chơi $D$: anh nhận $0.6 \cdot 5 + 0.4 \cdot 1 = 3.4$ thay vì $3$, tức là lợi thêm $0.4$. Trong trạng thái $P$, không sự đi lệch nào có lợi.
:::

::: answer chk:rpgm-friedman
1. Phép thử trong $P$ so sánh các hành động thuần $a_i'$ với $\alpha_i$. Vì $P$ không bao giờ bị rời, mọi hành động dẫn đến cùng một phần tiếp diễn $e_i$, và không hành động nào tốt hơn $\alpha_i$ khi đối đầu với $\alpha_{-i}$. Vậy không sự đi lệch nào cần được thấy.
2. Cận là $5/(5 + 2) = \frac57$. Phép thử chính xác tại $(C, C)$ là $3 \ge 5 (1 - \delta) + \delta$, tức là $\delta \ge \frac12$.
:::

::: answer chk:rpgm-fudenberg-maskin
1. Trong bộ minmax lẫn nhau, một người trừng phạt có thể nhận ít hơn lợi ích minmax của anh; trong @ex:rpgm-mutual-minmax, người chơi 2 nhận $0$ tại $(D, r)$ nhưng nhận $1$ từ $l$. Nếu một sự đi lệch bị bỏ qua, anh sẽ chơi $l$ trong mọi kỳ của sự trừng phạt và không mất gì về sau. Việc bắt đầu lại làm anh mất ít nhất thêm một kỳ trừng phạt, và đây là phép thử @eq:rpgm-fm-punish.
2. Khi đó, tại $\delta = 1$, hai vế của @eq:rpgm-fm-reward bằng nhau, nên các số hạng bậc $1 - \delta$ quyết định phép thử. Khi đó một người trừng phạt $i$ có lợi ích $u_i(m^j)$ thấp hơn nhiều so với $w_i$ có thể có lợi nhờ một sự đi lệch: anh đổi một số kỳ ở mức $u_i(m^j)$ lấy các kỳ ở mức $w_i$ và trở về cùng $x_i$. Hiệu $\frac12 \rho$ là một khoản mất không biến mất khi $\delta \to 1$.
:::

::: answer chk:rpgm-self-generation
1. $(1, 1)$ là giá trị của $a = (D, D)$ với $\gamma \equiv (1, 1)$, và cặp này chấp nhận được vì $(D, D)$ là một cân bằng giai đoạn. Vậy $\{ (1, 1) \} \subset B(\{ (1, 1) \})$. Ôtômát có một trạng thái, trạng thái này chơi $(D, D)$ mãi mãi.
2. Cặp này chấp nhận được nếu $(1 - \delta) 3 + 3 \delta \ge (1 - \delta) 5 + \delta$, tức là với $\delta \ge \frac12$.
:::

::: answer chk:rpgm-cav-u
1. $u(\frac12) = \frac14$ và $v_1(\frac12) = \frac12$. Ở đây $C = 1$ và $\sum_k \sqrt{p^k (1 - p^k)} = 1$, nên cận là $v_4(\frac12) \le \frac14 + \frac12 = \frac34$.
2. Sau một lần tiết lộ hoàn toàn, người chơi 2 biết $k$, và trò chơi trở thành $G^1$ hoặc $G^2$, có các giá trị $u(1) = u(0) = 0$. Thay vào đó, phép tách thành các niềm tin $\frac14$ và $\frac34$ cho $1$ mỗi kỳ.
:::

::: answer chk:rpgm-next
1. Một tín hiệu xấu có xác suất dương ngay cả khi không ai đi lệch. Nếu không tín hiệu xấu nào từng được theo sau bởi một sự trừng phạt, tương lai sẽ không phụ thuộc vào các hành động, và mỗi người chơi sẽ chơi một phản ứng tốt nhất trong trò chơi giai đoạn. Vậy các sự trừng phạt phải theo sau một số tín hiệu xấu, và các tín hiệu này xảy ra trên đường đi.
2. Lấy một trạng thái $s$ với các lợi ích giai đoạn $u(a)$ và xác suất chuyển $P(s \mid s, a) = 1$ với mọi bộ $a$. @def:zsum-stochastic-game được phát biểu cho trường hợp tổng bằng không, còn ở đây mỗi người chơi có hàm lợi ích riêng của mình.
:::

## Bài tập

::: solution exr:rpgm-grim-general
Trong trạng thái hợp tác, một sự đi lệch cho $(1 - \delta) T + \delta P$, và đường đi cho $R$. Phép thử $R \ge (1 - \delta) T + \delta P$ là $\delta (T - P) \ge T - R$. Trong trạng thái trừng phạt, $(D, D)$ là một cân bằng giai đoạn và trạng thái không đổi, nên phép thử đúng. Theo @cor:rpgm-automaton, điều kiện là $\delta \ge (T - R)/(T - P)$. Với các lợi ích đã cho, cận này là $\frac{10 - 4}{10 - 2} = \frac34$.
:::

::: solution exr:rpgm-minmax-examples
1. Nếu người chơi 2 chơi mặt ngửa với xác suất $q$, người chơi 1 nhận $2 q - 1$ hoặc $1 - 2 q$, và số lớn hơn là $\lvert 2 q - 1 \rvert$, nhỏ nhất tại $q = \frac12$. Vậy $w_1 = 0$, và $w_2 = 0$ theo cùng cách. Trước một hành động thuần, người chơi kia luôn có thể chọn khớp hoặc không khớp, nên cả hai lợi ích minmax thuần đều là $1$.
2. Nếu người chơi 2 chơi $C$ với xác suất $q$, người chơi 1 nhận $2 + 4 q$ từ $C$ và $7 q$ từ $D$. Cả hai tăng theo $q$, nên số lớn hơn nhỏ nhất tại $q = 0$, nơi nó bằng $2$. Vậy $w_1 = 2$, đạt được bằng hành động thuần $D$, và lợi ích minmax thuần cũng là $2$. Do tính đối xứng, $w_2 = 2$.
:::

::: solution exr:rpgm-chicken-feasible
Các điểm $(2, 7)$ và $(7, 2)$ nằm trên đường thẳng $x + y = 9$, và $(6, 6)$ nằm phía trên nó, nên $V$ là tứ giác với các đỉnh $(0, 0)$, $(7, 2)$, $(6, 6)$ và $(2, 7)$. Cạnh từ $(0, 0)$ đến $(7, 2)$ là $y = \frac27 x$, cạnh này gặp $y = 2$ chỉ tại $(7, 2)$; theo cùng cách, đường thẳng $x = 2$ gặp cạnh từ $(0, 0)$ đến $(2, 7)$ chỉ tại $(2, 7)$. Vậy phần có $x, y \ge 2$ là tứ giác với các đỉnh $(2, 2)$, $(7, 2)$, $(6, 6)$ và $(2, 7)$.

Với $e = (\frac{14}{3}, \frac{14}{3})$, @thm:rpgm-friedman cho các điểm của $V$ có cả hai tọa độ lớn hơn $\frac{14}{3}$. Đường thẳng $x = \frac{14}{3}$ gặp cạnh từ $(2, 7)$ đến $(6, 6)$ tại $(\frac{14}{3}, \frac{19}{3})$, và $y = \frac{14}{3}$ gặp cạnh từ $(6, 6)$ đến $(7, 2)$ tại $(\frac{19}{3}, \frac{14}{3})$. Vậy định lý cho tứ giác với các đỉnh $(\frac{14}{3}, \frac{14}{3})$, $(\frac{19}{3}, \frac{14}{3})$, $(6, 6)$ và $(\frac{14}{3}, \frac{19}{3})$, không kể hai cạnh dưới của nó. Các cân bằng thuần cho $(7, 2)$ và $(2, 7)$, và không điểm nào trong hai điểm này nằm dưới một điểm của $V$ theo cả hai tọa độ.
:::

::: solution exr:rpgm-finite-pd
Cho $\sigma$ là một cân bằng Nash, và giả sử rằng tại một lịch sử được đi đến nào đó, một người chơi chơi $C$ với xác suất dương. Cho $t$ là kỳ cuối cùng mà điều này xảy ra, tại lịch sử được đi đến $h$, với người chơi $i$. Đổi $\sigma_i$ thành $D$ tại $h$ và tại mọi lịch sử về sau. Tại $h$, việc này làm tăng lợi ích giai đoạn của $i$ trước mỗi hành động của người chơi kia. Sau $h$, trên đường đi của $\sigma$, mọi lịch sử được đi đến đều có $(D, D)$, nên người chơi $i$ nhận $1$ trong mỗi kỳ về sau. Sau khi đổi, anh chơi $D$, và $u_i(D, a_j) \ge 1$ với cả hai $a_j$, nên anh nhận ít nhất $1$. Việc đổi có lợi với xác suất dương, và không bao giờ bị thiệt. Điều này mâu thuẫn với cách chọn $\sigma$.
:::

::: solution exr:rpgm-tft-never
1. Chiến lược ăn miếng trả miếng chơi $C$ trong các kỳ chẵn và $D$ trong các kỳ lẻ, vì nó chép người chơi 1 chậm một kỳ. Vậy người chơi 1 nhận $10, 0, 10, 0, \dots$, với lợi ích $(1 - \delta) \cdot 10/(1 - \delta^2) = 10/(1 + \delta)$.
2. $10/(1 + \delta) > 5 > 4$ với mọi $\delta < 1$, nên khi đối đầu với chiến lược ăn miếng trả miếng, chiến lược này tốt hơn chính chiến lược ăn miếng trả miếng. Chiến lược trừng phạt vĩnh viễn cần $\delta \ge \frac34$ theo @exr:rpgm-grim-general.
3. Sự luân phiên cho $(T + \delta S)/(1 + \delta)$, số này lớn hơn $R$ khi và chỉ khi $T - R > \delta (R - S)$. Nếu $T + S > 2 R$, thì $T - R > R - S > \delta (R - S)$ với mọi $\delta < 1$.
:::

::: solution exr:rpgm-correlated-punishers
1. Cho người chơi 1 và 2 chơi $a$ với các xác suất $p$ và $q$. Khi đó $L$ cho $1 - (1 - p)(1 - q)$ và $R$ cho $1 - p q$, và số lớn hơn là $1 - \min(p q, (1 - p)(1 - q))$. Vì $p (1 - p) \le \frac14$ và $q (1 - q) \le \frac14$, số nhỏ hơn nhiều nhất bằng $\sqrt{p q (1 - p)(1 - q)} \le \frac14$. Vậy người chơi 3 nhận ít nhất $\frac34$, với dấu bằng tại $p = q = \frac12$, và $w_3 = \frac34$.
2. $L$ cho $1$ chỉ khi ra mặt ngửa và $R$ chỉ khi ra mặt sấp, nên mỗi hành động cho $\frac12$.
3. Chứng minh của phần 2 dùng điều sau: khi biết những gì người chơi $i$ thấy, những người khác rút các hành động của họ một cách độc lập. Với một biến cố chung bí mật, các hành động của họ tương quan khi biết những gì người chơi 3 thấy, và cận $w_3$ trên các hành động hỗn hợp độc lập không còn áp dụng được. Fudenberg và Maskin loại trừ các sự trừng phạt như vậy [@fudenberg1986, p. 536].
:::

::: solution exr:rpgm-two-equilibria
1. Trước $D$, các hành động $C$, $D$, $R$ cho $0$, $2$, $-1$, nên $(D, D)$ là một cân bằng. Trước $R$, chúng cho $-1$, $-1$, $0$, nên $(R, R)$ là một cân bằng. Trước $C$, $D$ cho $4 > 3$, nên $(C, C)$ không phải là cân bằng.
2. Sau một sự đi lệch, lối chơi là $(R, R)$ trong mọi kỳ sau mọi lịch sử, và điều này hoàn hảo trò chơi con theo @lem:rpgm-stage-nash. Trong kỳ $T - 1$ trên đường đi, $(D, D)$ là một cân bằng giai đoạn. Trong một kỳ $t < T - 1$ trên đường đi, $C$ cho $3$ rồi $c_t = \sum_{s = t + 1}^{T - 2} 3 \delta^{s - t} + 2 \delta^{T - 1 - t}$. $D$ cho $4$ rồi $0$, và $R$ cho ít hơn. Vậy phép thử là $c_t \ge 1$. Với $t = T - 2$, nó là $2 \delta \ge 1$. Với $t < T - 2$, ta có $c_t \ge 3 \delta \ge 1$ một khi $\delta \ge \frac12$. Chứng minh của @prop:rpgm-one-shot cũng dùng được trong trò chơi hữu hạn $G^T$, không cần bước cắt, vì chỉ có $T$ kỳ. Vậy bộ chiến lược là hoàn hảo trò chơi con khi và chỉ khi $\delta \ge \frac12$.
:::

::: solution exr:rpgm-friedman-pure
Ôtômát có các trạng thái $R$, trạng thái chơi $a$, và $P$, trạng thái chơi $\alpha$ mãi mãi, như trong chứng minh của @thm:rpgm-friedman. Các giá trị là $V(R) = u(a)$ và $V(P) = e$. Trong $P$, phép thử đúng vì $\alpha$ là một cân bằng giai đoạn. Trong $R$, sự đi lệch tốt nhất của $i$ cho $(1 - \delta) d_i + \delta e_i$, nên phép thử là $\delta (d_i - e_i) \ge d_i - u_i(a)$. Ở đây $d_i \ge u_i(a) > e_i$, nên đây là cận đã phát biểu, và nó đúng với mọi $\delta$ nếu $d_i = u_i(a)$. Áp dụng @cor:rpgm-automaton.
:::

::: solution exr:rpgm-limit-pd
1. $V$ là tứ giác với các đỉnh $(1, 1)$, $(5, 0)$, $(3, 3)$ và $(0, 5)$. Đường thẳng $y = 1$ gặp cạnh $3 x + 2 y = 15$ tại $(\frac{13}{3}, 1)$, và $x = 1$ gặp $2 x + 3 y = 15$ tại $(1, \frac{13}{3})$. Các cạnh từ $(1, 1)$ đến $(5, 0)$ và đến $(0, 5)$ nằm dưới $y = 1$ và bên trái $x = 1$. Điều này cho $Q$, và $E(\delta) \subset Q$ theo @prop:rpgm-minmax-bound với $w = (1, 1)$.
2. Dùng @thm:rpgm-friedman với $e = (1, 1)$ và $\overline{u}_i - \underline{u}_i = 5$: cận là $\max_i 5/(4 + v_i)$.
3. Cho $v \in Q$, và cho $v(\varepsilon) = (1 - \varepsilon) v + \varepsilon (3, 3)$. Các tọa độ của nó ít nhất bằng $1 + 2 \varepsilon$, nên $v(\varepsilon) \in E(\delta)$ nếu $\delta \ge 5/(5 + 2 \varepsilon)$. Lấy $\varepsilon = 5 (1 - \delta)/(2 \delta)$ với $\delta \ge \frac57$. Khi đó $v(\varepsilon) \in E(\delta)$, và $v(\varepsilon) \to v$ khi $\delta \to 1$.
:::

::: solution exr:rpgm-l-period
1. Cho $P_k$ có nghĩa là "còn $k$ kỳ trừng phạt". Từ $R$, bộ $(C, C)$ dẫn trở lại $R$ và mọi bộ khác dẫn đến $P_L$. Từ $P_k$, $(D, D)$ dẫn đến $P_{k - 1}$, với $P_0 = R$, và mọi bộ khác dẫn đến $P_L$. Khi đó $V(R) = 3$ và $V(P_k) = (1 - \delta^k) + 3 \delta^k = 1 + 2 \delta^k$ với cả hai người chơi.
2. Trong $R$, phép thử là $3 \ge 5 (1 - \delta) + \delta (1 + 2 \delta^L)$, tức là $2 \delta^{L + 1} - 4 \delta + 2 \le 0$. Trong $P_k$, $D$ cho $(1 - \delta) + \delta (1 + 2 \delta^{k - 1}) = 1 + 2 \delta^k$, và $C$ cho $\delta (1 + 2 \delta^L) < 1 + 2 \delta^k$. Vậy chỉ có phép thử trong $R$ là đáng kể.
3. Với $L = 1$, $\delta^2 - 2 \delta + 1 = (1 - \delta)^2 > 0$. Với $L = 2$, $\delta^3 - 2 \delta + 1 = (\delta - 1)(\delta^2 + \delta - 1)$, số này nhiều nhất bằng $0$ khi và chỉ khi $\delta^2 + \delta - 1 \ge 0$, tức là $\delta \ge (\sqrt5 - 1)/2 \approx 0.618$. Nếu $\delta \le \frac12$, thì $\delta^{L + 1} - 2 \delta + 1 > 0$ với mọi $L$. Nếu $\delta > \frac12$, thì $\delta^{L + 1} \le 2 \delta - 1$ với mọi $L$ đủ lớn. Vậy $\delta$ nhỏ nhất dùng được tiến về $\frac12$, cận của chiến lược trừng phạt vĩnh viễn.
:::

::: solution exr:rpgm-cav-compute
Hàm `Tree` của gói dựng $\Gamma_n(p)$ thành một cây trò chơi. May rủi chọn trạng thái, rồi hai người chơi chọn một hàng và một cột trong mỗi kỳ của $n$ kỳ. Người chơi 1 biết trạng thái và mọi hành động trước đó. Người chơi 2 chỉ biết các hành động trước đó. Một lá trả trung bình của $n$ khoản trả. Hàm `Value` lập dạng dãy của cây này bằng gói `examples/C21/extensive` và giải quy hoạch tuyến tính của nó bằng số thực dấu phẩy động. Phương pháp đơn hình xoay trên một vế phải bị nhiễu nhẹ, để phá các thế ngang nhau tại nhiều đỉnh suy biến, rồi tính nghiệm cho vế phải thật từ cơ sở cuối cùng. Sau đó nó làm tròn hai chiến lược thành các chiến lược hành vi chính xác và tính các phản ứng tốt nhất chính xác đối với chúng. Điều này cho các số hữu tỉ chính xác $\mathrm{Lo} \le v_n(p) \le \mathrm{Hi}$, nên phép tính dấu phẩy động có thể làm khoảng rộng ra nhưng không bao giờ làm nó sai. Tại $p = 0$ và $p = 1$, trạng thái đã được biết, và $v_n$ là giá trị của $G^1$ hoặc $G^2$. Phép kiểm thử `TestCavTable` in ra các số khi biến `REPEATED_TABLE` được đặt. Trong mọi trường hợp dưới đây, hai đầu mút trùng nhau đến sáu chữ số thập phân, và phép kiểm thử kiểm tra các cận của @eq:rpgm-cav-u với $C = \max \lvert G^k_{ij} \rvert$.

*Giấu.* Ở đây $u = \operatorname{cav} u = p(1 - p)$. Các số tại $1 - p$ giống như tại $p$, như tính đối xứng của trò chơi cho biết, nên bảng dừng ở $p = \frac12$.

| $p$ | $u(p)$ | $v_1$ | $v_2$ | $v_3$ | $v_4$ |
| --- | --- | --- | --- | --- | --- |
| $\frac18$ | $0.1094$ | $0.1250$ | $0.1250$ | $0.1250$ | $0.1250$ |
| $\frac14$ | $0.1875$ | $0.2500$ | $0.2500$ | $0.2500$ | $0.2344$ |
| $\frac38$ | $0.2344$ | $0.3750$ | $0.3438$ | $0.3125$ | $0.2991$ |
| $\frac12$ | $0.2500$ | $0.5000$ | $0.3750$ | $0.3333$ | $0.3214$ |

Vậy $v_n(p) \ge \operatorname{cav} u(p)$ tại mỗi điểm, như @eq:rpgm-cav-u nói. Cột đầu tiên là $v_1(p) = \min(p, 1 - p)$, như trong @ex:rpgm-cav-examples. Tại $p = \frac12$, các giá trị $\frac12$, $\frac38$, $\frac13$ và $0.3214$ (số này trùng với $\frac{9}{28}$ đến sáu chữ số thập phân) giảm dần về $\frac14$. Phần vượt $v_n(\frac12) - \frac14$ là $0.25$, $0.125$, $0.083$ và $0.071$. Bốn giá trị không thể cho thấy một bậc giảm, nhưng Zamir báo cáo bậc $(\ln n)/n$ cho trò chơi này [@zamir1992, p. 129]. Cận của @eq:rpgm-cav-u cho phép $1/\sqrt{n}$ tại $p = \frac12$, vì $C = 1$, và số này lớn hơn nhiều. Tại $p = \frac18$, giá trị tính được giữ ở $\frac18 = \min(p, 1 - p)$ với $n \le 4$. Vì $v_n \to u(\frac18) = \frac{7}{64}$, sự giảm phải đến trong các trò chơi dài hơn.

*Tiết lộ một phần.* Ở đây $u(p) = \min(4p, 4 - 4p, \lvert 4p - 2 \rvert)$ và $\operatorname{cav} u(p) = \min(4p, 1, 4 - 4p)$. Các số lại đối xứng theo $p$ và $1 - p$.

| $p$ | $u(p)$ | $\operatorname{cav} u(p)$ | $v_1$ | $v_2$ | $v_3$ | $v_4$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\frac18$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ |
| $\frac14$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\frac38$ | $0.5$ | $1$ | $1.5$ | $1$ | $1$ | $1$ |
| $\frac12$ | $0$ | $1$ | $2$ | $1$ | $1$ | $1$ |

Với $n \ge 2$, các giá trị tính được bằng $\operatorname{cav} u$ tại mỗi điểm, đến sáu chữ số thập phân. Với $p \in [\frac14, \frac34]$, chiến lược của @ex:rpgm-cav-examples, chiến lược tách niềm tin tại $\frac14$ và $\frac34$ rồi chơi một hàng mãi mãi, bảo đảm $1 = \operatorname{cav} u(p)$. Với các $p$ khác, một chiến lược tối ưu không tiết lộ của $D(p)$ bảo đảm $u(p) = \operatorname{cav} u(p)$. Vậy với $n = 2, 3, 4$, các chiến lược này là tối ưu tại các điểm của bảng. Trong một kỳ, anh có thể làm tốt hơn: tại $p = \frac12$, anh chơi hàng trên trong trạng thái 1 và hàng dưới trong trạng thái 2, và khi đó mỗi cột trả trung bình $2$. Tại $p = \frac12$, một người chơi hoàn toàn không dùng thông tin của mình chỉ nhận $u(\frac12) = 0$ mỗi kỳ, chứ không phải $1$.

*Trò chơi của @exr:rpgm-order-root-n.* Cùng chương trình đó cho $v_n(\frac12) = 0.5$, $0.25$, $0.25$ và $0.1875$ với $n = 1, 2, 3, 4$. Các số này nằm giữa $1/(4 \sqrt{n})$ và $1/(2 \sqrt{n})$, và do đó nằm trên cận $1/(45 \sqrt{n})$ của bài tập đó. Ở đây $\operatorname{cav} u = 0$, nên phần vượt $v_n - \operatorname{cav} u$ có bậc $1/\sqrt{n}$, như bài tập chứng minh.
:::

::: solution exr:rpgm-lean-grim
Nhân với $1 - \delta > 0$. Bất đẳng thức trở thành $5 (1 - \delta) + \delta \le 3$, tức là $\delta \ge \frac12$. Ngược lại, $3/(1 - \delta)$ bằng $5 + \delta/(1 - \delta)$ cộng $2 (2 \delta - 1)/(1 - \delta)$, và số hạng này ít nhất bằng $0$ khi $\delta \ge \frac12$.

Lean 4 với Mathlib chấp nhận tệp này.

```lean
import Mathlib

theorem grim_trigger (δ : ℝ) (h0 : 0 ≤ δ) (h1 : δ < 1) :
    5 + δ / (1 - δ) ≤ 3 / (1 - δ) ↔ 1 / 2 ≤ δ := by
  have hpos : 0 < 1 - δ := by linarith
  have hne : 1 - δ ≠ 0 := hpos.ne'
  constructor
  · intro h
    have h2 := mul_le_mul_of_nonneg_right h hpos.le
    have e1 : (5 + δ / (1 - δ)) * (1 - δ) = 5 * (1 - δ) + δ := by
      field_simp
    have e2 : 3 / (1 - δ) * (1 - δ) = 3 := by
      field_simp
    rw [e1, e2] at h2
    linarith
  · intro h
    have e : (3 : ℝ) / (1 - δ) = (5 + δ / (1 - δ)) + 2 * (2 * δ - 1) / (1 - δ) := by
      field_simp
      ring
    rw [e]
    have : 0 ≤ 2 * (2 * δ - 1) / (1 - δ) := div_nonneg (by linarith) hpos.le
    linarith
```
:::

::: solution exr:rpgm-fm-example
1. Nếu hai người chơi kia chọn các hành động khác nhau, người chơi $i$ nhận $0$ dù anh làm gì, nên $w_i = 0$. Mọi bộ cho $(1, 1, 1)$ hoặc $(0, 0, 0)$, nên $V$ là đoạn thẳng giữa hai điểm này.
2. Hai trong ba số $p_1, p_2, p_3$ nằm cùng một phía của $\frac12$, chẳng hạn $p_j$ và $p_k$. Nếu cả hai ít nhất bằng $\frac12$, người chơi thứ ba nhận $p_j p_k \ge \frac14$ từ hành động $1$. Nếu cả hai nhiều nhất bằng $\frac12$, anh nhận $(1 - p_j)(1 - p_k) \ge \frac14$ từ hành động $2$.
3. Các cân bằng hoàn hảo trò chơi con tồn tại theo @lem:rpgm-stage-nash, và trong mỗi cân bằng đó mọi người chơi nhận cùng một lợi ích. Lấy một cân bằng như vậy, và một điểm $\omega$ của thiết bị trong kỳ $0$. Theo phần 2, một người chơi $i$ nào đó có một hành động cho anh ít nhất $\frac14$ khi đối đầu với $\sigma_{-i}(\varnothing, \omega)$. Sau mọi bộ đầu tiên, phần tiếp diễn là một cân bằng hoàn hảo trò chơi con của cùng trò chơi, nên nó cho ít nhất $\beta$. Vậy $i$ có thể nhận ít nhất $(1 - \delta) \frac14 + \delta \beta$ bằng một sự đi lệch một bước, và vì $\sigma$ là một cân bằng, lợi ích chung khi biết $\omega$ ít nhất bằng số này. Lấy trung bình theo $\omega$ và lấy cận dưới đúng theo $\sigma$: $\beta \ge (1 - \delta) \frac14 + \delta \beta$, nên $\beta \ge \frac14$. Fudenberg và Maskin đưa ra lập luận này [@fudenberg1986, p. 543].
:::

::: solution exr:rpgm-self-generating-pd
1. Cho $(x, y) \in L$, nên $3 x + 2 y = 15$, $3 \le x \le \frac{13}{3}$ và $1 \le y \le 3$.

   Nếu $y \le \frac94$, giá trị của $(D, C)$ với lời hứa $\gamma$ là $\frac14 (5, 0) + \frac34 \gamma = (x, y)$. Lời hứa thỏa mãn $3 \cdot \frac{4 x - 5}{3} + 2 \cdot \frac{4 y}{3} = \frac43 (3 x + 2 y) - 5 = 15$, và $\frac{4 y}{3} \in [\frac43, 3]$, nên nó nằm trên $L$. Người chơi 1 chơi hành động giai đoạn tốt nhất của mình và nhận $x \ge 3$; với $C$, anh sẽ nhận $\frac34 + \frac34 = \frac32$. Người chơi 2 nhận $y \ge 1$; với $D$, anh sẽ nhận $\frac14 + \frac34 = 1$.

   Nếu $y > \frac94$, thì $x < \frac72$, và giá trị của $(C, C)$ với lời hứa là $\frac14 (3, 3) + \frac34 \gamma = (x, y)$. Lại có $3 (\frac{4 x}{3} - 1) + 2 (\frac{4 y}{3} - 1) = 15$, với $\frac{4 y}{3} - 1 \in (2, 3]$, nên lời hứa nằm trên $L$. Một sự đi lệch sang $D$ cho $\frac54 + \frac34 = 2$, nhỏ hơn $x$ và $y$.

   Cũng các cặp đó, với hai người chơi đổi vai cho nhau, dùng được trên $L'$, và $(1, 1)$ là giá trị của $(D, D)$ với $\gamma \equiv (1, 1)$. Mọi lời hứa đều nằm trong $W$, nên $W \subset B(W)$.
2. $W$ bị chặn, nên @thm:rpgm-self-generation cho $W \subset B(W) \subset \mathcal{E}(\frac34)$.
3. Bao lồi của $W$ là $Q$, vì $W$ chứa bốn đỉnh của $Q$. Vậy $v = \sum_k \lambda_k x_k$ với $x_k \in W$ và nhiều nhất ba số hạng, theo @thm:cvxs-caratheodory. Lấy thiết bị $\pi(k) = \lambda_k$. Trong kỳ $0$, nó rút $k$, rồi các người chơi đi theo một cân bằng hoàn hảo trò chơi con thuần với lợi ích $x_k$ và bỏ qua các lần rút về sau. Mọi phần tiếp diễn là một phần tiếp diễn của một trong các cân bằng này, và trong kỳ $0$, phép thử là phép thử của cân bằng đó tại $\varnothing$. Vậy theo @prop:rpgm-one-shot, bộ chiến lược là hoàn hảo trò chơi con, với lợi ích $v$. Cùng với $E(\frac34) \subset Q$ từ @exr:rpgm-limit-pd, các lợi ích chính là các điểm của $Q$.
:::

::: solution exr:rpgm-concave-u
1. Chiến lược không phụ thuộc vào $k$, nên các niềm tin của người chơi 2 giữ nguyên ở $p$, và trong mỗi kỳ, khoản trả kỳ vọng khi biết lịch sử ít nhất bằng $u(p)$. Nếu $u$ lõm, thì $\operatorname{cav} u = u$, và @thm:rpgm-cav-u cho $v_n(p) \le u(p) + (C/\sqrt{n}) \sum_k \sqrt{p^k (1 - p^k)}$. Không chiến lược nào bảo đảm nhiều hơn $v_n(p)$.
2. Trong $\Gamma_1(p)$, người chơi 1 chọn một hàng cho mỗi trạng thái. Kế hoạch "hàng trên trong trạng thái 1, hàng dưới trong trạng thái 2" cho $p$ khi đối đầu với cột bên trái và $1 - p$ khi đối đầu với cột bên phải, và không kế hoạch nào khác cho nhiều hơn khi đối đầu với một trong hai cột. Khi đối đầu với hỗn hợp cột có $y$ trên cột bên trái, kế hoạch tốt nhất cho $y p + (1 - y)(1 - p)$, số này nhỏ nhất, bằng $\min(p, 1 - p)$, tại $y = 0$ hoặc $y = 1$. Vậy $v_1(p) = \min(p, 1 - p)$.
3. Trong kỳ $1$, người chơi 2 chơi cột bên trái nếu $p \le \frac12$ và cột bên phải trong trường hợp ngược lại, và trả $\min(p, 1 - p)$. Sau kỳ đó, anh biết $k$ và chơi cột bên phải trong trạng thái 1 và cột bên trái trong trạng thái 2, và trả $0$. Vậy trung bình là $\min(p, 1 - p)/n$. Vì $u(p) = \min(p, 1 - p) \max(p, 1 - p)$ và $\max(p, 1 - p) \ge \frac12$, số này nhỏ hơn $u(p)$, với $0 < p < 1$, khi và chỉ khi $n \ge 3$, hoặc $n = 2$ và $p \ne \frac12$.
:::

::: solution exr:rpgm-order-root-n
1. $D(p) = \begin{pmatrix} a & -b \\ -a & b \end{pmatrix}$ với $a = 2 + p$ và $b = 2 - p$. Hai hàng đối nhau, nên mỗi hỗn hợp cột cho $z$ và $-z$ với một $z$ nào đó, và hỗn hợp cột có $z = 0$ giữ người chơi 1 ở mức $0$. Hỗn hợp hàng $(\frac12, \frac12)$ cho $0$ khi đối đầu với cả hai cột. Vậy $u(p) = 0$.
2. Khi biết lịch sử, cho $q = q_t$. Khi đối đầu với cột bên trái, khoản trả kỳ vọng là $q \cdot 6 \varepsilon - (1 - q) \cdot 4 \varepsilon = \varepsilon (10 q - 4)$, và khi đối đầu với cột bên phải, nó là $-q \cdot 2 \varepsilon + (1 - q) \cdot 4 \varepsilon = \varepsilon (4 - 6 q)$. Cả hai ít nhất bằng $\varepsilon (1 - 10 \lvert q - \frac12 \rvert)$, và mọi hỗn hợp của chúng cũng vậy.
3. Sau hàng trên, quy tắc Bayes cho $q_{t + 1} - q_t = 2 \varepsilon q_t (1 - q_t)/(\frac12 + \varepsilon (2 q_t - 1))$, và mẫu số ít nhất bằng $\frac12 - \varepsilon$; với hàng dưới cũng vậy, với $-\varepsilon$. Vậy $\lvert q_{t + 1} - q_t \rvert \le \frac{\varepsilon/2}{1/2 - \varepsilon} = \varepsilon/(1 - 2 \varepsilon)$. Các niềm tin lập thành một martingale, nên theo @eq:mconv-orthogonal, $\mathbb{E} (q_t - \frac12)^2$ là tổng bình phương các số gia, nhiều nhất bằng $(t - 1) \varepsilon^2/(1 - 2 \varepsilon)^2$. Sau đó dùng $\mathbb{E} \lvert X \rvert \le (\mathbb{E} X^2)^{1/2}$ và $t \le n$.
4. Với $\varepsilon = 1/(20 \sqrt{n})$, ta được $10 \sqrt{n} \, \varepsilon = \frac12$ và $1 - 2 \varepsilon \ge \frac{9}{10}$. Vậy mỗi khoản trả kỳ vọng ít nhất bằng $\varepsilon (1 - \frac59) = \frac{4}{9} \varepsilon = 1/(45 \sqrt{n})$, dù người chơi 2 làm gì. Định lý cho $v_n(\frac12) \le 3/\sqrt{n}$. Zamir báo cáo các cận sắc hơn $p (1 - p)/\sqrt{n} \le v_n(p) \le \sqrt{p (1 - p)}/\sqrt{n}$ cho trò chơi này [@zamir1992, p. 140]. Ông cũng phát biểu rằng $\sqrt{n} \, v_n(p)$ hội tụ, với một giới hạn cho bởi phân phối chuẩn [@zamir1992, p. 141].
:::
