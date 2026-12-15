---
title: Vì sao trò ảo thuật lại đúng?
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/03-pzr-tricks.md
source_hash: "247423c6"
translator: agent
reviewed_by: ""
---

Kim làm cho Ben xem một trò ảo thuật. “Hãy nghĩ một số. Cộng 5. Nhân đôi. Trừ đi 4. Chia đôi. Trừ đi số mà cậu nghĩ lúc đầu.” Rồi bạn ấy nói: “Kết quả của cậu là 3.” Bạn ấy đúng, và bạn ấy đúng với bất kỳ số nào.

Hãy thử với 7: $7 + 5 = 12$, rồi 24, rồi 20, rồi 10, và $10 - 7 = 3$. Hãy thử với 50: bạn cũng được 3. Nhưng vài lần thử không cho thấy trò ảo thuật đúng với mọi số. Một chữ cái có thể cho thấy điều đó.

Hãy đặt số bí mật vào một cái hộp, và gọi nó là $n$ (@sec:ltr-number). Hãy theo dõi cái hộp và các đơn vị ở @fig:pzr-trick.

::: figure fig:pzr-trick {fig=s8-pzr-trick width=0.95}
Các bước của trò ảo thuật. Một cái hộp chứa số bí mật $n$, và một chấm là một đơn vị. Số 7 của Kim đi qua cùng các bước đó.
:::

- Sau “Cộng 5”, bạn có cái hộp và 5 đơn vị: $n + 5$.
- “Nhân đôi” nhân đôi mọi thứ: 2 cái hộp và 10 đơn vị, $2 \times n + 10$.
- “Trừ đi 4” để lại 2 cái hộp và 6 đơn vị.
- “Chia đôi” cho 1 cái hộp và 3 đơn vị: $n + 3$.
- “Trừ đi số của cậu” lấy đi cái hộp. Chỉ còn lại 3 đơn vị.

Cái hộp có thể chứa bất kỳ số nào, nên kết quả là 3 với mọi số.

::: example ex:pzr-own (Một trò ảo thuật trả lại số của bạn)
Hãy nghĩ một số. Nhân nó với 3. Cộng 6. Chia cho 3. Trừ đi 2. Với một chữ cái: $n$, rồi $3 \times n$, rồi $3 \times n + 6$, rồi $n + 2$, và rồi $n$. Bạn được lại đúng số mà bạn đã nghĩ.
:::

::: pitfall pit:pzr-few-tries (Vài lần thử không chứng minh được một quy tắc)
Ben thử một trò ảo thuật với 1, 2 và 3, và lần nào nó cũng đúng. Bạn ấy nói: “Nó luôn đúng.” Nhưng một trò ảo thuật có thể đúng với các số nhỏ và sai với các số khác. Hãy viết các bước bằng một chữ cái: khi đó bạn thấy được rằng nó đúng với mọi số.
:::

::: check chk:pzr-tricks
1. Hãy làm trò ảo thuật của Kim với 12. Bạn được bao nhiêu?
2. Hãy nghĩ một số. Cộng 3. Nhân đôi. Trừ đi 6. Chia đôi. Bạn được gì? Hãy giải thích bằng một chữ cái.
3. Hãy thay đổi một bước trong trò ảo thuật của Kim để kết quả luôn là 4.
:::
