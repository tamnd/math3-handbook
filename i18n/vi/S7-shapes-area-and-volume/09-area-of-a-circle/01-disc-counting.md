---
title: "Đếm ô vuông trong một hình tròn"
source: content/S7-shapes-area-and-volume/09-area-of-a-circle/01-disc-counting.md
source_hash: "814a4c5f"
translator: agent
reviewed_by: ""
---


Cách lâu đời nhất để tìm một diện tích là đếm các ô vuông. Hình tròn khó hơn hình chữ nhật, vì mép của nó cắt nhiều ô vuông thành từng mảnh.

## Đếm các ô vuông

Vẽ một hình tròn có bán kính 5 cm trên lưới ô vuông 1 cm, như ở @fig:disc-grid. Đặt mũi compa lên một góc của một ô vuông. Khi đó có những ô vuông nằm trọn bên trong hình tròn, và có những ô vuông bị mép của nó cắt qua.

::: figure fig:disc-grid {fig=s7-disc-grid width=0.6}
Một hình tròn có bán kính 5 cm trên lưới ô vuông 1 cm. Có 60 ô vuông nguyên bên trong, 20 ô bị cắt có hơn một nửa nằm bên trong, và 8 ô bị cắt có ít hơn một nửa nằm bên trong.
:::

Trước hết hãy đếm các ô vuông sẫm màu. Đó là những ô vuông nằm trọn bên trong hình tròn. Có 60 ô như vậy, mỗi phần tư hình tròn có 15 ô. Vậy diện tích của hình tròn lớn hơn $60\ \text{cm}^2$.

Bây giờ hãy đếm các ô vuông bị mép cắt qua. Có 28 ô như vậy, mỗi phần tư có 7 ô. Nếu bạn cộng tất cả lại, bạn được $60 + 28 = 88$. Hình tròn không phủ kín hết các ô bị cắt này, nên diện tích của nó nhỏ hơn $88\ \text{cm}^2$.

Diện tích nằm giữa 60 và 88 xăng-ti-mét vuông. Để được gần hơn, hãy nhìn từng ô bị cắt. Nếu hơn một nửa ô đó nằm bên trong hình tròn, hãy tính nó là một ô nguyên. Nếu ít hơn một nửa nằm bên trong, đừng tính nó. Ở @fig:disc-grid, 20 ô bị cắt có hơn một nửa nằm bên trong, và các ô này có màu nhạt. Diện tích vào khoảng $60 + 20 = 80\ \text{cm}^2$.

::: example ex:disc-count-quarter (Đếm một phần tư)
Bạn không phải đếm cả hình tròn. Hình tròn có hai trục đối xứng nằm dọc theo các đường kẻ lưới đi qua tâm của nó, nên bốn phần tư của nó giống hệt nhau. Hãy đếm một phần tư rồi nhân với 4. Ở phần tư phía trên bên phải của @fig:disc-grid có 15 ô nguyên và 5 ô nhạt màu. Điều đó lại cho $4 \times (15 + 5) = 80$ ô vuông.
:::

Mỗi ô vuông mà ta đếm có thể có một mẩu nhỏ nằm ngoài hình tròn, và mỗi ô vuông mà ta bỏ qua có thể có một mẩu nhỏ nằm bên trong. Vì vậy 80 chỉ là một ước lượng.

## Kẹp hình tròn giữa hai hình vuông

Đặt một hình vuông bên trong hình tròn và một hình vuông bao quanh nó, như ở @fig:disc-bounds. Diện tích của hình tròn nằm giữa diện tích của hai hình vuông đó.

::: figure fig:disc-bounds {fig=s7-disc-bounds width=0.65}
(a) Một hình vuông bên trong một hình tròn bán kính 5 cm, với bốn góc nằm trên đường tròn. Các nét đứt cắt nó thành 4 hình tam giác. (b) Một hình vuông bao quanh cùng hình tròn đó.
:::

Hình vuông bên ngoài có cạnh dài bằng đường kính, $2 \times 5 = 10$ cm. Diện tích của nó là $10 \times 10 = 100\ \text{cm}^2$. Hình vuông bên trong bị xoay nghiêng, nên khó hơn. Nhưng các nét đứt cắt nó thành 4 hình tam giác. Mỗi hình tam giác có đáy 5 cm và chiều cao 5 cm, nên diện tích của nó là $5 \times 5 \div 2 = 12.5\ \text{cm}^2$ (Chương 7). 4 hình tam giác cho $4 \times 12.5 = 50\ \text{cm}^2$. Vậy diện tích của hình tròn nằm giữa 50 và 100 xăng-ti-mét vuông. Kết quả đếm 80 nằm giữa hai số đó.

