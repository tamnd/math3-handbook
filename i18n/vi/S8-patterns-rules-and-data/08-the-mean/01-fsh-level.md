---
title: San bằng các tháp
source: content/S8-patterns-rules-and-data/08-the-mean/01-fsh-level.md
source_hash: "74d87c37"
translator: agent
reviewed_by: ""
---

Ben có một cách chia táo mà không cần đếm hết. Bạn ấy xếp một tháp khối lập phương cho mỗi bạn, mỗi quả táo là một khối. Rồi bạn ấy chuyển các khối từ những tháp cao sang những tháp thấp cho đến khi mọi tháp cao bằng nhau. @fig:fsh-level cho thấy các bước chuyển của bạn ấy.

::: figure fig:fsh-level {fig=s8-fsh-level width=1}
(a) Các tháp 7, 3, 6 và 4 khối. Ben chuyển 2 khối được khoanh tròn từ tháp của Kim sang tháp của Ben, và khối được khoanh tròn từ tháp của Mai sang tháp của Sam. Các ô vuông nét đứt cho thấy chỗ chúng được chuyển tới. (b) Sau các bước chuyển, cả bốn tháp đều cao 5 khối.
:::

Tháp của Kim cao thừa 2 khối, và tháp của Ben thấp thiếu 2 khối. Vậy 2 khối được chuyển từ Kim sang Ben. Tháp của Mai cao thừa 1 khối, và tháp của Sam thấp thiếu 1 khối. Vậy 1 khối được chuyển từ Mai sang Sam. Bây giờ mọi tháp đều cao 5.

Chiều cao của các tháp sau khi được san bằng gọi là **số trung bình cộng** của các số. Số trung bình cộng của 7, 3, 6 và 4 là 5. Số trung bình cộng là phần chia công bằng: phần mà mỗi người nhận được khi tổng được chia đều. Người ta thường gọi tắt số trung bình cộng là số trung bình.

::: example ex:fsh-three (Ba tháp)
Các tháp 2, 9 và 7 khối. Tháp 9 cho tháp 2 ba khối, và tháp 7 cũng cho nó 1 khối. Bây giờ các tháp là 6, 6 và 6. Số trung bình cộng của 2, 9 và 7 là 6.
:::

::: pitfall pit:fsh-take-all (Những bước chuyển không san bằng được)
Ben chuyển 3 khối từ tháp 7 của Kim sang tháp 3 của mình. Bây giờ tháp của bạn ấy là 6 và tháp của Kim là 4. Các tháp vẫn chưa bằng nhau. Chỉ chuyển phần cao hơn mức chung, và chỉ lấp phần thấp hơn mức đó. Bạn cũng có thể chuyển từng khối một rồi nhìn lại.
:::

::: check chk:fsh-level
1. San bằng các tháp 5, 1 và 3. Số trung bình cộng của chúng là bao nhiêu?
2. San bằng các tháp 8, 2, 5 và 5. Số trung bình cộng của chúng là bao nhiêu?
3. Bốn tháp đều cao 6. Số trung bình cộng của chúng là bao nhiêu?
:::
