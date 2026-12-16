---
title: Bài tập
source: content/D11-olympiad-combinatorics/12-games/exercises.md
source_hash: "6f259386"
translator: agent
reviewed_by: ""
---

::: exercise exr:cgt-take-three {level=1}
Trong trò chơi trừ với $S = \{1, 2, 3\}$, chứng tỏ rằng các thế P là các bội của 4. Ai thắng từ một đống 21, và từ một đống 40? Đưa ra một nước đi đầu tiên thắng nếu có.
:::

::: exercise exr:cgt-powers-two {level=1}
Một nước đi lấy một lũy thừa của 2 từ một đống: 1, 2, 4, 8 viên sỏi hoặc nhiều hơn. Chứng tỏ rằng các thế P là các bội của 3.
:::

::: exercise exr:cgt-sub-25 {level=1}
Trong trò chơi trừ với $S = \{2, 5\}$, tính các giá trị Grundy của các đống từ 0 đến 13. Dùng phép thử sau @lem:cgt-subtraction-period để chứng tỏ rằng các giá trị có chu kỳ 7 ngay từ đầu, và liệt kê các thế P. Tìm mọi nước đi thắng từ một đống 100.
:::

::: exercise exr:cgt-nim-small {level=1}
Trò chơi Nim với các đống 3, 5 và 6 có phải là thế P không? Tìm mọi nước đi thắng từ các đống 2, 5 và 6.
:::

::: exercise exr:cgt-mex-small {level=1}
Một nước đi lấy ít nhất một viên sỏi từ một đống $n$, và nhiều nhất một nửa số sỏi, tức là nhiều nhất $\lfloor n/2 \rfloor$. Tính các giá trị Grundy của các đống từ 0 đến 15 theo @eq:cgt-grundy. Những đống nào là thế P? Đoán quy luật.
:::

::: exercise exr:cgt-tetrahedron {level=1}
Chơi trò chơi của @prop:cgt-polyhedron trên một tứ diện, có bốn mặt và ba cạnh tại mỗi đỉnh. Chứng tỏ rằng trò chơi kết thúc mà không có người thắng, dù hai người chơi làm gì.
:::

::: exercise exr:cgt-wythoff-small {level=1}
Liệt kê các thế P $(a_k, b_k)$ của trò chơi Wythoff với $b_k \le 20$, theo @prop:cgt-wythoff. Sau đó tìm mọi nước đi thắng từ $(5, 9)$.
:::

::: exercise exr:cgt-chomp-square {level=2}
Tìm một chiến lược thắng cho người đi trước trong Chomp trên một bàn vuông có $n$ hàng và $n$ cột, $n \ge 2$. (Đi nước đầu tiên tại $(1, 1)$, và mô tả các nước đáp trả tiếp theo.)
:::

::: exercise exr:cgt-chomp-two-rows {level=2}
Xét Chomp trên các bàn hai hàng, trong đó hàng trên không bao giờ dài hơn hàng dưới. Viết một thế dưới dạng $(t, b)$, với $t$ ô ở hàng trên và $b$ ô ở hàng dưới, trong đó có ô có độc. Chứng tỏ rằng các thế P là các thế với $b = t + 1$. Nước đi đầu tiên thắng trên bàn đầy đủ 2 hàng và $n$ cột là gì?
:::

::: exercise exr:cgt-kayles-first {level=2}
Chứng tỏ mà không dùng các giá trị của Kayles rằng người đi trước thắng trên mọi hàng $n \ge 1$ con ki. (Dùng một nước đi đầu tiên để lại hai hàng bằng nhau, rồi một chiến lược ghép cặp.)
:::

::: exercise exr:cgt-nim-sum-props {level=2}
Cho $a$, $b$ và $c$ là các số tự nhiên.

