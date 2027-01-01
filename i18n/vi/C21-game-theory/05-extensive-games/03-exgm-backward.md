---
title: "Quy nạp lùi"
source: content/C21-game-theory/05-extensive-games/03-exgm-backward.md
source_hash: "60d155fb"
translator: agent
reviewed_by: ""
---

Một lời đe dọa chỉ đáng tin nếu người chơi sẽ thực hiện nó khi đến lúc. Để nói điều này một cách chính xác, ta cắt cây tại một lịch sử và xét trò chơi bắt đầu tại đó.

Cho $\Gamma$ là một trò chơi thông tin hoàn hảo (@def:exgm-extensive-game) và cho $h \in H \setminus Z$. **Trò chơi con** $\Gamma(h)$ là trò chơi có các lịch sử là các dãy $g$ với $(h, g) \in H$, trong đó $(h, g)$ là $h$ nối tiếp bởi $g$. Nó có cùng các người chơi, và hàm người chơi, các xác suất may rủi và các lợi ích của nó tại $g$ là những thứ của $\Gamma$ tại $(h, g)$. Một chiến lược thuần $s_i$ của $\Gamma$ cho một chiến lược $s_i|_h$ của $\Gamma(h)$, với $s_i|_h(g) = s_i((h, g))$, và $s|_h = (s_1|_h, \dots, s_n|_h)$. Ta viết $U_i^h$ cho lợi ích kỳ vọng @eq:exgm-expected-payoff trong $\Gamma(h)$.

::: definition def:exgm-subgame-perfect (Cân bằng hoàn hảo trò chơi con) {lean="none: không dự định nối với Lean"}
Một bộ chiến lược thuần $s$ của một trò chơi thông tin hoàn hảo là một **cân bằng hoàn hảo trò chơi con** nếu, với mọi $h \in H \setminus Z$, bộ chiến lược $s|_h$ là một cân bằng Nash của $\Gamma(h)$.
:::

Với $h = \varnothing$, định nghĩa đòi hỏi $s$ là một cân bằng Nash của $\Gamma$. Trong trò chơi gia nhập, $(\mathrm{Out}, F)$ không hoàn hảo trò chơi con, vì trong trò chơi con sau $\mathrm{In}$, người đương nhiệm được lợi nhờ $A$.

## Định lý Zermelo

