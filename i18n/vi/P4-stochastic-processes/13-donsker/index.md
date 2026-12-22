---
title: "Nguyên lý bất biến Donsker"
source: content/P4-stochastic-processes/13-donsker/index.md
source_hash: "0174a116"
translator: agent
reviewed_by: ""
---

Những tính chất nào của một trò chơi công bằng kéo dài phụ thuộc vào luật chơi, và những tính chất nào thì không? Định lý giới hạn trung tâm trả lời câu hỏi này cho tổng tiền lãi. Chương này trả lời cho toàn bộ diễn biến của trò chơi: tiền lãi cao nhất, thời gian đang dẫn, thời điểm cuối cùng mà hai người chơi hòa nhau. Quỹ đạo co giãn của mọi bước ngẫu nhiên có phương sai hữu hạn đều có cùng một giới hạn theo phân phối, và giới hạn đó là [[brownian-motion|chuyển động Brown]]. Trong @fig:dnsk-opening, hai trò chơi trông khác nhau sau mười ván, và giống nhau sau $10^4$ ván.

::: figure fig:dnsk-opening {fig=p4-dnsk-opening width=1.0 panels=3}
Các bước ngẫu nhiên với $n = 10$, $100$ và $10^4$ bước, vẽ trên khoảng thời gian $[0, 1]$ với độ cao chia cho $\sqrt n$. Trong mỗi hình nhỏ, một quỹ đạo có các bước $\pm 1$ và quỹ đạo kia có các bước $E - 1$, trong đó $E$ có phân phối mũ với trung bình $1$. Tất cả đều được mô phỏng, từ hạt giống numpy $13$. Với $n = 10$, các đoạn của quỹ đạo thứ nhất chỉ có hai độ dốc. Trong hình cuối, mỗi cột hẹp của hình vẽ chỉ cho thấy giá trị nhỏ nhất và giá trị lớn nhất trong cột đó.
:::

Ta chứng minh cột mốc này của cuốn sách theo hai cách. Chứng minh thứ nhất dùng tính compact trong không gian các quỹ đạo liên tục. Chứng minh thứ hai tìm thấy bước ngẫu nhiên bên trong một quỹ đạo Brown. Sau đó ta dùng định lý để tìm các phân phối giới hạn, và dùng phép nhúng để chứng minh luật logarit lặp.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một dãy phân phối trên $C[0, 1]$ có chặt hay không, từ môđun liên tục của nó;
- chứng minh định lý Donsker từ định lý giới hạn trung tâm và một bất đẳng thức cực đại;
- đi từ giới hạn của các quỹ đạo đến phân phối giới hạn của một phiếm hàm, và kiểm tra rằng phiếm hàm đó liên tục tại hầu hết mọi quỹ đạo Brown;
- tìm các phân phối giới hạn của cực đại, của thời gian ở trên số không và của không điểm cuối cùng của một bước ngẫu nhiên;
- nhúng một phân phối có trung bình $0$ và phương sai hữu hạn vào một quỹ đạo Brown;
- chứng minh luật logarit lặp cho các bước ngẫu nhiên từ luật logarit lặp cho chuyển động Brown;
- nói được phân phối giới hạn của thống kê Kolmogorov-Smirnov đến từ đâu.

## Kiến thức cần có

Từ P3 bạn cần sự hội tụ yếu cùng với định lý ánh xạ liên tục, bổ đề Slutsky và định lý Prokhorov (Chương 5). Bạn cần định lý giới hạn trung tâm cùng với định lý Cramér-Wold (Chương 6). Bạn cũng cần định lý Lindeberg (Chương 7), luật mạnh số lớn với bất đẳng thức cực đại của nó (Chương 4), bất đẳng thức Doob (Chương 10) và [[brownian-motion|chuyển động Brown]] (Chương 13).

Từ cuốn sách này bạn cần không gian các quỹ đạo liên tục và sự tồn tại của chuyển động Brown (Chương 10), các không điểm và luật logarit lặp của nó (Chương 11). Tính Markov mạnh và phân phối của cực đại đến từ Chương 12.

Từ N3 bạn cần tính đầy đủ của $C[0, 1]$ (Chương 3), định lý Arzelà-Ascoli (Chương 10) và tính khả li của $C[0, 1]$ (Chương 14). Các chứng minh cũng dùng công thức Stirling (N1, Chương 12) và bổ đề Borel-Cantelli thứ nhất (P1, Chương 2). Chỉ mục cuối cần đến kiểm định Kolmogorov-Smirnov (P2, Chương 8), cầu Brown (Chương 9) và quá trình Poisson (Chương 5).
