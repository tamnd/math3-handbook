---
title: "Hình khai triển của hình hộp, hình lăng trụ và hình chóp"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/03-nets-boxes-prisms-pyramids.md
source_hash: "2148f141"
translator: agent
reviewed_by: ""
---


Mọi khối hình có các mặt phẳng đều có hình khai triển. Trong mục này, bạn vẽ hình khai triển của hình hộp, hình lăng trụ và hình chóp, và bạn học cách kiểm tra xem các cạnh có khớp với nhau không.

## Hình khai triển của một hình hộp

Một hình hộp có sáu mặt là hình chữ nhật. Chúng đi thành ba cặp. Mặt trên và mặt dưới giống nhau, mặt trước và mặt sau giống nhau, mặt trái và mặt phải giống nhau. @fig:nets-box-net cho thấy một hình hộp dài 6 cm, rộng 4 cm và cao 2 cm, cùng một hình khai triển của nó.

::: figure fig:nets-box-net {fig=s7-nets-box-net width=0.8}
(a) Một hình hộp dài 6 cm, rộng 4 cm và cao 2 cm. (b) Một hình khai triển của hình hộp đó. Hai mặt của mỗi cặp được tô cùng một màu.
:::

Để vẽ hình khai triển, hãy bắt đầu với mặt dưới, một hình chữ nhật 6 cm nhân 4 cm. Vẽ mặt trước và mặt sau trên hai cạnh dài của nó. Chúng dài 6 cm và cao 2 cm. Vẽ mặt trái và mặt phải trên hai cạnh ngắn của nó. Chúng rộng 4 cm và cao 2 cm. Cuối cùng, vẽ mặt trên ở phía bên kia của mặt sau. Nó giống hệt mặt dưới.

::: pitfall pit:nets-edges-fit (Các cạnh phải khớp nhau)
Khi bạn gấp một hình khai triển, hai cạnh gặp nhau để tạo thành một cạnh của khối hình. Hai cạnh này phải có cùng độ dài. Ở @fig:nets-box-net (b), mặt trái có một cạnh 2 cm nằm cạnh mặt trước, và mặt trước cũng có một cạnh 2 cm ở chỗ đó. Nếu bạn vẽ mặt trái cao 3 cm, cạnh của nó sẽ không khớp với cạnh của mặt trước. Hình khai triển đó không gấp được thành hình hộp.
:::

## Hình khai triển của một hình lăng trụ

Một hình lăng trụ có hai đầu là cùng một đa giác, và mỗi cạnh của đầu có một hình chữ nhật. Hãy đặt các hình chữ nhật cạnh nhau thành một hàng. Rồi đặt một đầu lên mỗi cạnh dài của hàng. @fig:nets-prism-net cho thấy một hình lăng trụ tam giác giống một cái lều, cùng hình khai triển của nó.

::: figure fig:nets-prism-net {fig=s7-nets-prism-net width=0.8}
(a) Một hình lăng trụ tam giác dài 8 cm. Hai đầu của nó là những hình tam giác có các cạnh 5 cm, 5 cm và 6 cm, và chiều cao 4 cm. (b) Một hình khai triển của hình lăng trụ: ba hình chữ nhật trên một hàng, với một hình tam giác ở mỗi bên.
:::

Cả ba hình chữ nhật đều dài 8 cm, vì đó là chiều dài của hình lăng trụ. Chiều rộng của chúng là các cạnh của hình tam giác: 5 cm, 6 cm và 5 cm. Các hình chữ nhật trên một hàng tạo thành một hình chữ nhật dài, rộng $5 + 6 + 5 = 16$ cm. Đây là chu vi của hình tam giác.

## Hình khai triển của một hình chóp

Một hình chóp có một mặt ở dưới, và mỗi cạnh của mặt dưới có một hình tam giác. Hãy vẽ mặt dưới, rồi vẽ một hình tam giác trên mỗi cạnh của nó. Khi bạn gấp các hình tam giác lên, các đỉnh nhọn của chúng gặp nhau ở trên cùng. @fig:nets-pyramid-net cho thấy một hình chóp đáy vuông và hình khai triển của nó.

::: figure fig:nets-pyramid-net {fig=s7-nets-pyramid-net width=0.85}
(a) Một hình chóp đáy vuông. Mặt dưới là một hình vuông cạnh 6 cm, và mỗi hình tam giác có chiều cao 5 cm, tính từ trung điểm cạnh dưới của nó lên tới đỉnh. (b) Một hình khai triển của hình chóp: một hình vuông với một hình tam giác trên mỗi cạnh, giống một ngôi sao. (c) Một hình không gấp được thành hình chóp, vì các hình tam giác quá thấp.
:::

Bốn hình tam giác của một hình chóp đáy vuông giống nhau, nên hình khai triển có bốn [[line-of-symmetry|trục đối xứng]], giống như hình vuông. Để các đỉnh nhọn của các hình tam giác gặp nhau, hai cạnh của các hình tam giác gặp nhau phải có cùng độ dài. Ở @fig:nets-pyramid-net (c), các hình tam giác có chiều cao 2 cm trên cạnh dưới 6 cm. Khi bạn gấp chúng lên, các đỉnh nhọn của chúng không chạm tới nhau, nên ở trên cùng có một lỗ hở.

::: example ex:nets-tetra (Một hình chóp gồm bốn hình tam giác)
Vẽ một [[equilateral-triangle|tam giác đều]] có cạnh 8 cm. Đánh dấu trung điểm của mỗi cạnh, và nối ba trung điểm đó lại. Bạn được bốn tam giác đều nhỏ có cạnh 4 cm. Gấp ba tam giác ở ba góc lên quanh tam giác ở giữa. Các đỉnh nhọn của chúng gặp nhau, và bạn được một hình chóp tam giác có bốn mặt giống hệt nhau.
:::

## Khối trụ và khối nón

Khối trụ có một mặt cong, nhưng bạn vẫn mở nó ra được. Hãy bóc nhãn khỏi một cái lon. Nhãn là một hình chữ nhật. Chiều dài của nó là [[circumference|chu vi hình tròn]] của cái lon, và chiều rộng của nó là chiều cao của cái lon. Vậy hình khai triển của một khối trụ là một hình chữ nhật với một hình tròn trên mỗi cạnh dài. Hình khai triển của một khối nón là một hình tròn và một [[sector|hình quạt]] của một hình tròn lớn hơn.

::: check chk:nets-boxes
1. Một hình hộp dài 5 cm, rộng 3 cm và cao 2 cm. Hãy nêu kích thước của sáu mặt của nó.
2. Một hình lăng trụ tam giác dài 10 cm, và hai đầu của nó có các cạnh 3 cm, 4 cm và 5 cm. Hình khai triển của nó có bao nhiêu hình chữ nhật, và kích thước của chúng là bao nhiêu?
3. Hình khai triển của một hình chóp có mặt dưới là đa giác 5 cạnh. Nó có bao nhiêu hình tam giác?
4. Một cái lon có bán kính 4 cm và chiều cao 10 cm. Nhãn của nó dài bao nhiêu? Hãy dùng 3.14.
:::
