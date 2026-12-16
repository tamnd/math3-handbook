---
title: "Gói quà, sơn và xếp chồng"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/05-nets-wrap-and-paint.md
source_hash: "448b65a7"
translator: agent
reviewed_by: ""
---


Diện tích toàn phần cho bạn biết cần bao nhiêu giấy để gói một món quà, bao nhiêu sơn để phủ một bức tường, và bao nhiêu bìa để làm một cái hộp. Trong mục này, bạn giải những bài toán như vậy. Trước khi cộng, hãy luôn hỏi xem bạn cần những mặt nào.

## Không phải mặt nào cũng cần

Đôi khi một bài toán chỉ dùng một vài mặt. Một cái hộp không có nắp có năm mặt. Một căn phòng có tường, sàn và trần, nhưng ta không sơn sàn.

::: example ex:nets-no-lid (Một cái hộp không có nắp)
Một cái hộp không có nắp dài 20 cm, rộng 10 cm và cao 5 cm. Mặt đáy là $20 \times 10 = 200\ \text{cm}^2$. Mặt trước và mặt sau là $2 \times 20 \times 5 = 200\ \text{cm}^2$. Hai đầu là $2 \times 10 \times 5 = 100\ \text{cm}^2$. Bìa để làm cái hộp là $200 + 200 + 100 = 500\ \text{cm}^2$.
:::

Một căn phòng cũng là một hình hộp. @fig:nets-room cho thấy hình khai triển của một căn phòng.

::: figure fig:nets-room {fig=s7-nets-room width=0.55}
Hình khai triển của một căn phòng dài 5 m, rộng 4 m và cao 2.5 m. Sàn nằm ở giữa, và bốn bức tường gấp lên quanh nó. Trần treo vào bức tường phía sau. Một bức tường có một cửa ra vào cao 2 m và rộng 1 m, và một bức tường khác có một cửa sổ rộng 1.5 m và cao 1 m.
:::

::: example ex:nets-room (Sơn một căn phòng)
Ben muốn sơn bốn bức tường và trần của căn phòng ở @fig:nets-room, nhưng không sơn cửa ra vào, cửa sổ hay sàn. Mỗi bức tường dài là $5 \times 2.5 = 12.5\ \text{m}^2$, và mỗi bức tường ngắn là $4 \times 2.5 = 10\ \text{m}^2$. Bốn bức tường là $2 \times 12.5 + 2 \times 10 = 45\ \text{m}^2$. Trần là $5 \times 4 = 20\ \text{m}^2$. Trừ đi cửa ra vào, $2 \times 1 = 2\ \text{m}^2$, và cửa sổ, $1.5 \times 1 = 1.5\ \text{m}^2$. Ben sơn $45 + 20 - 2 - 1.5 = 61.5\ \text{m}^2$. Một thùng sơn phủ được $10\ \text{m}^2$, nên 6 thùng là không đủ. Bạn ấy cần 7 thùng.
:::

## Gói một món quà

Giấy gói quà phải phủ hết mọi mặt, và thêm một chút nữa để các mép chồng lên nhau. Trước tiên hãy tìm diện tích toàn phần. Đó là lượng giấy ít nhất mà bạn có thể dùng.

::: example ex:nets-present (Một món quà)
Một món quà là một hình hộp dài 30 cm, rộng 20 cm và cao 10 cm. Theo @prop:nets-box-surface, diện tích toàn phần của nó là $2 \times (600 + 300 + 200) = 2 \times 1100 = 2200\ \text{cm}^2$. Một tờ giấy 50 cm nhân 40 cm có diện tích $2000\ \text{cm}^2$. Diện tích này nhỏ hơn diện tích toàn phần, nên tờ giấy không thể phủ kín cái hộp.
:::

## Mười hai khối lập phương trong những hình hộp khác nhau

Kim có 12 khối lập phương có cạnh 1 cm. Bạn ấy xếp thành bốn hình hộp khác nhau, mỗi hình dùng hết 12 khối lập phương, như ở @fig:nets-twelve. Mọi hình hộp đều có cùng thể tích, 12 khối lập phương. Chúng có cùng diện tích toàn phần không?

