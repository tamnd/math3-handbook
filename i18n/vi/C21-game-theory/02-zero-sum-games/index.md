---
title: "Trò chơi tổng bằng không và định lý minimax"
source: content/C21-game-theory/02-zero-sum-games/index.md
source_hash: "9e8c46c9"
translator: agent
reviewed_by: ""
---

Một tên trộm trốn trong một trong ba chiếc hộp, và một người bảo vệ tìm trong một hộp. Người bảo vệ chỉ tìm thấy tên trộm nếu cô tìm đúng hộp, và ngay cả khi đó, một hộp khó vẫn giấu hắn kỹ. Mỗi người nên đi đâu? @fig:zsum-opening cho thấy trò chơi và lời giải của nó. Trong một trò chơi tổng bằng không, phần được của người chơi này là phần mất của người chơi kia, nên không người chơi nào có thể tin người kia, và mỗi người phải lên kế hoạch cho trường hợp xấu nhất.

::: figure fig:zsum-opening {fig=c21-zsum-opening width=0.9}
Trò trốn tìm với ba hộp. Một lần tìm ở hộp $i$ thấy tên trộm trong hộp đó với xác suất $d_i$. Các cột màu nhấn cho thấy chiến lược tối ưu $y$, chiến lược này như nhau cho cả hai người chơi: hộp $i$ nhận một xác suất tỉ lệ với $1/d_i$. Các cột màu xám cho thấy $d_i y_i$, xác suất để một lần tìm ở hộp $i$ thấy tên trộm. Xác suất này bằng $\frac16$ với mọi hộp, nên mọi lựa chọn của người chơi kia đều cho cùng một xác suất tìm thấy $\frac16$.
:::

Kết quả chính là định lý minimax. Khi các người chơi được dùng các lựa chọn ngẫu nhiên, tức là [[matrix-game|chiến lược hỗn hợp]], người bảo vệ và tên trộm có thể bảo đảm cùng một kết quả tốt nhất, và cả hai người chơi đều có chiến lược đạt được kết quả đó. Ta chứng minh định lý bằng phép tách và giải các trò chơi nhỏ bằng tay. Sau đó ta mở rộng nó theo ba hướng: cho các hàm lõm-lồi trên các tập lồi (định lý Sion), cho các trò chơi liên tục trên hình vuông, và cho các trò chơi chuyển qua lại giữa các trạng thái (trò chơi ngẫu nhiên).

## Mục tiêu

Sau chương này bạn có thể:

- tính giá trị dưới và giá trị trên của một trò chơi, và tìm các điểm yên ngựa của nó;
- chứng minh định lý minimax cho các trò chơi ma trận bằng một siêu phẳng tách;
- giải các trò chơi nhỏ bằng các chiến lược san bằng, tính đối xứng, sự trội và bao dưới của một trò chơi $2 \times n$;
- phát biểu và chứng minh định lý minimax Sion, và nói vì sao mỗi giả thiết là cần thiết;
- tìm giá trị của một trò chơi liên tục trên hình vuông với các chiến lược hỗn hợp là các phân phối trên $[0, 1]$;
- tính giá trị của một trò chơi ngẫu nhiên có chiết khấu bằng toán tử Shapley.

## Kiến thức cần có

Từ C4 bạn cần các trò chơi ma trận và định lý minimax bằng quy hoạch tuyến tính (@def:lpsx-matrix-game, @thm:lpsx-minimax), phép tách một điểm khỏi một tập lồi đóng (@thm:cvxs-separation), và các hàm tựa lồi (@def:cvxf-quasiconvex). Từ N2 và N3 bạn cần các tập compact (@thm:heine-borel, @prop:cpt-fip), các tập liên thông của đường thẳng (@thm:mcon-intervals) và định lý điểm bất động Banach (@thm:cmap-banach). Từ P3 bạn cần hội tụ yếu và tính chặt (@def:wconv-weak, @prop:wconv-tight-real). Không cần Chương 1, nhưng các chữ của nó được giữ: $x \in \Delta_m$ cho người chơi hàng và $y \in \Delta_n$ cho người chơi cột.
