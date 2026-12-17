---
title: Chứng minh bằng quy nạp
source: content/F1-proofs/07-induction/02-induction-proofs.md
source_hash: "4cb0d5d4"
translator: agent
reviewed_by: ""
---

Có lần một thầy giáo bảo cả lớp cộng các số từ 1 đến 100, để cả lớp bận rộn một lúc. Một cậu bé chín tuổi, Carl Friedrich Gauss, viết ngay đáp số 5050. Câu chuyện được kể theo nhiều cách, và một cách để có đáp số là một hình vẽ. Hãy dựng một cầu thang với các cột gồm $1, 2, \dots, n$ ô vuông. Một bản sao thứ hai của nó, lật ngược lại, khớp lên trên bản thứ nhất, và hai bản ghép thành một hình chữ nhật $n$ nhân $n + 1$ ô vuông, như ở @fig:gauss-staircase. Vậy hai lần tổng bằng $n(n + 1)$, và với $n = 100$, tổng bằng $100 \cdot 101 / 2 = 5050$.

::: figure fig:gauss-staircase {fig=f1-gauss-staircase width=0.4}
Với $n = 5$: cầu thang được tô màu có $1 + 2 + 3 + 4 + 5$ ô vuông, và cầu thang màu trắng là chính cầu thang đó lật ngược lại. Cùng nhau, chúng lấp đầy một hình chữ nhật $5 \cdot 6 = 30$ ô vuông, nên $1 + 2 + 3 + 4 + 5 = 15$.
:::

Hình vẽ có sức thuyết phục, nhưng nó chỉ cho thấy một giá trị của $n$. Quy nạp biến nó thành một chứng minh với mọi $n$. Mục này chứng minh các công thức tính tổng, rồi các bất đẳng thức, rồi các sự kiện về tính chia hết và một sự kiện về cách lát kín, và kết thúc bằng một khuôn mẫu để viết những chứng minh như vậy.

## Tổng

::: proposition prop:gauss-sum (Tổng của n số đầu tiên)
Với mỗi $n \geq 1$,
$$ 1 + 2 + \dots + n = \frac{n(n + 1)}{2} . $$
:::

::: proof
Ta dùng quy nạp từ $n = 1$ (@cor:ind-start-at-m). Gọi $P(n)$ là đẳng thức của mệnh đề.

Bước cơ sở. Với $n = 1$, vế trái bằng 1 và vế phải bằng $1 \cdot 2 / 2 = 1$.

Bước quy nạp. Cho $k \geq 1$, và giả sử $1 + 2 + \dots + k = k(k + 1)/2$. Cộng $k + 1$ vào hai vế:
$$ 1 + 2 + \dots + k + (k + 1) = \frac{k(k + 1)}{2} + (k + 1) = \frac{k(k + 1) + 2(k + 1)}{2} = \frac{(k + 1)(k + 2)}{2} . $$
Đây là $P(k + 1)$. Theo quy nạp, $P(n)$ đúng với mỗi $n \geq 1$.
:::

::: lean prop:gauss-sum
:::

Bước quy nạp có một khuôn mẫu lặp lại trong hầu hết các chứng minh về tổng. Tổng đến $k + 1$ bằng tổng đến $k$ cộng thêm một số hạng. Giả thiết quy nạp thay tổng đến $k$ bằng công thức của nó, rồi các phép biến đổi đại số đưa kết quả về dạng của công thức với $k + 1$. Hãy viết ra đích $P(k + 1)$ trước khi bắt đầu biến đổi, để bạn biết các phép biến đổi phải đi tới đâu.

::: example ex:ind-odd-sum (Tổng các số lẻ)
Ta chứng minh quy luật ở @sec:natural-numbers: với mỗi $n \geq 1$,
$$ 1 + 3 + 5 + \dots + (2n - 1) = n^2 . $$
Bước cơ sở: với $n = 1$, cả hai vế đều bằng 1. Bước quy nạp: cho $k \geq 1$ và giả sử $1 + 3 + \dots + (2k - 1) = k^2$. Số lẻ tiếp theo là $2(k + 1) - 1 = 2k + 1$, và
$$ 1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2 . $$
Đây là khẳng định với $k + 1$. @fig:odd-squares cho thấy bước này: số lẻ $2k + 1$ là một hình chữ L biến một hình vuông cạnh $k$ thành một hình vuông cạnh $k + 1$.
:::

