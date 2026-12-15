---
title: Đếm theo cột
source: content/S3-multiplying-and-dividing/02-arrays/02-count-by-columns.md
source_hash: "b7258388"
translator: agent
reviewed_by: ""
---

Một mảng có các hàng, và nó cũng có các cột. Bạn có thể đếm cùng một mảng theo hai cách. @fig:arr-count vẽ các ghế của buổi biểu diễn bằng các vật để đếm, 3 hàng, mỗi hàng 5. Ở (a), Lan đếm theo hàng: 5, 10, 15. Ở (b), Kim đếm theo cột. Mỗi cột có 3 cái ghế, và có 5 cột: 3, 6, 9, 12, 15.

::: figure fig:arr-count {fig=s3-arr-count width=1}
Một mảng, hai cách đếm. (a) Theo hàng: 3 hàng, mỗi hàng 5. (b) Theo cột: 5 cột, mỗi cột 3.
:::

Cả hai bạn đều tìm được 15 cái ghế. Hai bạn đếm cùng những cái ghế, nên phải được cùng một số. Lan viết $3 \times 5 = 15$. Kim viết $5 \times 3 = 15$.

::: proposition prop:arr-columns (Theo hàng hay theo cột)
Một mảng có 3 hàng, mỗi hàng 5, cũng có 5 cột, mỗi cột 3. Vậy $3 \times 5$ và $5 \times 3$ đếm cùng những đồ vật, và $3 \times 5 = 5 \times 3$.
:::

::: proof (Vì sao lại như vậy)
Mỗi cái ghế nằm trong một hàng và trong một cột. Khi đếm theo hàng, bạn đếm mỗi cái ghế một lần. Khi đếm theo cột, bạn cũng đếm mỗi cái ghế một lần. Vậy cả hai cách đếm đều cho số ghế.
:::

Chương 4 cho thấy điều này đúng với mọi phép nhân. Bây giờ, hãy dùng nó để chọn cách đếm dễ hơn. Với 4 hàng, mỗi hàng 10, hãy đếm theo hàng, thêm 10: 10, 20, 30, 40. Cách đó nhanh hơn đếm 10 cột, mỗi cột 4.

::: example ex:arr-muffins (Một khay nướng bánh)
Một khay nướng bánh có 2 hàng, mỗi hàng 6 khuôn. Đếm thêm 6, 2 bước: 6, 12. Hoặc đếm theo cột: có 6 cột, mỗi cột 2, nên đếm thêm 2: 2, 4, 6, 8, 10, 12. Cả hai cách đều cho 12 khuôn.
:::

::: pitfall pit:arr-corner-twice (Đếm mỗi vật một lần)
Ben đếm các chấm ở hàng trên cùng của một mảng 3 hàng, mỗi hàng 4, rồi đếm các chấm ở cột đầu tiên: $4 + 3 = 7$. Nhưng chấm ở góc nằm trong cả hai, còn các chấm khác thì không nằm trong cái nào. Hãy đếm tất cả các hàng, hoặc tất cả các cột.
:::

::: check chk:arr-columns
1. Một mảng có 4 hàng, mỗi hàng 2. Có bao nhiêu cột? Mỗi cột có bao nhiêu?
2. Viết hai phép nhân cho một mảng 2 hàng, mỗi hàng 10. Có tất cả bao nhiêu?
3. Với 5 hàng, mỗi hàng 2, cách đếm nào nhanh hơn: theo hàng hay theo cột?
:::
