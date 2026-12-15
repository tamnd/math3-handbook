---
title: Tìm quy tắc
source: content/S8-patterns-rules-and-data/04-input-rule-output/03-iro-find-rule.md
source_hash: "97673855"
translator: agent
reviewed_by: ""
---

Bây giờ hãy quay lại cỗ máy hộp các-tông của Ben. Lan có ba cặp số: 3 cho 7, 10 cho 21, và 4 cho 9. Bạn ấy đoán một quy tắc và thử nó trên mọi cặp.

::: example ex:iro-guess (Đoán và thử)
Lần đoán đầu tiên của Lan là “$+ 4$”, vì $3 + 4 = 7$. Thử với cặp tiếp theo: $10 + 4 = 14$, nhưng đầu ra là 21. Vậy “$+ 4$” sai. Lần đoán tiếp theo của bạn ấy là “$\times 2$, rồi $+ 1$”. Thử: $3 \times 2 + 1 = 7$, $10 \times 2 + 1 = 21$, và $4 \times 2 + 1 = 9$. Quy tắc này hợp với cả ba cặp.
:::

Một cặp số có thể hợp với nhiều quy tắc. Với 3 và 7, các quy tắc “$+ 4$”, “$\times 2$, rồi $+ 1$” và “$\times 3$, rồi $- 2$” đều hợp. Vì vậy hãy luôn thử một quy tắc trên mọi cặp của bảng.

Có một cách nhanh hơn khi các đầu vào là 1, 2, 3, 4 và cứ thế. Hãy nhìn xem mỗi lần đầu ra tăng bao nhiêu. @fig:iro-find cho thấy một bảng có các đầu ra tăng mỗi lần 4.

::: figure fig:iro-find {fig=s8-iro-find width=1}
Khi đầu vào tăng 1, đầu ra tăng 4. Vậy cỗ máy nhân với 4. Khi đó $1 \times 4 = 4$, và đầu ra 5 nhiều hơn 1: quy tắc là “$\times 4$, rồi $+ 1$”.
:::

::: proposition prop:iro-goes-up (Đầu ra tăng đúng bằng số nhân)
Xét cỗ máy “$\times d$, rồi $+ c$”. Khi đầu vào tăng 1, đầu ra tăng $d$.
:::

::: proof (Vì sao lại như vậy)
Khi đầu vào tăng 1, bước thứ nhất cho thêm một lần $d$: chẳng hạn $5 \times d$ thay cho $4 \times d$. Bước thứ hai cộng cùng một số $c$ vào cả hai. Vậy đầu ra nhiều hơn $d$.
:::

Vì vậy khi các đầu ra tăng mỗi lần 4, trước hết hãy nhân với 4. Rồi so sánh: $1 \times 4 = 4$, và đầu ra của 1 là 5, nên cộng 1. Quy tắc là “$\times 4$, rồi $+ 1$”, hay $4n + 1$.

::: example ex:iro-find-two (Tìm một quy tắc)
Một bảng có các đầu vào 1, 2, 3, 4 và các đầu ra 8, 11, 14, 17. Các đầu ra tăng mỗi lần 3, nên nhân với 3. Khi đó $1 \times 3 = 3$, và đầu ra là 8, nên cộng 5. Quy tắc là “$\times 3$, rồi $+ 5$”. Thử với đầu vào 4: $12 + 5 = 17$. Quy tắc hợp.
:::

::: example ex:iro-find-gaps (Các đầu vào cách quãng)
Một bảng có các đầu vào 2, 4, 6 và các đầu ra 7, 13, 19. Các đầu vào tăng mỗi lần 2, và các đầu ra tăng mỗi lần 6. Vậy đầu vào tăng 1 thì đầu ra tăng 3: nhân với 3. Khi đó $2 \times 3 = 6$, và đầu ra là 7, nên cộng 1. Quy tắc là “$\times 3$, rồi $+ 1$”.
:::

::: pitfall pit:iro-one-pair (Một quy tắc chỉ hợp với một cặp)
Với bảng ở @fig:iro-find, Ben nói: “1 cho 5, nên quy tắc là $+ 4$.” Hãy thử nó với đầu vào 2: $2 + 4 = 6$, nhưng đầu ra là 9. Một quy tắc phải hợp với mọi cặp.
:::

::: check chk:iro-find-rule
1. Tìm quy tắc: các đầu vào 1, 2, 3, 4 và các đầu ra 6, 11, 16, 21.
2. Tìm quy tắc: các đầu vào 1, 2, 3, 4 và các đầu ra 1, 3, 5, 7.
3. Tìm hai quy tắc khác nhau cùng biến 2 thành 10. Rồi tìm một cặp số thứ hai chỉ hợp với một trong hai quy tắc đó.
:::
