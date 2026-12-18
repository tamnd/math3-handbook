---
title: "Số dư và trọng số"
source: content/D11-olympiad-combinatorics/02-invariants/03-ivt-remainders.md
source_hash: "4aeb80cb"
translator: agent
reviewed_by: ""
---

Tính chẵn lẻ là số dư theo môđun 2. Khi một nước đi thay đổi một đại lượng một bội của 3, hay của 5, hay của một số $n$ nào khác, số dư theo môđun $n$ là một bất biến. Khi đó ta làm việc với [[congruence|đồng dư]] như trong F1 Chương 9. Thường thì đại lượng đúng không phải là một tổng đơn thuần mà là một tổng có trọng số, với các trọng số được chọn sao cho mọi nước đi cộng thêm một bội của $n$.

## Những con tắc kè hoa

Câu đố tiếp theo đã cũ và đã xuất hiện trong nhiều tuyển tập. Một hòn đảo có 13 con tắc kè hoa màu xám, 15 con màu nâu và 17 con màu đỏ thẫm. Khi hai con tắc kè hoa khác màu gặp nhau, cả hai đổi sang màu thứ ba. Không có sự đổi màu nào khác xảy ra. Cuối cùng cả 45 con tắc kè hoa có thể cùng một màu không?

Viết trạng thái là $(g, b, c)$, số tắc kè hoa màu xám, nâu và đỏ thẫm. Một cuộc gặp giữa một con màu xám và một con màu nâu cho $(g - 1, b - 1, c + 2)$, và các cuộc gặp khác cũng tương tự. Mỗi cuộc gặp cộng $-1$ vào hai số đếm và $+2$ vào số đếm thứ ba, nên nó thay đổi mọi hiệu của hai số đếm một lượng 0 hoặc $\pm 3$. Các hiệu $g - b$, $b - c$ và $c - g$ theo môđun 3 là các bất biến.

Lúc đầu, $g - b = -2$, $b - c = -2$ và $c - g = 4$, và không số nào trong các số này chia hết cho 3. Nếu mọi con tắc kè hoa có cùng một màu, hai số đếm sẽ bằng 0, và hiệu của chúng sẽ chia hết cho 3. Vậy câu trả lời là không.

Bất biến còn cho biết nhiều hơn. Mọi con tắc kè hoa có thể trở thành màu đỏ thẫm chỉ khi lúc đầu $g \equiv b \pmod 3$, vì lúc cuối $g = b = 0$. Một bài tập chỉ ra rằng điều kiện này cũng là đủ, trừ một ngoại lệ tầm thường.

## Trò chơi ngũ giác

Bài toán tiếp theo là Bài 2 của Olympic Toán học Hoa Kỳ năm 2011 [@usamo2011].

::: example ex:ivt-pentagon (USAMO 2011, Bài 2)
Một số nguyên được viết tại mỗi đỉnh của một ngũ giác đều, và năm số nguyên cộng lại bằng 2011. Một lượt chơi chọn một số nguyên $m$, có thể âm, và hai đỉnh kề nhau. Nó trừ $m$ khỏi các số nguyên tại hai đỉnh này và cộng $2m$ vào đỉnh đối diện với chúng, đỉnh không kề với đỉnh nào trong hai đỉnh đó. Trò chơi thắng tại một đỉnh nếu, sau một số lượt, đỉnh đó có 2011 và bốn đỉnh còn lại có 0. Chứng minh rằng với mọi cách chọn các số nguyên ban đầu, trò chơi có thể thắng tại đúng một đỉnh.
:::

Đánh số các đỉnh $0, 1, 2, 3, 4$ quanh ngũ giác, và đọc các số theo môđun 5, sao cho đỉnh 4 kề với đỉnh 0. Cho $x_i$ là số nguyên tại đỉnh $i$. Đỉnh đối diện với cạnh $\{i + 2, i + 3\}$ là $i$, nên một lượt chơi cộng $2m$ vào $x_i$ và $-m$ vào $x_{i+2}$ và $x_{i+3}$, với một $i$ và $m$ nào đó. @fig:ivt-pentagon cho thấy một lượt chơi.

::: figure fig:ivt-pentagon {fig=d11-ivt-pentagon}
Một lượt của trò chơi ngũ giác. Bên trái: các đỉnh mang trọng số từ 0 tới 4, lượt chơi tác động tại đỉnh 0 và tại cạnh được đánh dấu đối diện với nó. Bên phải: sau lượt chơi với $m = 100$. Tổng vẫn là 2011 và tổng có trọng số vẫn là 3 theo môđun 5.
:::

