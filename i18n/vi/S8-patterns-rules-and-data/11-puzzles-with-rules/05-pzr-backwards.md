---
title: Thắng bằng cách làm ngược
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/05-pzr-backwards.md
source_hash: "597fb991"
translator: agent
reviewed_by: ""
---

Hai người chơi đếm từ 1 lên đến 21. Họ lần lượt đến lượt, và trong mỗi lượt một người chơi nói 1, 2 hoặc 3 số tiếp theo. Người chơi nói 21 sẽ thắng. Chẳng hạn, Kim nói “1, 2”, Ben nói “3”, Kim nói “4, 5, 6”, và cứ thế.

Có cách nào để lần nào cũng thắng không? Hãy bắt đầu từ cuối. Bạn muốn nói 21. Vậy bạn muốn nói 17. Dù Ben nói gì sau 17, bạn ấy cũng dừng ở 18, 19 hoặc 20, và bạn có thể đếm tiếp đến 21. Cũng vậy, bạn muốn nói 13 trước 17, và trước đó là 9, 5 và 1, như ở @fig:pzr-track.

::: figure fig:pzr-track {fig=s8-pzr-track width=0.95}
Các số từ 1 đến 21. Các số thắng 1, 5, 9, 13, 17 và 21 cách nhau 4.
:::

::: proposition prop:pzr-four (Các số thắng)
Trong trò chơi đến 21 với 1, 2 hoặc 3 số mỗi lượt, các số thắng là 1, 5, 9, 13, 17 và 21. Đó là các số $4 \times n + 1$. Người chơi thứ nhất nói 1 và thắng.
:::

::: proof
Trong một vòng, hai người chơi luôn có thể cùng nhau nói 4 số. Nếu Ben nói 1 số, bạn nói 3. Nếu bạn ấy nói 2, bạn nói 2. Nếu bạn ấy nói 3, bạn nói 1. Vậy từ một số thắng, bạn luôn đến được số thắng tiếp theo, sau đó 4 số, và bạn đến được 21.
:::

::: example ex:pzr-twenty (Trò chơi đến 20)
Đổi số cuối thành 20. Hãy làm ngược theo các bước 4: 20, 16, 12, 8 và 4. Người chơi thứ nhất không thể nói 4, vì 1 đến 3 số thì dừng ở 1, 2 hoặc 3. Vậy người chơi thứ hai nói 4, và người chơi thứ hai thắng.
:::

::: pitfall pit:pzr-late (Chờ đến cuối mới tính)
Ben chơi ngẫu nhiên và chỉ cố thắng khi gần đến 21. Nhưng khi Kim nói 17, bạn ấy đã thua rồi. Hãy lên kế hoạch từ cuối, chứ không phải từ đầu.
:::

::: check chk:pzr-backwards
1. Kim nói 13. Ben nói “14, 15”. Kim nói gì?
2. Trong trò chơi đến 21 với 1 hoặc 2 số mỗi lượt, những số nào là số thắng?
3. Trong trò chơi đến 30 với 1, 2 hoặc 3 số mỗi lượt, bạn nên chơi trước hay chơi sau? Bạn nói gì?
:::

## Trò chơi: Nói 21

Dành cho 2 người chơi. Lần lượt đếm tiếp từ 1, với 1, 2 hoặc 3 số mỗi lượt. Người chơi nói 21 sẽ thắng.

Hãy chơi vài ván với một người bạn chưa biết quy tắc. Rồi thay đổi trò chơi: đếm đến 30, hoặc nói 1 đến 4 số mỗi lượt. Hãy làm ngược để tìm các số thắng mới trước khi chơi.
