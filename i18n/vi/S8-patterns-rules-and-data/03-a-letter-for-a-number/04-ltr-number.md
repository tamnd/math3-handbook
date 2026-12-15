---
title: Một chữ cái là một số
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/04-ltr-number.md
source_hash: "d2abfa60"
translator: agent
reviewed_by: ""
---

Chữ cái trong một quy tắc luôn là một số. Nó không phải là một đồ vật. @fig:ltr-legs cho thấy các cái bàn và chân bàn. Mỗi cái bàn có 4 chân. Gọi $t$ là số cái bàn. Khi đó số chân bàn là $4t$.

::: figure fig:ltr-legs {fig=s8-ltr-legs width=1}
Bàn và chân bàn. 1 cái bàn có 4 chân, 2 cái bàn có 8 chân, 3 cái bàn có 12 chân. Với $t$ cái bàn, có $4t$ chân.
:::

Ở đây $t$ là số cái bàn, chẳng hạn 3, chứ không phải một cái bàn. “$4t$” là số chân bàn: với $t = 3$ thì nó là 12. Nó không có nghĩa là “4 cái bàn”.

::: example ex:ltr-any-letter (Chữ cái nào cũng được)
Quy tắc của chân bàn có thể dùng bất kỳ chữ cái nào: $4t$, $4n$ hay $4k$. Mỗi cách viết đều nói “4 lần số cái bàn”. Người ta thường chọn một chữ cái giúp họ nhớ số đó đếm cái gì, như $t$ cho số cái bàn (*table* trong tiếng Anh).
:::

::: pitfall pit:ltr-thing (Chữ cái bị hiểu là đồ vật)
Ở một cửa hàng, một cái bút giá 3 nghìn đồng. Ben viết “$3p$” và đọc nó là “3 cái bút”. Nhưng trong một quy tắc, $p$ phải là một số. Nếu $p$ là số cái bút, thì $3p$ là số tiền phải trả (nghìn đồng): với $p = 4$ cái bút, $3p = 12$. Hãy luôn nói rõ chữ cái thay cho số nào: “$p$ là số cái bút”.
:::

::: example ex:ltr-two-letters (Hai số cùng thay đổi)
Trong @fig:ltr-legs, số cái bàn và số chân bàn cùng thay đổi. Lan viết $t$ cho số cái bàn và $L$ cho số chân bàn. Khi đó quy tắc là $L = 4t$. Với $t = 6$, $L = 24$.
:::

::: example ex:ltr-chairs (Ghế quanh bàn)
Các bàn vuông được kê thành một hàng. Mỗi bàn có một cái ghế ở cạnh trên và một cái ghế ở cạnh dưới, và có thêm một cái ghế ở mỗi đầu hàng. Với $t$ cái bàn, có $2t + 2$ cái ghế. Với $t = 1$: 4 cái ghế. Với $t = 10$: 22 cái ghế.
:::

::: check chk:ltr-number
1. Một con nhện có 8 chân. Viết quy tắc cho số chân của $s$ con nhện. 7 con nhện có bao nhiêu chân?
2. Một hộp đựng 6 quả trứng. Nếu $b$ là số hộp, thì $6b$ chỉ số nào? Tính nó với $b = 5$.
3. Ben viết “$5c$ nghĩa là 5 con mèo”. Hãy giải thích chỗ sai, và viết xem $5c$ có thể có nghĩa là gì.
:::
