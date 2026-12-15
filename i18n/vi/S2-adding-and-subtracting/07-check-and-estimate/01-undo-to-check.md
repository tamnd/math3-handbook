---
title: Làm ngược lại để kiểm tra
source: content/S2-adding-and-subtracting/07-check-and-estimate/01-undo-to-check.md
source_hash: "98bcdfce"
translator: agent
reviewed_by: ""
---

Kim tìm $604 - 278$ theo cột, và bạn ấy được 326. Kết quả đó có đúng không? Bạn ấy có thể làm lại đúng phép trừ đó. Nhưng nếu bạn ấy đã nhầm, bạn ấy có thể nhầm lại y như vậy. Một cách kiểm tra tốt hơn là đi theo chiều ngược lại.

Hãy nghĩ đến các phần và tổng thể (@sec:parts-and-whole). Trong $604 - 278 = 326$, tổng thể là 604. Một phần là 278, và phần kia là 326. Vậy hai phần phải làm thành tổng thể: $326 + 278$ phải bằng 604. Kim cộng theo cột. Đơn vị: $6 + 8 = 14$. Viết 4, nhớ 1. Chục: $1 + 2 + 7 = 10$. Viết 0, nhớ 1. Trăm: $1 + 3 + 2 = 6$. Tổng là 604, nên kết quả của bạn ấy là đúng. @fig:est-undo (a) cho thấy phép kiểm tra này.

::: figure fig:est-undo {fig=s2-est-undo width=0.9}
Làm ngược lại bước tính để kiểm tra nó. (a) Bớt đi 278, rồi thêm 278: bạn trở lại 604. (b) Thêm 357, rồi bớt đi 357: bạn trở lại 468.
:::

Bớt đi 278 rồi thêm 278 đưa bạn trở lại chỗ bắt đầu. Thêm vào làm ngược lại việc bớt đi. Cũng như vậy, bớt đi làm ngược lại việc thêm vào, như trong (b). Thêm vào và bớt đi là hai bước ngược nhau.

::: proposition prop:est-undo (Làm ngược lại để kiểm tra)
Nếu $a - b = c$, thì $c + b = a$. Nếu $a + b = c$, thì $c - b = a$. Vậy bạn có thể kiểm tra một phép trừ bằng một phép cộng, và một phép cộng bằng một phép trừ.
:::

::: proof (Vì sao lại như vậy)
Trong $a - b = c$, tổng thể là $a$, và các phần của nó là $b$ và $c$. Hai phần gộp lại làm thành tổng thể, nên $c + b = a$. Trong $a + b = c$, tổng thể là $c$, và các phần của nó là $a$ và $b$. Lấy một phần ra khỏi tổng thể thì còn lại phần kia, nên $c - b = a$.
:::

::: example ex:est-check-sum (Kiểm tra một phép cộng)
Hội chợ bán được $468 + 357 = 825$ vé (@sec:add-in-columns). Kiểm tra: $825 - 357$. Đơn vị: tách một chục, $15 - 7 = 8$. Chục: tách một trăm, $11 - 5 = 6$. Trăm: $7 - 3 = 4$. Bạn được 468, số thứ nhất. Vậy 825 là đúng.
:::

::: example ex:est-find-mistake (Phép kiểm tra tìm ra một lỗi)
Ben nói rằng $52 - 17 = 45$. Kiểm tra: $45 + 17 = 62$. Số đó không phải 52, nên 45 là sai. Ben nhìn lại và tìm ra lỗi của mình: ở hàng đơn vị, bạn ấy đã lấy 7 trừ 2. Kết quả đúng là 35, và $35 + 17 = 52$.
:::

::: pitfall pit:est-check-wrong-number (Thêm lại đúng số)
Kim kiểm tra $604 - 278 = 326$. Bạn ấy cộng $326 + 604$ và được 930. Số đó không phải 604, nên bạn ấy nghĩ kết quả của mình sai. Nhưng bạn ấy đã cộng nhầm số. Để làm ngược lại “bớt đi 278”, hãy thêm lại 278, chứ không phải tổng thể. Phép kiểm tra là $326 + 278$.
:::

::: check chk:est-undo
1. Kiểm tra $731 - 285 = 446$ bằng một phép cộng. Kết quả đó có đúng không?
2. Kiểm tra $389 + 247 = 626$ bằng một phép trừ. Kết quả đó có đúng không? Nếu không, hãy tìm kết quả đúng.
3. Phép cộng nào dùng để kiểm tra $900 - 362 = 538$?
:::
