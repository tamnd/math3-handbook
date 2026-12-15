---
title: Số hàng nhân với số ô vuông trong một hàng
source: content/S3-multiplying-and-dividing/09-counting-squares/03-rows-times-squares.md
source_hash: "339a46bb"
translator: agent
reviewed_by: ""
---

Để tìm diện tích của một hình chữ nhật lớn, bạn không cần đếm từng ô vuông. Các ô vuông trong một hình chữ nhật xếp thành hàng, và các hàng dài bằng nhau. Vậy hình chữ nhật là một mảng, như bạn đã thấy ở @sec:squared-paper. Hình chữ nhật trong @fig:csq-rows có 3 hàng, mỗi hàng 5 ô vuông, nên diện tích của nó là $3 \times 5 = 15$ ô vuông.

::: figure fig:csq-rows {fig=s3-csq-rows width=0.7}
Một hình chữ nhật có 3 hàng, mỗi hàng 5 ô vuông: diện tích của nó là 15 ô vuông.
:::

::: proposition prop:csq-rows (Diện tích của một hình chữ nhật)
Diện tích của một hình chữ nhật gồm các ô vuông là số hàng nhân với số ô vuông trong mỗi hàng.
:::

::: proof (Vì sao lại như vậy)
Hình chữ nhật là một mảng các ô vuông, nên nó là các nhóm bằng nhau: mỗi hàng là một nhóm. Số ô vuông là số hàng nhân với số ô trong mỗi hàng (@prop:arr-rectangle). Diện tích là số ô vuông đó.
:::

::: example ex:csq-turn (Xoay hình chữ nhật)
Xoay hình chữ nhật của @fig:csq-rows nằm nghiêng sang một bên. Bây giờ nó có 5 hàng, mỗi hàng 3 ô vuông. Diện tích là $5 \times 3 = 15$ ô vuông, giống như trước. Quy tắc đổi chỗ cho bạn biết rằng $3 \times 5 = 5 \times 3$.
:::

::: pitfall pit:csq-edge (Đếm tất cả các ô vuông, không chỉ đường viền)
Ben đếm các ô vuông dọc theo cạnh của hình chữ nhật: 5 ô ở trên, 5 ô ở dưới và 1 ô ở mỗi đầu của hàng giữa. Bạn ấy được 12. Nhưng diện tích đếm mọi ô vuông, cả các ô vuông ở giữa. Hình chữ nhật có 3 hàng, mỗi hàng 5, nên có 15 ô vuông.
:::

::: check chk:csq-rows
1. Tìm diện tích của một hình chữ nhật có 4 hàng, mỗi hàng 6 ô vuông.
2. Một hình chữ nhật có 7 hàng, mỗi hàng 3 ô vuông. Hãy tìm diện tích của nó theo hai cách.
3. Một hình chữ nhật có diện tích 20 ô vuông và có 4 hàng. Mỗi hàng có bao nhiêu ô vuông?
:::
