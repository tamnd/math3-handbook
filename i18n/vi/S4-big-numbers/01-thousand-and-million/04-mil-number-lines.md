---
title: Các số lớn trên tia số
source: content/S4-big-numbers/01-thousand-and-million/04-mil-number-lines.md
source_hash: "232c946c"
translator: agent
reviewed_by: ""
---

Các khối cho biết có bao nhiêu. Một tia số cho biết một số nằm ở đâu, và những số nào ở gần nó. Trong bài này bạn đặt các số lớn lên tia số và đếm tiếp theo những bước lớn.

## Chọn bước

Ở S2 bạn đã dùng một tia số từ 0 đến 1000. Với các số lớn hơn, ta chọn một bước lớn hơn giữa các vạch chia. Hãy nhìn @fig:mil-lines.

::: figure fig:mil-lines {fig=s4-mil-lines width=1}
Ba tia số. Trên cùng: từ 0 đến $10\,000$, một vạch chia ở mỗi nghìn và một vạch ngắn ở mỗi 500. Các chấm tròn ở 4000 và 7500. Ở giữa: từ 3000 đến 4000, một vạch chia ở mỗi trăm. Một chấm tròn ở 3600. Dưới cùng: từ 0 đến $1\,000\,000$, một vạch chia ở mỗi trăm nghìn. Một chấm tròn ở $500\,000$.
:::

Tia số trên cùng đi từ 0 đến $10\,000$. Có 10 bước, nên mỗi bước là 1000. Chấm tròn ở 7500 nằm chính giữa 7000 và 8000, trên một vạch ngắn.

Tia số ở giữa chỉ cho thấy một bước của tia số trên cùng, từ 3000 đến 4000. Bước đó lại được chia thành 10 bước, nên bây giờ mỗi bước là 100. Chấm tròn nằm sau 3000 sáu bước, nên nó ở 3600.

Tia số dưới cùng đi từ 0 đến một triệu trong 10 bước. Mỗi bước là $100\,000$. Chấm tròn nằm ở chính giữa, tại $500\,000$. Nửa triệu là $500\,000$.

Để đọc một tia số, hãy nhìn các số ở hai vạch chia và đếm số bước giữa chúng. Rồi tìm độ dài của một bước.

::: example ex:mil-read-line (Tìm bước)
Một tia số đi từ 0 đến $50\,000$. Nó có 10 bước bằng nhau. (a) Một bước là bao nhiêu? (b) Vạch chia thứ ba sau 0 ở đâu? (c) $25\,000$ ở đâu?

*Đáp án.* (a) $50\,000$ chia thành 10 bước bằng nhau: mỗi bước là 5000, vì $10 \times 5000 = 50\,000$. (b) $3 \times 5000 = 15\,000$. (c) $25\,000$ là 5 bước 5000, nên nó ở vạch chia thứ năm, chính giữa tia số.
:::

## Đếm tiếp theo nghìn

Bắt đầu ở 7400 và đếm tiếp theo nghìn: 8400, 9400, $10\,400$. Mỗi bước là 1000, và số nào cũng tận cùng bằng 400. Khi bạn cộng 1000, chỉ có chữ số hàng nghìn tăng thêm 1. Sau 9 nghìn, 10 nghìn làm thành một hàng mới: 9400 thêm 1000 là $10\,400$. Cũng như vậy, khi bạn cộng $10\,000$, chỉ có chữ số hàng chục nghìn tăng thêm 1: $34\,500$, $44\,500$, $54\,500$.

Để đếm lùi, mỗi lần bớt đi một: 6250, 5250, 4250, 3250.

::: pitfall pit:mil-wrong-digit (Đổi đúng chữ số)
Ben cộng 1000 vào 9400 và viết 9500. Bạn ấy đã đổi chữ số hàng trăm, nên bạn ấy chỉ cộng 100. Hãy nhìn chỗ của chữ số 1 trong 1000: nó ở hàng nghìn. Vậy số nghìn tăng thêm 1: 9 nghìn và 1 nghìn là 10 nghìn. Đáp số là $10\,400$.
:::

## Trò chơi: Về đích ở mười nghìn

Người chơi: 2. Bạn cần một con xúc xắc, một cây bút chì và một tia số từ 0 đến $10\,000$, có một vạch dài ở mỗi nghìn và một vạch ngắn ở mỗi trăm. Mỗi người chơi có một quân cờ. Hãy nhìn @fig:mil-game.

::: figure fig:mil-game {fig=s4-mil-game width=1}
Một đường đua từ 0 đến $10\,000$. Quân cờ của Ben ở 3500 và quân cờ của Kim ở 6200. Xúc xắc ra 4.
:::

1. Cả hai quân cờ bắt đầu ở 0.
2. Đến lượt mình, bạn gieo xúc xắc. Bạn chọn đi bấy nhiêu trăm hoặc bấy nhiêu nghìn. Gieo được 4 thì đi 400 hoặc 4000.
3. Nói chỗ bạn bắt đầu, bước đi và chỗ bạn đến: “3500 thêm 4000 là 7500.”
4. Bạn không được đi quá $10\,000$. Nếu cả hai cách đi đều quá, bạn mất lượt.
5. Người đầu tiên đến đúng $10\,000$ thắng.

Trong @fig:mil-game, Kim ở 6200 và gieo được 4. Nếu bạn ấy đi 4000, bạn ấy đến $10\,200$, quá vạch đích. Vậy bạn ấy đi 400 và đến 6600.

Hãy trao đổi về trò chơi. Gần cuối, khi nào thì đi theo trăm tốt hơn? Kim ở 9600. Gieo được những số nào thì bạn ấy thắng ngay?

::: check chk:mil-lines
1. Một tia số đi từ 0 đến $100\,000$ trong 10 bước bằng nhau. Một bước là bao nhiêu?
2. Đếm tiếp theo nghìn từ 8700. Viết ba số tiếp theo.
3. Số nào nằm chính giữa 4000 và 5000?
:::
