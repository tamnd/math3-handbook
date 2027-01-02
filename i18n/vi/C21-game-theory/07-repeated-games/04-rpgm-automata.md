---
title: "Các chiến lược dưới dạng ôtômát"
source: content/C21-game-theory/07-repeated-games/04-rpgm-automata.md
source_hash: "a61489d6"
translator: agent
reviewed_by: ""
---

Một chiến lược của trò chơi lặp là một quy tắc cho vô hạn lịch sử. Để thử một bộ chiến lược, ta cần một phép thử xét từng kỳ một. Chương 5 đã cho một phép thử như vậy, @prop:exgm-one-shot. Nhưng phép thử đó dành cho các trò chơi thông tin hoàn hảo và các chiến lược thuần, và nó chỉ cho phép các nước đi may rủi trong các trò chơi hữu hạn. Một trò chơi lặp có các nước đi đồng thời, và thiết bị công khai là một nước đi may rủi trong một trò chơi vô hạn. Vậy ta phát biểu và chứng minh lại phép thử cho các trò chơi lặp. Chứng minh đi theo chứng minh của @prop:exgm-one-shot.

## Nguyên lý lệch một bước

Cố định một bộ chiến lược $\sigma$ của $G^\infty(\delta)$, một lịch sử $h$ và một điểm $\omega \in \Omega$. Sau $(h, \omega)$, nếu các người chơi theo $\sigma$, người chơi $i$ kỳ vọng
$$ V_i(\sigma \mid h, \omega) = \sum_{a \in A} \sigma(h, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, U_i\bigl( \sigma|_{h(\omega, a)} \bigr) \Bigr] . $$
Theo @eq:rpgm-recursion cho $\sigma|_h$, $U_i(\sigma|_h) = \sum_\omega \pi(\omega) V_i(\sigma \mid h, \omega)$. Một *chiến lược lệch một bước* của người chơi $i$ tại $(h, \omega)$ là một chiến lược chỉ khác $\sigma_i$ tại đúng một điểm $(h, \omega)$. Nếu nó chơi hành động $a_i' \in A_i$ ở đó, người chơi $i$ kỳ vọng sau $(h, \omega)$
$$ D_i(\sigma \mid h, \omega, a_i') = \sum_{a_{-i}} \sigma_{-i}(h, \omega)(a_{-i}) \Bigl[ (1 - \delta) u_i(a_i', a_{-i}) + \delta \, U_i\bigl( \sigma|_{h(\omega, (a_i', a_{-i}))} \bigr) \Bigr] , $$
vì từ kỳ tiếp theo trở đi, mọi người chơi lại theo $\sigma$. Nếu chiến lược lệch chơi một hành động hỗn hợp $\alpha_i'$ tại $(h, \omega)$, giá trị của nó là $\sum_{a_i'} \alpha_i'(a_i') D_i(\sigma \mid h, \omega, a_i')$. Biểu thức này tuyến tính theo $\alpha_i'$, nên một chiến lược lệch một bước hỗn hợp chỉ được lợi nếu một chiến lược lệch một bước thuần nào đó được lợi.

::: proposition prop:rpgm-one-shot (Nguyên lý lệch một bước cho các trò chơi lặp) {lean="none: không dự định nối với Lean"}
Một bộ chiến lược $\sigma$ của $G^\infty(\delta)$, có hoặc không có ngẫu nhiên hóa công khai, là một cân bằng hoàn hảo trò chơi con khi và chỉ khi
$$ V_i(\sigma \mid h, \omega) \ge D_i(\sigma \mid h, \omega, a_i') $$ {#eq:rpgm-one-shot}
với mọi người chơi $i$, mọi lịch sử $h \in H$, mọi $\omega \in \Omega$ và mọi hành động $a_i' \in A_i$.
:::

::: proof
Kế hoạch giống như với @prop:exgm-one-shot. Các lợi ích thay đổi ít sau một thời gian dài, nên một sự đi lệch có lợi có thể được cắt còn hữu hạn kỳ. Sau đó các kỳ của nó có thể được bỏ từng kỳ một, bắt đầu từ kỳ cuối.

Giả sử $\sigma$ là hoàn hảo trò chơi con, và @eq:rpgm-one-shot sai tại $(h, \omega, a_i')$. Cho $\sigma_i'$ là chiến lược lệch một bước chơi $a_i'$ tại $(h, \omega)$. Không lịch sử nào sau $h(\omega, a)$ bằng $h$, nên $(\sigma_i', \sigma_{-i})$ và $\sigma$ có cùng phần tiếp diễn tại $h(\omega, a)$ với mỗi $a$. Vậy @eq:rpgm-recursion cho
$$ U_i\bigl( (\sigma_i', \sigma_{-i})|_h \bigr) - U_i(\sigma|_h) = \pi(\omega) \bigl( D_i(\sigma \mid h, \omega, a_i') - V_i(\sigma \mid h, \omega) \bigr) > 0 , $$
vì $\pi(\omega) > 0$. Vậy $\sigma|_h$ không là một cân bằng Nash, mâu thuẫn.

Ngược lại, giả sử @eq:rpgm-one-shot đúng ở mọi nơi, và $\sigma|_h$ không là một cân bằng Nash với một $h$ nào đó. Các điều kiện cho $\sigma|_h$ nằm trong số các điều kiện cho $\sigma$, tại các lịch sử $hh'$. Vậy ta có thể thay $\sigma$ bằng $\sigma|_h$ và giả sử $h = \varnothing$. Khi đó có một người chơi $i$, một chiến lược $\tau_i$ và một $\varepsilon > 0$ với $U_i(\tau_i, \sigma_{-i}) > U_i(\sigma) + \varepsilon$.

*Cắt.* Đặt $M = \max_a \lvert u_i(a) \rvert$, và chọn $T$ với $2 M \delta^T < \varepsilon$. Với $0 \le k \le T$, cho $\tau^k$ trùng với $\tau_i$ tại các lịch sử có độ dài nhỏ hơn $k$ và trùng với $\sigma_i$ tại các lịch sử khác. Vậy $\tau^0 = \sigma_i$. Các bộ chiến lược $(\tau_i, \sigma_{-i})$ và $(\tau^T, \sigma_{-i})$ cho cùng một luật trên các lịch sử có độ dài nhiều nhất $T$. Trong @eq:rpgm-split với $k = T$, các số hạng đầu của chúng bằng nhau, và các số hạng cuối của chúng khác nhau nhiều nhất $2 M \delta^T$, vì các lợi ích nằm trong $[-M, M]$. Vậy $U_i(\tau^T, \sigma_{-i}) > U_i(\tau_i, \sigma_{-i}) - \varepsilon > U_i(\sigma)$.

*Bỏ kỳ cuối.* Ta chứng minh rằng $U_i(\tau^k, \sigma_{-i}) \le U_i(\tau^{k - 1}, \sigma_{-i})$ với $1 \le k \le T$. Vì $\tau^0 = \sigma_i$, điều này cho $U_i(\tau^T, \sigma_{-i}) \le U_i(\sigma)$, mâu thuẫn. Các chiến lược $\tau^k$ và $\tau^{k - 1}$ chỉ khác nhau tại các lịch sử có độ dài $k - 1$. Vậy hai bộ chiến lược cho cùng một luật trên các lịch sử có độ dài nhiều nhất $k - 1$, và cùng một số hạng đầu trong @eq:rpgm-split với $k - 1$ kỳ. Với một lịch sử $h$ có độ dài $k - 1$, phần tiếp diễn của $(\tau^{k - 1}, \sigma_{-i})$ tại $h$ là $\sigma|_h$. Phần tiếp diễn của $(\tau^k, \sigma_{-i})$ chơi $\tau_i(h, \cdot)$ trong kỳ đầu tiên của nó rồi theo $\sigma$. Vậy theo @eq:rpgm-recursion và @eq:rpgm-one-shot,
$$ U_i\bigl( (\tau^k, \sigma_{-i})|_h \bigr) = \sum_\omega \pi(\omega) \sum_{a_i'} \tau_i(h, \omega)(a_i') \, D_i(\sigma \mid h, \omega, a_i') \le \sum_\omega \pi(\omega) V_i(\sigma \mid h, \omega) = U_i(\sigma|_h) . $$
Lấy trung bình trên $h$ theo luật chung, và dùng @eq:rpgm-split với $k - 1$ kỳ.
:::

Cận $2 M \delta^T$ là tính liên tục tại vô cùng của @eq:exgm-continuity-infinity. Phép thử phải đúng tại mọi lịch sử, cả tại các lịch sử mà $\sigma$ không bao giờ đi đến: đó là nơi các lời đe dọa nằm.

## Ôtômát

Nhiều chiến lược chỉ cần nhớ một phần nhỏ của quá khứ. Một ôtômát ghi lại phần nhỏ này.

::: definition def:rpgm-automaton (Ôtômát) {lean="none: không dự định nối với Lean"}
Một *ôtômát* cho một bộ chiến lược của $G^\infty(\delta)$ là một bộ $(Q, q^0, f, \phi)$ gồm một tập $Q$ các *trạng thái*, một *trạng thái ban đầu* $q^0 \in Q$, một *hàm ra* $f \colon Q \times \Omega \to \prod_i \Delta(A_i)$ và một *hàm chuyển* $\phi \colon Q \times \Omega \times A \to Q$. Nó định nghĩa trạng thái $q(h)$ của mỗi lịch sử bởi $q(\varnothing) = q^0$ và $q(h(\omega, a)) = \phi(q(h), \omega, a)$, và bộ chiến lược $\sigma(h, \omega) = f(q(h), \omega)$.
:::

Mọi bộ chiến lược đều có một ôtômát: lấy $Q = H$, $q^0 = \varnothing$, $f(h, \omega) = \sigma(h, \omega)$ và $\phi(h, \omega, a) = h(\omega, a)$. Tập $Q$ có thể vô hạn. Một trạng thái $q$ là *đạt được* nếu $q = q(h)$ với một lịch sử $h$ nào đó, có xác suất dương hay không.

Phần tiếp diễn $\sigma|_h$ là bộ chiến lược của cùng ôtômát đó khi nó bắt đầu trong trạng thái $q(h)$. Vậy các lợi ích tiếp diễn chỉ phụ thuộc vào trạng thái. Cho $V_i(q)$ là lợi ích của ôtômát khi bắt đầu trong $q$. Theo @eq:rpgm-recursion,
$$ V_i(q) = \sum_\omega \pi(\omega) \sum_a f(q, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, V_i\bigl( \phi(q, \omega, a) \bigr) \Bigr] . $$ {#eq:rpgm-state-values}
Vế phải, xem như một ánh xạ trên các hàm bị chặn $V_i$ trên $Q$, làm hiệu lớn nhất của hai hàm co lại theo thừa số $\delta < 1$. Vậy @eq:rpgm-state-values có đúng một nghiệm bị chặn, và nó là vectơ các lợi ích. Với $Q$ hữu hạn, nó là một hệ tuyến tính.

::: corollary cor:rpgm-automaton (Phép thử cho các ôtômát) {lean="none: không dự định nối với Lean"}
Bộ chiến lược của một ôtômát là một cân bằng hoàn hảo trò chơi con khi và chỉ khi, với mọi trạng thái đạt được $q$, mọi người chơi $i$, mọi $\omega \in \Omega$ và mọi $a_i' \in A_i$,
$$ \begin{aligned} & \sum_a f(q, \omega)(a) \bigl[ (1 - \delta) u_i(a) + \delta V_i(\phi(q, \omega, a)) \bigr] \\ & \quad \ge \sum_{a_{-i}} f_{-i}(q, \omega)(a_{-i}) \bigl[ (1 - \delta) u_i(a_i', a_{-i}) + \delta V_i(\phi(q, \omega, (a_i', a_{-i}))) \bigr] . \end{aligned} $$
:::

::: proof
Tại một lịch sử $h$ với $q(h) = q$, hai vế là $V_i(\sigma \mid h, \omega)$ và $D_i(\sigma \mid h, \omega, a_i')$. Áp dụng @prop:rpgm-one-shot.
:::

Trong phần còn lại của mục này không có thiết bị, và $\omega$ được bỏ đi.

::: example ex:rpgm-grim (Trừng phạt vĩnh viễn)
Chiến lược của @sec:rpgm-opening cho cả hai người chơi là **chiến lược trừng phạt vĩnh viễn**. Ôtômát của nó có các trạng thái $R$ và $P$, với $q^0 = R$, $f(R) = (C, C)$ và $f(P) = (D, D)$. Hàm chuyển là $\phi(R, (C, C)) = R$, và mọi cặp khác đi đến $P$. Hệ @eq:rpgm-state-values cho $V_i(R) = 3$ và $V_i(P) = 1$. Cả hai trạng thái đều đạt được. Theo tính đối xứng, ta chỉ thử người chơi 1.

- Trong $R$: chơi $C$ cho $3$, và $D$ cho $(1 - \delta) 5 + \delta \cdot 1$. Phép thử là $3 \ge 5 - 4 \delta$, tức là $\delta \ge \frac12$.
- Trong $P$: chơi $D$ cho $1$, và $C$ cho $(1 - \delta) \cdot 0 + \delta \cdot 1 = \delta$. Phép thử $1 \ge \delta$ luôn đúng.

Vậy chiến lược trừng phạt vĩnh viễn là một cân bằng hoàn hảo trò chơi con khi và chỉ khi $\delta \ge \frac12$, theo @cor:rpgm-automaton. Các ôtômát của chiến lược trừng phạt vĩnh viễn và của chiến lược ăn miếng trả miếng được vẽ trong @fig:rpgm-automata.
:::

::: figure fig:rpgm-automata {fig=c21-rpgm-automata width=0.85}
Ôtômát của một người chơi cho chiến lược trừng phạt vĩnh viễn (trái) và cho chiến lược ăn miếng trả miếng (phải). Mỗi hình tròn là một trạng thái, với hành động của người chơi ở bên trong, và mũi tên không có gốc đánh dấu trạng thái ban đầu. Một mũi tên là một phép chuyển. Với chiến lược trừng phạt vĩnh viễn, nó được ghi bằng bộ hành động của kỳ, và "còn lại" có nghĩa là mọi bộ khác. Một mũi tên không có nhãn được đi theo sau mọi bộ. Với chiến lược ăn miếng trả miếng, nó được ghi bằng hành động của người chơi kia. Các ôtômát của bài là các cặp của những ôtômát này, một cho mỗi người chơi.
:::

::: example ex:rpgm-tft (Ăn miếng trả miếng)
Chiến lược **ăn miếng trả miếng** chơi $C$ trong kỳ $0$ rồi chép lại hành động cuối cùng của người chơi kia. Cho cả hai người chơi dùng nó. Ôtômát có bộ cuối cùng làm trạng thái: $Q = \{ CC, CD, DC, DD \}$, với $q^0 = CC$ và $\phi(q, a) = a$. Trong trạng thái $xy$, người chơi 1 chơi $y$ và người chơi 2 chơi $x$. Từ $CD$ ván chơi là $(D, C)$, dẫn đến $DC$, và từ $DC$ nó là $(C, D)$, dẫn trở lại $CD$. Vậy với người chơi 1
$$ V_1(CC) = 3 , \quad V_1(DD) = 1 , \quad V_1(CD) = (1 - \delta) 5 + \delta V_1(DC) , \quad V_1(DC) = \delta V_1(CD) , $$
điều này cho $V_1(CD) = 5/(1 + \delta)$ và $V_1(DC) = 5 \delta/(1 + \delta)$. Mỗi trạng thái đạt được từ $CC$ trong một kỳ. Các phép thử của @cor:rpgm-automaton cho người chơi 1 là như sau.

- Trong $CC$: $C$ cho $3$; $D$ dẫn đến $DC$ và cho $(1 - \delta) 5 + \delta \cdot 5\delta/(1 + \delta) = 5/(1 + \delta)$. Phép thử $3 \ge 5/(1 + \delta)$ có nghĩa là $\delta \ge \frac23$.
- Trong $CD$: $D$ cho $5/(1 + \delta)$; $C$ dẫn đến $CC$ và cho $3$. Phép thử có nghĩa là $\delta \le \frac23$.
- Trong $DC$: $C$ cho $5 \delta/(1 + \delta)$; $D$ dẫn đến $DD$ và cho $1$. Phép thử có nghĩa là $\delta \ge \frac14$.
- Trong $DD$: $D$ cho $1$; $C$ dẫn đến $CD$ và cho $\delta \cdot 5/(1 + \delta)$. Phép thử có nghĩa là $\delta \le \frac14$.

Các phép thử trong $CC$ và trong $DD$ cần $\delta \ge \frac23$ và $\delta \le \frac14$. Vậy chiến lược ăn miếng trả miếng không là cân bằng hoàn hảo trò chơi con với $\delta$ nào cả. Sau một sự phản bội của người chơi 1, chiến lược ăn miếng trả miếng làm cho các người chơi luân phiên giữa $(C, D)$ và $(D, C)$ mãi mãi. Sau một kỳ $(D, D)$, nó làm cho họ phản bội mãi mãi. Với một người chơi kiên nhẫn, cả hai sự trừng phạt đều quá nặng đối với chính người trừng phạt.
:::

Chiến lược ăn miếng trả miếng vẫn là một cân bằng Nash với $\delta \ge \frac23$. Chống lại chiến lược ăn miếng trả miếng, người chơi 1 đối mặt với một bài toán có một người ra quyết định. Trạng thái $s_t$ là hành động của người chơi 2 trong kỳ $t$, tức là hành động của người chơi 1 trong kỳ $t - 1$, với $s_0 = C$. Người chơi 1 nhận $u_1(a_t, s_t)$, rồi $s_{t + 1} = a_t$. Cho $\delta \ge \frac23$, và đặt $W(C) = 3$ và $W(D) = 3 \delta$. Khi đó với mỗi trạng thái $s$ và hành động $a$
$$ W(s) \ge (1 - \delta) u_1(a, s) + \delta W(a) . $$ {#eq:rpgm-tft-bound}
Thật vậy, bốn trường hợp được viết là $3 \ge 3$, $3 \ge 5(1 - \delta) + 3 \delta^2$, $3 \delta \ge 3 \delta$ và $3 \delta \ge 1 - \delta + 3 \delta^2$. Trường hợp thứ hai là $(3 \delta - 2)(\delta - 1) \le 0$, và trường hợp thứ tư là $(3 \delta - 1)(\delta - 1) \le 0$; cả hai đúng với $\delta \ge \frac23$. Cho người chơi 1 dùng một chiến lược bất kỳ. Lấy kỳ vọng của @eq:rpgm-tft-bound tại $(s_t, a_t)$, nhân với $\delta^t$, và cộng trên $t < k$. Các số hạng $\delta^{t + 1} \, \mathbb{E} \, W(s_{t + 1})$ triệt tiêu, và
$$ W(C) - \delta^k \, \mathbb{E} \, W(s_k) \ge (1 - \delta) \sum_{t < k} \delta^t \, \mathbb{E} \, u_1(a_t, s_t) . $$
Khi $k \to \infty$, lợi ích của người chơi 1 nhiều nhất bằng $W(C) = 3$, là lợi ích mà chiến lược ăn miếng trả miếng cho. Theo tính đối xứng, chiến lược ăn miếng trả miếng là một cân bằng Nash. Với $\delta < \frac23$ thì không: dòng $D, C, D, C, \dots$ chống lại chiến lược ăn miếng trả miếng cho $(1 - \delta)(5 + 5 \delta^2 + 5 \delta^4 + \dots) = 5/(1 + \delta) > 3$.

::: check chk:rpgm-automata
1. Viết ôtômát của bộ chiến lược trong đó cả hai người chơi luôn chơi $D$, và chứng minh bằng @cor:rpgm-automaton rằng nó là một cân bằng hoàn hảo trò chơi con với mọi $\delta$.
2. Trong chiến lược trừng phạt vĩnh viễn với $\delta = 0.4$, chiến lược lệch một bước nào được lợi, và được lợi bao nhiêu?
:::
