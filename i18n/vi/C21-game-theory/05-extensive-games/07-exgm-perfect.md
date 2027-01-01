---
title: "Cân bằng hoàn hảo và cân bằng tuần tự"
source: content/C21-game-theory/05-extensive-games/07-exgm-perfect.md
source_hash: "cbe225b1"
translator: agent
reviewed_by: ""
---

Quy nạp lùi thử một nước đi tại một nút mà người chơi biết lịch sử. Khi có các tập thông tin, một người chơi có thể đi tại một tập các nút. Khi đó một trò chơi con chỉ có thể bắt đầu tại một lịch sử $h$ mà tự nó là một tập thông tin và sao cho mọi tập thông tin nằm trong $\Gamma(h)$ hoặc nằm ngoài nó. Một bộ chiến lược là *hoàn hảo trò chơi con* nếu nó cho một cân bằng Nash trong mỗi trò chơi con. Nhiều trò chơi có ít trò chơi con, và khi đó phép thử này yếu.

::: example ex:exgm-two-doors (Hai cửa vào thị trường)
Đổi trò chơi gia nhập. Người gia nhập có thể đứng ngoài, với các lợi ích $(0, 2)$, hoặc vào bằng một trong hai đường, $\mathrm{In}_1$ hoặc $\mathrm{In}_2$, và người đương nhiệm thấy rằng người gia nhập đã vào nhưng không thấy bằng đường nào. Sau $\mathrm{In}_1$, chống trả cho $(-1, -1)$ và nhượng bộ cho $(1, 1)$. Sau $\mathrm{In}_2$, chống trả cho $(-2, -1)$ và nhượng bộ cho $(0, 0)$. Trò chơi con duy nhất là toàn bộ trò chơi, nên mọi cân bằng Nash đều hoàn hảo trò chơi con, và $(\mathrm{Out}, F)$ là một cân bằng như vậy: trước $F$, người gia nhập nhận $-1$ hoặc $-2$ nếu nó vào. Nhưng tại tập thông tin của mình, người đương nhiệm nhận $-1$ khi chống trả và $0$ hoặc $1$ khi nhượng bộ, bất kể người gia nhập đã vào bằng đường nào. Lời đe dọa cũng rỗng tuếch như ở @sec:exgm-opening.
:::

Mục này cho hai cách thử các nước đi ngoài đường đi của ván. Cách thứ nhất cho mọi người chơi mắc sai lầm với các xác suất nhỏ, để mọi tập thông tin đều được đi đến. Cách thứ hai cho mỗi người chơi một niềm tin tại mỗi tập thông tin của cô.

## Bàn tay run

Cho $G$ là một trò chơi dạng chiến lược hữu hạn với các tập $S_i$ và các lợi ích $u_i$. Một chiến lược hỗn hợp $\sigma_i$ là *hoàn toàn hỗn hợp* nếu $\sigma_i(s_i) > 0$ với mỗi $s_i \in S_i$, và một bộ chiến lược là hoàn toàn hỗn hợp nếu mỗi chiến lược của nó là hoàn toàn hỗn hợp.

::: definition def:exgm-perfect-equilibrium (Cân bằng hoàn hảo) {lean="none: không dự định nối với Lean"}
Một bộ chiến lược hỗn hợp $\sigma$ của một trò chơi dạng chiến lược hữu hạn là một **cân bằng hoàn hảo** nếu có các bộ chiến lược hoàn toàn hỗn hợp $\sigma^k$ với $\sigma^k \to \sigma$ và có tính chất sau. Với mỗi $i$ và mỗi $k$, $\sigma_i$ là một phản ứng tốt nhất với $\sigma^k_{-i}$.
:::

Mỗi người chơi muốn chơi $\sigma_i$, nhưng tay của những người khác có thể trượt, với các xác suất nhỏ, sang bất kỳ chiến lược nào. Một cân bằng hoàn hảo vẫn là một phản ứng tốt nhất với các sai lầm nhỏ như vậy. Ý tưởng này là của Selten [@selten1975], và Kreps và Wilson nói về các cân bằng hoàn hảo bàn tay run của Selten [@kreps1982]. Một phản ứng tốt nhất hỗn hợp chỉ đặt xác suất dương lên các phản ứng tốt nhất thuần, vì lợi ích của nó là một trung bình của các lợi ích của chúng; ta dùng sự kiện này hai lần dưới đây.

