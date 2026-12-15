---
title: Gấp và so khớp
source: content/S7-shapes-area-and-volume/04-folding-and-turning/01-symm-fold.md
source_hash: "f66c443c"
translator: agent
reviewed_by: ""
---

Con bướm của Kim có hai nửa khớp nhau. Trong bài này, bạn học một cách thử điều đó: gấp hình lại và nhìn. Bạn cũng thấy mỗi điểm của một nửa đi tới đâu trên nửa kia.

## Phép thử gấp

Vẽ một hình lên một mẩu giấy và cắt nó ra. Gấp nó theo một đường thẳng, sao cho một phần nằm lên phần kia. Rồi giơ hình đã gấp lên chỗ sáng.

- Nếu hai phần khớp nhau hoàn toàn, không có mẩu giấy nào thò ra ở bên nào, thì nếp gấp là một **trục đối xứng** của hình. Hình trái tim trong @fig:symm-fold-test (a) là một ví dụ.
- Nếu có giấy thò ra, nếp gấp không phải là trục đối xứng.

Một hình có ít nhất một trục đối xứng là hình **đối xứng**. Trục đối xứng chia hình thành hai nửa cùng kích thước và cùng hình dạng. Một nửa là ảnh qua gương của nửa kia.

::: figure fig:symm-fold-test {fig=s7-symm-fold-test width=0.8}
(a) Nếp gấp dọc chính giữa hình trái tim là một trục đối xứng. (b) Nếp gấp dọc chính giữa chữ L thì không phải: ảnh của phần bên phải, vẽ bằng nét đứt, không nằm lên phần bên trái.
:::

Trong @fig:symm-fold-test và trong mọi hình vẽ của chương này, trục đối xứng được vẽ bằng một đường gạch chấm. Hãy nhìn hình chữ L ở (b). Nếp gấp đi qua giữa hình, từ trên xuống dưới. Nhưng khi ta gấp, chân của chữ L thò ra bên trái và phần cao thò ra bên phải. Một đường thẳng đi qua giữa một hình không phải lúc nào cũng là trục đối xứng.

::: example ex:symm-cut-out (Cắt một hình đối xứng)
Gấp đôi một tờ giấy. Vẽ nửa hình trái tim lên tờ giấy đã gấp, với phần giữa của trái tim nằm trên nếp gấp. Cắt theo nét vẽ qua cả hai lớp giấy. Mở tờ giấy ra. Bạn được cả một hình trái tim, và nếp gấp là một trục đối xứng, vì hai nửa đã được cắt cùng nhau. Người ta cắt búp bê giấy, ngôi sao và mặt nạ theo cách này.
:::

## Phép thử gương

Một cái gương nhỏ cho ta phép thử thứ hai. Dựng gương thẳng đứng trên trang giấy, dọc theo đường thẳng mà bạn muốn thử. Nhìn vào gương từ một bên. Bạn thấy một nửa của hình và ảnh của nó trong gương. Nếu hình bạn thấy giống hệt cả hình, đường thẳng đó là một trục đối xứng. Phép thử này hợp với các hình trong sách, những hình mà ta không gấp được.

::: check chk:symm-fold
1. Gấp một tờ giấy A4 sao cho hai cạnh ngắn chạm nhau. Nếp gấp có phải là trục đối xứng của tờ giấy không? Hãy tìm một nếp gấp thứ hai cũng là trục đối xứng.
2. Viết chữ A in hoa thật to lên một mẩu giấy. Bạn có thể gấp nó ở đâu để hai nửa khớp nhau?
3. Ben nói: “Một đường thẳng đi qua giữa một hình luôn là trục đối xứng.” Hãy nhìn chữ L trong @fig:symm-fold-test. Ben có đúng không?
:::

## Một điểm đi tới đâu?

Khi ta gấp theo một trục đối xứng, mỗi điểm của một nửa rơi đúng lên một điểm của nửa kia. Ta gọi điểm này là ảnh của nó. Trên con bướm, mỗi chấm sơn đã in ảnh của nó lên cánh kia. @fig:symm-point-image cho thấy một hình tam giác ABC và ảnh $A'B'C'$ của nó. Ta đọc $A'$ là “A phẩy”. Đó là điểm mà A rơi xuống.

::: figure fig:symm-point-image {fig=s7-symm-point-image width=0.6}
Một hình tam giác và ảnh qua gương của nó. [[line-segment|Đoạn thẳng]] từ A tới ảnh $A'$ của nó cắt trục đối xứng tại M, theo một góc vuông. Các dấu gạch cho thấy AM và $MA'$ dài bằng nhau.
:::

Nối A với $A'$ và đo. Làm như vậy với B và $B'$, và với C và $C'$. Lần nào bạn cũng thấy cùng hai điều.

::: proposition prop:symm-point-image (Một điểm và ảnh của nó)
Gấp theo một đường thẳng, và cho một điểm A rơi xuống điểm $A'$. Khi đó A và $A'$ cách đường thẳng một khoảng như nhau, ở hai phía của nó. Đoạn thẳng $AA'$ [[perpendicular|vuông góc]] với đường thẳng.
:::

::: proof (Vì sao điều này đúng)
Cho đoạn thẳng $AA'$ cắt đường thẳng tại điểm M. M nằm trên nếp gấp, nên nếp gấp không làm nó di chuyển. Khi ta gấp, A rơi xuống $A'$ còn M vẫn ở nguyên chỗ. Vậy đoạn thẳng MA nằm lên đoạn thẳng $MA'$, và hai đoạn dài bằng nhau. Góc giữa MA và đường thẳng cũng nằm lên góc giữa $MA'$ và đường thẳng, nên hai góc này bằng nhau. Đặt cạnh nhau, hai góc tạo thành một góc bẹt. Hai góc bằng nhau tạo thành một góc bẹt là các góc vuông. Đây cũng chính là lý do khiến góc của ê ke giấy của bạn là góc vuông ở Chương 1.
:::

Điều này cho ta một cách vẽ ảnh của một điểm mà không cần gấp. Từ điểm đó, vẽ một đoạn thẳng tới đường thẳng theo một góc vuông. Đo nó. Kéo dài qua đường thẳng thêm một đoạn như thế ở phía bên kia. Đầu mút của đoạn thẳng là ảnh. Các điểm nằm trên trục đối xứng không di chuyển: mỗi điểm đó là ảnh của chính nó.

::: example ex:symm-image-point (Vẽ một ảnh)
Một điểm P cách một đường thẳng 3 cm, ở bên trái. Ảnh của nó ở đâu? Đặt ê ke lên đường thẳng và vẽ một đoạn thẳng từ P tới đường thẳng theo một góc vuông. Đoạn đó dài 3 cm. Kéo dài nó thêm 3 cm ở phía bên phải đường thẳng. Đầu mút mới là ảnh $P'$. Đoạn thẳng $PP'$ dài 6 cm, và đường thẳng cắt nó ở chính giữa.
:::

::: check chk:symm-image
1. Một điểm cách trục đối xứng 25 mm. Ảnh của nó cách điểm đó bao xa?
2. Vẽ một đường thẳng và một hình tam giác ở một phía của nó. Vẽ ảnh của hình tam giác bằng thước kẻ và ê ke. Kiểm tra hình vẽ của bạn bằng một cái gương.
3. Ảnh của một điểm nằm trên trục đối xứng ở đâu?
:::
