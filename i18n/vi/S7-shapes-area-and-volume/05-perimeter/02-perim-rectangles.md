---
title: Hình chữ nhật và hình vuông
source: content/S7-shapes-area-and-volume/05-perimeter/02-perim-rectangles.md
source_hash: "3350abb7"
translator: agent
reviewed_by: ""
---

Nhiều hình quanh ta là hình chữ nhật: một trang giấy, một cánh cửa, một cái bàn, một sân bóng đá. Bạn có thể tìm chu vi của một hình chữ nhật bằng cách cộng bốn cạnh của nó. Nhưng hình chữ nhật chỉ có hai độ dài khác nhau, nên có một cách ngắn hơn.

## Đi nửa vòng rồi quay về

Hãy nhìn [[rectangle|hình chữ nhật]] trong @fig:perim-half-way. Nó dài 8 cm và rộng 5 cm.

::: figure fig:perim-half-way {fig=s7-perim-half-way width=0.62}
Một hình chữ nhật dài 8 cm và rộng 5 cm. Cạnh đáy và cạnh phải được tô đậm: chúng đi từ dấu chấm này tới dấu chấm kia, 8 + 5 = 13 cm. Cạnh trên và cạnh trái là nét đứt: chúng đi quay về, cũng 8 + 5 = 13 cm. Các vạch nhỏ chỉ ra các cặp cạnh bằng nhau.
:::

Trong một hình chữ nhật, các cạnh đối diện có cùng độ dài. Cắt một hình chữ nhật bằng giấy và gấp đôi nó, sao cho cạnh trái nằm lên cạnh phải. Hai cạnh khớp nhau, đầu khớp với đầu. Rồi gấp theo chiều kia, sao cho cạnh trên nằm lên cạnh đáy. Chúng cũng khớp nhau. Vậy cạnh trên dài bằng cạnh đáy, và cạnh trái dài bằng cạnh phải.

Bây giờ hãy đi từ góc dưới bên trái tới góc trên bên phải, dọc theo cạnh đáy rồi lên cạnh phải. Đó là nửa vòng, và nó dài $8 + 5 = 13$ cm. Đường quay về, dọc theo cạnh trên rồi xuống cạnh trái, có cùng hai độ dài đó, nên nó cũng dài 13 cm. Cả vòng dài $2 \times 13 = 26$ cm.

::: proposition prop:perim-rectangle (Chu vi hình chữ nhật)
Chu vi của một hình chữ nhật bằng hai lần tổng chiều dài và chiều rộng của nó:

$$\text{chu vi} = 2 \times (\text{chiều dài} + \text{chiều rộng}).$$
:::

::: proof (Vì sao điều này đúng)
Bốn cạnh của một hình chữ nhật là chiều dài, chiều rộng, lại chiều dài và lại chiều rộng, vì các cạnh đối diện bằng nhau. Vậy chu vi là chiều dài + chiều rộng + chiều dài + chiều rộng. Hai cạnh đầu là một lần chiều dài + chiều rộng, và hai cạnh sau là lần thứ hai. Hai lần chiều dài + chiều rộng là $2 \times (\text{chiều dài} + \text{chiều rộng})$. Trong @fig:perim-half-way, nửa tô đậm là lần thứ nhất và nửa nét đứt là lần thứ hai.
:::

Quy tắc nói “cộng trước, rồi nhân đôi”. Dấu ngoặc bảo bạn làm phép cộng trước. Bạn cũng có thể nhân đôi từng cạnh trước rồi cộng các kết quả: $2 \times 8 + 2 \times 5 = 16 + 10 = 26$ cm. Cả hai cách cho cùng một chu vi, vì cả hai đều đếm mỗi cạnh một lần.

::: example ex:perim-card (Một tấm thiệp)
Một tấm thiệp sinh nhật dài 15 cm và rộng 10 cm. Chu vi của nó là $2 \times (15 + 10) = 2 \times 25 = 50$ cm.
:::

::: pitfall pit:perim-no-brackets (Nhân đôi cả hai cạnh)
Ben tìm chu vi của hình chữ nhật 8 cm nhân 5 cm. Bạn ấy viết $2 \times 8 + 5 = 21$ cm. Bạn ấy đã nhân đôi chiều dài, nhưng không nhân đôi chiều rộng, nên thiếu một cạnh 5 cm. Hãy đặt dấu ngoặc quanh tổng: $2 \times (8 + 5) = 26$ cm.
:::

## Hình vuông và các hình có cạnh bằng nhau

Một [[square|hình vuông]] là một hình chữ nhật có chiều dài và chiều rộng bằng nhau. Vì thế cả bốn cạnh của hình vuông bằng nhau, và chu vi bằng bốn lần cạnh.

::: proposition prop:perim-square (Chu vi hình vuông)
Chu vi của một hình vuông bằng bốn lần cạnh của nó: $\text{chu vi} = 4 \times \text{cạnh}$.
:::

::: proof (Vì sao điều này đúng)
Một hình vuông là một hình chữ nhật có chiều dài = chiều rộng = cạnh. Theo @prop:perim-rectangle, chu vi của nó là $2 \times (\text{cạnh} + \text{cạnh}) = 2 \times 2 \times \text{cạnh} = 4 \times \text{cạnh}$.
:::

Cùng ý đó dùng được cho mọi hình có tất cả các cạnh bằng nhau. Một [[regular-polygon|đa giác đều]] có tất cả các cạnh bằng nhau, nên chu vi của nó bằng số cạnh nhân với độ dài một cạnh. @fig:perim-regular cho thấy ba hình như vậy.

::: figure fig:perim-regular {fig=s7-perim-regular width=0.9}
Ba hình có tất cả các cạnh bằng nhau. Mỗi cạnh có một vạch nhỏ, cho biết các cạnh có cùng độ dài. (a) Một hình vuông có cạnh 7 cm. (b) Một tam giác đều có cạnh 5 cm. (c) Một lục giác đều có cạnh 3 cm.
:::

::: example ex:perim-equal-sides (Đếm số cạnh, rồi nhân)
Hình vuông có 4 cạnh 7 cm: $4 \times 7 = 28$ cm. Tam giác đều có 3 cạnh 5 cm: $3 \times 5 = 15$ cm. Lục giác đều có 6 cạnh 3 cm: $6 \times 3 = 18$ cm.
:::

::: check chk:perim-rectangles
1. Tìm chu vi của một hình chữ nhật dài 9 cm và rộng 4 cm.
2. Tìm chu vi của một hình vuông có cạnh 12 m.
3. Một bát giác đều có cạnh 2.5 cm. Chu vi của nó là bao nhiêu?
4. Kim viết chu vi của một hình chữ nhật 6 m nhân 3 m là $6 + 3 = 9$ m. Bạn ấy đã quên điều gì?
:::