::: theorem thm:exgm-perfect-exists (Các cân bằng hoàn hảo) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi dạng chiến lược hữu hạn.

1. Mọi cân bằng hoàn hảo của $G$ đều là một cân bằng Nash.
2. Trong một cân bằng hoàn hảo, không người chơi nào cho xác suất dương cho một chiến lược thuần bị trội yếu.
3. $G$ có một cân bằng hoàn hảo.
:::

::: proof
Cho $\sigma^k \to \sigma$ như trong @def:exgm-perfect-equilibrium.

Phần 1. Với mỗi $t_i \in S_i$ ta có $u_i(\sigma_i, \sigma^k_{-i}) \ge u_i(t_i, \sigma^k_{-i})$. Các lợi ích là các đa thức theo các xác suất (@prop:sgam-multilinear), nên qua giới hạn $u_i(\sigma_i, \sigma_{-i}) \ge u_i(t_i, \sigma_{-i})$, và $\sigma$ là một cân bằng Nash.

Phần 2. Cho $\tau_i$ trội yếu $s_i$, với $u_i(\tau_i, s_{-i}) > u_i(s_i, s_{-i})$ với một bộ chiến lược $s_{-i}$ nào đó. Bộ chiến lược $\sigma^k_{-i}$ cho $s_{-i}$ xác suất dương, nên $u_i(\tau_i, \sigma^k_{-i}) > u_i(s_i, \sigma^k_{-i})$. Vậy $s_i$ không là một phản ứng tốt nhất với $\sigma^k_{-i}$, và phản ứng tốt nhất $\sigma_i$ cho nó xác suất $0$.

Phần 3. Kế hoạch là buộc mỗi chiến lược thuần có xác suất ít nhất $\eta$, tìm một cân bằng của trò chơi bị ràng buộc này bằng một định lý điểm bất động, và cho $\eta \to 0$.

Cho $0 < \eta < \min_i 1/|S_i|$, và đặt $\Delta_i^\eta$ là tập các $\sigma_i \in \Delta(S_i)$ với $\sigma_i(s_i) \ge \eta$ với mỗi $s_i$. Tập này compact và lồi, và nó chứa phân phối đều. Trò chơi với các tập chiến lược $\Delta_i^\eta$ và các lợi ích hỗn hợp là một trò chơi lõm, vì các lợi ích liên tục và afin theo $\sigma_i$ (@prop:sgam-multilinear). Theo @thm:nfix-concave-games, nó có một cân bằng $\sigma^\eta$, và cân bằng này hoàn toàn hỗn hợp. Cho $s_i$ là một chiến lược thuần không là phản ứng tốt nhất với $\sigma^\eta_{-i}$, và cho $t_i$ là một chiến lược thuần là phản ứng tốt nhất. Nếu $\sigma^\eta_i(s_i) > \eta$, chuyển khối lượng $d = \sigma^\eta_i(s_i) - \eta$ từ $s_i$ sang $t_i$. Chiến lược mới nằm trong $\Delta_i^\eta$, và lợi ích của $i$ tăng thêm $d \, ( u_i(t_i, \sigma^\eta_{-i}) - u_i(s_i, \sigma^\eta_{-i}) ) > 0$, điều này không thể xảy ra. Vậy $\sigma^\eta_i(s_i) = \eta$.

Lấy $\eta_k \to 0$. Các bộ chiến lược $\sigma^{\eta_k}$ nằm trong tập compact $\prod_i \Delta(S_i)$, nên theo định lý Bolzano-Weierstrass, một dãy con hội tụ đến một $\sigma$ nào đó; ta chỉ giữ dãy con này. Nếu $\sigma_i(s_i) > 0$, thì $\sigma^{\eta_k}_i(s_i) > \eta_k$ với mọi $k$ đủ lớn, nên $s_i$ là một phản ứng tốt nhất với $\sigma^{\eta_k}_{-i}$. Có hữu hạn chiến lược thuần. Vậy có một $k_0$ sao cho, với $k \ge k_0$ và mỗi $i$, mọi chiến lược thuần trong giá của $\sigma_i$ là một phản ứng tốt nhất với $\sigma^{\eta_k}_{-i}$. Khi đó $\sigma_i$ cũng vậy. Phần đuôi $(\sigma^{\eta_k})_{k \ge k_0}$ cho thấy $\sigma$ hoàn hảo.
:::