::: figure fig:odd-squares {fig=f1-odd-squares width=0.38}
Các số lẻ dưới dạng các hình chữ L. Hình chữ L gồm $2k + 1$ ô vuông bọc một hình vuông $k$ nhân $k$ thành một hình vuông $(k + 1)$ nhân $(k + 1)$, nên $1 + 3 + 5 + 7 + 9 = 5^2$.
:::

Tổng tiếp theo là tổng nằm sau lãi kép, số thập phân tuần hoàn và việc chia đôi một quãng đường lặp đi lặp lại.

::: proposition prop:finite-geometric-sum (Tổng cấp số nhân hữu hạn)
Cho $r$ là một số thực với $r \neq 1$. Với mỗi $n \in \mathbb{N}$,
$$ 1 + r + r^2 + \dots + r^n = \frac{r^{n+1} - 1}{r - 1} . $$
:::

::: proof
Bước cơ sở. Với $n = 0$, vế trái bằng $1$, và vế phải bằng $(r - 1)/(r - 1) = 1$, vì $r \neq 1$.

Bước quy nạp. Cho $k \in \mathbb{N}$, và giả sử công thức đúng với $k$. Khi đó
$$ 1 + r + \dots + r^k + r^{k+1} = \frac{r^{k+1} - 1}{r - 1} + r^{k+1} = \frac{r^{k+1} - 1 + r^{k+2} - r^{k+1}}{r - 1} = \frac{r^{k+2} - 1}{r - 1} , $$
và đó là công thức với $k + 1$. Theo quy nạp, công thức đúng với mỗi $n \in \mathbb{N}$.
:::

Với $r = 2$, mệnh đề cho $1 + 2 + 4 + \dots + 2^n = 2^{n+1} - 1$. Với $r = \tfrac12$, nó cho $1 + \tfrac12 + \dots + \tfrac{1}{2^n} = 2 - \tfrac{1}{2^n}$, số này nhỏ hơn 2 với mọi $n$, dù $n$ lớn đến đâu. Một người chạy, mỗi phút đi được một nửa quãng đường còn lại, không bao giờ vượt qua vạch đích.

## Bất đẳng thức

Quy nạp chứng minh các bất đẳng thức theo cùng cách đó. Chỗ khác là bước quy nạp có một chuỗi bất đẳng thức thay cho một chuỗi đẳng thức, và mỗi mắt xích của chuỗi cần một lý do.

::: proposition prop:bernoulli-inequality (Bất đẳng thức Bernoulli)
Cho $x$ là một số thực với $x \geq -1$. Với mỗi $n \in \mathbb{N}$,
$$ (1 + x)^n \geq 1 + nx . $$
:::

::: proof
Bước cơ sở. Với $n = 0$, cả hai vế đều bằng 1.

Bước quy nạp. Cho $k \in \mathbb{N}$, và giả sử $(1 + x)^k \geq 1 + kx$. Vì $x \geq -1$, số $1 + x$ lớn hơn hoặc bằng 0, nên ta có thể nhân hai vế của giả thiết quy nạp với nó mà không đổi chiều bất đẳng thức:
$$ (1 + x)^{k+1} = (1 + x)^k (1 + x) \geq (1 + kx)(1 + x) = 1 + (k + 1)x + kx^2 \geq 1 + (k + 1)x . $$
Bước cuối dùng $kx^2 \geq 0$. Đây là khẳng định với $k + 1$.
:::

Chứng minh dùng giả thiết $x \geq -1$ ở một chỗ, để nhân một bất đẳng thức với $1 + x$. Không có giả thiết này, mệnh đề có thể sai: với $x = -3$ và $n = 5$, vế trái bằng $(-2)^5 = -32$ và vế phải bằng $1 - 15 = -14$.

## Tính chia hết

