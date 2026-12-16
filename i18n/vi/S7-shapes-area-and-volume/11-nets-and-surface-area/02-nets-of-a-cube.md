---
title: "Hình khai triển của khối lập phương"
source: content/S7-shapes-area-and-volume/11-nets-and-surface-area/02-nets-of-a-cube.md
source_hash: "7c9f4d15"
translator: agent
reviewed_by: ""
---


Hãy cắt một cái hộp hình lập phương dọc theo một vài cạnh của nó và mở nó ra phẳng. Bạn được sáu hình vuông dính liền với nhau. Trong mục này, bạn học xem những hình nào gồm sáu ô vuông thì gấp lại được thành một khối lập phương.

## Mở một khối lập phương

Một hình phẳng gấp lại được thành một khối hình, không có chỗ hở và không có chỗ chồng lên nhau, là một **hình khai triển** của khối hình đó. @fig:nets-fold (a) cho thấy một hình khai triển của khối lập phương. Nó trông giống một hình chữ thập. Ô vuông ở giữa là mặt dưới của khối lập phương. Gấp bốn ô vuông xung quanh nó lên, chúng tạo thành mặt trước, mặt sau, mặt trái và mặt phải. Ô vuông cuối cùng gấp lên trên để tạo thành mặt trên.

::: figure fig:nets-fold {fig=s7-nets-fold width=0.65}
(a) Một hình khai triển của khối lập phương có dạng chữ thập. Mỗi ô vuông có ghi tên mặt mà nó tạo thành. (b) Khối lập phương sau khi bạn gấp lại. Bạn nhìn thấy mặt trên, mặt trước và mặt phải.
:::

Hình khai triển có 6 ô vuông, mỗi mặt của khối lập phương một ô. Khi bạn gấp nó lại, hai cạnh của hình khai triển gặp nhau để tạo thành một cạnh của khối lập phương. Ở @fig:nets-fold (a), hình khai triển có 5 cạnh ở bên trong, nơi hai ô vuông nối với nhau, và 14 cạnh quanh viền ngoài. 14 cạnh viền ngoài ghép thành từng cặp để tạo ra 7 cạnh của khối lập phương, và $5 + 7 = 12$.

## Gấp trong đầu

Bạn có thể thử một hình mà không cần kéo. Chọn một ô vuông làm mặt dưới. Rồi gấp các ô vuông khác lên, từng ô một, và nói mỗi ô tạo thành mặt nào. Nếu hai ô vuông cùng muốn tạo thành một mặt, thì hình đó không phải là hình khai triển. Hai điều sau giúp việc thử nhanh hơn.

::: proposition prop:nets-opposite (Các mặt đối diện trong một hình khai triển)
Trong một hình khai triển của khối lập phương, lấy ba ô vuông nằm trên một hàng thẳng. Ô thứ nhất và ô thứ ba tạo thành hai mặt đối diện của khối lập phương.
:::

::: proof (Vì sao lại như vậy)
Cho ô vuông ở giữa là mặt dưới của khối lập phương. Ô thứ nhất gấp lên dọc theo một cạnh của mặt dưới và tạo thành một mặt bên. Ô thứ ba gấp lên dọc theo cạnh đối diện của mặt dưới. Vậy nó tạo thành mặt bên ở phía bên kia, đối diện với ô thứ nhất.
:::

::: proposition prop:nets-not-net (Hai kiểu hình không bao giờ gấp được)
Một hình gồm sáu ô vuông không phải là hình khai triển của khối lập phương khi nó có năm ô vuông trên một hàng thẳng, hoặc bốn ô vuông quây quanh một điểm.
:::

::: proof (Vì sao lại như vậy)
Lấy năm ô vuông trên một hàng. Theo @prop:nets-opposite, ô thứ nhất và ô thứ ba tạo thành hai mặt đối diện. Ô thứ ba và ô thứ năm cũng tạo thành hai mặt đối diện. Vậy ô thứ nhất và ô thứ năm tạo thành cùng một mặt, và chúng chồng lên nhau. Bây giờ lấy bốn ô vuông quây quanh một điểm. Tại một đỉnh của khối lập phương chỉ có ba mặt gặp nhau, nên bốn ô vuông không thể gấp quanh một đỉnh. Hai trong số chúng chồng lên nhau.
:::

::: example ex:nets-test (Thử một hình)
Hãy nhìn hình (b) của @fig:nets-not. Nó là một hàng bốn ô vuông, có một ô vuông ở trên ô thứ nhất và một ô vuông ở dưới ô thứ ba. Cho ô thứ hai của hàng là mặt dưới. Ô thứ nhất và ô thứ ba gấp lên để tạo thành mặt trái và mặt phải. Ô thứ tư nằm trên một hàng ba ô cùng với mặt dưới, nên theo @prop:nets-opposite nó tạo thành mặt trên. Ô vuông ở trên ô thứ nhất treo vào mặt trái và gấp vòng lại để tạo thành mặt sau. Ô vuông ở dưới ô thứ ba treo vào mặt phải và gấp vòng lại để tạo thành mặt trước. Cả sáu mặt đều khác nhau, nên hình đó là một hình khai triển.
:::