1. Chứng tỏ rằng $a + b = (a \oplus b) + 2 d$, trong đó $d$ là số mà chữ số nhị phân ở mỗi vị trí bằng 1 khi cả $a$ và $b$ đều có chữ số 1 ở đó.
2. Suy ra rằng $a \oplus b \le a + b$, và $a \oplus b$ và $a + b$ cùng chẵn hoặc cùng lẻ.
3. Chứng tỏ rằng nếu $a \oplus b \oplus c = 0$, thì số lớn nhất trong $a$, $b$ và $c$ nhiều nhất bằng tổng của hai số còn lại.
:::

::: exercise exr:cgt-dominoes {level=2}
Hai người chơi lần lượt đặt các quân domino lên một bàn có $m$ hàng và $n$ cột. Mỗi quân domino phủ hai ô trống có chung một cạnh, và người chơi không thể đặt quân domino là người thua. Chứng tỏ rằng người đi sau thắng khi $m$ và $n$ đều chẵn, và người đi trước thắng khi $m$ chẵn và $n$ lẻ.
:::

::: exercise exr:cgt-pegs-small {level=2}
Lấy $n = 4$ và $k = 2$ trong @prop:cgt-pegs. Với mỗi nước đi đầu tiên trong bốn nước đi đầu tiên của Alice, đưa ra nước đáp trả của Bob theo chứng minh, và chơi ván đến cuối. Sau đó lấy $n = 5$ và $k = 2$, và tìm mọi nước đi đầu tiên thắng của Alice bằng một phép tìm kiếm.
:::

::: exercise exr:cgt-sum-values {level=2}
Một thế là tổng của một đống 11 viên sỏi trong trò chơi trừ với $S = \{1, 2\}$ và một đống 12 viên sỏi trong trò chơi trừ với $S = \{1, 3, 4\}$. Tìm giá trị Grundy của tổng và mọi nước đi thắng.
:::

::: exercise exr:cgt-hex-small {level=2}
Đánh số các hàng của một bàn Hex từ 0 ở trên cùng và các ô của mỗi hàng từ 0 ở bên trái. Mỗi hàng dịch nửa ô sang phải so với hàng trên, như trong @fig:cgt-hex, nên ô $(r, c)$ chạm vào $(r, c \pm 1)$, $(r - 1, c)$, $(r - 1, c + 1)$, $(r + 1, c - 1)$ và $(r + 1, c)$. Người đi trước nối cạnh trên với cạnh dưới.

1. Trên bàn 2 hàng, tìm một nước đi đầu tiên thắng, và các nước đáp trả tiếp theo.
2. Trên bàn 3 hàng, chứng tỏ rằng người đi trước thắng với viên đá đầu tiên ở tâm $(1, 1)$.
:::

::: exercise exr:cgt-rook-queen {level=2}
Một quân xe đứng trên ô $(a, b)$ của một bàn cờ lớn, với các cột và hàng được đánh số từ 0 ở góc dưới bên trái. Một nước đi chuyển nó một số dương bất kỳ ô sang trái hoặc xuống dưới. Người chơi không thể đi là người thua.

1. Chứng tỏ rằng trò chơi này là trò chơi Nim với hai đống, và tìm các thế P của nó.
2. Bây giờ một quân hậu đứng trên $(a, b)$, và nó cũng có thể đi một số ô bất kỳ theo đường chéo xuống về bên trái. Chứng tỏ rằng trò chơi này là trò chơi Wythoff, và tìm một nước đi thắng từ $(9, 14)$.
:::

::: exercise exr:cgt-grundy-code {level=2 compute=true}
Dùng chương trình examples/D11/grundy, với hàm Subtraction, để tính các giá trị Grundy của trò chơi trừ với $S = \{2, 5, 6\}$ cho các đống từ 0 đến 40. Tìm chu kỳ, và chứng minh nó bằng phép thử sau @lem:cgt-subtraction-period.
:::

