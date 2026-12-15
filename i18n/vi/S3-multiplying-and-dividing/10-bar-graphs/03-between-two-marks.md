---
title: Giữa hai vạch
source: content/S3-multiplying-and-dividing/10-bar-graphs/03-between-two-marks.md
source_hash: "c8afe765"
translator: agent
reviewed_by: ""
---

Kim, Ben và Lan đếm số sách các bạn đã đọc trong kỳ nghỉ. Các bạn vẽ biểu đồ cột của @fig:bgr-books. Thang chia tăng theo bước 2: 0, 2, 4, 6, và cứ thế, giống như các hình ứng với 2 ở @sec:one-picture-for-two. Cột của Lan kết thúc ở vạch 12, nên Lan đã đọc 12 cuốn sách. Cột của Kim kết thúc ở 10.

::: figure fig:bgr-books {fig=s3-bgr-books width=0.65}
Số sách đã đọc trong kỳ nghỉ, với thang chia bước 2: Lan 12, Ben 7, Kim 10.
:::

Cột của Ben kết thúc giữa vạch 6 và vạch 8, ở chính giữa. Số ở chính giữa 6 và 8 là 7. Vậy Ben đã đọc 7 cuốn sách.

::: proposition prop:bgr-between (Chính giữa hai vạch)
Khi một thang chia tăng theo bước 2, một cột kết thúc ở chính giữa hai vạch cho thấy số nằm giữa hai vạch đó. Khi một thang chia tăng theo bước 10, một cột kết thúc ở chính giữa hai vạch cho thấy số lớn hơn vạch dưới 5.
:::

::: proof (Vì sao lại như vậy)
Mỗi bước của thang chia đều dài như nhau. Với thang chia bước 2, một bước là 2, nên nửa bước là 1. Với thang chia bước 10, một bước là 10, nên nửa bước là 5. Một cột kết thúc ở chính giữa thì đi quá vạch dưới nửa bước.
:::

::: example ex:bgr-tens (Thang chia bước 10)
Trên một biểu đồ có các vạch 0, 10, 20, 30 và 40, một cột kết thúc ở chính giữa 30 và 40. Nó cho thấy $30 + 5 = 35$.
:::

::: pitfall pit:bgr-half-step (Nửa bước không phải lúc nào cũng là 1)
Lan đọc một cột ở chính giữa 20 và 30 là 21. Nhưng bước là 10, và một nửa của 10 là 5. Cột cho thấy 25.
:::

::: check chk:bgr-books
1. Lan đã đọc nhiều hơn Ben bao nhiêu cuốn sách?
2. Một thang chia tăng theo bước 2. Một cột kết thúc ở chính giữa 14 và 16. Nó cho thấy số nào?
3. Một thang chia tăng theo bước 5. Một cột kết thúc ở vạch thứ ba sau 0. Nó cho thấy số nào?
:::
