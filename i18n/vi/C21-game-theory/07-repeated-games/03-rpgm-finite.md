---
title: "Lặp hữu hạn lần"
source: content/C21-game-theory/07-repeated-games/03-rpgm-finite.md
source_hash: "db0c1f04"
translator: agent
reviewed_by: ""
---

Giả sử các người chơi biết rằng trò chơi kết thúc sau $T$ kỳ. *Trò chơi lặp hữu hạn lần* $G^T$ được chơi trong các kỳ $t = 0, \dots, T - 1$ như trong @def:rpgm-repeated-game, không có thiết bị công khai, và người chơi $i$ nhận $\sum_{t < T} \delta^t \, \mathbb{E} \, u_i(a^t)$, bây giờ với $\delta \in (0, 1]$. Với $\delta = 1$, đây là tổng thông thường. Các chiến lược được định nghĩa tại các lịch sử có độ dài nhỏ hơn $T$, và $\sigma$ là một cân bằng hoàn hảo trò chơi con nếu $\sigma|_h$ là một cân bằng Nash của trò chơi còn lại $G^{T - \ell(h)}$ với mỗi lịch sử $h$ có $\ell(h) < T$. Trò chơi $G^T$ là một trò chơi dạng mở rộng hữu hạn có các nước đi đồng thời.

Trước hết ta ghi nhận một loại cân bằng mà mọi trò chơi lặp đều có, hữu hạn hay không.

::: lemma lem:rpgm-stage-nash (Các cân bằng giai đoạn trong mọi kỳ) {lean="none: không dự định nối với Lean"}
Cho $\alpha^0, \alpha^1, \alpha^2, \dots$ là các cân bằng Nash của mở rộng hỗn hợp của $G$. Bộ chiến lược chơi $\alpha^t$ trong kỳ $t$ sau mọi lịch sử là một cân bằng hoàn hảo trò chơi con của $G^T$ và của $G^\infty(\delta)$.
:::

::: proof
Kế hoạch là chặn lợi ích của một sự đi lệch từng kỳ một. Lấy một trò chơi con bắt đầu tại một lịch sử có độ dài $k$, một người chơi $i$ và một chiến lược $\tau_i$ của trò chơi con. Trong kỳ $t \ge k$, những người khác chơi $\alpha^t_{-i}$, bất kể lịch sử là gì. Vậy lấy một lịch sử $h$ có độ dài $t$ và một điểm $\omega$ của thiết bị. Khi đó người chơi $i$ kỳ vọng $u_i(\tau_i(h, \omega), \alpha^t_{-i}) \le u_i(\alpha^t)$. Điều này đúng vì $\alpha^t$ là một cân bằng Nash của $G$, và $u_i$ tuyến tính theo hành động hỗn hợp của $i$. Lấy trung bình trên $h$ và $\omega$, và cộng các kỳ với các trọng số của chúng. Lợi ích của $\tau_i$ trong trò chơi con nhiều nhất bằng lợi ích của bộ chiến lược.
:::

::: proposition prop:rpgm-finite-unique (Một cân bằng giai đoạn duy nhất) {lean="none: không dự định nối với Lean"}
Giả sử mở rộng hỗn hợp của $G$ có đúng một cân bằng Nash $\alpha^*$. Khi đó với mỗi $T \ge 1$ và mỗi $\delta \in (0, 1]$, trò chơi $G^T$ có đúng một cân bằng hoàn hảo trò chơi con: mọi người chơi $i$ chơi $\alpha_i^*$ sau mọi lịch sử.
:::

::: proof
Kế hoạch là quy nạp lùi theo số kỳ. Bộ chiến lược là hoàn hảo trò chơi con theo @lem:rpgm-stage-nash. Ta chứng minh bằng quy nạp theo $T$ rằng không có bộ nào khác. Với $T = 1$, $G^1 = G$. Cho $T \ge 2$, và cho $\sigma$ là một cân bằng hoàn hảo trò chơi con của $G^T$.

