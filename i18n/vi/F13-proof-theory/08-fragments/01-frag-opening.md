---
title: "Trong một chứng minh có bao nhiêu quy nạp?"
source: content/F13-proof-theory/08-fragments/01-frag-opening.md
source_hash: "66569ab6"
translator: agent
reviewed_by: ""
---

Số học Peano có một tiên đề quy nạp cho mỗi công thức. Mỗi chứng minh chỉ dùng hữu hạn tiên đề trong số đó, và thường chỉ dùng một hoặc hai. Vì vậy, với mỗi chứng minh, ta có thể hỏi: nó dùng phép quy nạp cho những công thức nào? Mục này xem xét bốn chứng minh. Trong mỗi chứng minh, ta đánh dấu công thức quy nạp và đếm các lượng từ của công thức ấy.

## Bốn chứng minh

::: example ex:frag-four-proofs (Bốn phép quy nạp)
*Phép cộng có tính giao hoán.* Cố định $x$ và quy nạp theo $y$ cho công thức $y + x = x + y$. Với $y = 0$, công thức này là $0 + x = x$. Bước quy nạp là $S(y) + x = S(y + x) = S(x + y) = x + S(y)$. Đẳng thức $0 + x = x$ và luật $S(y) + x = S(y + x)$ có các phép quy nạp riêng theo $x$, cũng cho các đẳng thức. Các chi tiết có trong @ex:hilp-commutative. Không công thức quy nạp nào của chứng minh này có lượng từ. Biến còn lại là một *tham số*: nó được giữ cố định trong suốt phép quy nạp.

