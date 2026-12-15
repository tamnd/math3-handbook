---
title: Đi hết một vòng
source: content/S7-shapes-area-and-volume/05-perimeter/01-perim-around.md
source_hash: "543d30f4"
translator: agent
reviewed_by: ""
---

Đặt ngón tay lên một góc của trang sách này. Di ngón tay dọc theo mép trang, đi hết một vòng, cho tới khi nó quay về góc đó. Ngón tay của bạn đã đi dọc theo bốn cạnh của trang sách. Độ dài của đường đi đó là chu vi của trang sách.

## Độ dài quanh một hình

**Chu vi** của một hình phẳng là độ dài đường viền của nó, đi hết một vòng. Để tìm chu vi, hãy bắt đầu tại một điểm trên đường viền, đi quanh hình một lần, và quay về chỗ xuất phát. Độ dài của đường đi là chu vi.

Chu vi là một [[length|độ dài]]. Vì thế ta đo nó bằng xăng-ti-mét, bằng mét hoặc bằng mi-li-mét, như mọi độ dài khác. Từ tiếng Anh “perimeter” đến từ tiếng Hy Lạp: “peri” nghĩa là “quanh” và “meter” nghĩa là “đo”.

Khi hình là một [[polygon|đa giác]], đường viền của nó gồm các cạnh thẳng. Khi đó đường đi quanh hình đi dọc theo mỗi cạnh một lần. Vậy chu vi của một đa giác là tổng độ dài các cạnh của nó.

@fig:perim-walk cho thấy một chú kiến bò quanh hai hình. Nó bắt đầu ở dấu chấm và bò theo các mũi tên.

::: figure fig:perim-walk {fig=s7-perim-walk width=0.85}
Một chú kiến bò quanh hai hình, từ dấu chấm và theo các mũi tên. (a) Một hình tam giác có các cạnh 4 cm, 5 cm và 3 cm. (b) Một hình ngôi nhà có các cạnh 4 cm, 2 cm, 2.5 cm, 2.5 cm và 2 cm.
:::

::: example ex:perim-triangle (Quanh một hình tam giác)
Hình tam giác trong @fig:perim-walk có các cạnh 4 cm, 5 cm và 3 cm. Chú kiến bò 4 cm dọc cạnh đáy, rồi 5 cm dọc cạnh dài, rồi 3 cm xuống chỗ xuất phát. Vậy chu vi là $4 + 5 + 3 = 12$ cm.
:::

::: example ex:perim-house (Quanh một ngôi nhà)
Hình ngôi nhà có năm cạnh: 4 cm, 2 cm, 2.5 cm, 2.5 cm và 2 cm. Hãy cộng chúng theo thứ tự của đường đi. Hai cạnh mái nhà mỗi cạnh dài 2.5 cm, cộng lại được 5 cm, và ba cạnh còn lại cộng lại được $4 + 2 + 2 = 8$ cm. Vậy chu vi là $5 + 8 = 13$ cm.
:::

::: pitfall pit:perim-forgot-side (Bỏ sót một cạnh)
Lan tìm chu vi của hình ngôi nhà. Bạn ấy cộng $4 + 2 + 2.5 + 2.5 = 11$ cm. Bạn ấy quên cạnh bên trái dài 2 cm, vì bạn ấy không đánh dấu chỗ xuất phát. Hãy đặt một dấu chấm ở chỗ xuất phát, như chú kiến. Đánh dấu mỗi cạnh khi bạn cộng nó, và dừng lại khi bạn quay về dấu chấm. Chu vi là 13 cm.
:::

## Hình cong và một sợi dây

Một chiếc lá không có cạnh thẳng, nên bạn không thể dùng thước để cộng các cạnh. Nhưng một sợi dây thì uốn cong được. Đặt sợi dây dọc theo mép lá, từ chóp lá đi hết một vòng và quay lại chóp lá. Giữ sợi dây tại điểm nó gặp lại đầu dây. Rồi kéo thẳng sợi dây và đặt nó dọc theo một cái thước. Hãy nhìn @fig:perim-string.

::: figure fig:perim-string {fig=s7-perim-string width=0.85}
(a) Một sợi dây, vẽ bằng nét đứt, đi hết một vòng quanh một chiếc lá, từ dấu chấm quay về dấu chấm. (b) Cũng sợi dây đó được kéo thẳng trên một cái thước. Nó tới vạch 17 cm.
:::

Sợi dây dài bằng mép lá. Nó tới vạch 17 cm, nên chu vi của chiếc lá khoảng 17 cm. Ta nói “khoảng”, vì sợi dây không nằm đúng trên mép lá ở mọi chỗ.

Bạn có thể đo chu vi của một cái đĩa, một đồng xu hay một cái lon theo cùng cách đó. Chu vi của hình tròn có một tên riêng, [[circumference>|chu vi hình tròn]], và ở Chương 8 bạn sẽ tìm một quy tắc cho nó.

## Chu vi trên giấy kẻ ô vuông

Trên giấy kẻ ô vuông có các ô 1 cm, mỗi cạnh của một ô dài 1 cm. Vì thế khi một hình đi theo các đường kẻ của tờ giấy, bạn có thể đếm chu vi của nó. Hãy đếm các cạnh ô nằm trên đường viền của hình, mỗi cạnh ô là một xăng-ti-mét. Hãy nhìn @fig:perim-edges (a).

::: figure fig:perim-edges {fig=s7-perim-edges width=0.9}
Một hình chữ nhật 4 ô nhân 3 ô trên giấy kẻ ô vuông có các ô 1 cm. (a) 14 cạnh ô quanh hình, đánh số từ 1 đến 14. (b) Thay vào đó, Ben đánh số 10 ô vuông dọc theo đường viền.
:::

::: example ex:perim-count-edges (Đếm các cạnh ô)
Hình chữ nhật trong @fig:perim-edges (a) dài 4 ô và cao 3 ô. Bắt đầu ở góc dưới bên trái và đi quanh hình. Có 4 cạnh ô dọc cạnh đáy, 3 cạnh ô lên cạnh phải, 4 cạnh ô dọc cạnh trên và 3 cạnh ô xuống cạnh trái. Vậy chu vi là $4 + 3 + 4 + 3 = 14$ cm.
:::

::: pitfall pit:perim-count-squares (Đếm cạnh ô, không đếm ô vuông)
Ben đếm các ô vuông dọc theo đường viền của hình chữ nhật, như trong @fig:perim-edges (b), và được 10. Nhưng chu vi là một độ dài, nên ta đếm các đoạn dài 1 cm, chứ không đếm ô vuông. Một ô ở góc có hai cạnh nằm trên đường viền, mỗi cạnh ở một bên của góc. Ben đếm mỗi ô ở góc một lần, nên bạn ấy mất 4 cạnh ô: $10 + 4 = 14$.
:::

::: check chk:perim-around
1. Một hình tam giác có các cạnh 6 cm, 8 cm và 10 cm. Chu vi của nó là bao nhiêu?
2. Một hình có năm cạnh: 3 cm, 4.5 cm, 2 cm, 3 cm và 1.5 cm. Chu vi của nó là bao nhiêu?
3. Trên giấy kẻ ô vuông có các ô 1 cm, một hình chữ nhật dài 5 ô và cao 2 ô. Hãy đếm chu vi của nó.
4. Một cái hộp thiếc tròn không có cạnh thẳng. Hãy nói hai cách đo chu vi của nó.
:::