Trong trò chơi gia nhập, $F$ bị $A$ trội yếu trong bảng @eq:exgm-entry-form, nên $(\mathrm{Out}, F)$ không hoàn hảo. @fig:exgm-trembles cho thấy vì sao. Nếu người gia nhập vào do nhầm với xác suất $\varepsilon$, thì $F$ cho người đương nhiệm $2 (1 - \varepsilon) - \varepsilon$ và $A$ cho $2 (1 - \varepsilon) + \varepsilon$. Với mỗi $\varepsilon > 0$, $A$ tốt hơn ngặt, nên $F$ không là phản ứng tốt nhất với bất kỳ chiến lược hoàn toàn hỗn hợp nào của người gia nhập. Tương tự, $(\mathrm{Out}, F)$ trong @ex:exgm-two-doors không hoàn hảo.

::: figure fig:exgm-trembles {fig=c21-exgm-trembles width=0.6}
Các lợi ích của người đương nhiệm từ $F$ và từ $A$ khi người gia nhập vào do nhầm với xác suất $\varepsilon$. Tại $\varepsilon = 0$ chúng bằng nhau, và với mọi $\varepsilon > 0$, nước đi $A$ tốt hơn ngặt.
:::

## Dạng tác nhân

Trong một trò chơi dạng mở rộng, một cân bằng hoàn hảo của dạng chiến lược vẫn có thể chứa một nước đi sai tại một nút mà chính người chơi tránh.

::: example ex:exgm-agent-form (Tính hoàn hảo cần các tác nhân)
Một người chơi đi hai lần. Đầu tiên cô chọn $a$, nước đi kết thúc trò chơi với lợi ích $1$, hoặc $b$. Sau $b$, cô chọn $c$, với lợi ích $1$, hoặc $d$, với lợi ích $0$. Các chiến lược thuần $ac$, $ad$, $bc$ và $bd$ của cô cho $1$, $1$, $1$ và $0$. Không có người chơi nào khác, nên điều kiện của @def:exgm-perfect-equilibrium chỉ đòi hỏi chiến lược là một phản ứng tốt nhất, và $ad$ là một phản ứng tốt nhất. Vậy $ad$ là một cân bằng hoàn hảo của dạng chiến lược, nhưng nước đi $d$ sau $b$ là sai.
:::

Cách chữa là *dạng tác nhân* của một trò chơi dạng mở rộng hữu hạn $\Gamma$. Đó là trò chơi dạng chiến lược có các người chơi là các tập thông tin $I$ của mọi người chơi, gọi là các tác nhân. Các chiến lược thuần của tác nhân $I$ là các nước đi trong $A(I)$, và lợi ích của $I \in \mathcal{I}_i$ là lợi ích của $i$. Một bộ chiến lược của dạng tác nhân là một bộ các chiến lược hành vi của $\Gamma$. Trong @ex:exgm-agent-form, tác nhân tại nút thứ hai có các lợi ích $1$ cho $c$ và $0$ cho $d$ mỗi khi tác nhân thứ nhất chơi $b$ với xác suất dương. Vậy $d$ không là phản ứng tốt nhất với một bộ chiến lược hoàn toàn hỗn hợp, và mọi cân bằng hoàn hảo của dạng tác nhân đều chơi $c$. Dạng tác nhân là một trò chơi dạng chiến lược hữu hạn, nên @thm:exgm-perfect-exists cho nó một cân bằng hoàn hảo.

## Các niềm tin

