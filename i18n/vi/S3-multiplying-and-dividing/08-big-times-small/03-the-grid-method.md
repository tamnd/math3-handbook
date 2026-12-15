---
title: Cách nhân bằng lưới
source: content/S3-multiplying-and-dividing/08-big-times-small/03-the-grid-method.md
source_hash: "8aec5b4d"
translator: agent
reviewed_by: ""
---

Bạn không cần vẽ tất cả các khối. Một lưới biểu diễn các phần một cách ngắn gọn. Với $4 \times 23$, hãy vẽ một hình chữ nhật có 4 hàng, rồi chia nó thành một phần rộng cho 20 và một phần hẹp cho 3, như trong @fig:bts-grid. Viết tích của mỗi phần vào trong phần đó, rồi cộng lại.

::: figure fig:bts-grid {fig=s3-bts-grid width=0.75}
Lưới cho $4 \times 23$: $4 \times 20 = 80$ và $4 \times 3 = 12$, nên $4 \times 23 = 92$.
:::

::: proposition prop:bts-grid (Lưới cộng các phần lại)
Trong lưới, mỗi phần là số nhỏ nhân với một phần của số lớn. Tích là tổng của các phần. Với $4 \times 23$, các phần là 80 và 12, và $80 + 12 = 92$.
:::

::: proof (Vì sao lại như vậy)
Lưới là một hình vẽ ngắn gọn của 4 hàng, mỗi hàng 23. Mỗi hàng là 20 và 3. Phần rộng chứa 4 lần 20, và phần hẹp chứa 4 lần 3. Gộp lại, chúng chứa cả 4 hàng.
:::

::: example ex:bts-stamps (Các tờ tem)
Một tờ có 25 con tem. 6 tờ có bao nhiêu con tem? Lưới: $6 \times 20 = 120$ và $6 \times 5 = 30$. Vậy $6 \times 25 = 120 + 30 = 150$.
:::

::: pitfall pit:bts-two-is-twenty (Chữ số 2 trong 23 là 2 chục)
Kim viết $4 \times 2 = 8$ vào phần rộng, và được $8 + 12 = 20$. Nhưng chữ số 2 trong 23 nghĩa là 2 chục, tức là 20. Phần rộng là $4 \times 20 = 80$.
:::

::: check chk:bts-grid
1. Vẽ một lưới cho $3 \times 24$ và tìm tích.
2. Vẽ một lưới cho $5 \times 16$ và tìm tích.
3. Kim tìm được $4 \times 31 = 34$. Hãy vẽ lưới và tìm chỗ sai của bạn ấy.
:::
