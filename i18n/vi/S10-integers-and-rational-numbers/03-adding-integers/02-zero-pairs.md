---
title: "Cặp triệt tiêu"
source: content/S10-integers-and-rational-numbers/03-adding-integers/02-zero-pairs.md
source_hash: "46d667e7"
translator: agent
reviewed_by: ""
---

Leo chơi một trò chơi với một túi thẻ. Một thẻ tô đầy có dấu cộng được 1 điểm, và một thẻ trắng có dấu trừ được $-1$ điểm. Leo lấy ra 3 thẻ có dấu cộng và 3 thẻ có dấu trừ. Điểm của Leo là bao nhiêu? Mỗi thẻ có dấu cộng triệt tiêu một thẻ có dấu trừ, nên điểm của Leo là 0. Những tấm thẻ như vậy cho ta một cách thứ hai để cộng, mà không cần trục số.

## Thẻ có dấu

@fig:iad-zero-pair cho thấy hai loại thẻ. Một thẻ dương có giá trị 1, và một thẻ âm có giá trị $-1$. Một nhóm thẻ có giá trị bằng tổng của tất cả các thẻ trong nhóm. Một thẻ dương và một thẻ âm đặt cùng nhau có giá trị $1 + (-1)$. Trên trục số, đây là lần di chuyển 1 đơn vị sang trái từ 1, và nó dừng ở 0.

::: figure fig:iad-zero-pair {fig=s10-iad-zero-pair width=0.95}
(a) Một thẻ dương có giá trị 1, và một thẻ âm có giá trị $-1$. (b) Mỗi loại một thẻ tạo thành một cặp triệt tiêu, có giá trị 0. (c) Ba cặp triệt tiêu cũng có giá trị 0.
:::

::: definition def:iad-zero-pair (Cặp triệt tiêu) {lean="none: a school model for the sum of a number and its opposite; the proposition below states the rule"}
Một **cặp triệt tiêu** là một thẻ dương và một thẻ âm đặt cùng nhau. Một cặp triệt tiêu có giá trị 0.
:::

Mỗi cặp triệt tiêu có giá trị 0, nên bao nhiêu cặp triệt tiêu cũng có giá trị 0. Điều này cũng đúng với các số, chứ không chỉ với các thẻ. Một số và số đối của nó triệt tiêu nhau.

::: proposition prop:iad-opposites-cancel (Một số cộng với số đối của nó)
Với mỗi số $a$,
$$a + (-a) = 0.$$
:::

::: proof
Nếu $a$ là số dương, bắt đầu tại $a$ và di chuyển $\lvert -a \rvert = a$ đơn vị sang trái. Đó đúng bằng khoảng cách từ $a$ tới 0, nên lần di chuyển dừng ở 0. Nếu $a$ là số âm, $-a$ là số dương. Bắt đầu tại $a$, nằm bên trái 0 và cách 0 là $\lvert a \rvert$ đơn vị, và di chuyển $\lvert a \rvert$ đơn vị sang phải. Lần di chuyển dừng ở 0. Nếu $a = 0$, thì $0 + 0 = 0$.
:::

Vậy $5 + (-5) = 0$, $-2.5 + 2.5 = 0$ và $-\tfrac{1}{3} + \tfrac{1}{3} = 0$. Với các thẻ, 5 thẻ dương và 5 thẻ âm tạo thành 5 cặp triệt tiêu, có giá trị 0.

::: example ex:iad-zero-pair-non (Một phản ví dụ)
Hai thẻ âm không phải là một cặp triệt tiêu. Chúng có giá trị $-1 + (-1) = -2$. Một cặp triệt tiêu cần mỗi loại một thẻ. Cũng như vậy, $-5 + (-5)$ không bằng 0: nó bằng $-10$.
:::

## Cùng một giá trị theo nhiều cách

