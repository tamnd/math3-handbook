---
title: Hàng và cột
source: content/S3-multiplying-and-dividing/02-arrays/01-rows-and-columns.md
source_hash: "c4f5396b"
translator: agent
reviewed_by: ""
---

Hãy nhìn các con tem trong @fig:arr-rows (a). Chúng nằm trên các đường đi ngang: đó là các hàng. Chúng cũng nằm trên các đường đi dọc: đó là các cột. Mỗi hàng có cùng số con tem. Đồ vật xếp thành hàng và cột như thế là một **mảng**.

::: figure fig:arr-rows {fig=s3-arr-rows width=1}
(a) Một mảng tem: 3 hàng, mỗi hàng 4 con tem. (b) Các cúc áo xếp thành các hàng dài ngắn khác nhau: đây không phải là một mảng.
:::

Các con tem tạo thành 3 hàng, mỗi hàng 4. Mỗi hàng là một nhóm 4, nên mảng là 3 nhóm, mỗi nhóm 4: $3 \times 4$. Đếm thêm 4, mỗi hàng một bước: 4, 8, 12. Có 12 con tem.

::: proposition prop:arr-rows (Một mảng là các nhóm bằng nhau)
Một mảng có 3 hàng, mỗi hàng 4, có $3 \times 4$ đồ vật. Mỗi hàng là một nhóm. Số hàng là số nhóm, và số vật trong một hàng là số vật của mỗi nhóm.
:::

::: proof (Vì sao lại như vậy)
Trong một mảng, mọi hàng có cùng số đồ vật. Vậy các hàng là các nhóm bằng nhau. Mỗi hàng là một nhóm. Bạn đã học trong @sec:times-sign rằng 3 nhóm, mỗi nhóm 4, là $3 \times 4$.
:::

Các cúc áo trong @fig:arr-rows (b) được xếp thành hàng, nhưng các hàng không dài bằng nhau. Chúng không phải là một mảng. Để đếm chúng, hãy cộng các hàng: $4 + 2 + 3 = 9$.

::: example ex:arr-window (Một cửa sổ)
Một cửa sổ có các ô kính nhỏ xếp thành 2 hàng, mỗi hàng 3 ô. Đó là một mảng 2 hàng, mỗi hàng 3. Vậy có $2 \times 3 = 6$ ô kính. Đếm thêm 3: 3, 6.
:::

::: pitfall pit:arr-rows-not-things (Hàng không phải là đồ vật)
Ben thấy 3 hàng, mỗi hàng 4 con tem. Bạn ấy nói: “3 và 4, vậy có 7 con tem.” Nhưng 3 là số hàng, còn 4 là số vật trong mỗi hàng. Không số nào là số con tem. Hãy đếm các con tem, mỗi bước 4: 4, 8, 12.
:::

::: check chk:arr-rows
1. Một mảng có 2 hàng, mỗi hàng 5 chấm. Viết một phép nhân. Có bao nhiêu chấm?
2. Các hàng có 3, 3 và 2 vật để đếm: đây có phải là một mảng không?
3. Vẽ một mảng 4 hàng, mỗi hàng 2 chấm. Có bao nhiêu chấm?
:::