## Những mặt nào đối diện nhau?

Các số trên một con xúc xắc nằm trên một khối lập phương. Các số trên hai mặt đối diện luôn có tổng bằng 7: 1 đối diện 6, 2 đối diện 5, và 3 đối diện 4. Hãy nhìn @fig:nets-dice. Các hình khai triển có ghi một vài số. Hãy dùng @prop:nets-opposite để tìm các số còn thiếu.

::: figure fig:nets-dice {fig=s7-nets-dice width=0.7}
Hai hình khai triển của một con xúc xắc. (a) Một hình chữ thập có ghi các số 1, 2 và 3. (b) Một hàng bốn ô có một ô vuông ở trên ô thứ hai và một ô vuông ở dưới ô thứ ba, có ghi các số 1, 2 và 4. Các ô vuông khác để trống.
:::

::: example ex:nets-dice (Hoàn thành con xúc xắc)
Ở hình khai triển (a), số 1 nằm ở đầu trên của hàng dài. Ô vuông cách nó hai ô ở phía dưới nằm trên một hàng ba ô cùng với nó, nên ô đó đối diện với số 1 và ghi 6. Số 2 nằm ở đầu trái của hàng ngắn, nên đầu phải đối diện với nó và ghi 5. Số 3 nằm ở đầu dưới của hàng dài. Ô vuông ở giữa chữ thập cách nó hai ô ở phía trên, nên ô đó ghi 4. Ở hình khai triển (b), số 1 và số 4 nằm trên hàng dài, và các ô vuông cách chúng hai ô về bên phải là đối diện với chúng. Các ô này ghi 6 và 3. Còn lại hai ô vuông, ô số 2 và ô vuông ở dưới hàng. Chúng phải là cặp mặt đối diện cuối cùng, nên ô vuông cuối cùng ghi 5.
:::

## Tất cả các hình khai triển của khối lập phương

Có 35 hình khác nhau gồm sáu ô vuông ghép cạnh với cạnh. Ta coi một hình khi xoay đi hay lật lại vẫn là cùng một hình. Chỉ có 11 trong 35 hình đó là hình khai triển của khối lập phương. @fig:nets-eleven cho thấy tất cả 11 hình.

::: figure fig:nets-eleven {fig=s7-nets-eleven width=1}
11 hình khai triển của khối lập phương. Ở hàng đầu có sáu hình khai triển có một hàng bốn ô vuông. Ở hàng thứ hai có ba hình khai triển có một hàng ba ô vuông ở giữa, một hình khai triển có hai hàng ba ô, và một hình khai triển có ba hàng hai ô.
:::

Hãy nhìn các hình khai triển ở hàng đầu. Mỗi hình có một hàng bốn ô vuông, chúng đi vòng quanh khối lập phương thành mặt trước, mặt phải, mặt sau và mặt trái. Một ô vuông nằm ở trên hàng và một ô nằm ở dưới hàng, thành mặt trên và mặt dưới. Có 6 cách đặt chúng.

::: figure fig:nets-not {fig=s7-nets-not width=0.85}
Bốn hình gồm sáu ô vuông. (a) Hai hàng ba ô. (b) Một hàng bốn ô có một ô vuông ở trên ô thứ nhất và một ô vuông ở dưới ô thứ ba. (c) Một hàng năm ô có một ô vuông ở trên. (d) Một hàng bốn ô có hai ô vuông ở trên, nằm cạnh nhau.
:::

::: pitfall pit:nets-six-is-not-enough (Sáu ô vuông là chưa đủ)
Mọi hình khai triển của khối lập phương đều có sáu ô vuông, nhưng không phải hình nào gồm sáu ô vuông cũng là hình khai triển. Hãy nhìn @fig:nets-not. Hình (a) có bốn ô vuông quây quanh một điểm, và hình (c) có năm ô vuông trên một hàng, nên theo @prop:nets-not-net chúng không gấp được. Hình (d) cũng có bốn ô vuông quây quanh một điểm. Chỉ có hình (b) là hình khai triển.
:::

::: check chk:nets-cube
1. Một hình khai triển của khối lập phương là một hàng bốn ô vuông, có một ô vuông ở trên ô thứ nhất và một ô vuông ở dưới ô cuối cùng. Nó có gấp được thành một khối lập phương không? Ô vuông nào đối diện với ô thứ nhất của hàng?
2. Một hàng sáu ô vuông có phải là hình khai triển của khối lập phương không? Hãy nói vì sao.
3. Một hình khai triển của khối lập phương phải có bao nhiêu ô vuông? Có bao nhiêu cạnh của khối lập phương nằm bên trong hình khai triển, nơi hai ô vuông nối với nhau?
:::
