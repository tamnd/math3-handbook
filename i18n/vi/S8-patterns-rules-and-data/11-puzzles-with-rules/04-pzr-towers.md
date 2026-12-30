---
title: Tháp Hà Nội
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/04-pzr-towers.md
source_hash: "3ca739b2"
translator: agent
reviewed_by: ""
---

Câu đố có 3 cái cọc, A, B và C. Trên cọc A có một số cái đĩa với các cỡ khác nhau, đĩa lớn nhất ở dưới cùng. Hãy chuyển tất cả các đĩa sang cọc C. Có hai quy tắc:

1. Mỗi lần chỉ chuyển một đĩa, từ một cọc sang một cọc khác.
2. Không bao giờ đặt một đĩa lớn hơn lên trên một đĩa nhỏ hơn.

Với 1 đĩa, chỉ cần 1 lần chuyển. Với 2 đĩa, bạn cần 3 lần chuyển, như ở @fig:pzr-two.

::: figure fig:pzr-two {fig=s8-pzr-two width=0.85}
Hai đĩa được chuyển từ cọc A sang cọc C trong 3 lần chuyển.
:::

Với 3 đĩa, hãy dùng các lần chuyển của 2 đĩa. Chuyển 2 đĩa trên cùng sang cọc B: 3 lần chuyển. Chuyển đĩa lớn sang cọc C: 1 lần chuyển. Chuyển 2 đĩa trên cùng từ B lên trên nó: 3 lần chuyển. Tất cả là $3 + 1 + 3 = 7$ lần chuyển, như ở @fig:pzr-three.

::: figure fig:pzr-three {fig=s8-pzr-three width=0.85}
Ba đĩa: 2 đĩa trên cùng được chuyển sang cọc B, đĩa lớn được chuyển sang cọc C, và 2 đĩa trên cùng được chuyển lên trên nó.
:::

Mỗi đĩa mới đều làm theo cùng một cách. Chuyển các đĩa ở trên nó đi, rồi chuyển đĩa mới, rồi lại chuyển các đĩa kia lên trên nó. Vậy số lần chuyển được nhân đôi rồi cộng thêm 1.

| Số đĩa | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Số lần chuyển | 1 | 3 | 7 | 15 | 31 | 63 |

::: proposition prop:pzr-moves (Số lần chuyển của tháp)
Quy tắc từ một số đến số tiếp theo là “nhân đôi rồi cộng 1”. Hãy cộng 1 vào mỗi số lần chuyển: bạn được 2, 4, 8, 16, 32 và 64, trong đó mỗi số gấp đôi số đứng trước nó. Vậy với $n$ đĩa, số lần chuyển là $2 \times 2 \times \dots \times 2 - 1$, với $n$ số 2.
:::

::: example ex:pzr-ten (Mười đĩa)
Với 10 đĩa, hãy nhân 10 số 2 với nhau: $2 \times 2 \times \dots \times 2 = 1024$. Câu đố cần $1024 - 1 = 1023$ lần chuyển.
:::

::: pitfall pit:pzr-add-two (Số lần chuyển không tăng theo cùng một bước nhảy)
Lan thấy 1, 3 và đoán 5 cho 3 đĩa, với bước nhảy 2 mỗi lần. Nhưng các bước nhảy là 2, 4, 8, 16: chúng gấp đôi lên. Hãy dùng quy tắc “nhân đôi rồi cộng 1”, chứ không phải “cộng 2”.
:::

::: check chk:pzr-towers
1. 7 đĩa cần bao nhiêu lần chuyển?
2. Với 4 đĩa, đĩa lớn nhất được chuyển mấy lần?
3. Với 3 đĩa, đĩa nhỏ nhất được chuyển ở các lần chuyển thứ 1, 3, 5 và 7. Với 4 đĩa, đĩa nhỏ nhất được chuyển ở những lần chuyển nào?
:::