Một nhóm thẻ có thể biểu diễn cùng một số theo nhiều cách. @fig:iad-same-value cho thấy ba nhóm đều có giá trị 2. Nhóm thứ nhất có 2 thẻ dương. Nhóm thứ hai có 3 thẻ dương và 1 thẻ âm: một cặp triệt tiêu và còn lại 2 thẻ dương. Nhóm thứ ba có 5 thẻ dương và 3 thẻ âm: ba cặp triệt tiêu và còn lại 2 thẻ dương.

::: figure fig:iad-same-value {fig=s10-iad-same-value width=1}
Ba nhóm thẻ, mỗi nhóm có giá trị 2. (a) 2 thẻ dương. (b) 3 thẻ dương và 1 thẻ âm. (c) 5 thẻ dương và 3 thẻ âm. Các vòng nét đứt cho thấy các cặp triệt tiêu.
:::

::: proposition prop:iad-add-zero-pairs (Cặp triệt tiêu không làm thay đổi giá trị)
Nếu bạn đặt thêm các cặp triệt tiêu vào một nhóm thẻ, hoặc lấy các cặp triệt tiêu ra, giá trị của nhóm vẫn giữ nguyên.
:::

::: proof
Giá trị của một nhóm là tổng của tất cả các thẻ trong nhóm. Một cặp triệt tiêu có giá trị 0. Đặt thêm một cặp triệt tiêu là cộng 0 vào giá trị, và lấy một cặp ra là bớt đi 0. Theo @prop:iad-direction, cộng 0 không làm thay đổi một số. Vì vậy giá trị vẫn giữ nguyên.
:::

Để tìm giá trị của một nhóm, bạn lấy ra tất cả các cặp triệt tiêu. Các thẻ còn lại đều cùng một loại, và bạn có thể đếm chúng.

## Cộng bằng thẻ

Để cộng hai số bằng thẻ, bạn biểu diễn mỗi số thành một nhóm, gộp hai nhóm lại với nhau, rồi lấy ra các cặp triệt tiêu. @fig:iad-counters-sum cho thấy tổng $-7 + 4$ của câu hỏi mở đầu.

::: figure fig:iad-counters-sum {fig=s10-iad-counters-sum width=0.75}
Tổng $-7 + 4$ bằng thẻ: 7 thẻ âm và 4 thẻ dương. Bốn cặp triệt tiêu có giá trị 0, và còn lại 3 thẻ âm. Vậy $-7 + 4 = -3$.
:::

::: example ex:iad-counters (Cộng bằng thẻ)
Tìm $-7 + 4$ bằng thẻ.

Bước 1. Biểu diễn số thứ nhất. Đặt 7 thẻ âm cho $-7$.

Bước 2. Biểu diễn số thứ hai. Đặt 4 thẻ dương cho $4$.

Bước 3. Tạo các cặp triệt tiêu. Mỗi thẻ dương ghép cặp với một thẻ âm. Ta được 4 cặp triệt tiêu.

Bước 4. Lấy ra các cặp triệt tiêu và đếm những thẻ còn lại. Còn lại 3 thẻ âm, có giá trị $-3$. Vậy $-7 + 4 = -3$, đúng như Mai đã tìm được bằng nhiệt kế.
:::

::: pitfall pit:iad-left-over (Giữ dấu của những thẻ còn lại)
Sau khi lấy ra các cặp triệt tiêu, bạn hãy nhìn loại của những thẻ còn lại. Trong @fig:iad-counters-sum còn lại 3 thẻ, và chúng là thẻ âm. Vậy tổng là $-3$, chứ không phải 3. Loại của những thẻ còn lại cho ta dấu của tổng.
:::

::: check chk:iad-zero-pairs
1. Tìm $9 + (-9)$, $-0.4 + 0.4$ và $-12 + 12$.
2. Vẽ một nhóm thẻ có giá trị $-2$ và có 6 thẻ.
3. Dùng thẻ để tìm $5 + (-8)$ và $-6 + 2$.
4. Một nhóm có 7 thẻ dương và 4 thẻ âm. Bạn đặt thêm 3 cặp triệt tiêu. Bây giờ giá trị của nhóm là bao nhiêu?
:::
