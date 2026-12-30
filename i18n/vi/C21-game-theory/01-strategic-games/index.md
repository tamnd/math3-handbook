---
title: "Trò chơi dạng chiến lược"
source: content/C21-game-theory/01-strategic-games/index.md
source_hash: "e3da9106"
translator: agent
reviewed_by: ""
---

Hai người chơi chọn cùng một lúc, và lợi ích của mỗi người phụ thuộc vào cả hai lựa chọn. Trong thế lưỡng nan của người tù, mỗi người chơi có một lựa chọn tốt hơn trước mọi lựa chọn của người kia, và kết quả lại tồi cho cả hai. Trong trận chiến giới tính có hai kết cục ổn định, và trong trò khớp đồng xu không kết cục nào ổn định. @fig:sgam-opening cho thấy ba trò chơi đó. Một người chơi duy lý nên làm gì, và những kết cục nào có thể bền vững?

::: figure fig:sgam-opening {fig=c21-sgam-opening width=0.95}
Ba trò chơi của @sec:sgam-opening. Trong mỗi ô, số thứ nhất là lợi ích của người chơi hàng và số thứ hai là lợi ích của người chơi cột. Một lợi ích có màu nhấn là một phản ứng tốt nhất đối với chiến lược của người chơi kia, và một ô được tô nền là một cân bằng thuần. Trò khớp đồng xu không có ô nào được tô nền.
:::

Chương này cho hai câu trả lời. Sự trội loại bỏ các chiến lược mà một người chơi duy lý không bao giờ dùng, còn cân bằng Nash đòi hỏi một bộ chiến lược mà tại đó không người chơi nào được lợi khi chỉ đổi chiến lược của riêng mình. Ta chứng minh rằng hai câu trả lời ăn khớp với nhau, giải các trò chơi mà mỗi người chơi có hai chiến lược, tìm các cân bằng thuần trong các trò chơi thế năng, và xét các trò chơi mà trong đó một chiến lược là một con số.

## Mục tiêu

Sau chương này bạn có thể:

- viết một trò chơi hữu hạn dưới dạng chiến lược, và tính các lợi ích trong mở rộng hỗn hợp của nó;
- kiểm tra bằng một bài toán quy hoạch tuyến tính xem một chiến lược có bị trội ngặt bởi một chiến lược hỗn hợp hay không, và thực hiện phép loại bỏ lặp;
- tìm mọi cân bằng của một trò chơi mà mỗi người chơi có hai chiến lược;
- tìm một cân bằng thuần của một trò chơi tắc nghẽn bằng thế năng Rosenthal, và giải thích nghịch lý Braess;
- tính cân bằng Cournot với hàm cầu tuyến tính;
- giải thích tính hợp lý hóa được và các cách hiểu một cân bằng.

## Kiến thức cần có

Từ C4 bạn cần đơn hình $\Delta_m$ (@eq:cvxs-simplex), trò chơi ma trận và định lý minimax (@def:lpsx-matrix-game, @thm:lpsx-minimax), và đối ngẫu của quy hoạch tuyến tính (@thm:lpsx-duality). Từ P1 bạn cần kỳ vọng, và từ N2 bạn cần tập compact và định lý giá trị cực trị (@thm:extreme-value-rn).

Các người chơi là $N = \{1, \dots, n\}$. Người chơi $i$ có tập $S_i$ các chiến lược thuần, với các phần tử $s_i$, và $S = S_1 \times \dots \times S_n$. Một bộ chiến lược không có chiến lược của người chơi $i$ là $s_{-i} \in S_{-i}$, và $(t_i, s_{-i})$ là bộ chiến lược có $t_i$ ở chỗ của $s_i$. Ta viết $\Delta(X)$ cho các vectơ xác suất trên một tập hữu hạn $X$, và $\mathbf 1$ cho một vectơ gồm các số một. Trong một trò chơi hai người, ta dùng chữ $x \in \Delta_m$ cho người chơi hàng và $y \in \Delta_n$ cho người chơi cột. C4 dùng $y$ cho người chơi hàng và $x$ cho người chơi cột; ta chỉ giữ các chữ của C4 khi áp dụng @thm:lpsx-minimax.
