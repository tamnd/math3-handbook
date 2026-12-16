---
title: "Lời giải"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/solutions.md
source_hash: "7f44f52b"
translator: agent
reviewed_by: ""
---


::: answer chk:nets-parts
1. Một hình lăng trụ tam giác có 5 mặt, 6 đỉnh và 9 cạnh. Kiểm tra: $5 + 6 - 9 = 2$.
2. Ở đây $n = 5$. Nó có $5 + 2 = 7$ mặt, $2 \times 5 = 10$ đỉnh và $3 \times 5 = 15$ cạnh.
3. Nó có 8 hình tam giác và mặt dưới, nên có $8 + 1 = 9$ mặt.
4. $6 + 8 - 14 = 0$, mà công thức Euler nói rằng kết quả phải là 2. Vậy bạn ấy đếm sai. Một hình hộp có 12 cạnh.
:::

::: answer chk:nets-cube
1. Có, nó gấp được. Nó là hình khai triển đầu tiên ở hàng đầu của @fig:nets-eleven. Ô thứ nhất và ô thứ ba của hàng nằm trên một hàng ba ô, nên theo @prop:nets-opposite ô thứ ba đối diện với ô thứ nhất.
2. Không. Một hàng sáu ô vuông có năm ô vuông trên một hàng, nên theo @prop:nets-not-net nó không gấp được. Ô thứ nhất và ô thứ năm tạo thành cùng một mặt.
3. Một hình khai triển của khối lập phương có 6 ô vuông, mỗi mặt một ô. Nó có 5 cạnh ở bên trong, nơi hai ô vuông nối với nhau.
:::

::: answer chk:nets-boxes
1. Hai mặt 5 cm nhân 3 cm (mặt trên và mặt dưới), hai mặt 5 cm nhân 2 cm (mặt trước và mặt sau), và hai mặt 3 cm nhân 2 cm (hai đầu).
2. Nó có 3 hình chữ nhật. Chúng đều dài 10 cm, và rộng 3 cm, 4 cm và 5 cm.
3. Nó có 5 hình tam giác, mỗi cạnh của mặt dưới một hình.
4. Nhãn dài bằng chu vi hình tròn: $2 \times 3.14 \times 4 = 25.12$ cm.
:::

::: answer chk:nets-surface
1. $6 \times 5 \times 5 = 150\ \text{cm}^2$.
2. $2 \times (10 \times 5 + 10 \times 4 + 5 \times 4) = 2 \times (50 + 40 + 20) = 220\ \text{cm}^2$.
3. Mặt dưới là $4 \times 4 = 16\ \text{cm}^2$. Mỗi hình tam giác là $4 \times 3 \div 2 = 6\ \text{cm}^2$. Diện tích toàn phần là $16 + 4 \times 6 = 40\ \text{cm}^2$.
4. Mỗi mặt là $150 \div 6 = 25\ \text{cm}^2$. Vì $5 \times 5 = 25$, mỗi cạnh dài 5 cm.
:::

::: answer chk:nets-wrap
1. Mặt đáy là $10 \times 10 = 100\ \text{cm}^2$, và mỗi mặt trong bốn mặt bên là $10 \times 6 = 60\ \text{cm}^2$. Lượng bìa là $100 + 4 \times 60 = 340\ \text{cm}^2$.
2. Theo @prop:nets-tower, $4 \times 5 + 2 = 22\ \text{cm}^2$.
3. Các hình hộp là 8 nhân 1 nhân 1, 4 nhân 2 nhân 1 và 2 nhân 2 nhân 2. Diện tích toàn phần của chúng là $34$, $28$ và $24\ \text{cm}^2$. Khối lập phương 2 nhân 2 nhân 2 có diện tích toàn phần nhỏ nhất.
:::

::: solution exr:nets-count
(a) $n = 10$: $10 + 2 = 12$ mặt, $20$ đỉnh và $30$ cạnh. Kiểm tra: $12 + 20 - 30 = 2$. (b) $n = 6$: $6 + 1 = 7$ mặt, $7$ đỉnh và $12$ cạnh. Kiểm tra: $7 + 7 - 12 = 2$.
:::

