---
title: Các mẫu lặp lại
source: content/S8-patterns-rules-and-data/01-what-comes-next/01-nxt-repeat.md
source_hash: "40fec05d"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại các hạt cườm của Kim. Hai hạt tím và một hạt trắng xuất hiện lặp đi lặp lại. Một dãy các vật trong đó cùng một phần xuất hiện lặp đi lặp lại, luôn theo cùng một thứ tự, là một **mẫu lặp lại**. Phần lặp lại đó là **phần lặp** của mẫu. Phần lặp của chiếc vòng cổ của Kim là “tím, tím, trắng”. Nó có 3 hạt. @fig:nxt-core cho thấy chiếc vòng được cắt thành các phần lặp.

::: figure fig:nxt-core {fig=s8-nxt-core width=1}
Cũng 12 hạt đó được cắt thành 4 phần lặp. Mỗi phần lặp có 2 hạt tím và 1 hạt trắng, theo cùng một thứ tự.
:::

Mọi phần lặp đều giống nhau. Khi bạn biết phần lặp, bạn có thể làm mẫu dài bao nhiêu tùy thích: đặt phần lặp xuống hết lần này đến lần khác.

::: example ex:nxt-claps (Một mẫu bằng âm thanh)
Ben tạo một mẫu bằng tiếng động: vỗ tay, vỗ tay, dậm chân, vỗ tay, vỗ tay, dậm chân, vỗ tay, vỗ tay, dậm chân. Phần lặp là “vỗ tay, vỗ tay, dậm chân”. Nó có 3 tiếng. Sau lần dậm chân thứ ba là một tiếng vỗ tay, vì một phần lặp mới bắt đầu.
:::

::: example ex:nxt-week (Một mẫu các ngày)
Các ngày trong tuần tạo thành một mẫu lặp lại: thứ Hai, thứ Ba, thứ Tư, thứ Năm, thứ Sáu, thứ Bảy, Chủ nhật, thứ Hai, thứ Ba, và cứ thế. Phần lặp có 7 ngày.
:::

::: example ex:nxt-not-repeat (Một mẫu không lặp lại)
Lan xếp gạch: 1 trắng, 1 tím, 1 trắng, 2 tím, 1 trắng, 3 tím. Không có phần nào xuất hiện lại với cùng một dạng, vì nhóm gạch tím lớn thêm mỗi lần. Đây là một mẫu, nhưng nó không phải là một mẫu lặp lại. Chương 2 nói về các mẫu lớn dần.
:::

Để tìm phần lặp, hãy bắt đầu ở vật đầu tiên. Tìm chỗ đầu tiên mà phần đầu của mẫu xuất hiện lại, và kiểm tra rằng cả mẫu tiếp tục theo cùng một cách.

::: pitfall pit:nxt-short-core (Một phần lặp quá ngắn)
Ben nhìn các hạt tím, tím, trắng, tím, tím, trắng. Bạn ấy nói: “Phần lặp là tím, tím.” Nhưng sau hai hạt tím là một hạt trắng, không phải một hạt tím. Phần lặp phải là toàn bộ phần lặp lại: tím, tím, trắng.
:::

::: check chk:nxt-repeat
1. Phần lặp của mẫu A, B, C, C, A, B, C, C, A, B, C, C là gì? Nó có bao nhiêu chữ cái?
2. Hãy vẽ 4 hình tiếp theo: hình tròn, hình vuông, hình vuông, hình tròn, hình vuông, hình vuông, hình tròn.
3. 1, 2, 1, 2, 1, 2 có phải là một mẫu lặp lại không? 1, 2, 3, 1, 2, 3, 4 thì sao? Vì sao?
:::
