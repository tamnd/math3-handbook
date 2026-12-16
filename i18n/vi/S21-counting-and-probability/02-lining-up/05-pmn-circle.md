---
title: "Bàn tròn"
source: content/S21-counting-and-probability/02-lining-up/05-pmn-circle.md
source_hash: "5d0ed266"
translator: agent
reviewed_by: ""
---

Bốn người bạn $A$, $B$, $C$ và $D$ ngồi quanh một cái bàn tròn có 4 chỗ. Với họ, chỉ thứ tự quanh bàn là quan trọng: ai ngồi bên trái và ai ngồi bên phải mỗi người. Nếu tất cả cùng dịch một chỗ theo cùng một chiều, cách ngồi không thay đổi.

Vậy hai cách ngồi là như nhau nếu cách này là một phép xoay của cách kia. Bốn người bạn có thể ngồi theo bao nhiêu cách khác nhau?

## Cố định một người

Xoay mỗi cách ngồi để $A$ ngồi ở chỗ trên cùng. Mỗi cách ngồi có đúng một phép xoay như vậy. Khi đó $B$, $C$ và $D$ điền ba chỗ còn lại, theo chiều kim đồng hồ từ $A$, theo thứ tự bất kỳ. Vậy có $3! = 6$ cách ngồi, như @fig:pmn-circle cho thấy.

::: figure fig:pmn-circle {fig=s21-pmn-circle width=1}
6 cách ngồi khác nhau của bốn người bạn quanh một bàn tròn. Trong mỗi cách ngồi, $A$ ngồi ở trên cùng, và ba người bạn còn lại ngồi theo chiều kim đồng hồ từ $A$ theo một trong $3! = 6$ thứ tự.
:::

::: theorem thm:pmn-circle (Các cách ngồi quanh bàn tròn)
Cho $n \ge 1$. Có $n$ người và một bàn tròn có $n$ chỗ, và hai cách ngồi khác nhau bởi một phép xoay bàn được coi là như nhau. Khi đó có $(n - 1)!$ cách ngồi khác nhau.
:::

::: proof
Chọn một người $P$. Mỗi cách ngồi có đúng một phép xoay đưa $P$ đến chỗ trên cùng, nên ta có thể đếm các cách ngồi có $P$ ở trên cùng. Đọc $n - 1$ người còn lại theo chiều kim đồng hồ từ $P$. Ta được một hoán vị của $n - 1$ người, và mỗi hoán vị cho đúng một cách ngồi. Theo @thm:pmn-orders, có $(n - 1)!$ hoán vị.
:::

Có một cách thứ hai để thấy kết quả đếm này. Đánh số các chỗ từ 1 đến $n$. Khi đó có $n!$ cách ngồi trên một hàng chỗ được đánh số. Mỗi cách ngồi quanh bàn tròn cho đúng $n$ cách trong số đó, mỗi cách ứng với một phép xoay bàn. Vậy có $\frac{n!}{n} = (n - 1)!$ cách ngồi quanh bàn tròn. Đây lại là ý tưởng của @sec:pmn-repeats: đếm mỗi đối tượng nhiều lần, rồi chia.

::: example ex:pmn-round-ten (Mười người khách quanh bàn tròn)
Mười người khách ở đầu chương bây giờ ngồi quanh một bàn tròn có mười chỗ. Theo @thm:pmn-circle, có $9! = 362\,880$ cách ngồi khác nhau. Số này bằng $\frac{1}{10}$ của 3 628 800 thứ tự trên một hàng.
:::

::: example ex:pmn-couples (Các cặp vợ chồng ngồi cạnh nhau)
Ba cặp vợ chồng ngồi quanh một bàn tròn có 6 chỗ, và mỗi cặp ngồi cạnh nhau. Họ có thể ngồi theo bao nhiêu cách?

Buộc mỗi cặp thành một khối. 3 khối ngồi quanh bàn theo $(3 - 1)! = 2$ thứ tự. Với mỗi thứ tự đó, mỗi cặp có thể ngồi theo 2 thứ tự bên trong khối của mình. Vậy có $2 \cdot 2 \cdot 2 \cdot 2 = 16$ cách ngồi.
:::

::: pitfall pit:pmn-necklace (Có thể lật một vòng cổ)
Năm hạt khác nhau được xâu trên một vòng cổ. Kai đếm được $(5 - 1)! = 24$ vòng cổ. Nhưng một vòng cổ cũng có thể lật lại, và việc này đổi chiều kim đồng hồ thành ngược chiều kim đồng hồ. Một cách ngồi quanh bàn thì không thể lật lại. Với 3 hạt trở lên, mỗi vòng cổ xuất hiện hai lần trong 24 thứ tự, nên có $\frac{24}{2} = 12$ vòng cổ. Luôn hỏi những phép di chuyển nào cho cùng một đối tượng.
:::

::: check chk:pmn-circle
1. 6 người có thể ngồi quanh một bàn tròn có 6 chỗ theo bao nhiêu cách?
2. Năm người ngồi quanh một bàn tròn có 5 chỗ, và Ann ngồi cạnh Ben. Có bao nhiêu cách ngồi?
3. Bạn có thể làm được bao nhiêu vòng cổ khác nhau với 6 hạt khác nhau?
4. Các chỗ của một bàn tròn được đánh số từ 1 đến $n$, và số của chỗ ngồi là quan trọng. Tại sao bây giờ có $n!$ cách ngồi?
:::
