---
title: Tìm một cạnh còn thiếu
source: content/S7-shapes-area-and-volume/06-area-of-rectangles/03-arect-missing-side.md
source_hash: "0c3d9119"
translator: agent
reviewed_by: ""
---

Lớp của Lan dự định làm một luống rau trong vườn trường. Luống phải có diện tích $24\ \text{m}^2$, và phải dài 6 m để vừa dọc theo bức tường. Luống phải rộng bao nhiêu? Trong mục này, bạn đi ngược lại: từ diện tích và một cạnh tới cạnh kia.

## Chia diện tích cho cạnh

Hãy nhìn @fig:arect-missing (a). Ta biết chiều dài nhân chiều rộng là diện tích: $6 \times \text{chiều rộng} = 24$. Số nào nhân 6 được 24? Đó là 4, vì $6 \times 4 = 24$. Vậy luống phải rộng 4 m. Ta đã tìm chiều rộng bằng một [[division|phép chia]]: $24 \div 6 = 4$.

::: figure fig:arect-missing {fig=s7-arect-missing width=0.75}
(a) Một hình chữ nhật dài 6 m có diện tích $24\ \text{m}^2$. (b) Một hình vuông có diện tích $49\ \text{cm}^2$.
:::

::: proposition prop:arect-missing (Một cạnh còn thiếu)
Nếu bạn biết diện tích của một hình chữ nhật và một cạnh của nó, thì cạnh kia là
$$\text{chiều rộng} = \text{diện tích} \div \text{chiều dài}.$$
Diện tích và chiều dài phải dùng các đơn vị tương ứng, như mét vuông và mét.
:::

::: proof (Vì sao quy tắc đúng)
Theo @prop:arect-area, diện tích = chiều dài $\times$ chiều rộng. Phép chia hoàn tác phép nhân: nếu ta nhân chiều rộng với chiều dài rồi chia cho chiều dài, ta lại được chiều rộng. Vậy diện tích chia cho chiều dài là chiều rộng.
:::

::: example ex:arect-decimal-side (Một cạnh là số thập phân)
Một tấm thảm có diện tích $7.5\ \text{m}^2$ và dài 3 m. Chiều rộng của nó là $7.5 \div 3 = 2.5$ m. Thử lại: $3 \times 2.5 = 7.5$.
:::

::: example ex:arect-units-side (Đổi đơn vị trước)
Một tờ giấy hình chữ nhật có diện tích $600\ \text{cm}^2$, và dài 0.3 m. Diện tích tính bằng xăng-ti-mét vuông, nên hãy đổi chiều dài sang xăng-ti-mét: 0.3 m = 30 cm. Chiều rộng là $600 \div 30 = 20$ cm.
:::

## Cạnh của hình vuông

Bây giờ hãy nhìn @fig:arect-missing (b). Hình vuông có diện tích $49\ \text{cm}^2$. Hai cạnh của nó bằng nhau, nên ta cần một số nhân với chính nó được 49. Hãy thử vài số: $6 \times 6 = 36$ quá nhỏ, và $8 \times 8 = 64$ quá lớn. $7 \times 7 = 49$, nên mỗi cạnh dài 7 cm.

Các diện tích 1, 4, 9, 16, 25, 36, 49, 64, 81 và 100 đến từ các hình vuông có cạnh là số tự nhiên. Hãy học thuộc chúng: chúng giúp bạn tìm ngay cạnh của một hình vuông. Với diện tích $2.25\ \text{m}^2$, cạnh là 1.5 m, vì $1.5 \times 1.5 = 2.25$.

## Nhiều hình chữ nhật, một diện tích

Luống rau có thể có những hình dạng khác với cùng diện tích. @fig:arect-area-24 cho thấy mọi hình chữ nhật có diện tích $24\ \text{cm}^2$ và các cạnh là số xăng-ti-mét tròn. Để tìm chúng, hãy liệt kê các cặp số có tích bằng 24: 24 và 1, 12 và 2, 8 và 3, 6 và 4. Rồi danh sách dừng lại, vì chiều rộng tiếp theo, 5, không chia hết 24, và sau đó các cặp quay lại theo thứ tự ngược.

::: figure fig:arect-area-24 {fig=s7-arect-area-24 width=0.95}
Bốn hình chữ nhật có cạnh là số xăng-ti-mét tròn và diện tích $24\ \text{cm}^2$.
:::

Bốn hình chữ nhật này có cùng diện tích, nhưng hình dạng của chúng không giống nhau. Một dải 24 nhân 1 thì dài và hẹp. Một hình chữ nhật 6 nhân 4 thì gần giống hình vuông. Ở Mục 5, bạn so sánh độ dài đường bao quanh mỗi hình.

::: check chk:arect-missing
1. Một hình chữ nhật có diện tích $56\ \text{cm}^2$ và chiều dài 8 cm. Tìm chiều rộng của nó.
2. Một hình vuông có diện tích $81\ \text{m}^2$. Mỗi cạnh dài bao nhiêu?
3. Một luống vườn có diện tích $4.5\ \text{m}^2$ và chiều rộng 1.5 m. Luống dài bao nhiêu?
4. Liệt kê mọi hình chữ nhật có cạnh là số xăng-ti-mét tròn và diện tích $36\ \text{cm}^2$. Hình nào là hình vuông?
:::
