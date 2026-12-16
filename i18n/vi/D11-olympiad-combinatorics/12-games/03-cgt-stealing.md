---
title: Đánh cắp chiến lược
source: content/D11-olympiad-combinatorics/12-games/03-cgt-stealing.md
source_hash: "455e9f15"
translator: agent
reviewed_by: ""
---

Với một số trò chơi, ta có thể chứng minh rằng người đi trước thắng mà vẫn không biết thắng như thế nào. Chứng minh giả sử rằng người đi sau có một chiến lược thắng, rồi để người đi trước dùng chính chiến lược đó chống lại chủ nhân của nó. Đây là **đánh cắp chiến lược**. Nó cần một tính chất của trò chơi: một nước đi thêm, hay một quân thêm trên bàn, không bao giờ gây hại cho người chơi có nó.

## Tic-tac-toe trên bàn bất kỳ

Lấy một tập hữu hạn các ô bất kỳ và một số tập con của nó, gọi là các đường. Hai người chơi lần lượt chiếm một ô chưa bị chiếm. Người đầu tiên sở hữu mọi ô của một đường thì thắng, và nếu mọi ô đều đã bị chiếm mà không ai thắng, ván đấu hòa. Tic-tac-toe có 9 ô và 8 đường. Trò chơi $k$ ô liên tiếp trên bàn $m \times n$ có các đường là các dãy $k$ ô kề nhau theo hàng ngang, hàng dọc và các đường chéo. Các trò chơi này là thiên vị, vì mỗi người chơi có loại dấu khác nhau.

::: proposition prop:cgt-tic-tac-toe (Người đi trước không thua)
Trong một trò chơi như vậy, người đi sau không có chiến lược thắng. Vậy người đi trước có thể ép thắng hoặc ép hòa.
:::

::: proof
Giả sử người đi sau có một chiến lược thắng $\sigma$. Người đi trước chơi như sau. Ở nước đi đầu tiên, chiếm một ô bất kỳ, và gọi nó là ô thừa. Từ đó trở đi, giả vờ rằng ô thừa chưa bị chiếm và rằng bạn là người đi sau, và đáp lại mỗi nước đi của đối thủ bằng nước đi mà $\sigma$ đưa ra. Nếu $\sigma$ yêu cầu ô thừa, mà bạn đã sở hữu, hãy chiếm một ô trống bất kỳ thay vào đó, và cho nó là ô thừa mới. Nếu không còn ô trống nào, trò chơi đã kết thúc.

Ở mỗi thời điểm, người đi trước sở hữu các ô của người đi sau giả vờ và một ô thừa, và đối thủ sở hữu đúng các ô của người đi trước giả vờ. Vậy mọi nước đi đều hợp lệ. Một ô thừa không bao giờ gây hại: sở hữu nhiều ô hơn chỉ có thể hoàn thành nhiều đường hơn, và nó không lấy gì của đối thủ. Trong ván giả vờ, $\sigma$ thắng, nên người đi sau giả vờ hoàn thành một đường trước. Trong ván thật, khi đó người đi trước hoàn thành một đường không muộn hơn, và đối thủ không sớm hơn. Vậy chiến lược này thắng cho người đi trước trước mọi cách chơi của người đi sau.

Bây giờ để người đi sau dùng $\sigma$ chống lại chiến lược này. Cả hai chiến lược đều thắng trước mọi cách chơi, và hai người chơi không thể cùng thắng một ván. Mâu thuẫn này cho thấy $\sigma$ không tồn tại. Theo dạng của định lý Zermelo cho các trò chơi có hòa, sau @thm:cgt-zermelo, người đi trước khi đó có thể ép ít nhất một trận hòa.
:::

Với tic-tac-toe trên 9 ô, cả hai người chơi đều có thể ép hòa. Chương trình examples/D11/tictactoe chứng minh điều này bằng cách tìm kiếm trên toàn bộ 5478 thế mà một ván chơi có thể đạt tới. Chứng minh trên không nói gì về việc kết quả nào trong hai kết quả đúng với một bàn lớn hơn.

