---
title: Một mẫu, hai cách nhìn
source: content/S8-patterns-rules-and-data/02-growing-patterns/03-grw-matchsticks.md
source_hash: "2d720942"
translator: agent
reviewed_by: ""
---

Ben xếp các hình vuông thành một hàng bằng que diêm, như trong @fig:grw-sticks. Một hình vuông cần 4 que. Hai hình vuông cạnh nhau dùng chung một que, nên chúng cần 7 que, chứ không phải 8.

::: figure fig:grw-sticks {fig=s8-grw-sticks width=1}
Các hàng gồm 1, 2, 3 và 4 hình vuông làm bằng que diêm. Chúng cần 4, 7, 10 và 13 que.
:::

Các số đếm là 4, 7, 10, 13. Dãy nhảy theo bước 3: mỗi hình vuông mới cần một que ở trên, một que ở dưới và một que ở cạnh bên. Lan và Ben nhìn hàng 4 hình vuông theo hai cách, như trong @fig:grw-two-ways.

::: figure fig:grw-two-ways {fig=s8-grw-two-ways width=1}
Hai cách đếm 13 que của 4 hình vuông. (a) Lan nhìn thấy một hình vuông đầu tiên, rồi 3 que cho mỗi hình vuông trong 3 hình vuông còn lại. (b) Ben nhìn thấy một que ở bên trái, rồi 3 que cho mỗi hình vuông trong 4 hình vuông.
:::

::: example ex:grw-lan-way (Cách của Lan)
Lan nhìn thấy hình vuông đầu tiên gồm 4 que. Mỗi hình vuông còn lại thêm 3 que. Một hàng 4 hình vuông có thêm 3 hình vuông sau hình đầu tiên, nên nó cần $4 + 3 \times 3 = 13$ que. Một hàng 10 hình vuông cần $4 + 3 \times 9 = 31$ que.
:::

::: example ex:grw-ben-way (Cách của Ben)
Ben nhìn thấy một que ở bên trái. Rồi mỗi hình vuông thêm một que ở trên, một que ở dưới và một que ở cạnh phải: 3 que. Một hàng 4 hình vuông cần $1 + 3 \times 4 = 13$ que. Một hàng 10 hình vuông cần $1 + 3 \times 10 = 31$ que.
:::

Hai cách cho cùng một số, và điều đó là tất nhiên: chúng đếm cùng những que đó. Khi hai cách khớp nhau, bạn có thể chắc chắn về kết quả đếm. Cách của Ben dễ dùng hơn, vì số hình vuông đi thẳng vào phép nhân.

::: proposition prop:grw-sticks (Các hình vuông thành một hàng)
Một hàng $n$ hình vuông làm bằng que diêm cần $1 + 3 \times n$ que.
:::

::: proof (Vì sao lại như vậy)
Hãy đếm như Ben. Có một que ở bên trái. Mỗi hình vuông trong $n$ hình vuông thêm 3 que: một que ở trên, một que ở dưới và một que ở cạnh phải. Tức là $3 \times n$ que, và cùng với que ở bên trái là $1 + 3 \times n$.
:::

::: example ex:grw-kim-way (Một cách thứ ba)
Kim nói: “Mỗi hình vuông có 4 que, nên 4 hình vuông có $4 \times 4 = 16$ que. Nhưng 3 que nằm giữa các hình vuông được đếm hai lần.” Vậy hàng đó cần $16 - 3 = 13$ que. Cách này cũng cho 13.
:::

::: pitfall pit:grw-four-each (Bốn que cho mỗi hình vuông)
“Một hình vuông cần 4 que, nên 10 hình vuông cần 40 que.” Cách này đếm mỗi que dùng chung hai lần. Một hàng 10 hình vuông có 9 que dùng chung, nên nó cần $40 - 9 = 31$ que.
:::

::: check chk:grw-matchsticks
1. Một hàng 6 hình vuông cần bao nhiêu que? Hãy tìm đáp án theo hai cách.
2. Ben có 40 que. Bạn ấy có thể xếp được bao nhiêu hình vuông thành một hàng? Có thừa que nào không?
3. Một hàng hình tam giác làm bằng que diêm, mỗi hình tam giác lộn ngược so với hình bên cạnh, cần 3, 5, 7, 9 que cho 1, 2, 3, 4 hình tam giác. 10 hình tam giác cần bao nhiêu que?
:::
