---
title: "Trốn và tìm"
source: content/C21-game-theory/02-zero-sum-games/01-zsum-opening.md
source_hash: "183c7eb1"
translator: agent
reviewed_by: ""
---

Một tên trộm trốn trong một trong ba chiếc hộp, và cùng lúc đó một người bảo vệ chọn một hộp để tìm. Nếu người bảo vệ tìm đúng hộp có tên trộm, cô tìm thấy hắn với xác suất $d_i$, trong đó
$$ d_1 = 1 , \qquad d_2 = \tfrac12 , \qquad d_3 = \tfrac13 . $$
Nếu cô tìm một hộp khác, cô không thấy gì. Người bảo vệ là người chơi hàng và muốn tìm thấy tên trộm; tên trộm là người chơi cột và muốn không bị tìm thấy. Lợi ích của người bảo vệ là xác suất tìm thấy, và tên trộm mất đúng phần mà người bảo vệ được. Vậy trò chơi có ma trận $A = \operatorname{diag}(1, \frac12, \frac13)$: hàng $i$ là việc tìm hộp $i$, và cột $j$ là chỗ trốn $j$.

Không cặp lựa chọn thuần nào ổn định. Nếu tên trộm luôn trốn trong hộp $3$, người bảo vệ sẽ tìm hộp $3$; khi đó tên trộm chuyển sang hộp $1$, và cứ thế tiếp tục. Vậy mỗi người chơi chọn một cách ngẫu nhiên. Giả sử tên trộm trốn trong hộp $j$ với xác suất $y_j$. Khi đó việc tìm hộp $i$ thấy hắn với xác suất $d_i y_i$, và người bảo vệ tìm một hộp mà ở đó $d_i y_i$ lớn nhất. Vậy tên trộm muốn làm cho số lớn nhất trong ba số $d_i y_i$ nhỏ nhất có thể. Hắn làm tốt nhất khi ba số bằng nhau. Nếu không, việc chuyển một chút xác suất từ các hộp có số lớn nhất sang một hộp có số nhỏ hơn sẽ làm số lớn nhất nhỏ đi. Vậy $y_i$ tỉ lệ với $1/d_i$:
$$ y = \left( \tfrac16, \tfrac13, \tfrac12 \right) , \qquad d_1 y_1 = d_2 y_2 = d_3 y_3 = \tfrac16 . $$
Với cách trộn này, tên trộm bị tìm thấy với xác suất $\frac16$, dù người bảo vệ làm gì.

Bây giờ hãy đứng về phía người bảo vệ. Nếu cô tìm hộp $i$ với xác suất $x_i$, một tên trộm trong hộp $j$ bị tìm thấy với xác suất $x_j d_j$. Cùng lập luận đó cho $x = (\frac16, \frac13, \frac12)$, và khi đó mọi chỗ trốn đều cho xác suất tìm thấy $\frac16$. Vậy người bảo vệ có thể bảo đảm $\frac16$, và tên trộm có thể bảo đảm rằng người bảo vệ không được nhiều hơn $\frac16$. Không người chơi nào làm tốt hơn được trước một đối thủ cẩn thận, và số
$$ \frac16 = \frac{1}{1/d_1 + 1/d_2 + 1/d_3} $$
là giá trị của trò chơi. Người bảo vệ tìm hộp khó thường xuyên nhất, và tên trộm trốn ở đó thường xuyên nhất. Không ai trong hai người luôn chọn hộp này.

Chương này làm cho lập luận trên trở nên tổng quát. @sec:zsum-saddle định nghĩa các giá trị của một trò chơi mà một người chơi có thể bảo đảm, và @sec:zsum-minimax chứng minh rằng với các chiến lược hỗn hợp, các giá trị đó bằng nhau trong mọi trò chơi ma trận. @sec:zsum-solving cho các công cụ để giải các trò chơi nhỏ, và các mục cuối mở rộng định lý cho các tập chiến lược vô hạn và cho các trò chơi kéo dài qua nhiều giai đoạn.

::: check chk:zsum-opening
1. Với $d = (1, \frac12, \frac13)$, tên trộm trốn trong hộp $1$ với xác suất $1$. Người bảo vệ nên tìm hộp nào, và cô được bao nhiêu?
2. Tìm giá trị của trò trốn tìm với hai hộp và $d = (1, \frac14)$.
:::
