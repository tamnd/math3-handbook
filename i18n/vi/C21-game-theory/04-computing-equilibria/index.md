---
title: "Tính các cân bằng: Lemke-Howson và PPAD"
source: content/C21-game-theory/04-computing-equilibria/index.md
source_hash: "5c8cfab2"
translator: agent
reviewed_by: ""
---

Định lý Nash nói rằng mọi trò chơi hữu hạn đều có một cân bằng, nhưng chứng minh của nó không nói cách tìm một cân bằng. Với một trò chơi hai người chơi, phép tìm kiếm là một bài toán hữu hạn: đoán các giá, giải các phương trình tuyến tính, và kiểm tra kết quả. Chương này hỏi phép tìm kiếm có thể nhanh đến đâu. Câu trả lời có hai mặt. Thuật toán của Lemke và Howson đi theo một đường đi qua các góc của hai đa diện lồi và luôn kết thúc tại một cân bằng. Đường đi đó cũng chứng minh rằng một trò chơi không suy biến có một số lẻ cân bằng. Nhưng đường đi có thể dài theo hàm mũ. Lớp PPAD giải thích vì sao chưa biết phương pháp nhanh nào: tìm một cân bằng của một trò chơi hai ma trận khó ngang với mọi phép tìm điểm cuối của một đường đi ẩn. @fig:lmkh-opening cho thấy phương pháp thứ nhất trên một trò chơi nhỏ.

::: figure fig:lmkh-opening {fig=c21-lmkh-opening width=0.85}
Các cặp giá có cùng cỡ của trò chơi $3 \times 3$ của @sec:lmkh-opening: chín cặp cỡ $1$, chín cặp cỡ $2$ và một cặp cỡ $3$. Trong mỗi khung, các giá $I$ của người chơi hàng xếp dọc theo cạnh bên, và các giá $J$ của người chơi cột xếp ngang theo cạnh trên. Một ô được tô mang một cân bằng. Ba trong $19$ ô được tô.
:::

Chương có ba phần. Các Mục 4.1 đến 4.4 cho các phương pháp chính xác: liệt kê giá, các đa diện lồi của các phản ứng tốt nhất, và thuật toán Lemke-Howson với chứng minh của nó. Các Mục 4.5 và 4.6 cho các giới hạn: các trò chơi có đường đi dài, bài toán END-OF-LINE và lớp PPAD. Các Mục 4.7 và 4.8 cho các cách vượt qua các giới hạn: các cân bằng xấp xỉ, và các lớp trò chơi dễ hay khó vì những lý do khác.

## Mục tiêu

Sau chương này bạn có thể:

- tìm mọi cân bằng của một trò chơi hai ma trận không suy biến nhỏ bằng liệt kê giá, và nói việc này tốn bao nhiêu;
- viết ra các đa diện phản ứng tốt nhất của một trò chơi có các lợi ích dương, và đọc các cân bằng từ các nhãn của chúng;
- chạy thuật toán Lemke-Howson bằng tay và dưới dạng các phép xoay trong hai bảng đơn hình, và chứng minh rằng nó kết thúc tại một cân bằng;
- chứng minh rằng một trò chơi không suy biến có một số lẻ cân bằng;
- phát biểu bài toán END-OF-LINE, chứng minh rằng nó luôn có một nghiệm, và nói tính PPAD-đầy đủ của các trò chơi hai ma trận có nghĩa là gì;
- tính một $\frac12$-cân bằng trong thời gian tuyến tính, và chứng minh rằng có các $\varepsilon$-cân bằng với các giá nhỏ.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi hai ma trận, các chiến lược hỗn hợp, các phản ứng tốt nhất và điều kiện về giá (@def:sgam-bimatrix-game, @def:sgam-best-response, @prop:sgam-support). Từ C4 bạn cần các đa diện lồi và các đỉnh của chúng (@def:lpsx-basic-solution, @prop:lpsx-bfs-extreme) và các phép xoay của phương pháp đơn hình trong một bảng đơn hình (@def:lpsx-tableau, @prop:lpsx-pivot), cùng với phép thử tỉ số (@prop:lpsx-ratio-test). Từ P1 bạn cần bất đẳng thức Hoeffding (@thm:hoeffding). @sec:lmkh-ppad dùng các cửa của bổ đề Sperner từ Chương 3 (@lem:nfix-doors) và ý tưởng về một phép quy dẫn trong thời gian đa thức. D14 xét kỹ các phép quy dẫn như vậy và lớp TFNP, nhưng chương này phát biểu những gì nó dùng.

Ta viết $x \in \Delta_m$ cho một chiến lược hỗn hợp của người chơi hàng và $y \in \Delta_n$ cho một chiến lược hỗn hợp của người chơi cột, như trong Chương 1. Các lợi ích là $x^{\mathsf T} A y$ và $x^{\mathsf T} B y$, và cả hai người chơi đều làm cực đại. Vectơ có mọi tọa độ bằng một là $\mathbf 1$, và $e_i$ là vectơ đơn vị thứ $i$. Một phát biểu về chi phí của một thuật toán nêu tên mô hình của nó: đầu vào là gì, một bước tốn bao nhiêu, và cái gì được tính là một kết quả.
