---
title: Tìm quy tắc của một dãy
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/05-ltr-find-rule.md
source_hash: "2ba89ff6"
translator: agent
reviewed_by: ""
---

Đôi khi bạn chỉ có dãy số của một mẫu, mà không có hình vẽ. Bạn có tìm được quy tắc tổng quát không? Hãy nhìn dãy 7, 10, 13, 16. Dãy nhảy mỗi lần 3, nên quy tắc có $3n$: dãy lớn thêm 3 ở mỗi bước, giống bảng nhân 3.

Bây giờ hãy so sánh dãy với bảng nhân 3:

| bước $n$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $3n$ | 3 | 6 | 9 | 12 |
| dãy | 7 | 10 | 13 | 16 |

Mỗi số của dãy lớn hơn $3n$ là 4. Vì vậy quy tắc tổng quát là $3n + 4$.

@fig:ltr-back cho thấy một cách khác để tìm số 4. Lùi lại một bước nhảy từ số đầu tiên: $7 - 3 = 4$. Đây là số ở bước 0, chính là phần giữ nguyên.

::: figure fig:ltr-back {fig=s8-ltr-back width=1}
Dãy 7, 10, 13, 16 trên tia số, với các bước nhảy 3. Lùi một bước nhảy từ 7 được 4: số ở bước 0.
:::

::: proposition prop:ltr-rule (Quy tắc của một dãy có các bước nhảy bằng nhau)
Một dãy bắt đầu từ $a$ và tăng $d$ ở mỗi bước. Khi đó số ở bước $n$ là $dn + (a - d)$.
:::

::: proof (Vì sao lại như vậy)
Lùi lại một bước nhảy từ số đầu tiên: bước 0 có $a - d$. Để đi từ bước 0 tới bước $n$, bạn nhảy $n$ bước nhảy $d$, tức là $dn$. Vậy bước $n$ có $dn + (a - d)$.
:::

::: example ex:ltr-crosses-list (Từ dãy của các hình chữ thập)
Các hình chữ thập cho dãy 5, 9, 13, 17. Bước nhảy là 4, và lùi một bước nhảy từ 5 được 1. Quy tắc là $4n + 1$, chính là quy tắc mà hình vẽ đã cho ở @sec:ltr-words.
:::

::: example ex:ltr-jump-two (Bước nhảy 2)
Dãy 11, 13, 15, 17 nhảy mỗi lần 2. Lùi một bước nhảy từ 11 được 9. Quy tắc là $2n + 9$. Kiểm tra với $n = 3$: $6 + 9 = 15$. Đúng.
:::

::: pitfall pit:ltr-start (Số đầu tiên không phải là phần giữ nguyên)
Với dãy 5, 9, 13, Ben viết $4n + 5$. Kiểm tra với $n = 1$: $4 + 5 = 9$, nhưng bước 1 là 5. Phần giữ nguyên là số ở bước 0, lùi một bước nhảy từ số đầu tiên: $5 - 4 = 1$. Quy tắc là $4n + 1$.
:::

Hãy luôn kiểm tra một quy tắc với $n = 1$ và $n = 2$. Nếu nó cho đúng hai số đầu tiên của dãy, và các bước nhảy khớp nhau, thì nó cho đúng cả dãy.

::: check chk:ltr-find-rule
1. Tìm quy tắc tổng quát của dãy 9, 14, 19, 24. Dùng nó để tìm bước 100.
2. Tìm quy tắc tổng quát của dãy 3, 5, 7, 9.
3. Một dãy có quy tắc $6n + 2$. Số 50 có trong dãy không? Số 60 thì sao?
:::
