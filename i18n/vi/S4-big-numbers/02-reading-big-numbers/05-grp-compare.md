---
title: So sánh và sắp thứ tự các số lớn
source: content/S4-big-numbers/02-reading-big-numbers/05-grp-compare.md
source_hash: "28013b6d"
translator: agent
reviewed_by: ""
---

Để so sánh các số lớn, ta lại dùng các hàng.

## Nhiều chữ số hơn, số lớn hơn

Số nào lớn hơn, $98\,765$ hay $102\,345$? Số thứ nhất có các chữ số lớn, nhưng nó chỉ có năm chữ số. Số thứ hai có sáu chữ số. Hãy nhìn hai số trên tia số trong @fig:s4-grp-more-digits.

::: figure fig:s4-grp-more-digits {fig=s4-grp-more-digits width=1}
Một tia số từ 0 đến $200\,000$. Mọi số có năm chữ số đều nhỏ hơn $100\,000$. Mọi số có sáu chữ số đều từ $100\,000$ trở lên. Vậy $98\,765$ ở bên trái $102\,345$.
:::

::: proposition prop:grp-more-digits (Nhiều chữ số hơn, số lớn hơn)
Lấy hai số tự nhiên không bắt đầu bằng 0. Nếu một số có nhiều chữ số hơn số kia, thì nó là số lớn hơn.
:::

::: proof (Vì sao lại như vậy)
Mọi số có năm chữ số đều nhiều nhất là $99\,999$, nên nó nhỏ hơn $100\,000$. Mọi số có sáu chữ số đều ít nhất là $100\,000$. Vậy trên tia số, mọi số có sáu chữ số đều nằm bên phải mọi số có năm chữ số, như trong @fig:s4-grp-more-digits. Điều này đúng với hai độ dài bất kỳ: một số có nhiều chữ số hơn thì có một chữ số ở một hàng mà số ngắn hơn không có.
:::

::: pitfall pit:grp-first-digit (Hãy đếm các chữ số trước)
Kim so sánh $98\,765$ và $102\,345$. Bạn ấy nhìn các chữ số đầu tiên, 9 và 1, và nói rằng $98\,765$ lớn hơn. Nhưng các chữ số đầu tiên không ở cùng một hàng. Chữ số 9 có giá trị $90\,000$, và chữ số 1 có giá trị $100\,000$. Hãy đếm các chữ số trước, hoặc viết các số thẳng hàng ở bên phải.
:::

## Cùng số chữ số: so sánh từ bên trái

Lan và Ben đếm số bước chân trong một chuyến đi bộ dài. Lan đi $346\,012$ bước và Ben đi $345\,678$ bước. Cả hai số đều có sáu chữ số. Hãy đặt chúng vào một bảng, số này dưới số kia, như trong @fig:s4-grp-compare.

::: figure fig:s4-grp-compare {fig=s4-grp-compare width=1}
Số $346\,012$ của Lan ở trên số $345\,678$ của Ben. Từ bên trái, hàng trăm nghìn giống nhau và hàng chục nghìn giống nhau. Hàng đầu tiên khác nhau là hàng nghìn: 6 lớn hơn 5.
:::

Bắt đầu từ bên trái, ở hàng lớn nhất. Hàng trăm nghìn là 3 và 3: giống nhau. Hàng chục nghìn là 4 và 4: giống nhau. Hàng nghìn là 6 và 5. Ở đây hai số khác nhau, và $6 > 5$. Vậy $346\,012 > 345\,678$, và Lan đi nhiều bước hơn.

Vì sao các hàng còn lại không quan trọng? Lan đi ít nhất $346\,000$ bước. Ben đi ít hơn $346\,000$ bước, vì ba chữ số đầu của bạn ấy là 345. Các hàng ở bên phải gộp lại có giá trị nhỏ hơn một nghìn.

::: example ex:grp-compare (Số nào lớn hơn?)
Điền $>$ hoặc $<$ vào giữa $5\,090\,300$ và $5\,089\,999$.

*Đáp án.* Cả hai số đều có bảy chữ số. Hàng triệu là 5 và 5, giống nhau. Hàng trăm nghìn là 0 và 0, giống nhau. Hàng chục nghìn là 9 và 8, và $9 > 8$. Vậy $5\,090\,300 > 5\,089\,999$. Nhiều chữ số 9 ở bên phải không quan trọng.
:::

## Sắp thứ tự các số lớn

Để sắp thứ tự nhiều số, hãy so sánh từng cặp hai số. @fig:s4-grp-order vẽ bốn thị trấn trên một tia số. Thị trấn A có $45\,230$ người, thị trấn B có $54\,320$, thị trấn C có $45\,032$ và thị trấn D có $50\,400$.

::: figure fig:s4-grp-order {fig=s4-grp-order width=1}
Bốn thị trấn trên một tia số từ $40\,000$ đến $60\,000$. Từ bên trái: C ($45\,032$), A ($45\,230$), D ($50\,400$), B ($54\,320$).
:::

::: example ex:grp-order (Sắp thứ tự các thị trấn)
Xếp bốn thị trấn theo thứ tự từ nhỏ nhất đến lớn nhất.

*Đáp án.* Cả bốn số đều có năm chữ số, nên hãy nhìn hàng chục nghìn. A và C có 4 chục nghìn, còn B và D có 5. Vậy A và C là hai số nhỏ nhất. Với A và C, hàng nghìn là 5 và 5, giống nhau, và hàng trăm là 2 và 0. Vậy C nhỏ hơn A. Với B và D, hàng nghìn là 4 và 0, nên D nhỏ hơn B. Thứ tự là C, A, D, B, như trên tia số.
:::

## Trò chơi: Số lớn nhất

Một trò chơi cho hai hoặc ba người. Bạn cần mười tấm thẻ ghi các chữ số từ 0 đến 9, và mỗi người chơi có một bảng sáu ô, như trong @fig:s4-grp-game.

1. Trộn các tấm thẻ và úp chúng xuống.
2. Lần lượt chơi. Lật một tấm thẻ. Mỗi người chơi viết chữ số đó vào một ô trống trên bảng của mình. Sau đó bạn không được di chuyển chữ số nữa.
3. Đặt tấm thẻ trở lại và trộn lại các tấm thẻ. Chơi cho đến khi cả sáu ô đều đầy.
4. Mỗi người chơi đọc to số của mình. Số lớn nhất thắng ván đó.

::: figure fig:s4-grp-game {fig=s4-grp-game width=0.9}
(a) Sáu chữ số đã lật được trong một ván. (b) Số lớn nhất lập được từ chúng, $975\,310$: các chữ số từ lớn nhất đến nhỏ nhất.
:::

Chữ số 9 nên ở ô bên trái, vì hàng đó có giá trị lớn nhất, và chữ số 0 nên ở ô bên phải. Nhưng chữ số 6 có đủ lớn để đặt xa về bên trái không? Ở một ván mới, hãy thử lập số nhỏ nhất. Chữ số 0 không thể đứng đầu.

::: check chk:grp-compare
1. Số nào lớn hơn, $99\,999$ hay $100\,001$? Vì sao?
2. Điền $>$ hoặc $<$ vào giữa $703\,519$ và $730\,159$.
3. Xếp theo thứ tự từ số nhỏ nhất: $62\,500$, $26\,500$, $65\,200$, $56\,200$.
:::
