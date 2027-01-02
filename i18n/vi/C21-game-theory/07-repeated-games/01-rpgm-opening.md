---
title: "Hợp tác nhờ các lời đe dọa"
source: content/C21-game-theory/07-repeated-games/01-rpgm-opening.md
source_hash: "bf419dcf"
translator: agent
reviewed_by: ""
---

Lấy thế lưỡng nan của người tù của @sec:sgam-opening, với các hành động $C$ (hợp tác) và $D$ (phản bội).

|  | $C$ | $D$ |
| --- | --- | --- |
| $C$ | $(3, 3)$ | $(0, 5)$ |
| $D$ | $(5, 0)$ | $(1, 1)$ |

Khi được chơi một lần, trò chơi có một cân bằng Nash, $(D, D)$, vì $D$ tốt hơn $C$ đối với mỗi hành động của người chơi kia. Bây giờ cho hai người chơi chơi nó trong các kỳ $t = 0, 1, 2, \dots$, và cho mỗi người chơi thấy cả hai hành động vào cuối mỗi kỳ. Một người chơi định giá một dòng lợi ích $x_0, x_1, x_2, \dots$ bằng
$$ (1 - \delta) \sum_{t = 0}^{\infty} \delta^t x_t , $$ {#eq:rpgm-normalized-payoff}
với một hệ số chiết khấu $\delta \in (0, 1)$. Thừa số $1 - \delta$ làm cho các trọng số $(1 - \delta) \delta^t$ có tổng bằng $1$, nên một dòng hằng $x_t = c$ có giá trị $c$. Đây là *lợi ích chuẩn hóa*, và nó có cùng thang đo với các lợi ích của trò chơi. Có thể đọc $\delta$ là $1/(1 + r)$ với một lãi suất $r$ mỗi kỳ. Cũng có thể đọc nó là xác suất để ván chơi kéo dài thêm một kỳ. Trong cả hai cách đọc, các kỳ ngắn cho một $\delta$ gần $1$ [@kandori2008, pp. 4 and 7].

## Trừng phạt vĩnh viễn

Xét chiến lược sau cho mỗi người chơi: chơi $C$ trong kỳ $0$, và chơi $C$ trong kỳ $t$ nếu cả hai người chơi đã chơi $C$ trong mọi kỳ trước $t$; nếu không thì chơi $D$. Nếu cả hai người chơi dùng nó, cả hai chơi $C$ trong mọi kỳ, và mỗi người nhận $3$.

Một người chơi có thể được lợi khi đổi kế hoạch không? Giả sử người chơi 1 chơi $D$ lần đầu trong kỳ $k$. Trong kỳ $k$ anh nhận $5$ thay vì $3$. Từ kỳ $k + 1$ trở đi, người chơi 2 chơi $D$, nên người chơi 1 nhận nhiều nhất $1$ trong mỗi kỳ. Các kỳ trước $k$ giống nhau trong cả hai ván. Vậy sự đi lệch cho nhiều nhất
$$ (1 - \delta) \Bigl( \sum_{t < k} 3 \delta^t + 5 \delta^k + \sum_{t > k} \delta^t \Bigr) , $$
còn kế hoạch cho $(1 - \delta) \sum_t 3 \delta^t$. Hiệu bằng $\delta^k$ nhân với $(1 - \delta) 5 + \delta - 3 = 2 - 4 \delta$. Vậy không sự đi lệch nào có lợi khi và chỉ khi $\delta \ge \frac12$. Trong đơn vị của tổng $\sum_t \delta^t x_t$ không có thừa số $1 - \delta$, điều kiện được viết là
$$ \frac{3}{1 - \delta} \ge 5 + \frac{\delta}{1 - \delta} . $$ {#eq:rpgm-grim-condition}

Vậy với $\delta \ge \frac12$, cặp chiến lược là một cân bằng Nash của trò chơi lặp, và sự hợp tác kéo dài mãi mãi. Lời đe dọa cũng đáng tin. Sau một sự phản bội, cả hai người chơi chơi $D$ trong mọi kỳ sau đó. Một cân bằng của trò chơi giai đoạn được chơi trong mọi kỳ là một cân bằng của phần còn lại (@lem:rpgm-stage-nash). @ex:rpgm-grim chứng minh rằng cặp chiến lược là một cân bằng hoàn hảo trò chơi con khi và chỉ khi $\delta \ge \frac12$.

## Câu hỏi

Các lời đe dọa có thể làm nhiều hơn thế. Nếu các người chơi luân phiên giữa $(C, C)$ và $(D, D)$, mỗi người nhận $(3 + \delta)/(1 + \delta)$, một số nằm giữa $1$ và $3$, và trừng phạt vĩnh viễn sau một sự đi lệch cũng duy trì được điều này khi $\delta$ lớn. Vậy trò chơi lặp có nhiều cân bằng, với nhiều lợi ích. Một cân bằng hoàn hảo trò chơi con có thể cho những vectơ lợi ích nào? Có hai giới hạn rõ ràng. Một vectơ lợi ích phải là một trung bình của các vectơ lợi ích $u(a)$ của trò chơi, nên nó nằm trong bao lồi của chúng, tức là tứ giác của @fig:rpgm-opening. Và mỗi người chơi có thể nhận ít nhất $1$ trong mỗi kỳ bằng cách chơi $D$, nên không cân bằng nào cho anh ít hơn $1$. Định lý dân gian của @sec:rpgm-fudenberg-maskin nói rằng với các người chơi kiên nhẫn, đây là các giới hạn duy nhất. Mỗi điểm của tứ giác có cả hai tọa độ lớn hơn $1$ là một lợi ích cân bằng với mọi $\delta$ đủ gần $1$, nếu các người chơi cũng có thể rút một phép rút thăm chung trong mỗi kỳ (@sec:rpgm-model).

Cái tên "định lý dân gian" nói rằng các nhà lý thuyết trò chơi đã chờ đợi một kết quả loại này từ lâu trước khi nó được phát biểu và chứng minh [@kandori2008, p. 7]. @sec:rpgm-model cho mô hình, @sec:rpgm-finite cho thấy một thời hạn hữu hạn có thể phá hủy mọi sự hợp tác, và @sec:rpgm-automata cho công cụ chính, một phép thử các chiến lược từng kỳ một.

::: check chk:rpgm-opening
1. Với $\delta = 0.4$, người chơi 1 nhận gì nếu anh chơi $D$ trong mọi kỳ chống lại chiến lược trừng phạt vĩnh viễn? So sánh nó với $3$.
2. Kiểm tra rằng dòng $3, 1, 3, 1, \dots$ có lợi ích chuẩn hóa $(3 + \delta)/(1 + \delta)$.
:::
