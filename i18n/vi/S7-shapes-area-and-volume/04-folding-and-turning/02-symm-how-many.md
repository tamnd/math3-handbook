---
title: Có bao nhiêu trục?
source: content/S7-shapes-area-and-volume/04-folding-and-turning/02-symm-how-many.md
source_hash: "68cf03db"
translator: agent
reviewed_by: ""
---

Có hình không có trục đối xứng nào, có hình có một trục, và có hình có nhiều trục. Trong bài này, bạn đếm các trục đối xứng của những hình mà bạn đã biết.

## Hình chữ nhật, hình vuông và hình tam giác

Cắt một [[rectangle|hình chữ nhật]] bằng giấy và gấp nó. Một nếp gấp đặt hai cạnh ngắn chồng lên nhau là một trục đối xứng. Một nếp gấp đặt hai cạnh dài chồng lên nhau là trục thứ hai. @fig:symm-shapes-lines cho thấy hai trục này và các trục của bốn hình khác.

::: figure fig:symm-shapes-lines {fig=s7-symm-shapes-lines width=1.0}
Các trục đối xứng của một hình chữ nhật, một [[square|hình vuông]], một tam giác đều, một tam giác cân và một tam giác thường.
:::

Hình vuông có hai trục của hình chữ nhật, và thêm hai trục nữa: các nếp gấp từ góc này sang góc kia. Tam giác đều có ba trục. Mỗi trục đi từ một đỉnh tới điểm giữa của cạnh đối diện. Tam giác cân có một trục, nằm giữa hai cạnh bằng nhau của nó. Tam giác thường không có trục đối xứng nào. Ba cạnh của nó có ba độ dài khác nhau, nên không nếp gấp nào đặt được một cạnh lên một cạnh dài bằng nó.

::: pitfall pit:symm-diagonal (Đường chéo của hình chữ nhật)
Lan nói: “Đường thẳng nối hai góc đối nhau chia hình chữ nhật thành hai hình tam giác bằng nhau. Vậy nó là một trục đối xứng.” Hãy gấp hình chữ nhật theo đường này và nhìn @fig:symm-rect-diagonal. Góc B rơi xuống $B'$, ở bên ngoài hình chữ nhật. Hai hình tam giác có cùng kích thước và hình dạng, nhưng nếp gấp không đặt tam giác này lên tam giác kia. Vậy đường thẳng đó không phải là trục đối xứng. Một hình chữ nhật không phải hình vuông chỉ có hai trục đối xứng.
:::

::: figure fig:symm-rect-diagonal {fig=s7-symm-rect-diagonal width=0.45}
Gấp hình chữ nhật ABCD theo AC. Góc B rơi xuống $B'$, ở phía trên cạnh DC, nên hai nửa không khớp nhau.
:::

Có một cách thứ hai để thấy điều này. Theo @prop:symm-point-image, B và ảnh của nó được nối bằng một đoạn thẳng vuông góc với nếp gấp. Nếu B rơi xuống D, đoạn thẳng BD phải vuông góc với AC. Trong một hình chữ nhật không phải hình vuông, BD không vuông góc với AC, nên B không thể rơi xuống D.

## Đa giác đều

Ở Chương 3, bạn đã gặp các đa giác đều. Mọi cạnh của chúng dài bằng nhau, và mọi góc của chúng bằng nhau. Hãy nhìn @fig:symm-regular. Ngũ giác đều có 5 trục đối xứng. Lục giác đều có 6 trục. Hình vuông, một đa giác đều có 4 cạnh, có 4 trục. Tam giác đều có 3 trục. Có quy luật nào không?

::: figure fig:symm-regular {fig=s7-symm-regular width=1.0}
(a) Một ngũ giác đều: 5 trục. (b) Một lục giác đều: 6 trục. (c) Một [[circle|hình tròn]]: mọi đường thẳng đi qua tâm đều là trục đối xứng.
:::

::: proposition prop:symm-regular (Các trục của một đa giác đều)
Một đa giác đều có $n$ cạnh có đúng $n$ trục đối xứng.
:::

::: proof (Vì sao điều này đúng)
Trước hết ta tìm $n$ trục. Khi $n$ lẻ, như với ngũ giác, mỗi trục đi từ một đỉnh tới điểm giữa của cạnh đối diện. Có $n$ đỉnh, nên có $n$ trục. Khi $n$ chẵn, như với lục giác, một nửa số trục nối hai đỉnh đối nhau, và một nửa nối điểm giữa của hai cạnh đối nhau. Như vậy có $n \div 2 + n \div 2 = n$ trục.

Bây giờ ta chỉ ra rằng không có thêm trục nào. Chọn một đỉnh và gọi nó là A. Một nếp gấp làm hình khớp với chính nó đặt mỗi đỉnh lên một đỉnh. Vậy nó đặt A lên một trong $n$ đỉnh. Nếu A rơi xuống một đỉnh khác B, nếp gấp là đường thẳng đi qua điểm giữa của AB và vuông góc với AB, theo @prop:symm-point-image. Nếu A ở nguyên chỗ, hai đỉnh kề với nó đổi chỗ cho nhau. Chúng cũng không thể ở nguyên chỗ, vì khi đó nếp gấp sẽ nằm dọc theo một cạnh, và cả hình sẽ nằm về một phía của nếp gấp. Vậy nếp gấp là đường thẳng đi qua điểm giữa của đoạn thẳng nối hai đỉnh kề đó và vuông góc với đoạn ấy. Trong cả hai trường hợp, mỗi đỉnh mà A có thể rơi xuống cho nhiều nhất một nếp gấp. Có $n$ đỉnh, nên có nhiều nhất $n$ nếp gấp.
:::

Hình tròn không phải là đa giác, vì nó không có cạnh và không có đỉnh. Nhưng mọi điểm trên đường viền của nó đều cách tâm một khoảng như nhau. Gấp đôi một hình tròn bằng giấy, mép trùng mép. Nếp gấp luôn đi qua tâm, và nó luôn là một trục đối xứng. Vậy hình tròn có nhiều trục đối xứng đến mức ta không đếm hết được.

## Chữ cái

Một số chữ cái in hoa là hình đối xứng, khi ta viết chúng theo kiểu đơn giản. Trong @fig:symm-letters, A, T và M có một trục đối xứng thẳng đứng. E có một trục nằm ngang. H và X có cả hai. N, Z và F không có trục đối xứng nào.

::: figure fig:symm-letters {fig=s7-symm-letters width=1.0}
Các chữ cái in hoa và trục đối xứng của chúng. N, Z và F không có trục nào.
:::

::: example ex:symm-words (Những từ có trục đối xứng)
Từ Ô TÔ có một trục thẳng đứng đi qua giữa chữ T. Mỗi chữ cái của nửa bên trái có ảnh qua gương của nó ở nửa bên phải. Từ CHO, viết thành một cột với C ở trên H và H ở trên O, có một trục nằm ngang đi qua mỗi chữ cái, vì mỗi chữ C, H và O đều có một trục nằm ngang. Hãy thử tìm thêm những từ có trục đối xứng.
:::

::: check chk:symm-count
1. Một bát giác đều có bao nhiêu trục đối xứng? Hãy mô tả chúng nằm ở đâu.
2. Một hình thoi không phải hình vuông có hai trục đối xứng. Chúng nằm ở đâu?
3. Những chữ cái nào trong tên của bạn có trục đối xứng? Hãy vẽ chúng.
:::