Cho $\Gamma$ là một trò chơi dạng mở rộng hữu hạn có nhớ hoàn hảo. Cho $\beta$ là một bộ các chiến lược hành vi, và cho $h$ và $z$ là các lịch sử sao cho $h$ là một tiền tố của $z$. Đặt $\mathbb{P}_\beta(z \mid h)$ là tích của các xác suất mà may rủi và $\beta$ cho các nước đi của $z$ sau $h$. Đặt $\mathbb{P}_\beta(h) = \mathbb{P}_\beta(h \mid \varnothing)$, và $\mathbb{P}_\beta(I) = \sum_{h \in I} \mathbb{P}_\beta(h)$ với một tập thông tin $I$. Một *bộ đánh giá* là một cặp $(\beta, \mu)$. Ở đây $\beta$ là một bộ các chiến lược hành vi và $\mu$ cho, với mỗi tập thông tin $I$, một phân phối xác suất $\mu(\cdot \mid I)$ trên $I$, gọi là *niềm tin* của người chơi đi tại $I$. Lợi ích kỳ vọng của người chơi $i$ tại $I \in \mathcal{I}_i$ là
$$ U_i(\beta \mid I, \mu) = \sum_{h \in I} \mu(h \mid I) \sum_{z \in Z \text{ có tiền tố } h} \mathbb{P}_\beta(z \mid h) \, u_i(z) . $$ {#eq:exgm-belief-payoff}

::: definition def:exgm-sequential-equilibrium (Cân bằng tuần tự) {lean="none: không dự định nối với Lean"}
Một bộ đánh giá $(\beta, \mu)$ của một trò chơi dạng mở rộng hữu hạn có nhớ hoàn hảo là một **cân bằng tuần tự** nếu nó có hai tính chất.

1. Tính hợp lý tuần tự: với mỗi người chơi $i$, mỗi $I \in \mathcal{I}_i$ và mỗi chiến lược hành vi $\beta_i'$ của $i$, $U_i(\beta \mid I, \mu) \ge U_i(\beta_i', \beta_{-i} \mid I, \mu)$.
2. Tính nhất quán: có các bộ chiến lược hành vi hoàn toàn hỗn hợp $\beta^k \to \beta$ sao cho $\mu(h \mid I) = \lim_k \mathbb{P}_{\beta^k}(h) / \mathbb{P}_{\beta^k}(I)$ với mỗi $I$ và mỗi $h \in I$.
:::

Dưới một $\beta^k$ hoàn toàn hỗn hợp, mọi lịch sử đều có xác suất dương, và thương trong phần 2 là xác suất có điều kiện của $h$ khi biết $I$ theo quy tắc Bayes (@thm:bayes). Tính nhất quán đòi hỏi các niềm tin suy ra từ các chiến lược ở nơi điều này có thể, và ngoài đường đi của ván, chúng là các giới hạn của các niềm tin như vậy. Tính hợp lý tuần tự đòi hỏi mỗi người chơi, tại mỗi tập thông tin của cô, chơi một phản ứng tốt nhất với niềm tin của cô và với phần chơi về sau. Tại một tập $I$ với $\mathbb{P}_\beta(I) > 0$, tính nhất quán buộc $\mu(h \mid I) = \mathbb{P}_\beta(h) / \mathbb{P}_\beta(I)$. Trong @ex:exgm-two-doors, $A$ tốt hơn $F$ với mỗi niềm tin, nên không cân bằng tuần tự nào chơi $F$, và kết cục cân bằng tuần tự duy nhất là vào bằng $\mathrm{In}_1$ và được nhượng bộ. Một trò chơi trong đó các niềm tin quan trọng là chủ đề của @exr:exgm-signal.

Các cân bằng tuần tự được Kreps và Wilson định nghĩa [@kreps1982]. Chúng tôi chỉ đọc bản tóm tắt của bài báo của họ, bản này nói rằng bài báo đưa ra các mối liên hệ với các cân bằng hoàn hảo bàn tay run của Selten. Chúng tôi phát biểu hai sự kiện loại này mà không chứng minh, và chúng tôi không mở một nguồn nào cho chúng. Mọi cân bằng hoàn hảo $\beta$ của dạng tác nhân đều cho một cân bằng tuần tự $(\beta, \mu)$, trong đó $\mu$ là một giới hạn của các niềm tin của các dãy run tay của nó dọc theo một dãy con. Vậy một cân bằng tuần tự tồn tại theo @thm:exgm-perfect-exists.

::: check chk:exgm-perfect
1. Trong trò chơi gia nhập, tìm mọi cân bằng hoàn hảo.
2. Trong @ex:exgm-two-doors, những niềm tin $\mu$ nào của người đương nhiệm làm cho $F$ là một phản ứng tốt nhất?
:::
