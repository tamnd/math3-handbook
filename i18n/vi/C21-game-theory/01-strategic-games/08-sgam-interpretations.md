---
title: "Ý nghĩa của một cân bằng"
source: content/C21-game-theory/01-strategic-games/08-sgam-interpretations.md
source_hash: "206f1e6f"
translator: agent
reviewed_by: ""
---

Sự trội và cân bằng dựa trên những giả thiết khác nhau về điều mà các người chơi biết. Mục này phát biểu chính xác giả thiết nằm sau phép loại bỏ lặp, và liệt kê các cách hiểu một cân bằng Nash. Ở đây $G$ là một trò chơi hữu hạn.

## Tính hợp lý hóa được

Một người chơi là hợp lý nếu người đó chơi một phản ứng tốt nhất với niềm tin của mình. Giả sử mọi người chơi đều hợp lý, mỗi người biết điều này, mỗi người biết rằng mỗi người biết điều đó, và cứ thế tiếp tục. Khi đó mỗi người chơi chơi một chiến lược mà người đó có thể biện minh bằng một chuỗi niềm tin về các người chơi hợp lý.

::: definition def:sgam-rationalizable (Chiến lược hợp lý hóa được) {lean="none: không dự định nối với Lean"}
Một chiến lược $s_i \in S_i$ là một **chiến lược hợp lý hóa được** nếu có các tập $Z_j \subseteq S_j$ với mọi người chơi $j$, với $s_i \in Z_i$, sao cho mỗi $z_j \in Z_j$ là một phản ứng tốt nhất, trong mọi chiến lược thuộc $S_j$, với một niềm tin $\mu \in \Delta(Z_{-j})$ nào đó.
:::

Các tập $Z_j$ là phần biện minh: mỗi chiến lược trong các tập này là một phản ứng tốt nhất với một niềm tin chỉ đặt trọng số lên các chiến lược trong các tập này. Ở đây các niềm tin có thể tương quan, như trong @sec:sgam-dominance.

::: proposition prop:sgam-rationalizable (Các chiến lược hợp lý hóa được còn lại sau phép loại bỏ) {lean="none: không dự định nối với Lean"}
Một chiến lược là hợp lý hóa được khi và chỉ khi nó nằm trong tập $X^\infty$ của @thm:sgam-iterated-elimination.
:::

::: proof
Theo khẳng định thứ hai của @thm:sgam-iterated-elimination, các tập $Z_j = X^\infty_j$ có tính chất của định nghĩa, nên mỗi chiến lược trong $X^\infty$ là hợp lý hóa được. Ngược lại, cho các tập $Z_j$ có tính chất đó, và cho $X^0 \supsetneq \dots \supsetneq X^K = X^\infty$ là một dãy loại bỏ cực đại. Ta chứng minh $Z \subseteq X^k$ bằng quy nạp theo $k$, như trong bước 3 của chứng minh của @thm:sgam-iterated-elimination. Nếu $Z \subseteq X^k$, mỗi $z_j \in Z_j$ là một phản ứng tốt nhất trong $S_j$ với một niềm tin trên $Z_{-j} \subseteq X^k_{-j}$, nên nó không bị trội ngặt trong $G_{X^k}$, và nó nằm trong $X^{k+1}_j$.
:::

Vậy phép loại bỏ lặp các chiến lược bị trội ngặt tính đúng những gì mà tri thức chung về tính hợp lý cho phép. Đây là [@osborne1994, Proposition 61.2]. Khái niệm hợp lý hóa được do [@bernheim1984] và [@pearce1984] định nghĩa; Osborne và Rubinstein lưu ý rằng cả hai đều dùng các niềm tin mà theo đó các người chơi khác chọn một cách độc lập. Với các niềm tin độc lập, hai tập trùng nhau khi có hai người chơi và có thể khác nhau khi có ba người chơi (@exr:sgam-three-player-belief).

Theo @prop:sgam-survive, mọi chiến lược trong giá của một cân bằng đều hợp lý hóa được. Điều ngược lại không đúng: trong trận chiến giới tính, mọi chiến lược đều hợp lý hóa được, và cặp $(O, F)$ là hợp lý hóa được với cả hai người chơi nhưng không là cân bằng. Mỗi người chơi có thể tin rằng người kia sẽ đến chỗ mà chính mình thích nhất. Tính hợp lý hóa được đòi hỏi một chuỗi lý lẽ đúng; cân bằng đòi hỏi thêm rằng các niềm tin là đúng.

## Bốn cách hiểu một cân bằng

Vì sao các niềm tin phải đúng? Có bốn câu trả lời thường gặp, và các chương sau nghiên cứu từng câu trả lời.

1. Một thỏa thuận tự thực thi. Những người chơi bàn bạc trước trò chơi và thỏa thuận về một bộ chiến lược thì chỉ giữ thỏa thuận đó khi không người chơi nào được lợi nhờ tự đổi chiến lược của mình. Vậy một thỏa thuận bền mà không cần hợp đồng là một cân bằng.
2. Một trạng thái dừng của một quần thể. Các quần thể lớn gặp nhau theo từng cặp và chơi trò chơi nhiều lần, và tỉ lệ của một chiến lược tăng khi chiến lược đó cho kết quả tốt. Một điểm cân bằng của một quá trình như vậy, nếu nó hút các trạng thái ở gần, là một cân bằng; Chương 11 nghiên cứu phương trình nhân bản.
3. Giới hạn của việc học. Những người chơi chơi nhiều lần và thích nghi theo những gì mình thấy thì có thể đạt đến một cân bằng, hoặc một khái niệm yếu hơn. Chương 8 chỉ ra rằng các quy tắc học đơn giản dẫn đến các cân bằng tương quan và, trong các trò chơi tổng bằng không, đến các chiến lược minimax của Chương 2.
4. Chiến lược hỗn hợp như là niềm tin. Trong trò khớp đồng xu, một người chơi không cần tung đồng xu: cân bằng cho biết mỗi người chơi tin gì về người kia, và mỗi chiến lược thuần trong giá là một phản ứng tốt nhất với niềm tin này. Mục 6.6 trình bày một cách hiểu khác, bằng phép làm thuần: một cân bằng hỗn hợp là giới hạn của các cân bằng thuần của những trò chơi trong đó lợi ích của mỗi người chơi chịu một cú sốc riêng nhỏ.

Không cách hiểu nào trong bốn cách hiểu phù hợp với mọi trò chơi. Một trò chơi chỉ chơi một lần giữa những người lạ phù hợp kém với cách hiểu thứ nhất, và một trò chơi với một người chơi đơn lẻ tồn tại lâu dài thì phù hợp kém với cách hiểu thứ hai. Các định nghĩa của chương giữ nguyên dưới cả bốn cách hiểu.

::: check chk:sgam-interpretations
1. Trong trò chơi của @eq:sgam-elimination-game, các chiến lược nào là hợp lý hóa được?
2. Tìm các tập $Z_1$ và $Z_2$ biện minh cho chiến lược $O$ của người chơi hàng trong trận chiến giới tính.
3. Trong thế lưỡng nan của người tù, các chiến lược nào là hợp lý hóa được?
:::
