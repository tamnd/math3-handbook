---
title: "Tiếp theo là gì"
source: content/C21-game-theory/01-strategic-games/09-sgam-next.md
source_hash: "5125dcf4"
translator: agent
reviewed_by: ""
---

Chương này để ngỏ ba câu hỏi, và phần còn lại của Phần I trả lời chúng.

Thứ nhất, các trò chơi tổng bằng không. Khi $B = -A$, một cân bằng là một cặp chiến lược minimax, và mọi cân bằng cho cùng một lợi ích, là giá trị của trò chơi. C4 đã chứng minh điều này bằng đối ngẫu quy hoạch tuyến tính, và @thm:sgam-never-best-response đã dùng nó. Chương 2 chứng minh lại định lý minimax bằng phép tách, mở rộng nó cho các tập chiến lược vô hạn bằng định lý Sion, và nghiên cứu các trò chơi trên hình vuông và các trò chơi ngẫu nhiên.

Thứ hai, sự tồn tại. Định lý Nash (@thm:sgam-nash) nói rằng mọi trò chơi hữu hạn đều có một cân bằng, và ta mới chỉ phát biểu nó. Chương 3 chứng minh nó theo hai cách: bằng định lý điểm bất động Brouwer, mà chương đó suy ra từ bổ đề Sperner, và bằng định lý Kakutani cho các ánh xạ đa trị. Cùng các công cụ đó cho các cân bằng của các trò chơi lõm ở @sec:sgam-continuous, và ở Chương 12 cho các thị trường.

Thứ ba, việc tính toán. Phép liệt kê giá (@sec:sgam-nash) mất thời gian mũ. Chương 4 trình bày thuật toán Lemke-Howson cho các trò chơi hai ma trận; thuật toán này cũng chứng minh rằng một trò chơi không suy biến có một số lẻ cân bằng, như @prop:sgam-two-by-two-odd đã chỉ ra cho các trò chơi $2 \times 2$. Sau đó chương đó giải thích vì sao chưa biết thuật toán nhanh nào: bài toán tìm một cân bằng là bài toán đầy đủ đối với lớp PPAD.

Phần II thêm thời gian và thông tin vào dạng chiến lược: các nước đi lần lượt (Chương 5), thông tin riêng (Chương 6) và sự lặp lại (Chương 7). Chương 8 quay lại dạng chiến lược với các cân bằng tương quan và việc học.

::: check chk:sgam-next
1. Kết quả nào của chương này đã dùng định lý minimax của C4?
2. Kết quả nào của chương này được phát biểu mà không chứng minh, và được chứng minh ở Chương 3?
:::
