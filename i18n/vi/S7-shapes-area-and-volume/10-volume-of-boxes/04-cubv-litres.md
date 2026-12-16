---
title: "Lít và dung tích"
source: content/S7-shapes-area-and-volume/10-volume-of-boxes/04-cubv-litres.md
source_hash: "02fd4d73"
translator: agent
reviewed_by: ""
---


Bạn đã đo đồ uống và nước bằng [[litre|lít]] và [[millilitre|mi-li-lít]]. Một lít cũng là một thể tích, nên nó phải khớp với xăng-ti-mét khối. Trong mục này, bạn tìm hiểu nó khớp thế nào.

## Một vật chứa đựng được bao nhiêu

Một cái bình, một cái bể và một cái hộp đều có không gian bên trong. **Dung tích** của một vật chứa là thể tích của khoảng không gian bên trong nó: nó chứa được bao nhiêu nước, cát hay không khí. Ta thường cho dung tích bằng lít hoặc mi-li-lít. Ta cho thể tích của một vật đặc, như một viên gạch, bằng các đơn vị khối.

## Một lít là một khối lập phương

Hãy nhìn @fig:cubv-litre. Làm một khối lập phương rỗng có các cạnh bên trong dài 10 cm. Đáy của nó chứa một lớp $10 \times 10 = 100$ khối lập phương cạnh 1 cm. Khối lập phương cao 10 cm, nên nó chứa 10 lớp, tức $1000\ \text{cm}^3$. Đổ đầy nước vào khối lập phương này, và nó chứa đúng một lít.

::: figure fig:cubv-litre {fig=s7-cubv-litre width=0.7}
(a) Một lớp 10 nhân 10 khối lập phương cạnh 1 cm: 100 cm³. (b) Mười lớp tạo thành một khối lập phương cạnh 10 cm. Nó chứa 1000 cm³, tức 1 lít. Khối lập phương sẫm màu là 1 cm³, tức 1 mi-li-lít.
:::

::: proposition prop:cubv-litre (Lít và xăng-ti-mét khối)
$$1\ \mathrm{L} = 1000\ \mathrm{cm}^3 \qquad 1\ \mathrm{mL} = 1\ \mathrm{cm}^3 \qquad 1\ \mathrm{m}^3 = 1000\ \mathrm{L}$$
:::

::: proof (Vì sao lại như vậy)
Một lít là dung tích của một khối lập phương cạnh 10 cm, và khối lập phương này chứa $10 \times 10 \times 10 = 1000\ \text{cm}^3$. Một lít cũng là 1000 mL, nên 1000 mL và $1000\ \text{cm}^3$ là như nhau, và $1\ \text{mL} = 1\ \text{cm}^3$. Một khối lập phương cạnh 1 m có các cạnh dài 100 cm, và 100 cm gấp 10 lần 10 cm. Vậy nó chứa $10 \times 10 \times 10 = 1000$ khối lập phương cạnh 10 cm, tức 1000 L.
:::

Vậy một khối lập phương nhỏ cạnh 1 cm chứa 1 mL nước, vào khoảng 20 giọt. Một mét khối nước đổ đầy 1000 chai 1 lít.

## Một bể cá

::: example ex:cubv-tank (Một bể cá)
Một bể cá dài 50 cm, rộng 40 cm và cao 30 cm, như ở @fig:cubv-tank. Dung tích của nó là
$$50 \times 40 \times 30 = 60\,000\ \text{cm}^3.$$
Mỗi lít là $1000\ \text{cm}^3$, nên dung tích là $60\,000 \div 1000 = 60$ L. Nước trong bể sâu 20 cm, nên nước lấp đầy một hình hộp 50 cm nhân 40 cm nhân 20 cm: $50 \times 40 \times 20 = 40\,000\ \text{cm}^3$, tức 40 L.
:::

::: figure fig:cubv-tank {fig=s7-cubv-tank width=0.45}
Một bể cá dài 50 cm, rộng 40 cm và cao 30 cm. Nước trong bể sâu 20 cm.
:::

Bạn cũng có thể đi theo chiều ngược lại. Kim đổ 30 L vào bể đang trống. Nước sâu bao nhiêu? 30 L là $30\,000\ \text{cm}^3$. Đáy bể có diện tích $50 \times 40 = 2000\ \text{cm}^2$. Theo @prop:cubv-missing, độ sâu là $30\,000 \div 2000 = 15$ cm.

## Thể tích của một hòn đá

Một hòn đá không có cạnh thẳng, nên bạn không thể nhân ba độ dài. Nước có thể giúp bạn. Hãy thả hòn đá vào một bể nước. Hòn đá chiếm chỗ, nên nước dâng lên. Phần nước dâng lên có cùng thể tích với hòn đá.

::: example ex:cubv-stone (Một hòn đá trong bể)
Một bể kính dài 20 cm và rộng 15 cm. Nước trong bể sâu 10 cm. Ben thả một hòn đá vào, và nước dâng lên tới 12 cm, như ở @fig:cubv-stone. Nước đã dâng thêm $12 - 10 = 2$ cm. Phần không gian thêm ra dưới mặt nước là một hình hộp 20 cm nhân 15 cm nhân 2 cm:
$$20 \times 15 \times 2 = 600\ \text{cm}^3.$$
Vậy hòn đá có thể tích $600\ \text{cm}^3$.
:::

::: figure fig:cubv-stone {fig=s7-cubv-stone width=0.8}
(a) Một bể dài 20 cm và rộng 15 cm, có nước sâu 10 cm. (b) Khi có hòn đá trong bể, nước sâu 12 cm.
:::

Hòn đá phải chìm hẳn dưới nước. Nếu một phần hòn đá nhô lên khỏi mặt nước, phần nước dâng lên chỉ cho thể tích của phần nằm dưới nước.

## Những thể tích nước lớn

::: example ex:cubv-pool (Một bể bơi)
Một bể bơi dài 25 m, rộng 10 m, và nước trong bể sâu 2 m. Thể tích của nó là $25 \times 10 \times 2 = 500\ \text{m}^3$. Mỗi mét khối là 1000 L, nên bể chứa $500 \times 1000 = 500\,000$ L nước.
:::

::: check chk:cubv-litres
1. Viết $3500\ \text{cm}^3$ thành lít, và viết 2 L thành xăng-ti-mét khối.
2. Một hộp nước quả có lòng hộp 10 cm nhân 5 cm nhân 4 cm. Nó chứa được bao nhiêu mi-li-lít?
3. Một cái bể dài 1 m, rộng 50 cm và cao 40 cm. Tìm dung tích của nó tính bằng lít.
4. Một cái bể có đáy 30 cm nhân 20 cm. Một hòn đá trong bể làm nước dâng lên 1 cm. Thể tích của hòn đá là bao nhiêu?
:::
