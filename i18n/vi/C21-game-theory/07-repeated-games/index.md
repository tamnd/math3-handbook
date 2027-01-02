---
title: "Trò chơi lặp và định lý dân gian"
source: content/C21-game-theory/07-repeated-games/index.md
source_hash: "9581bb3d"
translator: agent
reviewed_by: ""
---

Hai hãng chỉ gặp nhau một lần có lý do để lừa nhau. Hai hãng gặp nhau mỗi ngày phải nghĩ đến ngày mai. Một người chơi lừa hôm nay có thể bị trừng phạt trong mọi kỳ sau đó, và lời đe dọa này có thể giữ cho sự hợp tác tồn tại. Chương này nghiên cứu một trò chơi dạng chiến lược được chơi lặp đi lặp lại, và hỏi những lợi ích nào các lời đe dọa như vậy có thể duy trì. @fig:rpgm-opening cho câu trả lời với thế lưỡng nan của người tù.

::: figure fig:rpgm-opening {fig=c21-rpgm-opening width=0.6}
Các vectơ lợi ích của thế lưỡng nan của người tù ở Mục 1.1 và bao lồi của chúng, tức là các lợi ích khả thi. Điểm $(1, 1)$ là điểm minmax. Phần tô bóng cho mỗi người chơi nhiều hơn $1$. Với hệ số chiết khấu gần $1$, mọi điểm của phần đó là lợi ích của một cân bằng hoàn hảo trò chơi con của trò chơi lặp có một thiết bị công khai.
:::

Câu trả lời đầu tiên đơn giản: nếu đủ kiên nhẫn, một lời đe dọa phản bội mãi mãi duy trì được sự hợp tác. Định lý dân gian (folk theorem) nói nhiều hơn thế. Khi các người chơi kiên nhẫn, mọi vectơ lợi ích khả thi cho mỗi người chơi nhiều hơn lợi ích nhỏ nhất mà những người khác có thể ép lên anh đều là một lợi ích cân bằng. Các lời đe dọa cũng phải đáng tin, nên những người trừng phạt phải muốn trừng phạt; các chứng minh xây dựng các chiến lược cho điều này một cách cẩn thận. Ta chứng minh các định lý của Friedman và của Fudenberg và Maskin, và mô tả mọi lợi ích cân bằng bằng sự tự sinh. Mục cuối xét một trò chơi tổng bằng không trong đó một người chơi biết nhiều hơn người kia. Ở đó người chơi có thông tin phải chọn để các hành động của mình cho thấy bao nhiêu phần hiểu biết của anh, và giá trị của trò chơi dài là phép lõm hóa của giá trị của trò chơi một lần.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một trò chơi lặp có chiết khấu, các chiến lược và các lợi ích của nó, và tính lợi ích của một chiến lược cho bởi một ôtômát;
- tính các lợi ích minmax và các lợi ích khả thi và hợp lý cá nhân của một trò chơi nhỏ, và chứng minh rằng không cân bằng Nash nào cho ít hơn;
- chứng minh rằng một trò chơi giai đoạn có đúng một cân bằng thì có đúng một cân bằng hoàn hảo trò chơi con khi nó được lặp một số hữu hạn lần;
- thử tính hoàn hảo trò chơi con của một bộ chiến lược bằng các chiến lược lệch một bước, như với chiến lược trừng phạt vĩnh viễn và chiến lược ăn miếng trả miếng;
- chứng minh các định lý dân gian của Friedman và của Fudenberg và Maskin, và tìm các hệ số chiết khấu mà một cách xây dựng cho trước cần đến;
- phân tích các lợi ích bằng sự tự sinh, và dùng nó để tìm các lợi ích cân bằng;
- chứng minh các cận $\operatorname{cav} u(p) \le v_n(p) \le \operatorname{cav} u(p) + O(1/\sqrt{n})$ cho một trò chơi lặp với thông tin không đầy đủ một phía, và tính $u$ và $\operatorname{cav} u$ trong các ví dụ.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi dạng chiến lược, các mở rộng hỗn hợp và các cân bằng Nash (@def:sgam-strategic-game, @def:sgam-mixed-extension, @prop:sgam-multilinear, @def:sgam-nash-equilibrium). Từ Chương 5 bạn cần các trò chơi dạng mở rộng, các chiến lược hành vi và tính hoàn hảo trò chơi con (@def:exgm-extensive-game, @def:exgm-behavior-strategy, @def:exgm-subgame-perfect), nguyên lý lệch một bước (@prop:exgm-one-shot) và định lý Kuhn (@thm:exgm-kuhn). @sec:rpgm-cav-u dùng định lý minimax (@thm:zsum-minimax) và cận Lipschitz của giá trị (@prop:zsum-value-lipschitz) của Chương 2. Mục đó cũng dùng các martingale của P3 (@def:mart-martingale, @eq:mconv-orthogonal). Các bao lồi và định lý Carathéodory lấy từ C4 (@def:cvxs-convex-hull, @thm:cvxs-caratheodory).
