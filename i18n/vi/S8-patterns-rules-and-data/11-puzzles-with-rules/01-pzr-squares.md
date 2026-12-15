---
title: Hình vuông có các tổng bằng nhau
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/01-pzr-squares.md
source_hash: "f3d206f5"
translator: agent
reviewed_by: ""
---

Một hình vuông có 8 đường: 3 hàng, 3 cột và 2 đường chéo. Kim muốn cả 8 đường có cùng một tổng. Tổng này phải bằng bao nhiêu?

::: proposition prop:pzr-fifteen (Tổng của mỗi đường)
Khi các số từ 1 đến 9 lấp đầy hình vuông và tất cả các đường của nó có cùng một tổng, thì mỗi đường có tổng bằng 15, và số ở giữa là 5.
:::

::: proof
3 hàng chứa tất cả 9 số, mỗi số một lần. Tổng của chúng là $1 + 2 + \dots + 9 = 45$. Vậy 3 hàng chia đều 45, và mỗi hàng có tổng bằng $45 \div 3 = 15$.

Bây giờ hãy lấy 4 đường đi qua ô giữa: hàng giữa, cột giữa và 2 đường chéo. Gộp lại, chúng có tổng bằng $4 \times 15 = 60$. Chúng chứa mỗi số một lần, nhưng chứa số ở giữa $m$ bốn lần, tức là thừa 3 lần. Ta được $45 + 3 \times m = 60$. Vậy $3 \times m = 15$, và $m = 5$.
:::

Khi 5 ở giữa, hai đầu của mỗi đường đi qua ô giữa có tổng bằng $15 - 5 = 10$. Vậy các cặp là 1 và 9, 2 và 8, 3 và 7, 4 và 6. @fig:pzr-square cho thấy một hình vuông đã giải xong.

::: figure fig:pzr-square {fig=s8-pzr-square width=0.9}
(a) Một hình vuông đã giải xong: mỗi đường trong 8 đường có tổng bằng 15. (b) Các ô cùng màu là hai đầu của một đường đi qua ô giữa. Chúng có tổng bằng 10.
:::

::: example ex:pzr-complete (Hoàn thành hình vuông)
Một hình vuông có 2 ở góc trên bên phải, 4 ở góc trên bên trái, và 5 ở giữa. Hãy hoàn thành nó.

Hàng trên cần $15 - 4 - 2 = 9$ ở ô giữa. Mỗi số ở viền và số đối diện với nó qua ô giữa cộng lại được 10. Vậy 6 nằm ở góc dưới bên phải, 8 ở góc dưới bên trái, và 1 ở ô giữa hàng dưới. Hàng giữa có 3 và 7: cột trái $4 + 3 + 8$ được 15, nên 3 nằm bên trái. Ta được hình vuông ở @fig:pzr-square.
:::

::: pitfall pit:pzr-diagonal (Quên các đường chéo)
Hình vuông của Lan có tổng 15 ở mỗi hàng và mỗi cột. Nhưng một đường chéo có tổng bằng 12. Hãy kiểm tra cả 8 đường, và đừng quên 2 đường chéo.
:::

::: check chk:pzr-squares
1. Trong hình vuông ở @fig:pzr-square, hãy cộng thêm 10 vào mỗi số. Bây giờ tổng của mỗi đường là bao nhiêu?
2. Các số từ 2 đến 10 lấp đầy một hình vuông, và tất cả các đường có cùng một tổng. Tổng này là bao nhiêu? Số ở giữa là số nào?
3. Số 1 có thể nằm ở giữa một hình vuông gồm các số từ 1 đến 9 không? Hãy nói vì sao.
:::
