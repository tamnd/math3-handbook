---
title: Mảng trên giấy kẻ ô vuông
source: content/S3-multiplying-and-dividing/02-arrays/04-squared-paper.md
source_hash: "051bedc0"
translator: agent
reviewed_by: ""
---

Trên giấy kẻ ô vuông, bạn có thể vẽ một mảng ô vuông. Hãy tô màu 2 hàng, mỗi hàng 5 ô vuông, như trong @fig:arr-grid (a). Các ô vuông chạm nhau, nên mảng là một hình chữ nhật. Nó có 2 hàng, mỗi hàng 5 ô vuông, nên nó có $2 \times 5 = 10$ ô vuông.

::: figure fig:arr-grid {fig=s3-arr-grid width=1}
Các mảng ô vuông: (a) 2 hàng, mỗi hàng 5; (b) 4 hàng, mỗi hàng 3; (c) một thanh sô-cô-la có 3 hàng, mỗi hàng 6 miếng.
:::

Một thanh sô-cô-la cũng là một mảng ô vuông. Thanh sô-cô-la trong @fig:arr-grid (c) có 3 hàng, mỗi hàng 6 miếng. Đếm thêm 6: 6, 12, 18. Có 18 miếng.

::: proposition prop:arr-rectangle (Một hình chữ nhật gồm các ô vuông)
Một hình chữ nhật gồm 4 hàng, mỗi hàng 3 ô vuông, có $4 \times 3$ ô vuông. Đếm các ô vuông dọc theo một cạnh bên để tìm số hàng, và dọc theo cạnh trên để tìm số ô trong mỗi hàng.
:::

::: proof (Vì sao lại như vậy)
Trong hình chữ nhật, các ô vuông xếp thành các hàng dài bằng nhau, nên nó là một mảng. Các ô vuông dọc theo một cạnh bên cho thấy mỗi hàng một ô, nên số ô đó là số hàng. Các ô vuông dọc theo cạnh trên là một hàng đầy đủ.
:::

::: example ex:arr-tiles (Gạch lát nền)
Một nền nhà được lát gạch vuông thành 5 hàng, mỗi hàng 4 viên. Đếm thêm 4, 5 bước: 4, 8, 12, 16, 20. Vậy có $5 \times 4 = 20$ viên gạch. Bạn không cần đếm từng viên.
:::

::: pitfall pit:arr-side-lines (Đếm ô vuông, không đếm đường kẻ)
Để tìm số hàng, Ben đếm các đường kẻ ở cạnh bên của hình chữ nhật, và bạn ấy được 5 đường kẻ cho 4 hàng. Số đường kẻ luôn nhiều hơn số ô vuông một, vì mỗi ô vuông có một đường kẻ ở mỗi bên. Hãy đếm các ô vuông.
:::

::: check chk:arr-grid
1. Một hình chữ nhật gồm các ô vuông có 3 hàng, mỗi hàng 3. Có bao nhiêu ô vuông?
2. Vẽ một mảng ô vuông có 2 hàng, mỗi hàng 7. Viết phép nhân của nó.
3. Một thanh sô-cô-la có 4 hàng, mỗi hàng 5 miếng. Ben ăn một hàng. Còn lại bao nhiêu miếng?
:::