::: solution exr:nets-which-fold
P, R và S gấp được thành một khối lập phương. Q thì không: hàng bốn ô của nó đi vòng quanh khối lập phương, và cả hai ô vuông ở trên hàng đều gấp lên để tạo thành mặt trên, nên chúng chồng lên nhau. T có bốn ô vuông quây quanh một điểm, nên theo @prop:nets-not-net nó không gấp được. Ở U, cho ô vuông ở giữa là mặt dưới. Ô vuông ở dưới bên trái và ô vuông ở dưới bên phải gấp thành mặt trái và mặt phải. Ô vuông ở trên bên phải treo vào mặt sau và cũng gấp về phía bên phải. Vậy U không gấp được.
:::

::: solution exr:nets-cube-area
(a) $6 \times 2 \times 2 = 24\ \text{cm}^2$. (b) $6 \times 4 \times 4 = 96\ \text{cm}^2$. (c) $6 \times 10 \times 10 = 600\ \text{cm}^2$.
:::

::: solution exr:nets-box-area
(a) $2 \times (40 + 24 + 15) = 158\ \text{cm}^2$. (b) $2 \times (100 + 20 + 20) = 280\ \text{cm}^2$. (c) $2 \times (5 + 10 + 8) = 46\ \text{m}^2$.
:::

::: solution exr:nets-opposite
A, B và C nằm trên một hàng ba ô, nên A đối diện với C. B, C và D nằm trên một hàng ba ô, nên B đối diện với D. Hai chữ cái cuối cùng, E và F, phải là một cặp, nên E đối diện với F.
:::

::: solution exr:nets-solids-area
(a) Mỗi đầu là $4 \times 3 \div 2 = 6\ \text{cm}^2$. Ba hình chữ nhật dài 10 cm, và tổng chiều rộng của chúng là $3 + 4 + 5 = 12$ cm, nên chúng tạo thành $10 \times 12 = 120\ \text{cm}^2$. Diện tích toàn phần là $2 \times 6 + 120 = 132\ \text{cm}^2$. (b) Mặt dưới là $10 \times 10 = 100\ \text{cm}^2$. Mỗi hình tam giác là $10 \times 12 \div 2 = 60\ \text{cm}^2$. Diện tích toàn phần là $100 + 4 \times 60 = 340\ \text{cm}^2$. (c) Mỗi hình chữ L là $6 \times 4 - 3 \times 2 = 18\ \text{cm}^2$. Các cạnh của hình chữ L cộng lại là $6 + 2 + 3 + 2 + 3 + 4 = 20$ cm, nên các hình chữ nhật bao quanh hình lăng trụ tạo thành $20 \times 2 = 40\ \text{cm}^2$. Diện tích toàn phần là $2 \times 18 + 40 = 76\ \text{cm}^2$.
:::

::: solution exr:nets-pyramid-parts
Mặt dưới có $n$ cạnh, và trên mỗi cạnh có một hình tam giác. Vậy có $n$ hình tam giác và mặt dưới, tức là $n + 1$ mặt. Mặt dưới có $n$ đỉnh, và có thêm một đỉnh ở trên cùng, nên có $n + 1$ đỉnh. Mặt dưới có $n$ cạnh, và từ mỗi đỉnh của mặt dưới có thêm một cạnh đi lên đỉnh trên cùng, nên có $n + n = 2 \times n$ cạnh.
:::

::: solution exr:nets-missing
(a) Mỗi mặt là $96 \div 6 = 16\ \text{cm}^2$, và $4 \times 4 = 16$, nên mỗi cạnh dài 4 cm. (b) Mặt trên và mặt dưới là $2 \times 5 \times 4 = 40\ \text{cm}^2$. Bốn mặt còn lại tạo thành $112 - 40 = 72\ \text{cm}^2$. Chúng đi vòng quanh hình hộp, một vòng dài $5 + 4 + 5 + 4 = 18$ cm, nên chiều cao là $72 \div 18 = 4$ cm.
:::

::: solution exr:nets-card
(a) $6 \times 20 \times 20 = 2400\ \text{cm}^2$. (b) Được. Tấm bìa là $80 \times 60 = 4800\ \text{cm}^2$, thừa đủ. Mỗi hình khai triển ở hàng đầu của @fig:nets-eleven dài 4 ô vuông và cao 3 ô vuông, nên nó vừa trong một hình chữ nhật 80 cm nhân 60 cm.
:::

