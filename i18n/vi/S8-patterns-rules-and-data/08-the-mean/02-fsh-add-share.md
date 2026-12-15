---
title: Cộng lại, rồi chia đều
source: content/S8-patterns-rules-and-data/08-the-mean/02-fsh-add-share.md
source_hash: "df5e2f7a"
translator: agent
reviewed_by: ""
---

San bằng thì chậm khi các tháp cao. Có một cách nhanh hơn. Khi Ben chuyển một khối, tổng số khối không đổi. Vậy hãy gộp tất cả các khối lại, rồi chia đều chúng. Với số táo: $7 + 3 + 6 + 4 = 20$, và $20 \div 4 = 5$.

::: proposition prop:fsh-mean (Cộng lại, rồi chia đều)
Để tìm số trung bình cộng của một dãy số, hãy cộng chúng lại, rồi chia tổng cho số các số:

$$\text{số trung bình cộng} = \text{tổng} \div \text{số các số}.$$

Vậy tổng bằng số trung bình cộng nhân với số các số.
:::

::: proof (Vì sao lại như vậy)
Khi bạn san bằng các tháp, mỗi bước chuyển lấy một khối từ một tháp và đặt nó lên một tháp khác. Tổng số khối giữ nguyên. Cuối cùng, mọi tháp đều cao bằng nhau, và gộp lại chúng chứa cả tổng. Vậy mỗi tháp chứa tổng chia cho số tháp. Chiều cao đó là số trung bình cộng.
:::

::: example ex:fsh-spelling (Các bài kiểm tra chính tả)
Điểm của Ben trong năm bài kiểm tra chính tả là 8, 6, 9, 7 và 10. Tổng là $8 + 6 + 9 + 7 + 10 = 40$. Có 5 điểm số, nên số trung bình cộng là $40 \div 5 = 8$.
:::

::: example ex:fsh-decimal (Một số trung bình cộng không phải là số tự nhiên)
Năm gia đình có 1, 2, 2, 0 và 3 con. Tổng là 8, và có 5 gia đình, nên số trung bình cộng là $8 \div 5 = 1.6$ con. Không gia đình nào có 1.6 con, nhưng số trung bình cộng vẫn là một phần chia công bằng: 8 đứa trẻ chia cho 5 gia đình.
:::

Hãy nhìn số bàn thắng của đội Ben trong năm trận, ở @fig:fsh-goals. Ở trận 2, đội không ghi được bàn nào, nên tháp của trận đó không có khối nào.

::: figure fig:fsh-goals {fig=s8-fsh-goals width=0.66}
Số bàn thắng trong năm trận: 2, 0, 3, 1 và 4. Số trung bình cộng là 2, được cho bởi đường nét đứt. Trận 2 không có tháp, nhưng nó vẫn được tính.
:::

::: pitfall pit:fsh-zero (Bỏ sót số 0)
Kim cộng số bàn thắng: $2 + 0 + 3 + 1 + 4 = 10$. Rồi bạn ấy chỉ đếm 4 tháp mà bạn ấy nhìn thấy và được $10 \div 4 = 2.5$. Nhưng có 5 trận. Một trận có 0 bàn thắng vẫn là một trận. Số trung bình cộng là $10 \div 5 = 2$ bàn thắng.
:::

::: check chk:fsh-add-share
1. Tìm số trung bình cộng của 12, 15, 9 và 16.
2. Kim đọc sách 20, 35, 0, 25 và 30 phút trong năm ngày. Thời gian trung bình mỗi ngày là bao nhiêu?
3. Tìm số trung bình cộng của 3, 4 và 4. Nó có phải là số tự nhiên không?
:::
