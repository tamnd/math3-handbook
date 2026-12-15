---
title: Làm ngược hai bước
source: content/S8-patterns-rules-and-data/07-missing-number/03-mbx-two-steps.md
source_hash: "37f15b9d"
translator: agent
reviewed_by: ""
---

Kim viết $3 \times \square + 4 = 19$. Để có vế trái, bạn bắt đầu với ô trống, nhân nó với 3, rồi cộng 4. Ở Chương 4, bạn đã cho một cỗ máy như thế chạy ngược (@sec:iro-backwards). Đây là một cách nhìn khác. Mỗi bước gói ô trống vào một lớp giấy, như trong @fig:mbx-wrap. Bước “$\times 3$” được gói trước, nên nó ở bên trong. Bước “$+ 4$” được gói sau cùng, nên nó ở bên ngoài. Để mở gói lấy ô trống, hãy bóc lớp ngoài cùng trước.

::: figure fig:mbx-wrap {fig=s8-mbx-wrap width=1}
Bên trái: ô trống được gói trong “$\times 3$”, rồi trong “$+ 4$”, và cả gói là 19. Bên phải: mở gói từ ngoài vào. Làm ngược “$+ 4$”: $19 - 4 = 15$. Làm ngược “$\times 3$”: $15 \div 3 = 5$.
:::

Làm ngược “$+ 4$”: $19 - 4 = 15$, nên $3 \times \square = 15$. Làm ngược “$\times 3$”: $15 \div 3 = 5$. Ô trống là 5. Kiểm tra: $3 \times 5 + 4 = 15 + 4 = 19$. Mỗi bước đều giữ cho cân thăng bằng (@prop:mbx-level): trước hết bớt 4 ở cả hai vế, rồi chia cả hai vế cho 3.

::: proposition prop:mbx-one-answer (Chỉ một số hợp)
Trong phương trình $a \times \square + b = c$, với $a$ khác 0, chỉ có một số hợp với ô trống.
:::

::: proof (Vì sao lại như vậy)
Hãy đặt một số lớn hơn vào ô trống. Khi đó $a \times \square$ lớn hơn, và $a \times \square + b$ cũng vậy. Vậy hai số khác nhau trong ô trống cho hai kết quả khác nhau, và chỉ một trong hai có thể là $c$. Khi bạn đã tìm được một số hợp, không còn số nào khác để tìm nữa.
:::

::: example ex:mbx-add-back (Bớt đi sau cùng)
$\square \times 4 - 6 = 30$. Bước cuối cùng là “$- 6$”, nên hãy làm ngược nó trước: $30 + 6 = 36$. Rồi làm ngược “$\times 4$”: $36 \div 4 = 9$. Kiểm tra: $9 \times 4 - 6 = 36 - 6 = 30$.
:::

::: example ex:mbx-halve (Chia trước)
$\square \div 2 + 7 = 15$. Làm ngược “$+ 7$”: $15 - 7 = 8$. Làm ngược “$\div 2$”: $8 \times 2 = 16$. Kiểm tra: $16 \div 2 + 7 = 8 + 7 = 15$.
:::

::: example ex:mbx-tiles (Với một chữ cái)
Một mẫu xếp bằng gạch có quy tắc $4n + 2$. Bước nào có 50 viên gạch? Giải $4n + 2 = 50$. Làm ngược “$+ 2$”: $50 - 2 = 48$. Làm ngược “$\times 4$”: $48 \div 4 = 12$. Bước 12 có 50 viên gạch. Kiểm tra: $4 \times 12 + 2 = 50$.
:::

::: pitfall pit:mbx-same-step (Làm ngược bằng chính bước đó)
Với $\square - 8 = 12$, Ben lại bớt 8 và được 4. Kiểm tra: $4 - 8$ không bằng 12, nên 4 là sai. Hãy làm ngược “bớt 8” bằng bước ngược lại, “thêm 8”: $12 + 8 = 20$. Kiểm tra: $20 - 8 = 12$.
:::

::: check chk:mbx-two-steps
1. Tìm ô trống. (a) $5 \times \square + 3 = 38$ (b) $\square \times 6 - 4 = 32$ (c) $\square \div 3 + 2 = 9$
2. Bước nào của mẫu $5n + 1$ có 76 viên gạch?
3. Ben nói rằng cả 5 và 6 đều hợp với ô trống trong $3 \times \square + 4 = 19$. Bạn ấy có thể đúng không? Hãy giải thích.
:::