::: exercise exr:cgt-nim-player {level=2 compute=true}
Viết một chương trình chơi Nim với một người. Nó đọc các đống, và đến lượt mình, nó dùng hàm NimMove của examples/D11/grundy. Khi không có nước đi nào thắng, nó lấy một viên sỏi từ đống lớn nhất và chờ một sai lầm. Chơi với nó từ các đống 3, 4 và 5, cả khi là người đi trước lẫn khi là người đi sau.
:::

::: exercise exr:cgt-misere {level=3}
Trong Nim misère, luật chơi giống trò chơi Nim, nhưng người lấy viên sỏi cuối cùng thua. Cho một thế có ít nhất một viên sỏi. Chứng tỏ rằng nó là một thế P đúng trong hai trường hợp. Hoặc có một đống có ít nhất 2 viên sỏi và tổng Nim bằng 0, hoặc mọi đống có nhiều nhất 1 viên sỏi và số đống có 1 viên sỏi là lẻ.
:::

::: exercise exr:cgt-staircase {level=3}
Chứng minh khẳng định ở cuối Mục 4 về các đồng xu trên một hàng: với các khoảng trống $g_1, g_2, \dots$ được định nghĩa ở đó, một thế là thế P đúng khi $g_1 \oplus g_3 \oplus g_5 \oplus \dots = 0$.
:::

::: exercise exr:cgt-two-moves {level=3}
Cho $1 \le a < b$, và xét trò chơi trừ với $S = \{a, b\}$. Cho $r$ là số dư của $n$ khi chia cho $a + b$. Chứng tỏ rằng đống $n$ là một thế P đúng khi $r < b$ và số dư của $r$ khi chia cho $2a$ nhỏ hơn $a$. Kiểm tra quy tắc với @exr:cgt-sub-25.
:::

::: exercise exr:cgt-wythoff-mex {level=3}
Tính các giá trị Grundy của các thế $(a, b)$ của trò chơi Wythoff với $a, b \le 5$. Sau đó chứng minh rằng trong mỗi hàng của bảng đầy đủ, tức là các thế $(a, 0), (a, 1), (a, 2), \dots$ với $a$ cố định, mọi số tự nhiên xuất hiện đúng một lần.
:::

::: exercise exr:cgt-kayles-period {level=4 source=guy1956}
Cho $n_0 \ge 0$ và $p \ge 1$, và giả sử rằng $K(n + p) = K(n)$ với mọi $n$ thỏa mãn $n_0 \le n < 2 n_0 + p + 2$. Chứng minh rằng $K(n + p) = K(n)$ với mọi $n \ge n_0$. Sau đó dùng chương trình examples/D11/grundy để kiểm tra điều kiện với $n_0 = 71$ và $p = 12$, và kết luận rằng các giá trị của Kayles có chu kỳ 12 từ 71 trở đi [@guy1956].
:::

::: exercise exr:cgt-hex-theorem {level=4 source=gale1979}
Chứng minh @thm:cgt-hex: trên một bàn Hex đầy, đúng một trong hai người chơi có một chuỗi nối hai cạnh [@gale1979].
:::

## Cùng trao đổi

- Các chứng minh của @thm:cgt-chomp và @prop:cgt-hex-first cho thấy một chiến lược thắng tồn tại, nhưng không đưa ra nó. Thảo luận với một người bạn xem một chứng minh như vậy có ích gì cho người chơi không, và nó cho bạn biết gì về trò chơi.
- Dạy trò chơi Nim cho một người bạn với ba chồng đồng xu. Chơi vài ván trong đó bạn thắng từ mọi thế N, rồi nhờ bạn mình tìm ra quy tắc của bạn từ dạng nhị phân của các đống.
- Một dự án nhỏ: dùng chương trình examples/D11/grundy để tính các giá trị của một trò chơi do bạn tự đặt ra, trong đó một nước đi có thể tách một đống, như trong Kayles. Ví dụ, chơi Kayles trong đó một nước đi phải làm đổ hai con ki đứng cạnh nhau. Tìm một chu kỳ, dài hơn chu kỳ của Kayles, và kiểm tra nó như trong @exr:cgt-kayles-period.