Nhắc lại rằng một số nguyên $a$ chia hết một số nguyên $b$ khi $b = am$ với một số nguyên $m$ nào đó. Chương 8 nghiên cứu quan hệ này. Ở đây nó cho một loại chứng minh quy nạp thứ ba.

::: example ex:ind-divisibility (Một sự kiện về tính chia hết)
Ta chứng minh rằng 3 chia hết $4^n - 1$ với mỗi $n \in \mathbb{N}$. Các giá trị đầu tiên là $0, 3, 15, 63, 255$, và mỗi giá trị đều là bội của 3.

Bước cơ sở: $4^0 - 1 = 0 = 3 \cdot 0$.

Bước quy nạp: cho $k \in \mathbb{N}$, và giả sử $4^k - 1 = 3m$ với một số nguyên $m$ nào đó. Ta viết $4^{k+1} - 1$ sao cho biểu thức $4^k - 1$ nằm bên trong:
$$ 4^{k+1} - 1 = 4 \cdot 4^k - 1 = 4(4^k - 1) + 3 = 4 \cdot 3m + 3 = 3(4m + 1) . $$
Vậy 3 chia hết $4^{k+1} - 1$.
:::

## Một cách lát kín

Quy nạp không chỉ dùng cho các công thức. Lấy một bàn cờ $2^n$ nhân $2^n$ ô vuông và bỏ đi một ô, ở chỗ nào cũng được. Bạn có thể phủ phần còn lại bằng các mảnh hình chữ L gồm ba ô vuông, gọi là các L-tromino, sao cho không chồng lên nhau và không để hở không?

::: proposition prop:ind-tromino (Lát kín bằng tromino)
Với mỗi $n \geq 1$ và mỗi ô vuông của một bàn cờ $2^n$ nhân $2^n$ ô vuông, bàn cờ bỏ đi ô vuông này có thể được lát kín bằng các L-tromino.
:::

::: proof
Ta dùng quy nạp theo $n$. Gọi $P(n)$ là mệnh đề “với mỗi ô vuông của bàn cờ $2^n$ nhân $2^n$, bàn cờ không có ô vuông này có thể được lát kín”.

Bước cơ sở. Một bàn cờ 2 nhân 2 thiếu một ô vuông là một L-tromino.

Bước quy nạp. Cho $k \geq 1$, và giả sử $P(k)$. Lấy một bàn cờ $2^{k+1}$ nhân $2^{k+1}$ ô vuông đã bỏ đi một ô. Cắt bàn cờ thành bốn phần tư, mỗi phần $2^k$ nhân $2^k$ ô vuông. Ô bị bỏ đi nằm trong một phần tư. Đặt một tromino ở tâm bàn cờ sao cho nó phủ một ô vuông của mỗi phần tư trong ba phần tư còn lại, đó là ô ở góc sát tâm. Bây giờ mỗi phần tư trong bốn phần tư là một bàn cờ $2^k$ nhân $2^k$ có một ô vuông bị thiếu hoặc đã được phủ. Theo giả thiết quy nạp, mỗi phần tư có thể được lát kín. Bốn cách lát kín đó cùng với tromino ở tâm lát kín bàn cờ. Điều này chứng minh $P(k + 1)$.
:::

@fig:tromino-tiling cho thấy chứng minh hoạt động như thế nào. Giả thiết quy nạp được dùng bốn lần, cho các lỗ hổng ở bốn vị trí khác nhau. Đó là lý do $P(n)$ nói “với mỗi ô vuông”. Một mệnh đề yếu hơn, về một lỗ hổng ở một góc cố định, sẽ không cho các phần tư điều chúng cần, vì ba trong các lỗ hổng của chúng nằm ở tâm bàn cờ. Ở đây một mệnh đề mạnh hơn lại dễ chứng minh hơn một mệnh đề yếu hơn, vì nó cho một giả thiết quy nạp mạnh hơn.