::: figure fig:nets-twelve {fig=s7-nets-twelve width=1}
Bốn hình hộp, mỗi hình gồm 12 khối lập phương có cạnh 1 cm. (a) 12 nhân 1 nhân 1. (b) 6 nhân 2 nhân 1. (c) 4 nhân 3 nhân 1. (d) 3 nhân 2 nhân 2.
:::

::: example ex:nets-twelve (So sánh các hình hộp)
Dùng @prop:nets-box-surface cho từng hình hộp.

- (a) $2 \times (12 + 12 + 1) = 50\ \text{cm}^2$.
- (b) $2 \times (12 + 6 + 2) = 40\ \text{cm}^2$.
- (c) $2 \times (12 + 4 + 3) = 38\ \text{cm}^2$.
- (d) $2 \times (6 + 6 + 4) = 32\ \text{cm}^2$.

Các hình hộp đều có cùng thể tích, nhưng diện tích toàn phần của chúng khác nhau. Hình hộp dài và mảnh có diện tích toàn phần lớn nhất. Hình hộp gần với khối lập phương nhất có diện tích toàn phần nhỏ nhất.
:::

## Dán các khối lập phương lại với nhau

Dán hai khối lập phương lại với nhau, mặt áp vào mặt. Mỗi khối lập phương có 6 mặt, tổng cộng là 12. Nhưng hai mặt chạm nhau bây giờ nằm ở bên trong, nên khối hình mới có $12 - 2 = 10$ mặt ở bên ngoài.

::: proposition prop:nets-tower (Một hàng khối lập phương)
Một hàng $n$ khối lập phương, dán với nhau mặt áp vào mặt, có $4 \times n + 2$ ô vuông ở mặt ngoài.
:::

::: proof (Vì sao lại như vậy)
$n$ khối lập phương có $6 \times n$ ô vuông. Trong một hàng $n$ khối lập phương có $n - 1$ chỗ hai khối chạm nhau, và mỗi chỗ che mất 2 ô vuông. Vậy mặt ngoài có $6 \times n - 2 \times (n - 1) = 6 \times n - 2 \times n + 2 = 4 \times n + 2$ ô vuông.
:::

Với 12 khối lập phương trên một hàng, công thức này cho $4 \times 12 + 2 = 50$, cùng đáp số với hình hộp (a) ở @fig:nets-twelve.

## Khối lập phương được sơn

Hãy làm một khối lập phương lớn từ 27 khối lập phương nhỏ, mỗi cạnh 3 khối, như ở @fig:nets-cube-grid. Sơn mặt ngoài của khối lập phương lớn. Rồi tháo nó ra. Có bao nhiêu khối lập phương nhỏ có sơn trên 3 mặt, trên 2 mặt, trên 1 mặt, hay không có mặt nào được sơn?

::: example ex:nets-painted (Đếm các mặt được sơn)
Một khối lập phương nhỏ ở một đỉnh của khối lập phương lớn có sơn trên 3 mặt. Có 8 đỉnh, nên có 8 khối. Một khối lập phương nhỏ ở giữa một cạnh có sơn trên 2 mặt. Có 12 cạnh, nên có 12 khối. Một khối lập phương nhỏ ở giữa một mặt có sơn trên 1 mặt. Có 6 mặt, nên có 6 khối. Một khối nằm ở chính giữa, không có sơn. Kiểm tra: $8 + 12 + 6 + 1 = 27$. Số mặt được sơn cộng lại là $8 \times 3 + 12 \times 2 + 6 \times 1 = 54$, đúng bằng diện tích toàn phần của khối lập phương lớn tính theo ô vuông.
:::

::: check chk:nets-wrap
1. Một cái hộp không có nắp dài 10 cm, rộng 10 cm và cao 6 cm. Nó dùng bao nhiêu bìa?
2. Tìm diện tích toàn phần của một hàng 5 khối lập phương có cạnh 1 cm.
3. Kim có 8 khối lập phương có cạnh 1 cm. Hình hộp nào làm từ cả 8 khối lập phương có diện tích toàn phần nhỏ nhất? Hãy tìm nó.
:::