::: solution exr:nets-tank
Mặt đáy là $2 \times 1.5 = 3\ \text{m}^2$. Hai mặt bên dài là $2 \times 2 \times 1 = 4\ \text{m}^2$, và hai mặt bên ngắn là $2 \times 1.5 \times 1 = 3\ \text{m}^2$. Vì không có nắp, Ben sơn $3 + 4 + 3 = 10\ \text{m}^2$.
:::

::: solution exr:nets-l-cubes
Bốn khối lập phương có $4 \times 6 = 24$ ô vuông. Các khối chạm nhau ở 3 chỗ, và mỗi chỗ che mất 2 ô vuông. Mặt ngoài có $24 - 6 = 18$ ô vuông, nên diện tích toàn phần là $18\ \text{cm}^2$.
:::

::: solution exr:nets-double
Khối lập phương nhỏ có $6 \times 2 \times 2 = 24\ \text{cm}^2$, và khối lập phương lớn có $6 \times 4 \times 4 = 96\ \text{cm}^2$. Diện tích này lớn gấp 4 lần. Mỗi mặt của khối lập phương lớn dài gấp 2 lần và rộng gấp 2 lần, nên diện tích của nó lớn gấp $2 \times 2 = 4$ lần. Cả sáu mặt đều lớn lên theo cùng một cách.
:::

::: hint exr:nets-24
Hãy liệt kê các hình hộp theo các cạnh của chúng: 1 nhân 1 nhân 24, 1 nhân 2 nhân 12, và cứ thế. Tích của ba cạnh phải bằng 24.
:::

::: solution exr:nets-24
Các hình hộp là 1 nhân 1 nhân 24 ($98\ \text{cm}^2$), 1 nhân 2 nhân 12 ($76\ \text{cm}^2$) và 1 nhân 3 nhân 8 ($70\ \text{cm}^2$). Các hình còn lại là 1 nhân 4 nhân 6 ($68\ \text{cm}^2$), 2 nhân 2 nhân 6 ($56\ \text{cm}^2$) và 2 nhân 3 nhân 4 ($52\ \text{cm}^2$). Hình hộp 2 nhân 3 nhân 4 có diện tích toàn phần nhỏ nhất, và hàng 1 nhân 1 nhân 24 có diện tích toàn phần lớn nhất.
:::

::: hint exr:nets-painted-4
Hãy nhìn các đỉnh, các cạnh, các mặt và phần bên trong của khối lập phương lớn, như ở @ex:nets-painted. Bây giờ mỗi cạnh có 2 khối lập phương nhỏ ở giữa.
:::

::: solution exr:nets-painted-4
8 khối lập phương ở các đỉnh có sơn trên 3 mặt. Mỗi cạnh trong 12 cạnh có 2 khối ở giữa, có sơn trên 2 mặt: $12 \times 2 = 24$. Mỗi mặt trong 6 mặt có $2 \times 2 = 4$ khối ở giữa, có sơn trên 1 mặt: $6 \times 4 = 24$. Bên trong có một khối lập phương gồm $2 \times 2 \times 2 = 8$ khối không có sơn. Kiểm tra: $8 + 24 + 24 + 8 = 64$.
:::

::: hint exr:nets-seven-cuts
Mỗi cạnh của khối lập phương hoặc bị cắt, hoặc được giữ lại làm một chỗ nối của hình khai triển. Một hình khai triển gồm sáu ô vuông có bao nhiêu chỗ nối?
:::

::: solution exr:nets-seven-cuts
Hãy đặt hình khai triển xuống từng ô vuông một. Mỗi ô vuông mới nối với các ô đã đặt xuống dọc theo một cạnh. Nếu nó nối với chúng dọc theo hai cạnh, các ô vuông sẽ tạo thành một vòng kín, và với chỉ sáu ô vuông thì một vòng kín là bốn ô vuông quây quanh một điểm. Theo @prop:nets-not-net, điều này không thể xảy ra trong một hình khai triển. Vậy 5 ô vuông sau ô đầu tiên cho 5 chỗ nối. Mỗi cạnh trong $12 - 5 = 7$ cạnh còn lại của khối lập phương phải bị cắt.
:::