*Phép chia có dư.* Cố định một số $y \ne 0$ và quy nạp theo $x$ cho công thức
$$ \exists q \le x \; \exists r < y \; \bigl( x = y \cdot q + r \bigr) . $$ {#eq:frag-division}
Với $x = 0$, lấy $q = r = 0$. Giả sử $x = y \cdot q + r$. Nếu $S(r) < y$ thì $q$ và $S(r)$ dùng được cho $S(x)$. Nếu không có $S(r) < y$ thì $S(r) = y$. Khi đó $S(x) = y \cdot q + y = y \cdot S(q)$, nên $S(q)$ và 0 dùng được. Công thức này có hai lượng từ, và cả hai đều có cận. Với $x$ và $y$ cho trước, một phép kiểm tra hữu hạn quyết định công thức ấy.

*Các lũy thừa của 2 tồn tại.* Cho $P(x, y)$ là một công thức nói rằng $y = 2^x$. Lúc này ta chỉ cần hai điều về nó: $P(0, 1)$, và $P(x, y) \rightarrow P(S(x), y + y)$. Ta quy nạp theo $x$ cho
$$ \exists y \, P(x, y) . $$ {#eq:frag-power-exists}
Nếu $y$ dùng được cho $x$ thì $y + y$ dùng được cho $S(x)$. Lượng từ ở đây không có cận. Ta có thể cho nó một cận không? Một cận phải là một hạng thức của ngôn ngữ. Các hạng thức được dựng từ $x$, $0$, $S$, $+$ và $\cdot$, nên chúng là các đa thức, và $2^x$ lớn hơn mỗi đa thức khi $x$ lớn.

*Hàm Ackermann có các giá trị.* Hàm $A$ có các đẳng thức $A(0, y) = y + 1$, $A(x + 1, 0) = A(x, 1)$ và $A(x + 1, y + 1) = A(x, A(x + 1, y))$ (@def:prec-ackermann). Có hai phép quy nạp. Phép quy nạp ngoài là theo $x$, cho công thức
$$ \forall y \, \exists z \, \bigl( A(x, y) = z \bigr) . $$ {#eq:frag-ackermann-exists}
Giả sử công thức này đúng với $x$. Phép quy nạp trong là theo $y$, cho $\exists z \, ( A(S(x), y) = z )$. Gọi $z$ là giá trị tại $S(x), y$. Khi đó giá trị tại $S(x), S(y)$ là $A(x, z)$, và giá trị này tồn tại theo giả thiết quy nạp ngoài cho số $z$.
:::

Trong chứng minh cuối, giả thiết quy nạp ngoài được dùng tại vị trí $z$ chứ không phải tại $y$. Đó là lý do công thức cần $\forall y$. Hãy nhìn các con số. Để tính $A(2, 3)$, phép quy nạp trong tìm ra $A(2, 0) = A(1, 1) = 3$, rồi $A(2, 1) = A(1, 3) = 5$, rồi $A(2, 2) = A(1, 5) = 7$ và $A(2, 3) = A(1, 7) = 9$. Vậy để có một giá trị trong hàng $x = 2$, ta cần hàng $x = 1$ tại các vị trí 1, 3, 5 và 7. Với hàng $x = 4$, các vị trí trở nên rất lớn: ngay giá trị $A(4, 1) = 65533$ đã dùng hàng $x = 3$ tại vị trí 13. Ta không biết trước cận nào, nên giả thiết phải đúng với mọi $y$.

## Số đếm này có ý nghĩa gì

Bảng sau sắp xếp bốn chứng minh.

| Định lý | Công thức quy nạp | Lượng từ |
| --- | --- | --- |
| $x + y = y + x$ | $y + x = x + y$ | không có |
| phép chia có dư | @eq:frag-division | chỉ có lượng từ bị chặn |
| $2^x$ tồn tại | @eq:frag-power-exists | một $\exists$ |
| $A(x, y)$ tồn tại | @eq:frag-ackermann-exists | một $\forall$ đứng trước một $\exists$ |

Ta đếm một thứ trong chứng minh chứ không phải trong định lý. Một định lý có thể có nhiều chứng minh, và một chứng minh khéo léo có thể dùng một công thức đơn giản hơn công thức đầu tiên mà ta nghĩ đến. Chứng minh rằng phép cộng có tính giao hoán trong @prop:pa-add-commutative có thể được đọc với một lượng từ $\forall x$ trong công thức quy nạp, nhưng nó không cần lượng từ này.

Vì vậy, khẳng định đáng quan tâm là một khẳng định về mọi chứng minh: mỗi chứng minh của định lý này đều dùng phép quy nạp cho một công thức có chừng ấy lượng từ. Đối với hai dòng cuối của bảng, một khẳng định như thế là đúng. Không chứng minh nào chỉ dùng phép quy nạp cho các công thức bị chặn mà chỉ ra được rằng $2^x$ tồn tại với mọi $x$. Chương 9 chứng minh điều này. Và không chứng minh nào chỉ dùng phép quy nạp cho các công thức có một $\exists$ mà chỉ ra được rằng hàm Ackermann có đủ mọi giá trị. Ta chứng minh điều này trong @sec:frag-parsons, bằng cách xem các chứng minh như vậy có thể tính được những gì. Số lượng từ trong các phép quy nạp là một thước đo của sức mạnh.

## Các lý thuyết của chương này

Sau đây là một cái nhìn tổng quan để dùng về sau. Các định nghĩa chính xác có trong @sec:frag-principles, và mỗi mục của bảng có chứng minh hoặc nguồn của nó trong chương này hoặc trong Chương 9. “Toàn phần” nghĩa là lý thuyết chứng minh rằng hàm có một giá trị với mỗi số.

| Lý thuyết | Nó có | Nó chứng minh | Nó không chứng minh |
| --- | --- | --- | --- |
| $\mathsf{I}\Sigma_0$ | quy nạp cho các công thức bị chặn | phép chia có dư | $2^x$ là toàn phần |
| $\mathsf{PRA}$ | ký hiệu cho mọi hàm đệ quy nguyên thủy, và quy nạp không có lượng từ | $2^x$ là toàn phần | quy nạp cho các công thức $\exists y \, \theta$ |
| $\mathsf{I}\Sigma_1$ | quy nạp cho các công thức $\exists y \, \theta$ | mọi điều mà $\mathsf{PRA}$ chứng minh | hàm Ackermann là toàn phần |
| $\mathsf{B}\Sigma_2$ | thu thập: một cận chung cho hữu hạn nhân chứng | mọi điều mà $\mathsf{I}\Sigma_1$ chứng minh | quy nạp cho các công thức $\exists y \, \forall z \, \theta$ |
| $\mathsf{I}\Sigma_2$ | quy nạp cho các công thức $\exists y \, \forall z \, \theta$ | hàm Ackermann là toàn phần | $F_{\omega^\omega}$ là toàn phần |
| $\mathsf{I}\Sigma_n$ | quy nạp cho $n$ lượng từ luân phiên nhau | $\mathsf{I}\Sigma_{n - 1}$ phi mâu thuẫn, với $n \ge 2$ | $\mathsf{I}\Sigma_n$ phi mâu thuẫn |
| $\mathsf{PA}$ | quy nạp cho mọi công thức | mỗi $\mathsf{I}\Sigma_n$ phi mâu thuẫn | tất cả các $\mathsf{I}\Sigma_n$ phi mâu thuẫn |

Dòng cuối có một điều hơi bất ngờ. Với mỗi $n$ cố định, có một chứng minh trong $\mathsf{PA}$ rằng $\mathsf{I}\Sigma_n$ phi mâu thuẫn. Nhưng $\mathsf{PA}$ không chứng minh một câu duy nhất nói điều này cho mọi $n$. Câu ấy sẽ kéo theo tính phi mâu thuẫn của $\mathsf{PA}$, vì mỗi chứng minh chỉ dùng hữu hạn tiên đề.

::: check chk:frag-opening

1. Phép quy nạp trong @eq:frag-division có tham số $y$. Nếu bạn đưa $\forall y \, (y \ne 0 \rightarrow \dots)$ vào công thức quy nạp thì chứng minh có còn dùng được không? Cái giá phải trả là gì?
2. Để tính $A(2, 4)$ theo cách của bài, bạn cần hàng $x = 1$ tại những vị trí nào?
3. Một người bạn nói: “Định lý $x + y = y + x$ có hai lượng từ với mọi ở phía trước, nên chứng minh của nó cần phép quy nạp cho các công thức có lượng từ.” Sai ở đâu?
:::