Điều tương tự đúng với mọi hình tròn. Ta gọi hình vuông có cạnh dài bằng bán kính là hình vuông bán kính. Diện tích của nó là $r \times r$.

::: proposition prop:disc-trap (Hình tròn nằm giữa hai hình vuông)
Diện tích của một hình tròn có bán kính $r$ lớn hơn 2 hình vuông bán kính và nhỏ hơn 4 hình vuông bán kính:
$$2 \times r \times r < \text{diện tích hình tròn} < 4 \times r \times r.$$
:::

::: proof (Vì sao lại như vậy)
Vẽ hai đường kính vuông góc với nhau. Bốn đầu mút của chúng nằm trên đường tròn, và chúng là bốn góc của một hình vuông bên trong hình tròn. Hai đường kính cắt hình vuông này thành 4 hình tam giác. Mỗi hình tam giác có đáy $r$ và chiều cao $r$, vì hai đường kính gặp nhau thành một góc vuông. Vậy mỗi hình tam giác có diện tích $r \times r \div 2$, và hình vuông bên trong có diện tích $4 \times r \times r \div 2 = 2 \times r \times r$. Hình tròn phủ hình vuông này và còn hơn thế, nên diện tích của nó lớn hơn $2 \times r \times r$. Hình vuông bên ngoài có cạnh $2 \times r$, nên diện tích của nó là $2 \times r \times 2 \times r = 4 \times r \times r$. Nó phủ hình tròn và cả bốn góc của nó nữa, nên hình tròn có diện tích nhỏ hơn $4 \times r \times r$.
:::

## Bao nhiêu hình vuông bán kính?

Hình vuông bao quanh hình tròn gồm 4 hình vuông bán kính, như ở @fig:disc-radius-squares (a). Hình tròn phủ phần lớn các hình vuông đó, nhưng không phủ 4 góc. Hình tròn phủ bao nhiêu hình vuông bán kính?

::: figure fig:disc-radius-squares {fig=s7-disc-radius-squares width=0.85}
(a) Hình vuông bao quanh một hình tròn gồm 4 hình vuông bán kính. Các góc màu xám nằm ngoài hình tròn. (b) Hình tròn phủ khoảng 3.14 hình vuông bán kính: 3 hình vuông nguyên và một dải mỏng của hình vuông thứ tư.
:::

Với hình tròn bán kính 5 cm, hình vuông bán kính có diện tích $5 \times 5 = 25\ \text{cm}^2$. Phép đếm cho khoảng $80\ \text{cm}^2$, và $80 \div 25 = 3.2$. Vậy hình tròn phủ hơn 3 hình vuông bán kính một chút. Nếu bạn vẽ một hình tròn lớn hơn trên cùng lưới ô vuông, phép đếm sẽ gần hơn. Một hình tròn có bán kính 10 cm phủ 316 ô vuông theo quy tắc hơn một nửa. Hình vuông bán kính của nó có diện tích $100\ \text{cm}^2$, nên nó phủ khoảng $316 \div 100 = 3.16$ hình vuông bán kính.

Ở Chương 8, bạn đã thấy rằng chu vi hình tròn bằng $\pi$ nhân với đường kính, và $\pi$ vào khoảng 3.14. Ở Mục 2, bạn sẽ thấy rằng con số ở đây chính là $\pi$ đó.

::: check chk:disc-count
1. Một hình tròn trên lưới ô vuông 1 cm phủ 45 ô vuông nguyên. Có 24 ô bị cắt, và 12 ô trong số đó có hơn một nửa nằm bên trong. Hãy ước lượng diện tích của hình tròn.
2. Một hình tròn có bán kính 4 cm. Diện tích của nó nằm giữa hai diện tích nào?
3. Lan nói rằng một hình tròn có bán kính 6 cm có diện tích $150\ \text{cm}^2$. Hãy dùng @prop:disc-trap để chỉ ra rằng bạn ấy sai.
:::
