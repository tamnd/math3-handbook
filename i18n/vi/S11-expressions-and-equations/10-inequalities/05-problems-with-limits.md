---
title: Bài toán có giới hạn
source: content/S11-expressions-and-equations/10-inequalities/05-problems-with-limits.md
source_hash: "5fd77702"
translator: agent
reviewed_by: ""
---

Bạn có $50$ euro, và một vé xem hòa nhạc giá $7$ euro. Bạn mua được bao nhiêu vé? Mua $n$ vé thì bạn trả $7n$ euro, và bạn không thể trả nhiều hơn số tiền mình có. Vậy $7n \le 50$. Chia cho $7$: $n \le \frac{50}{7}$, khoảng $7.14$. Nhưng bạn không thể mua $7.14$ vé. Số vé là một số tự nhiên, nên đáp số là $7$ vé. @fig:ine-tickets cho thấy vì sao $8$ vé là quá nhiều.

::: figure fig:ine-tickets {fig=s11-ine-tickets width=0.8}
Bảy vé giá $49$ euro, và $49 \le 50$. Tám vé giá $56$ euro, và $56 > 50$. Vé thứ tám vượt qua vạch $50$.
:::

## Những từ chỉ giới hạn

Một giới hạn bằng lời trở thành một dấu bằng ký hiệu. Hãy đọc kĩ từng cụm từ.

| Bằng lời | Dấu | Ví dụ | Bằng ký hiệu |
| --- | --- | --- | --- |
| nhiều nhất | $\le$ | nhiều nhất $8$ người | $p \le 8$ |
| không quá | $\le$ | không quá $20$ ki-lô-gam | $m \le 20$ |
| ít nhất | $\ge$ | ít nhất $18$ tuổi | $a \ge 18$ |
| ít hơn | $<$ | ít hơn $5$ euro | $c < 5$ |
| nhiều hơn | $>$ | nhiều hơn $100$ điểm | $s > 100$ |

Một bài toán có giới hạn đi theo các bước lập một [[model]]. Đặt tên cho ẩn, viết bất phương trình, giải nó, rồi đọc lại đáp số trong câu chuyện.

::: example ex:ine-lift (Thang máy)
Một thang máy chở được nhiều nhất $600$ ki-lô-gam. Một công nhân nặng $80$ ki-lô-gam mang những thùng hàng, mỗi thùng nặng $25$ ki-lô-gam. Mỗi chuyến công nhân đó mang được bao nhiêu thùng?

Bước 1. Đặt tên cho ẩn. Gọi $b$ là số thùng.

Bước 2. Viết bất phương trình. Khối lượng là $80 + 25b$, và nó nhiều nhất là $600$: $80 + 25b \le 600$.

Bước 3. Giải. Trừ $80$: $25b \le 520$. Chia cho $25$: $b \le 20.8$.

Bước 4. Đọc đáp số trong câu chuyện. Số thùng là một số tự nhiên, nên công nhân mang được nhiều nhất $20$ thùng. Thử lại: $80 + 25 \cdot 20 = 580 \le 600$, và $80 + 25 \cdot 21 = 605 > 600$.
:::

@fig:ine-lift cho thấy các nghiệm là số tự nhiên dưới dạng các chấm trên trục số. Ở đây đáp số không phải là một tia, vì một phần của thùng hàng không có nghĩa trong câu chuyện.

::: figure fig:ine-lift {fig=s11-ine-lift width=0.85}
Các số tự nhiên $b$ thỏa mãn $b \le 20.8$. Các chấm đặc từ $0$ đến $20$ là nghiệm. Các chấm rỗng từ $21$ trở đi thì không. Cận $20.8$ không phải là số tự nhiên.
:::

::: example ex:ine-phone (Hai gói cước điện thoại)
Gói A giá $20$ euro một tháng. Gói B giá $12$ euro một tháng, cộng $0.10$ euro cho mỗi phút gọi. Với bao nhiêu phút thì gói B rẻ hơn?

Bước 1. Gọi $m$ là số phút gọi trong một tháng.

Bước 2. Gói B rẻ hơn khi $12 + 0.1m < 20$.

Bước 3. Trừ $12$: $0.1m < 8$. Nhân với $10$: $m < 80$.

Bước 4. Gói B rẻ hơn khi gọi ít hơn $80$ phút một tháng. Với $80$ phút, hai gói có giá như nhau.
:::

::: example ex:ine-test (Điểm bài kiểm tra)
Sam có $38$ điểm. Mỗi câu trả lời đúng trong phần cuối được $4$ điểm. Sam cần ít nhất $60$ điểm để đạt. Sam cần bao nhiêu câu trả lời đúng?

Bước 1. Gọi $k$ là số câu trả lời đúng.

Bước 2. Viết bất phương trình: $38 + 4k \ge 60$.

Bước 3. Trừ $38$: $4k \ge 22$. Chia cho $4$: $k \ge 5.5$.

Bước 4. Số $k$ là một số tự nhiên, và nó phải ít nhất là $5.5$. Số tự nhiên nhỏ nhất như vậy là $6$. Sam cần ít nhất $6$ câu trả lời đúng.
:::

Không phải câu chuyện nào có số cũng cho một bất phương trình. “Vé giá $7$ euro và bạn trả $35$ euro; bạn mua bao nhiêu vé?” có một đáp số chính xác. Nó cho phương trình $7n = 35$, với nghiệm $n = 5$.

::: pitfall pit:ine-round (Làm tròn sai chiều)
Một người học làm tròn $b \le 20.8$ thành $21$ thùng, vì $20.8$ gần $21$. Nhưng $21$ thùng thì quá nặng. Với “nhiều nhất”, hãy làm tròn xuống số tự nhiên ngay dưới cận. Với “ít nhất”, như trong $k \ge 5.5$, hãy làm tròn lên. Hãy thử lại số tự nhiên bạn chọn trong bất phương trình ban đầu.
:::

::: check chk:ine-limits
1. Viết bằng ký hiệu: “cái túi nặng không quá $23$ ki-lô-gam”.
2. Mỗi cây bút giá $3$ euro. Với $20$ euro bạn mua được bao nhiêu cây bút?
3. Một câu lạc bộ cần ít nhất $45$ thành viên. Câu lạc bộ có $29$ thành viên và mỗi tuần có thêm $3$ thành viên mới. Sau bao nhiêu tuần thì câu lạc bộ có đủ thành viên?
:::
