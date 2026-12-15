---
title: Mất bao lâu?
source: content/S2-adding-and-subtracting/11-what-time/04-how-long.md
source_hash: "9394f743"
translator: agent
reviewed_by: ""
---

Ben bắt đầu làm bài tập về nhà lúc 3:40, và làm xong lúc 4:15. Việc đó mất bao lâu? Bạn không thể lấy 415 trừ 340, vì một giờ có 60 phút, không phải 100. Thay vào đó, hãy đếm thêm trên một trục thời gian, như trong @fig:time-elapsed.

::: figure fig:time-elapsed {fig=s2-time-elapsed width=0.8}
Từ 3:40 đến 4:15: 20 phút để đến 4:00, rồi thêm 15 phút. Tất cả là 35 phút.
:::

Từ 3:40 đến giờ đúng tiếp theo, 4:00, là 20 phút, vì $40 + 20 = 60$. Từ 4:00 đến 4:15 là 15 phút. Vậy bài tập về nhà mất $20 + 15 = 35$ phút. Đây cũng là cách đếm thêm như khi tìm tiền thừa ở Chương 10, nhưng “số tròn chục” tiếp theo bây giờ là giờ đúng tiếp theo.

::: proposition prop:time-count-up (Đếm thêm đến giờ đúng)
Để tìm khoảng thời gian từ một thời điểm đến một thời điểm muộn hơn, hãy đếm thêm từ thời điểm đầu đến giờ đúng tiếp theo, rồi đếm tiếp đến thời điểm muộn hơn. Cộng các bước lại. Bước đến giờ đúng là 60 trừ đi số phút của thời điểm đầu.
:::

::: proof (Vì sao lại như vậy)
Khoảng thời gian từ lúc bắt đầu đến lúc kết thúc là tổng các phần của nó: phần đến giờ đúng và phần sau đó. Ở giờ đúng, số phút bắt đầu lại từ 00. Vậy phần đầu là số phút còn thiếu để đủ 60, và phần sau là số phút của thời điểm muộn hơn, cộng thêm một giờ trọn vẹn cho mỗi giờ đúng đi qua trên đường.
:::

::: example ex:time-later (Lúc đó sẽ là mấy giờ?)
Một chiếc bánh được cho vào lò lúc 2:50, và nó nướng trong 25 phút. Khi nào bánh chín? Từ 2:50 đến 3:00 là 10 phút. Khi đó còn lại 15 phút nữa, vì $10 + 15 = 25$. Vậy bánh chín lúc 3:15, 3 giờ 15 phút.
:::

::: pitfall pit:time-not-100 (Một giờ không phải là 100 phút)
Lan tìm khoảng thời gian từ 3:40 đến 4:15 bằng phép trừ theo cột: $415 - 340 = 75$. Bạn ấy được 75 phút. Như vậy là sai: đó là 35 phút. Cách trừ theo cột coi như 100 phút làm thành một giờ. Thay vào đó, hãy đếm thêm đến giờ đúng.
:::

## Trò chơi: Lát nữa

Đây là trò chơi cho hai người chơi. Bạn cần một chiếc đồng hồ có kim xoay được, và vài tấm thẻ. Trên mỗi thẻ, hãy viết một khoảng thời gian để cộng thêm, chẳng hạn “10 phút sau”, “30 phút sau” hoặc “1 giờ sau”. Một người chơi chỉnh đồng hồ đến một thời điểm, chẳng hạn 2:45. Người chơi kia rút một thẻ và nói lúc đó sẽ là mấy giờ. Sau đó bạn ấy xoay kim để kiểm tra. Trong @fig:time-game, đồng hồ chỉ 2:45, và tấm thẻ ghi 30 phút sau. Từ 2:45 đến 3:00 là 15 phút, và thêm 15 phút nữa là 3:15. Trả lời đúng thì được giữ tấm thẻ.

::: figure fig:time-game {fig=s2-time-game width=1}
Trò chơi Lát nữa. Đồng hồ chỉ 2:45. Tấm thẻ ghi 30 phút sau. Khi đó đồng hồ chỉ mấy giờ?
:::

::: check chk:time-how-long
1. Một bộ phim bắt đầu lúc 5:30 và kết thúc lúc 7:00. Bộ phim dài bao lâu?
2. Một cuộc đi dạo bắt đầu lúc 10:45 và kéo dài 30 phút. Khi nào nó kết thúc?
3. Từ 8:50 đến 9:10 là bao lâu?
:::