::: figure fig:tromino-tiling {fig=f1-tromino-tiling width=1.0}
Các cách lát kín bàn cờ có một ô vuông bị bỏ đi (màu đen). (b) Bàn cờ 4 nhân 4 được cắt thành bốn phần tư; tromino được tô màu ở tâm phủ một ô vuông trong mỗi phần tư không có lỗ hổng, và khi đó mỗi phần tư là trường hợp (a). (c) Bàn cờ 8 nhân 8 dùng (b) bốn lần. Bàn cờ $2^n$ nhân $2^n$ cần $(4^n - 1)/3$ tromino, và @ex:ind-divisibility cho thấy đây là một số tự nhiên.
:::

## Cách viết một chứng minh bằng quy nạp

Người đọc một chứng minh quy nạp muốn thấy các phần của nó mà không phải tìm kiếm. Ta viết mỗi chứng minh trong chương này theo cùng một thứ tự.

1. Nói rằng chứng minh dùng quy nạp, và quy nạp theo biến nào. Viết ra mệnh đề $P(n)$ nếu nó không hiển nhiên từ khẳng định.
2. Bước cơ sở: chứng minh $P(0)$, hoặc $P(m)$ với $m$ là số đầu tiên của khẳng định.
3. Bước quy nạp: “Cho $k \geq m$, và giả sử $P(k)$.” Viết ra điều $P(k)$ nói. Sau đó chứng minh $P(k + 1)$, và nói rõ bạn dùng giả thiết quy nạp ở đâu.
4. Kết luận: “Theo quy nạp, $P(n)$ đúng với mỗi $n \geq m$.”

Trong bước quy nạp, $k$ là một số cố định nhưng tùy ý. Đừng giả sử mệnh đề đúng với mọi $k$, vì đó chính là khẳng định bạn muốn chứng minh.

::: pitfall pit:ind-horses
Sau đây là một chứng minh sai rằng mọi con ngựa đều cùng màu. Gọi $P(n)$ là mệnh đề: “trong mỗi tập gồm $n$ con ngựa, mọi con ngựa đều cùng màu”. $P(1)$ đúng. Giả sử $P(k)$, và lấy một tập gồm $k + 1$ con ngựa $h_1, \dots, h_{k+1}$. Bỏ $h_{k+1}$ ra, ta còn $k$ con ngựa, và chúng cùng một màu theo $P(k)$. Bỏ $h_1$ ra, ta còn $k$ con ngựa, và chúng cũng cùng một màu. Một con ngựa thuộc cả hai nhóm nối hai màu đó lại với nhau, nên cả $k + 1$ con ngựa cùng một màu.

Bước này không đúng khi $k = 1$. Hai nhóm là $\{h_1\}$ và $\{h_2\}$, và chúng không có con ngựa chung nào, như @fig:horses-flaw cho thấy. Lập luận “một con ngựa thuộc cả hai nhóm” cần $k \geq 2$. Vậy bước quy nạp chứng minh $P(k) \Rightarrow P(k + 1)$ với mỗi $k \geq 2$, nhưng không chứng minh $P(1) \Rightarrow P(2)$, và chuỗi bị đứt ngay ở mắt xích đầu tiên. Hãy thử bước quy nạp của bạn với giá trị nhỏ nhất của $k$ mà bạn dùng nó.
:::

::: figure fig:horses-flaw {fig=f1-horses-flaw width=0.8}
Hai nhóm trong chứng minh sai. (a) Với bốn con ngựa, nhóm không có $h_4$ (nét liền) và nhóm không có $h_1$ (nét đứt) có chung $h_2$ và $h_3$. (b) Với hai con ngựa, các nhóm không có con ngựa chung nào, nên bước từ một con ngựa lên hai con ngựa không đúng.
:::

::: check chk:ind-proofs
1. Hãy dùng @prop:finite-geometric-sum để tính $1 + 3 + 9 + \dots + 3^6$.
2. Hãy chứng minh bằng quy nạp rằng $2 + 4 + \dots + 2n = n(n + 1)$ với mỗi $n \geq 1$. Sau đó hãy suy ra nó từ @prop:gauss-sum mà không dùng quy nạp.
3. Trong chứng minh của @prop:bernoulli-inequality, chứng minh dùng $x \geq -1$ ở đâu?
4. Cần bao nhiêu tromino để lát kín một bàn cờ 16 nhân 16 đã bỏ đi một ô vuông?
:::