Cho $\Gamma$ hữu hạn và cho $s$ là một bộ chiến lược thuần. *Giá trị* của $s$ tại $h \in H$ là vectơ $v^s(h) = (U_1^h(s|_h), \dots, U_n^h(s|_h))$, và $v^s(z) = u(z)$ với $z \in Z$. Đi theo nước đi đầu tiên của trò chơi con cho hệ thức truy hồi
$$ \begin{aligned} v^s(h) &= v^s\bigl( (h, s_i(h)) \bigr) && \text{nếu } P(h) = i , \\ v^s(h) &= \sum_{a \in A(h)} p_c(a \mid h) \, v^s\bigl( (h, a) \bigr) && \text{nếu } P(h) = c . \end{aligned} $$ {#eq:exgm-value-recursion}
Vậy $v^s(h)$ chỉ phụ thuộc vào các nước đi của $s$ tại các lịch sử sau $h$. Một bộ chiến lược $s$ là một bộ chiến lược **quy nạp lùi** nếu
$$ v_i^s\bigl( (h, s_i(h)) \bigr) = \max_{a \in A(h)} v_i^s\bigl( (h, a) \bigr) \qquad \text{với mỗi } i \text{ và mỗi } h \in H_i . $$ {#eq:exgm-backward-induction}
Nói bằng lời, tại mỗi lịch sử của mình, mỗi người chơi chọn một nước đi tốt nhất cho cô, khi biết mọi người làm gì sau đó.

::: theorem thm:exgm-zermelo (Định lý Zermelo) {lean="none: một dạng cho các cây thắng và thua nằm trong exr:exgm-lean-zermelo"}
Cho $\Gamma$ là một trò chơi thông tin hoàn hảo hữu hạn.

1. Một bộ chiến lược thuần là một cân bằng hoàn hảo trò chơi con khi và chỉ khi nó là một bộ chiến lược quy nạp lùi.
2. $\Gamma$ có một cân bằng hoàn hảo trò chơi con trong các chiến lược thuần.
3. Nếu $\Gamma$ không có nước đi may rủi và mỗi $u_i$ là đơn ánh trên $Z$, thì $\Gamma$ có đúng một cân bằng hoàn hảo trò chơi con thuần.
:::

::: proof
Kế hoạch là so sánh một chiến lược với một thay đổi tại một lịch sử, và đi lên cây bằng quy nạp theo độ cao.

Phần 1, chiều "chỉ khi". Cho $s$ hoàn hảo trò chơi con, $h \in H_i$ và $a \in A(h)$. Cho $t_i$ trùng với $s_i$, trừ việc $t_i(h) = a$. Không lịch sử nào sau $(h, a)$ bằng $h$, nên trong $\Gamma(h)$ bộ chiến lược $(t_i, s_{-i})|_h$ đi đến $(h, a)$ rồi đi theo $s$, và lợi ích của nó cho $i$ là $v_i^s((h, a))$. Lợi ích của $s|_h$ là $v_i^s((h, s_i(h)))$. Vì $s|_h$ là một cân bằng Nash của $\Gamma(h)$, số thứ nhất không lớn hơn số thứ hai.

Phần 1, chiều "nếu". Cho $s$ là một bộ chiến lược quy nạp lùi. Ta chứng minh, bằng quy nạp theo độ cao $m$ của $h$, rằng $U_j^h(t_j, s_{-j}|_h) \le v_j^s(h)$ với mọi người chơi $j$ và mọi chiến lược thuần $t_j$ của $\Gamma(h)$; điều này nói rằng $s|_h$ là một cân bằng Nash của $\Gamma(h)$. Với $z \in Z$ không có gì để chứng minh. Cho $m \ge 1$, và viết $t_j'$ cho chiến lược mà $t_j$ cho trong trò chơi con sau nước đi đầu tiên. Nếu $P(h) = c$, thì theo giả thiết quy nạp
$$ U_j^h(t_j, s_{-j}|_h) = \sum_{a} p_c(a \mid h) \, U_j^{(h, a)}(t_j', s_{-j}|_{(h, a)}) \le \sum_{a} p_c(a \mid h) \, v_j^s\bigl( (h, a) \bigr) = v_j^s(h) . $$
Nếu $P(h) = k \ne j$, ván đi đến $b = s_k(h)$, và cùng lập luận đó với một số hạng cho $U_j^h \le v_j^s((h, b)) = v_j^s(h)$. Nếu $P(h) = j$, ván đi đến $a = t_j(\varnothing)$, và
$$ U_j^h(t_j, s_{-j}|_h) \le v_j^s\bigl( (h, a) \bigr) \le v_j^s\bigl( (h, s_j(h)) \bigr) = v_j^s(h) $$
theo giả thiết quy nạp và @eq:exgm-backward-induction.

Phần 2. Giá trị $v^s((h, a))$ chỉ phụ thuộc vào các nước đi của $s$ tại các lịch sử sau $(h, a)$, và các lịch sử này có độ cao nhỏ hơn độ cao của $h$. Vậy ta có thể cố định các nước đi theo thứ tự độ cao tăng dần: tại $h \in H_i$ có độ cao $m$, mọi giá trị $v^s((h, a))$ đã được biết. Ta cho $s_i(h)$ là một nước đi mà tại đó $v_i^s((h, a))$ lớn nhất. Nước đi đó tồn tại, vì $A(h)$ hữu hạn. Kết quả thỏa mãn @eq:exgm-backward-induction, nên nó hoàn hảo trò chơi con theo phần 1.

Phần 3. Cho $s$ và $t$ hoàn hảo trò chơi con, nên cả hai là các bộ chiến lược quy nạp lùi theo phần 1. Ta chứng minh rằng chúng trùng nhau tại mọi lịch sử có độ cao $m$, bằng quy nạp theo $m$. Cho $h \in H_i$ có độ cao $m$. Theo giả thiết quy nạp, $s$ và $t$ trùng nhau sau mỗi $(h, a)$, nên $v^s((h, a)) = v^t((h, a))$. Khi không có may rủi, $v^s((h, a)) = u(z_a)$ với lịch sử kết thúc $z_a$ mà $s$ đi đến từ $(h, a)$. Các lịch sử $z_a$ với các $a$ khác nhau có các tiền tố khác nhau, nên chúng khác nhau, và vì $u_i$ là đơn ánh, các số $v_i^s((h, a))$ khác nhau. Vậy có đúng một nước đi đạt giá trị lớn nhất, và $s_i(h) = t_i(h)$.
:::

Phần 3 cần cả hai giả thiết. Lấy một trò chơi có một người chơi, trong đó người chơi 1 chọn giữa lợi ích $2$ và một đồng xu cân đối cho $1$ hoặc $3$. Khi đó $u_1$ là đơn ánh trên ba lá, nhưng cả hai nước đi đều có giá trị $2$ và cả hai đều hoàn hảo trò chơi con. Khi có các giá trị bằng nhau, cũng có các cân bằng hoàn hảo trò chơi con hỗn hợp, mà phần 1 không mô tả.

::: remark rem:exgm-chess (Cờ vua)
Cho $\Gamma$ là một trò chơi hữu hạn của hai người chơi không có nước đi may rủi, trong đó mỗi lịch sử kết thúc là một thắng lợi của người chơi 1, một ván hòa hoặc một thắng lợi của người chơi 2. Khi đó đúng một trong ba trường hợp xảy ra. Trong trường hợp 1, người chơi 1 có một chiến lược thắng trước mọi chiến lược của người chơi 2. Trong trường hợp 2, người chơi 2 có một chiến lược thắng trước mọi chiến lược của người chơi 1. Trong trường hợp 3, mỗi người chơi có một chiến lược cho cô ít nhất một ván hòa trước mọi chiến lược của người kia. Để thấy điều này, cho $u_1$ bằng $1$, $0$ hoặc $-1$ ứng với một thắng lợi của người chơi 1, một ván hòa hoặc một thắng lợi của người chơi 2, cho $u_2 = -u_1$, và cho $s$ là một cân bằng hoàn hảo trò chơi con. Nếu $v_1^s(\varnothing) = 1$, thì với mỗi $t_2$, tính chất Nash cho $U_2(s_1, t_2) \le U_2(s) = -1$, nên $s_1$ luôn thắng. Các trường hợp $-1$ và $0$ cũng vậy. Nhiều nhất một trường hợp xảy ra, vì các chiến lược của hai trường hợp sẽ gặp nhau trong một ván có hai kết quả khác nhau.

Luật cờ vua làm cho nó hữu hạn bằng một quy tắc dừng; quy tắc thông thường kết thúc ván khi cùng một thế đã xuất hiện ba lần [@schwalbe2001, footnote 6]. Vậy cờ vua là một trò chơi xác định: một trong ba trường hợp xảy ra, dù không ai biết là trường hợp nào. Một chiến lược luôn thắng là một chiến lược thắng. Trong D11, các trò chơi như vậy, không có lợi ích bằng số, trong đó có trò chơi Nim, được chơi bằng quy nạp lùi, và trong F9, các trò chơi vô hạn loại này dẫn đến các câu hỏi của lý thuyết tập hợp. Schwalbe và Walker chỉ ra rằng phần lớn các phát biểu hiện đại của "định lý Zermelo" nói nhiều hơn, hoặc nói những điều khác, so với bài báo năm 1913 của Zermelo [@schwalbe2001, Section 1]; phần ghi chú nói thêm.
:::

## Các thay đổi tại một lịch sử

Để thử một bộ chiến lược trong một trò chơi hữu hạn, phần 1 của @thm:exgm-zermelo xét từng lịch sử một. Một *chiến lược lệch một bước* của người chơi $i$ khỏi $s_i$ tại $h \in H_i$ là một chiến lược $t_i$ chỉ khác $s_i$ tại $h$. Nó là *có lợi* nếu $U_i^h((t_i, s_{-i})|_h) > U_i^h(s|_h)$. Chứng minh của phần 1 cho thấy $s$ là một bộ chiến lược quy nạp lùi khi và chỉ khi không người chơi nào có một chiến lược lệch một bước có lợi. **Nguyên lý lệch một bước** nói rằng phép thử này cũng dùng được trong nhiều trò chơi vô hạn. Các trò chơi này cần một điều kiện: các nước đi sau một thời gian dài chỉ được làm đổi các lợi ích một lượng nhỏ. Với $z \in Z$, đặt $z|_T$ là tiền tố của $z$ có độ dài $T$, hoặc chính $z$ nếu $z$ ngắn hơn. Trò chơi là *liên tục tại vô cùng* nếu với mỗi người chơi $i$
$$ w_i(T) = \sup \{ |u_i(z) - u_i(z')| : z, z' \in Z, \ z|_T = z'|_T \} \to 0 \qquad (T \to \infty) . $$ {#eq:exgm-continuity-infinity}

::: proposition prop:exgm-one-shot (Nguyên lý lệch một bước) {lean="none: không dự định nối với Lean"}
Cho $\Gamma$ là một trò chơi thông tin hoàn hảo hữu hạn, hoặc không có nước đi may rủi và liên tục tại vô cùng. Một bộ chiến lược thuần $s$ là một cân bằng hoàn hảo trò chơi con khi và chỉ khi không người chơi nào có một chiến lược lệch một bước có lợi tại bất kỳ lịch sử nào.
:::

::: proof
Một chiến lược lệch một bước tại $h$ cho một chiến lược của $\Gamma(h)$, nên một cân bằng hoàn hảo trò chơi con không có chiến lược lệch một bước nào có lợi. Với $\Gamma$ hữu hạn, chiều ngược lại là phần 1 của @thm:exgm-zermelo cùng với chứng minh của nó.

Cho $\Gamma$ không có nước đi may rủi, liên tục tại vô cùng, và không có chiến lược lệch một bước nào có lợi. Khi không có may rủi, mỗi bộ chiến lược của $\Gamma(g)$ cho một lịch sử kết thúc, và ta viết $o^g(t)$ cho lịch sử kết thúc của $\Gamma$ mà nó cho. Giả sử $s|_h$ không là một cân bằng Nash của $\Gamma(h)$: một người chơi $i$ nào đó và một chiến lược $t_i$ nào đó có $u_i(o^h(t_i, s_{-i})) > u_i(o^h(s)) + \varepsilon$ với $\varepsilon > 0$. Lấy $T > \ell(h)$ với $w_i(T) < \varepsilon / 2$, trong đó $\ell(h)$ là độ dài của $h$. Với $\ell(h) \le k \le T$, đặt $t^k$ là chiến lược trùng với $t_i$ tại các lịch sử có độ dài nhỏ hơn $k$ và trùng với $s_i$ tại các lịch sử còn lại. Các ván của $(t_i, s_{-i})$ và $(t^T, s_{-i})$ trùng nhau ở $T$ nước đi đầu tiên của chúng, nên
$$ u_i(o^h(t^T, s_{-i})) > u_i(o^h(t_i, s_{-i})) - \frac{\varepsilon}{2} > u_i(o^h(s)) + \frac{\varepsilon}{2} . $$
Ta chứng minh rằng $u_i(o^h(t^k, s_{-i})) \ge u_i(o^h(t^{k + 1}, s_{-i}))$ với $\ell(h) \le k < T$. Vì $t^{\ell(h)}$ là $s_i$ sau $h$, điều này cho $u_i(o^h(s)) \ge u_i(o^h(t^T, s_{-i}))$, một mâu thuẫn.

Các chiến lược $t^k$ và $t^{k + 1}$ chỉ khác nhau tại các lịch sử có độ dài $k$. Hai ván trùng nhau cho đến khi chúng đến một lịch sử $g$ có độ dài $k$, hoặc một lịch sử kết thúc trước đó, và khi đó chúng bằng nhau. Nếu $g \notin H_i$, nước đi tiếp theo như nhau, và các ván cũng vậy. Nếu $g \in H_i$, thì sau $g$, chiến lược $t^{k + 1}$ đi nước $t_i(g)$ rồi đi theo $s_i$, nên trong $\Gamma(g)$ nó là một chiến lược lệch một bước khỏi $s_i|_g$, còn $t^k$ đi theo $s_i|_g$. Cả hai ván đi qua $g$, nên các lịch sử kết thúc của chúng là $o^g$ của hai bộ chiến lược này, và chiến lược lệch này không có lợi.
:::

Có hai loại trò chơi vô hạn liên tục tại vô cùng. Nếu $u_i(z) = \sum_{t \ge 0} \delta^t r_t(z)$ với $0 < \delta < 1$ và các lợi ích từng giai đoạn $|r_t| \le R$ chỉ phụ thuộc vào $t + 1$ nước đi đầu tiên, thì $w_i(T) \le 2 R \delta^T / (1 - \delta)$. Trong trò chơi mặc cả của @sec:exgm-bargaining, hai ván trùng nhau trong $T$ kỳ thì hoặc kết thúc với cùng một thỏa thuận, hoặc cả hai trả cho người chơi $i$ nhiều nhất $\delta_i^T$. @exr:exgm-never-stop cho thấy không thể bỏ điều kiện này.

## Hai dự đoán sắc nét

::: example ex:exgm-centipede (Trò chơi con rết)
Hai người chơi đi lần lượt. Tại mỗi nước trong sáu nước đi, người đi có thể lấy phần lớn hơn của một hũ tiền và kết thúc trò chơi, hoặc nhường; một lần nhường làm hũ tiền tăng gấp đôi. Trong phiên bản của McKelvey và Palfrey, hũ tiền bắt đầu với $40$ và $10$ xu, và các lợi ích tính bằng xu, cho một lần lấy ở các nước đi $1$ đến $6$, là
$$ (40, 10), \ (20, 80), \ (160, 40), \ (80, 320), \ (640, 160), \ (320, 1280) , $$
và $(2560, 640)$ nếu cả hai nhường ở cả sáu nước đi [@mckelveypalfrey1992, Section 2 and Figure 2]. Người chơi 1 đi ở các nước đi lẻ (@fig:exgm-centipede).

Quy nạp lùi bắt đầu ở nước đi 6, nơi người chơi 2 lấy, vì $1280 > 640$. Ở nước đi 5, người chơi 1 so sánh $640$ với $320$ mà cô nhận được sau một lần nhường, và lấy. Tương tự, mỗi người chơi lấy ở mỗi nước đi: $320 > 160$, $160 > 80$, $80 > 40$, $40 > 20$. Các lợi ích là đơn ánh trên bảy lá, nên theo @thm:exgm-zermelo, cân bằng hoàn hảo trò chơi con duy nhất là mỗi người chơi lấy ngay, và người chơi 1 kết thúc trò chơi ở nước đi đầu tiên với $40$ xu. Cả hai người chơi đều có thể nhận được hơn mười lần chừng đó.
:::

::: figure fig:exgm-centipede {fig=c21-exgm-centipede width=0.75}
Trò chơi con rết với sáu nước đi, các lợi ích tính bằng xu. Đi xuống nghĩa là lấy, đi ngang nghĩa là nhường. Tại mỗi lá, lợi ích của người chơi 1 nằm trên lợi ích của người chơi 2. Các cạnh đậm cho thấy quy nạp lùi lấy tại mọi nút.
:::

Một trò chơi loại này là một **trò chơi con rết**, theo hình dạng của cây của nó. @sec:exgm-paradoxes thuật lại con người làm gì trong trò chơi này.

::: example ex:exgm-ultimatum (Trò chơi tối hậu thư)
Người chơi 1 đề nghị cho người chơi 2 một phần $y \in [0, 1]$ của một đô la, và giữ $1 - y$. Người chơi 2 chấp nhận, và khi đó các lợi ích là $(1 - y, y)$, hoặc từ chối, và khi đó cả hai nhận $0$. Đây là **trò chơi tối hậu thư**. Nó không hữu hạn, vì người chơi 1 có vô hạn nước đi, nên @thm:exgm-zermelo không áp dụng được. Một chiến lược của người chơi 2 nói, với mỗi $y$, cô có chấp nhận hay không.

Trong một cân bằng hoàn hảo trò chơi con, người chơi 2 chấp nhận mỗi $y > 0$, vì $y > 0$. Nếu cô từ chối $y = 0$, thì người chơi 1 nhận $1 - y$ với $y > 0$ và $0$ với $y = 0$, và không đề nghị nào là tốt nhất, vì $1 - y < 1 - y/2$. Vậy cô cũng chấp nhận $y = 0$, và đề nghị tốt nhất là $y = 0$. Cân bằng hoàn hảo trò chơi con duy nhất là: đề nghị $0$, chấp nhận mọi thứ.

Các cân bằng Nash nhiều hơn rất nhiều. Với mỗi $y_0 \in [0, 1]$, cho người chơi 2 chấp nhận đúng các đề nghị $y \ge y_0$, và cho người chơi 1 đề nghị $y_0$. Một đề nghị lớn hơn cho người chơi 1 ít hơn, và một đề nghị nhỏ hơn cho cô $0 \le 1 - y_0$; người chơi 2 nhận $y_0 \ge 0$ và không thể làm tốt hơn trước đề nghị $y_0$. Vậy mọi cách chia đô la đều là một kết cục Nash, nhờ lời đe dọa từ chối các đề nghị nhỏ hơn.
:::

::: check chk:exgm-backward
1. Trong @ex:exgm-depth-three, tính các giá trị quy nạp lùi tại $(R, d)$, tại $(R)$ và tại $\varnothing$.
2. Trong trò chơi con rết, đổi lợi ích khi nhường ở cả sáu nước đi thành $(2560, 1300)$. Quy nạp lùi có thay đổi không?
:::
