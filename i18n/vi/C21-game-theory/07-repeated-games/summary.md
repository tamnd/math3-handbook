---
title: "Tóm tắt"
source: content/C21-game-theory/07-repeated-games/summary.md
source_hash: "84622816"
translator: agent
reviewed_by: ""
---

- Trong trò chơi lặp $G^\infty(\delta)$, các người chơi chơi một trò chơi giai đoạn $G$ trong mọi kỳ, thấy các hành động trong quá khứ, và định giá một dòng lợi ích bằng tổng chuẩn hóa $(1 - \delta) \sum_t \delta^t x_t$ (@def:rpgm-repeated-game). Một thiết bị công khai cho phép họ cùng rút thăm chung trong mỗi kỳ.
- Mọi lợi ích cân bằng đều khả thi, tức là nằm trong bao lồi $V$ của các lợi ích giai đoạn, và hợp lý cá nhân, tức là ít nhất bằng lợi ích minmax $w_i$ của mỗi người chơi (@def:rpgm-minmax, @def:rpgm-feasible, @prop:rpgm-minmax-bound).
- Một cân bằng giai đoạn được chơi sau mọi lịch sử là hoàn hảo trò chơi con (@lem:rpgm-stage-nash). Nếu trò chơi giai đoạn chỉ có một cân bằng, một sự lặp hữu hạn lần chỉ có cân bằng này (@prop:rpgm-finite-unique), nên thế lưỡng nan của người tù lặp $T$ lần không bao giờ có sự hợp tác.
- Một bộ chiến lược là hoàn hảo trò chơi con khi và chỉ khi không chiến lược lệch một bước nào được lợi (@prop:rpgm-one-shot). Với một bộ chiến lược cho bởi một ôtômát, đây là một phép thử tại mỗi trạng thái đạt được (@cor:rpgm-automaton). Chiến lược trừng phạt vĩnh viễn trong thế lưỡng nan của người tù qua được phép thử khi và chỉ khi $\delta \ge \frac12$ (@ex:rpgm-grim), và chiến lược ăn miếng trả miếng không qua được nó với $\delta$ nào cả (@ex:rpgm-tft).
- Định lý Friedman: mọi lợi ích khả thi lớn hơn lợi ích của một cân bằng giai đoạn là một lợi ích của cân bằng hoàn hảo trò chơi con với $\delta$ gần $1$ khi các người chơi có một thiết bị công khai, với một cận tường minh (@thm:rpgm-friedman).
- Định lý dân gian của Fudenberg và Maskin: với hai người chơi, mọi lợi ích khả thi và hợp lý cá nhân ngặt là một lợi ích của cân bằng hoàn hảo trò chơi con với $\delta$ gần $1$, khi có một thiết bị công khai. Với nhiều người chơi hơn, điều này đúng tại các điểm trong của $V$ khi $V$ có các điểm trong (@thm:rpgm-fudenberg-maskin). Chứng minh thưởng cho những người trừng phạt. Khi không có điều kiện về số chiều, định lý có thể sai (@exr:rpgm-fm-example).
- Với một $\delta$ cố định, tập $\mathcal{E}(\delta)$ các lợi ích cân bằng thuần là tập tự sinh bị chặn lớn nhất: $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$, và $B(W) \subset \mathcal{E}(\delta)$ với mỗi $W \subset B(W)$ bị chặn (@def:rpgm-enforceable, @thm:rpgm-self-generation).
- Trong một trò chơi tổng bằng không lặp mà chỉ người chơi 1 biết ma trận, cho $u(p)$ là giá trị của trò chơi trung bình. Giá trị $v_n$ của trò chơi $n$ kỳ nằm giữa $\operatorname{cav} u$ và $\operatorname{cav} u + O(1/\sqrt{n})$ (@def:rpgm-incomplete, @def:rpgm-cav, @thm:rpgm-cav-u). Người chơi có thông tin tách các niềm tin của người chơi kia rồi chơi mà không tiết lộ thêm (@ex:rpgm-cav-examples). Bậc $1/\sqrt{n}$ không thể cải thiện được (@exr:rpgm-order-root-n).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\delta$ | hệ số chiết khấu | @sec:rpgm-opening |
| $\overline{u}_i$ | lợi ích giai đoạn lớn nhất của người chơi $i$ | @sec:rpgm-model |
| $\underline{u}_i$ | lợi ích giai đoạn nhỏ nhất của người chơi $i$ | @sec:rpgm-model |
| $(\Omega, \pi)$ | một thiết bị công khai | @sec:rpgm-model |
| $G^\infty(\delta)$ | trò chơi lặp | @sec:rpgm-model |
| $H^t$, $\ell(h)$ | các lịch sử có độ dài $t$, và độ dài của $h$ | @sec:rpgm-model |
| $U_i(\sigma)$ | lợi ích chuẩn hóa của người chơi $i$ | @sec:rpgm-model |
| $\sigma \vert_h$ | phần tiếp diễn của $\sigma$ sau $h$ | @sec:rpgm-model |
| $w_i$, $m^i$ | lợi ích minmax của người chơi $i$, và một bộ minmax chống lại $i$ | @sec:rpgm-model |
| $V$ | các lợi ích khả thi | @sec:rpgm-model |
| $V^{*}$ | các lợi ích khả thi và hợp lý cá nhân ngặt | @sec:rpgm-model |
| $G^T$ | trò chơi lặp $T$ lần | @sec:rpgm-finite |
| $V_i(\sigma \mid h, \omega)$, $D_i(\sigma \mid h, \omega, a_i')$ | giá trị của việc theo $\sigma$ tại $(h, \omega)$, và của một chiến lược lệch một bước sang $a_i'$ | @sec:rpgm-automata |
| $(Q, q^0, f, \phi)$ | một ôtômát | @sec:rpgm-automata |
| $V(q)$ | các lợi ích của một ôtômát bắt đầu trong trạng thái $q$ | @sec:rpgm-automata |
| $e$ | vectơ lợi ích của một cân bằng giai đoạn | @sec:rpgm-friedman |
| $M_i$ | độ trải $\overline{u}_i - \underline{u}_i$ của các lợi ích giai đoạn của người chơi $i$ | @sec:rpgm-fudenberg-maskin |
| $L$, $\rho$, $x^j$ | độ dài của một sự trừng phạt, bán kính của một hình lập phương trong $V$, và lợi ích sau sự trừng phạt người chơi $j$ | @sec:rpgm-fudenberg-maskin |
| $\mathcal{E}(\delta)$ | các lợi ích của các cân bằng hoàn hảo trò chơi con thuần | @sec:rpgm-self-generation |
| $B(W)$ | các lợi ích cưỡng chế được đối với $W$ | @sec:rpgm-self-generation |
| $\Gamma_n(p)$ | trò chơi với thông tin không đầy đủ một phía, có $n$ kỳ | @sec:rpgm-cav-u |
| $v_n(p)$ | giá trị của $\Gamma_n(p)$ | @sec:rpgm-cav-u |
| $D(p)$ | trò chơi trung bình $\sum_k p^k G^k$ | @sec:rpgm-cav-u |
| $u(p)$ | giá trị của $D(p)$ | @sec:rpgm-cav-u |
| $\operatorname{cav} u$ | phép lõm hóa của $u$ | @sec:rpgm-cav-u |
