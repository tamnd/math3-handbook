---
title: "Tóm tắt"
source: content/C21-game-theory/01-strategic-games/summary.md
source_hash: "9e9cd986"
translator: agent
reviewed_by: ""
---

- Một trò chơi dạng chiến lược có các người chơi, các tập chiến lược và các hàm lợi ích (@def:sgam-strategic-game). Mở rộng hỗn hợp cho các lợi ích kỳ vọng; các lợi ích này là afin theo chiến lược của mỗi người chơi (@prop:sgam-multilinear).
- Một chiến lược của một trò chơi hữu hạn bị trội ngặt bởi một chiến lược hỗn hợp khi và chỉ khi nó không là phản ứng tốt nhất với bất kỳ niềm tin tương quan nào (@thm:sgam-never-best-response). Chứng minh dùng định lý minimax của C4, và cho một quy hoạch tuyến tính để kiểm tra sự trội.
- Mọi dãy loại bỏ cực đại các chiến lược bị trội ngặt đều kết thúc ở cùng một tập, và mỗi chiến lược trong tập đó là một phản ứng tốt nhất với một niềm tin trên tập đó (@thm:sgam-iterated-elimination). Với sự trội yếu, thứ tự là quan trọng (@sec:sgam-dominance). Các chiến lược còn lại chính là các chiến lược hợp lý hóa được (@prop:sgam-rationalizable).
- Một cân bằng Nash là một bộ chiến lược mà trong đó mỗi chiến lược là phản ứng tốt nhất với các chiến lược kia (@def:sgam-nash-equilibrium). Ở cân bằng đó, mỗi chiến lược thuần mà một người chơi dùng là một phản ứng tốt nhất, nên người chơi bàng quan giữa chúng (@prop:sgam-support). Các cân bằng vẫn còn nguyên sau phép loại bỏ các chiến lược bị trội ngặt (@prop:sgam-survive). Mọi trò chơi hữu hạn đều có một cân bằng (@thm:sgam-nash, chứng minh ở Chương 3).
- Một trò chơi $2 \times 2$ ở vị trí tổng quát có một hoặc ba cân bằng (@prop:sgam-two-by-two-odd).
- Trong một trò chơi hữu hạn có thế năng chính xác, mỗi điểm cực đại của thế năng là một cân bằng thuần và mỗi đường cải thiện là hữu hạn (@prop:sgam-potential-pure). Các trò chơi tắc nghẽn có thế năng Rosenthal (@thm:sgam-rosenthal). Các cân bằng không nhất thiết làm cho tổng chi phí nhỏ, như mạng của Braess cho thấy (@sec:sgam-potential).
- Cạnh tranh Cournot có một cân bằng duy nhất, và giá ở cân bằng giảm dần về chi phí khi số hãng tăng (@prop:sgam-cournot). Với các tập chiến lược vô hạn, có thể không có cân bằng (@sec:sgam-continuous).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$, $S_i$, $S$ | các người chơi, các chiến lược thuần của người chơi $i$, các bộ chiến lược thuần | @sec:sgam-games |
| $u_i$ | hàm lợi ích của người chơi $i$ | @sec:sgam-games |
| $s_{-i}$, $S_{-i}$ | một bộ chiến lược của những người chơi khác ngoài $i$, và tập các bộ đó | @sec:sgam-games |
| $(A, B)$ | trò chơi hai ma trận với các ma trận lợi ích $A$ và $B$ | @sec:sgam-games |
| $\Delta(S_i)$ | các chiến lược hỗn hợp của người chơi $i$ | @sec:sgam-games |
| $\sigma$, $\sigma_i$ | một bộ chiến lược hỗn hợp và một chiến lược hỗn hợp | @sec:sgam-games |
| $\mathrm{BR}_i$ | các phản ứng tốt nhất của người chơi $i$ | @sec:sgam-dominance |
| $G_X$ | trò chơi thu hẹp trên tích $X$ | @sec:sgam-dominance |
| $X^\infty$ | các chiến lược còn lại sau phép loại bỏ lặp các chiến lược bị trội ngặt | @sec:sgam-dominance |
| $e_i$, $f_i$ | các hiệu lợi ích của người chơi $i$ khi người kia chơi chiến lược thứ nhất và thứ hai, trong một trò chơi $2 \times 2$ | @sec:sgam-two-by-two |
| $\Phi$ | một thế năng chính xác | @sec:sgam-potential |
| $n_r(s)$, $c_r$, $C_i$ | tải và chi phí của một tài nguyên, và chi phí của một người chơi | @sec:sgam-potential |
| $P$ | thế năng Rosenthal của một trò chơi tắc nghẽn | @sec:sgam-potential |