Lấy một lịch sử $h = (a^0)$ có độ dài $1$. Các phần tiếp diễn của $\sigma|_h$ là các phần tiếp diễn của $\sigma$, vì $(\sigma|_h)|_{h'} = \sigma|_{hh'}$. Vậy $\sigma|_h$ là một cân bằng hoàn hảo trò chơi con của $G^{T - 1}$, và theo giả thiết quy nạp nó chơi $\alpha^*$ sau mọi lịch sử. Lợi ích của nó cho người chơi $i$ là $c_i = u_i(\alpha^*) \sum_{t < T - 1} \delta^t$, như nhau với mọi $a^0$.

Bây giờ cho người chơi $i$ đổi $\sigma_i$ chỉ trong kỳ $0$, thành một hành động hỗn hợp $\alpha_i'$. Sau kỳ $0$ không có gì thay đổi, nên lợi ích của $i$ trở thành $u_i(\alpha_i', \sigma_{-i}(\varnothing)) + \delta c_i$. Vì $\sigma$ là một cân bằng Nash của $G^T$, số này nhiều nhất bằng $u_i(\sigma(\varnothing)) + \delta c_i$. Vậy $\sigma(\varnothing)$ là một cân bằng Nash của $G$, và $\sigma(\varnothing) = \alpha^*$. Cùng với bước thứ nhất, $\sigma$ chơi $\alpha^*$ sau mọi lịch sử.
:::

Trong thế lưỡng nan của người tù, $D$ tốt hơn ngặt $C$ chống lại mỗi hành động. Vậy $(D, D)$ là cân bằng Nash duy nhất của mở rộng hỗn hợp: một hành động hỗn hợp đặt trọng số lên $C$ không bao giờ là một phản ứng tốt nhất. Vậy thế lưỡng nan của người tù lặp hữu hạn lần có đúng một cân bằng hoàn hảo trò chơi con, với $(D, D)$ trong mọi kỳ, dù $T$ lớn đến đâu. Lập luận đi ngược từ kỳ cuối: trong kỳ cuối không có gì có thể được thưởng hay bị phạt, nên cả hai phản bội; khi đó không có gì trong kỳ $T - 2$ có thể làm thay đổi kỳ $T - 1$, và cứ như thế. @exr:rpgm-finite-pd cho thấy nhiều hơn: mọi cân bằng Nash của thế lưỡng nan của người tù lặp hữu hạn lần đều chơi $(D, D)$ trong mọi kỳ được đi đến.

Vậy có một sự đứt gãy giữa thời hạn hữu hạn và thời hạn vô hạn. Kandori ghi nhận rằng sự đứt gãy này dựa trên tính duy nhất của cân bằng giai đoạn [@kandori2008, p. 4]. Nếu trò chơi giai đoạn có nhiều cân bằng, một người chơi có thể được thưởng gần cuối bằng một cân bằng tốt và bị phạt bằng một cân bằng xấu, và sự hợp tác có thể bắt đầu sớm. @exr:rpgm-two-equilibria cho một ví dụ. Benoit và Krishna đã chứng minh điều sau, theo lời Kandori. Nếu mỗi người chơi có nhiều lợi ích cân bằng trong trò chơi giai đoạn, thì một thời hạn hữu hạn dài cho gần như cùng một phạm vi hợp tác như thời hạn vô hạn. Như vậy định lý dân gian đúng xấp xỉ cho $G^T$ khi $T \to \infty$ [@kandori2008, p. 4]. Chúng tôi phát biểu điều này và không chứng minh nó. Chúng tôi đã không mở bài báo năm 1985 của họ trên Econometrica.

::: check chk:rpgm-finite
1. Cân bằng hoàn hảo trò chơi con duy nhất của thế lưỡng nan của người tù lặp $3$ lần cho mỗi người chơi bao nhiêu khi $\delta = 1$?
2. Cho hai cân bằng hoàn hảo trò chơi con khác nhau của trận chiến giới tính lặp hai lần.
:::