## Chomp

Một thanh sô-cô-la có $m$ hàng và $n$ cột ô. Ô ở góc dưới bên trái có độc. Hai người chơi lần lượt chọn một ô vẫn còn và ăn nó, cùng với mọi ô ở phía trên và bên phải nó. Người phải ăn ô có độc là người thua. Theo ngôn ngữ của Mục 1, ô có độc không được chọn, và người chơi không thể đi là người thua. D. Gale mô tả trò chơi này năm 1974 [@gale1974], và sau đó nó được đặt tên là Chomp.

Viết các ô dưới dạng cặp $(x, y)$, với $x$ là cột tính từ trái và $y$ là hàng tính từ dưới, cả hai bắt đầu từ 0. Nước đi tại $(a, b)$ bỏ đi mọi ô $(x, y)$ với $x \ge a$ và $y \ge b$, gọi là khối của nước đi. Chomp là trò chơi vô tư, và nó hữu hạn, vì mỗi nước đi bỏ đi ít nhất một ô. @fig:cgt-chomp cho thấy một nước đi trên bàn có 4 hàng và 7 cột ở bên trái.

::: theorem thm:cgt-chomp (Người đi trước thắng Chomp)
Trên mọi bàn có $m$ hàng và $n$ cột khác bàn chỉ có một ô, $m = n = 1$, bàn đầy đủ là một thế N.
:::

::: proof
Cho $c = (n - 1, m - 1)$ là ô ở góc trên bên phải. Nó không phải ô có độc, vì bàn có nhiều hơn một ô. Vậy người đi trước có thể chọn nó, và nước đi chỉ ăn $c$. Cho $X$ là bàn không có $c$.

Theo @thm:cgt-zermelo, $X$ là một thế P hoặc một thế N. Nếu $X$ là một thế P, bàn đầy đủ có một lựa chọn là thế P, và nó là một thế N.

Nếu $X$ là một thế N, thì $X$ có một lựa chọn $Y$ là thế P, đạt được bằng một nước đi tại một ô $(a, b)$ nào đó. Khối của $(a, b)$ chứa $c$, vì $n - 1 \ge a$ và $m - 1 \ge b$. Vậy nước đi tại $(a, b)$ trên bàn đầy đủ bỏ đi cùng các ô đó, trong đó có $c$, và cũng cho $Y$. Lại một lần nữa bàn đầy đủ có một lựa chọn là thế P, và nó là một thế N.
:::

::: figure fig:cgt-chomp {fig=d11-cgt-chomp}
Chomp trên 4 hàng và 7 cột, với ô có độc bị gạch chéo. Trái: nước đi tại ô ở cột 3 và hàng 1 bỏ đi khối được tô đậm. Giữa: nước đi đầu tiên của chứng minh @thm:cgt-chomp ăn ô ở góc trên bên phải. Phải: một nước đáp trả tại cùng ô như ở bên trái. Ô ở góc trên bên phải, màu tối, đã mất, nhưng khối của nước đáp trả chứa nó, nên bàn sau nước đáp trả là bàn sau một nước đi đầu tiên tại ô đó.
:::

Người đi trước đánh cắp nước đáp trả cho nước đi ở góc. Nếu nước đáp trả tốt, người đi trước đã có thể đi nó làm nước đi đầu tiên. Chứng minh cho thấy một nước đi đầu tiên thắng tồn tại, nhưng không cho biết đó là nước nào. Với các bàn vuông và các bàn hai hàng, nước đi thắng đã được biết (@exr:cgt-chomp-square, @exr:cgt-chomp-two-rows). Với một hình chữ nhật tổng quát, chưa có quy tắc nào cho nước đi thắng.

## Hex

