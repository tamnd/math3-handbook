---
title: Thử và xem
source: content/S8-patterns-rules-and-data/10-likely-or-unlikely/04-chc-try.md
source_hash: "6de5d06f"
translator: agent
reviewed_by: ""
---

Khả năng ra 6 là 1 trên 6. Vậy cứ 6 lần gieo thì có đúng một lần ra 6 không? Sam gieo một con xúc xắc 60 lần và ghi lại bằng vạch đếm. @fig:chc-tally cho thấy các kết quả của bạn ấy.

::: figure fig:chc-tally {fig=s8-chc-tally width=0.7}
60 lần gieo xúc xắc của Sam. Mỗi số xuất hiện từ 8 đến 12 lần. Khả năng 1 trên 6 gợi ý $60 \div 6 = 10$ lần, đường nét đứt.
:::

Khả năng 1 trên 6 gợi ý rằng mỗi số xuất hiện khoảng $60 \div 6 = 10$ lần. Không số nào xuất hiện đúng 10 lần, trừ 3 và 6. Nhưng tất cả các số lần đều gần 10. Đó chính là ý nghĩa của khả năng: các kết quả đến gần số lần mà khả năng gợi ý, nhưng không phải lần nào cũng khớp với nó. Bạn thử càng nhiều lần, thì các kết quả, tính như một phần của tất cả các lần thử, càng đến gần hơn.

::: example ex:chc-coin (Mười lần tung một đồng xu)
Mai tung một đồng xu 10 lần và được 7 lần mặt ngửa. Đồng xu có không công bằng không? Chưa nói được: với chỉ 10 lần tung, 7 lần mặt ngửa không phải là hiếm. Bạn ấy tung thêm 100 lần nữa và được 52 lần mặt ngửa. Bây giờ phần mặt ngửa gần với $\frac{1}{2}$, và đồng xu có vẻ công bằng.
:::

::: pitfall pit:chc-due (Không có kết quả nào "đến lượt" cả)
Tom tung một đồng xu và được 5 lần mặt ngửa liên tiếp. Bạn ấy nói: “Bây giờ thế nào cũng đến lượt mặt sấp.” Nhưng đồng xu không có trí nhớ. Khả năng ra mặt sấp ở lần tung tới vẫn là 1 trên 2.
:::

::: check chk:chc-try
1. Bạn gieo một con xúc xắc 120 lần. Bạn chờ đợi ra 4 khoảng bao nhiêu lần?
2. Bạn tung một đồng xu 50 lần. Ben nói rằng bạn phải được đúng 25 lần mặt ngửa. Bạn ấy có đúng không?
3. Một vòng quay có 4 phần bằng nhau có 1 phần màu xanh lam. Kim quay nó 40 lần. Bạn chờ đợi ra màu xanh lam khoảng bao nhiêu lần?
:::