Tổng của năm số nguyên không thay đổi, nhưng tổng đã được bài toán cố định là 2011 và không phân biệt được các đỉnh. Cho đỉnh $i$ trọng số $i$ và xét
$$ W = 0 \cdot x_0 + 1 \cdot x_1 + 2 \cdot x_2 + 3 \cdot x_3 + 4 \cdot x_4 . $$
Một lượt chơi tại đỉnh $i$ thay đổi $W$ một lượng bằng $2m$ nhân trọng số của đỉnh $i$, trừ đi $m$ nhân trọng số của các đỉnh $i + 2$ và $i + 3$. Trọng số của mỗi đỉnh đồng dư theo môđun 5 với số hiệu của nó, nên lượng thay đổi đồng dư theo môđun 5 với
$$ 2m \cdot i - m (i + 2) - m (i + 3) = -5m \equiv 0 . $$
Vậy $W \bmod 5$ là một bất biến.

::: proposition prop:ivt-pentagon-unique (Nhiều nhất một đỉnh thắng)
Trong trò chơi ngũ giác, trò chơi chỉ có thể thắng tại đỉnh $k$ với $k \equiv W \pmod 5$, trong đó $W$ là tổng có trọng số của các số nguyên ban đầu.
:::

::: proof
Nếu trò chơi thắng tại đỉnh $k$, trạng thái cuối có $x_k = 2011$ và các phần tử khác bằng 0, nên tổng có trọng số của nó là $2011k \equiv k \pmod 5$. Vì $W \bmod 5$ là một bất biến, $k \equiv W \pmod 5$, và chỉ một đỉnh $k$ trong $\{0, 1, 2, 3, 4\}$ thỏa mãn điều này.
:::

Điều này chứng minh một nửa bài toán: nhiều nhất một đỉnh. Nửa kia đòi hỏi các lượt chơi làm thắng trò chơi tại đỉnh đó. @exr:ivt-pentagon-win xây dựng chúng. Số 2011 có vai trò ở đây: nó không chia hết cho 5, nên tổng có trọng số cuối cùng $2011k$ cho biết đỉnh $k$.

## Câu đố MIU

D. Hofstadter mở đầu cuốn sách Gödel, Escher, Bach [@hofstadter1979] bằng một câu đố về các xâu gồm các chữ cái M, I và U. Ta bắt đầu với xâu MI và có thể dùng bốn quy tắc. Ở đây $x$ và $y$ chỉ các xâu bất kỳ, có thể rỗng.

1. Nếu một xâu kết thúc bằng I, ta có thể thêm U vào cuối: $x\mathrm{I} \to x\mathrm{IU}$.
2. Ta có thể nhân đôi mọi thứ sau M: $\mathrm{M}x \to \mathrm{M}xx$.
3. Ta có thể thay III bằng U: $x\mathrm{III}y \to x\mathrm{U}y$.
4. Ta có thể xóa UU: $x\mathrm{UU}y \to xy$.

Ta có thể đạt tới xâu MU không? @fig:ivt-miu cho thấy những xâu đầu tiên mà các quy tắc tạo ra.

::: figure fig:ivt-miu {fig=d11-ivt-miu}
Các xâu tạo ra từ MI bằng một, hai và ba quy tắc. Dưới mỗi xâu là số chữ cái I của nó theo môđun 3. Số này là 1 hoặc 2 với mọi xâu, không bao giờ là 0.
:::

::: proposition prop:ivt-miu (Không thể đạt tới MU)
Với mọi xâu tạo ra từ MI bằng bốn quy tắc, số chữ cái I không chia hết cho 3. Nói riêng, không thể tạo ra MU.
:::

::: proof
Cho $n$ là số chữ cái I. Các quy tắc 1 và 4 không thay đổi $n$. Quy tắc 3 giảm $n$ đi 3. Quy tắc 2 nhân đôi $n$. Vậy $n \bmod 3$ không phải là một bất biến, nhưng tính chất “$n$ không chia hết cho 3” được mọi quy tắc giữ nguyên: nếu $3 \nmid n$, thì $3 \nmid n - 3$, và $3 \nmid 2n$ vì 3 là số nguyên tố và $3 \nmid 2$. MI có $n = 1$, nên mọi xâu tạo ra từ nó có $3 \nmid n$. MU có $n = 0$.
:::

::: lean prop:ivt-miu
:::

Bất biến ở đây là giá trị chân lý của một mệnh đề, “$3 \nmid n$”, chứ không phải một số. Bất kỳ hàm nào của trạng thái cũng dùng được, miễn là không nước đi nào làm thay đổi nó, ít nhất là trên các trạng thái có thể xảy ra.

::: check chk:ivt-remainders
1. Đổi số tắc kè hoa thành 14 con màu xám, 15 con màu nâu và 17 con màu đỏ thẫm. Bất biến cho phép mọi con tắc kè hoa cuối cùng có cùng màu nào?
2. Trong trò chơi ngũ giác, các số nguyên tại các đỉnh $0, 1, 2, 3, 4$ là $1000, 1011, 0, 0, 0$. Trò chơi có thể thắng tại đỉnh nào?
3. Những xâu nào trong các xâu MUII, MIIIIII và MUUU bị @prop:ivt-miu loại trừ?
:::