Hex được chơi trên một bàn hình thoi, với $n$ hàng, mỗi hàng $n$ ô lục giác. Mỗi người chơi sở hữu hai cạnh đối diện của bàn: người đi trước có cạnh trên và cạnh dưới, người đi sau có cạnh trái và cạnh phải. Hai người chơi lần lượt đặt một viên đá loại của mình vào một ô trống. Người đi trước thắng bằng một chuỗi đá loại thứ nhất, mỗi viên kề với viên trước, từ cạnh trên xuống cạnh dưới. Người đi sau thắng bằng một chuỗi như vậy từ cạnh trái sang cạnh phải.

Trò chơi không có hòa. Sự kiện tiếp theo là định lý Hex.

::: theorem thm:cgt-hex (Định lý Hex)
Khi mọi ô của bàn đều có đá, đúng một trong hai người chơi có một chuỗi nối hai cạnh của người chơi đó.
:::

D. Gale đưa ra một chứng minh bằng một đường đi dọc theo các cạnh giữa hai loại đá, và ông chỉ ra rằng định lý tương đương với định lý điểm bất động của Brouwer trong mặt phẳng [@gale1979]. Ta để chứng minh cho @exr:cgt-hex-theorem. Chương trình của @fig:cgt-hex kiểm tra định lý trên 2000 bàn đầy ngẫu nhiên có 7 hàng.

::: figure fig:cgt-hex {fig=d11-cgt-hex}
Hai bàn Hex đầy với 7 hàng, mỗi hàng 7 ô. Người đi trước sở hữu các ô tối và cạnh trên và cạnh dưới, vẽ bằng nét liền. Người đi sau sở hữu các ô sáng và cạnh trái và cạnh phải, vẽ bằng nét đứt. Trái: một chuỗi ô tối, được đánh dấu bằng chấm, nối cạnh trên với cạnh dưới. Phải: một chuỗi ô sáng nối cạnh trái với cạnh phải. Trên mỗi bàn, chỉ một trong hai người chơi có chuỗi như vậy.
:::

::: proposition prop:cgt-hex-first (Người đi trước thắng Hex)
Trên mọi bàn có $n$ hàng, mỗi hàng $n$ ô, người đi trước có một chiến lược thắng.
:::

::: proof
Một ván chơi kết thúc sau nhiều nhất $n^2$ nước đi, khi bàn đầy hoặc một người chơi đã thắng. Theo @thm:cgt-hex, nó không thể kết thúc hòa. Vậy theo định lý Zermelo, một trong hai người chơi có một chiến lược thắng.

Giả sử người đi sau có một chiến lược như vậy. Người đi trước đánh cắp nó như trong chứng minh của @prop:cgt-tic-tac-toe. Đặt một viên đá ở bất kỳ đâu, rồi chơi theo chiến lược của người đi sau và bỏ qua viên đá thừa. Khi chiến lược yêu cầu ô của viên đá thừa, đặt một viên đá ở bất kỳ chỗ nào khác. Một viên đá thừa không bao giờ gây hại trong Hex, vì nó chỉ có thể bổ sung vào các chuỗi của chủ nhân nó. Vậy chiến lược bị đánh cắp thắng cho người đi trước, trước mọi cách chơi. Khi đó cả hai chiến lược đều sẽ thắng khi chúng đấu với nhau, điều không thể. Vậy người đi trước có chiến lược thắng.
:::

Chiến lược thắng chỉ được biết với các bàn nhỏ. Trên bàn có 2 hàng và trên bàn có 3 hàng, một viên đá đầu tiên đặt đúng chỗ sẽ thắng nhanh (@exr:cgt-hex-small). Với các bàn lớn, không ai biết một nước đi đầu tiên thắng.

::: check chk:cgt-stealing
1. Vì sao chứng minh của @thm:cgt-chomp thất bại trên bàn chỉ có một ô?
2. Trên bàn Chomp có 1 hàng và $n \ge 2$ ô, nước đi thắng là gì?
3. Trong chứng minh của @prop:cgt-tic-tac-toe, vì sao chỉ có vấn đề khi $\sigma$ yêu cầu ô thừa, mà không phải một ô khác mà người đi trước sở hữu?
4. Chứng minh của @prop:cgt-hex-first dùng @thm:cgt-hex ở đâu?
:::
