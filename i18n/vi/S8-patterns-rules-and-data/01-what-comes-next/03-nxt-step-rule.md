---
title: Các số tăng theo những bước nhảy bằng nhau
source: content/S8-patterns-rules-and-data/01-what-comes-next/03-nxt-step-rule.md
source_hash: "6686a5cd"
translator: agent
reviewed_by: ""
---

Lan để dành đồng xu. Lúc đầu bạn ấy có 5 đồng xu. Mỗi tuần bạn ấy bỏ thêm 3 đồng. Sau tuần 1, 2, 3 và 4, bạn ấy có 8, 11, 14 và 17 đồng xu. @fig:nxt-hops cho thấy các số này như những bước nhảy trên một tia số.

::: figure fig:nxt-hops {fig=s8-nxt-hops width=1}
Các đồng xu của Lan: bắt đầu ở 5 và mỗi tuần nhảy 3, tới 8, 11, 14 và 17. Mọi bước nhảy đều bằng nhau.
:::

Dãy 5, 8, 11, 14, 17 có một số bắt đầu và một bước nhảy. Nó bắt đầu ở 5, và mỗi số lớn hơn số đứng trước nó 3 đơn vị. Vậy bước nhảy là 3. “Bắt đầu ở 5 và mỗi lần cộng 3” là một **quy tắc bước**. Một quy tắc bước cho biết số đầu tiên, và cách tìm mỗi số từ số đứng trước nó.

::: example ex:nxt-down (Một dãy giảm dần)
Ben có 50 hình dán. Mỗi ngày bạn ấy cho một người bạn 4 hình dán. Ngày qua ngày, Ben còn 46, 42, 38, 34. Quy tắc bước là “bắt đầu ở 50 và mỗi lần bớt 4”.
:::

::: example ex:nxt-next (Các số tiếp theo)
Quy tắc bước là “bắt đầu ở 2 và mỗi lần cộng 7”. Dãy là 2, 9, 16, 23, 30, 37. Để tìm mỗi số, hãy cộng 7 vào số đứng trước nó.
:::

::: example ex:nxt-double (Các bước nhảy lớn dần)
Cái cây của Kim có 1 chiếc lá. Mỗi tuần, số lá tăng gấp đôi: 1, 2, 4, 8, 16. Quy tắc là “bắt đầu ở 1 và mỗi lần gấp đôi”. Đây là một quy tắc, nhưng các bước nhảy không bằng nhau: chúng là 1, 2, 4 và 8. Trong cuốn sách này, một quy tắc bước luôn cộng thêm hoặc bớt đi cùng một số.
:::

Một quy tắc bước dễ dùng để tìm số tiếp theo. Nhưng với một số ở xa trong dãy, bạn phải dùng nó nhiều lần. Để tìm số đồng xu của Lan ở tuần 20, bạn phải cộng 3 hai mươi lần. Ở Chương 3, bạn tìm ra một quy tắc nhanh hơn.

::: pitfall pit:nxt-start (Dãy bắt đầu ở đâu)
Kim đọc “bắt đầu ở 5 và mỗi lần cộng 3”. Bạn ấy viết 8, 11, 14, 17 và quên số 5. Số bắt đầu là số đầu tiên của dãy. Hãy viết nó trước, rồi mới cộng bước nhảy.
:::

::: check chk:nxt-step
1. Viết 6 số đầu tiên của dãy: bắt đầu ở 4 và mỗi lần cộng 5.
2. Viết 6 số đầu tiên của dãy: bắt đầu ở 60 và mỗi lần bớt 8.
3. Lan có 5 đồng xu và mỗi tuần bỏ thêm 3 đồng. Sau 8 tuần bạn ấy có bao nhiêu đồng xu?
:::
