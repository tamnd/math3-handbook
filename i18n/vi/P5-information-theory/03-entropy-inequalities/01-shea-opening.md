---
title: "Ba cái bóng"
source: content/P5-information-theory/03-entropy-inequalities/01-shea-opening.md
source_hash: "ec0ba0bd"
translator: agent
reviewed_by: ""
---

Một tập hữu hạn $A$ gồm các điểm trong $\mathbb{Z}^3$ được đặt trong một căn phòng. Ánh sáng từ trên cao chiếu cái bóng của tập này xuống sàn, và ánh sáng từ hai bên chiếu bóng của tập lên hai bức tường, mỗi bức một cái bóng. Các bóng có 4, 6 và 9 điểm. Tập $A$ có thể có bao nhiêu điểm?

Viết thành công thức, các cái bóng, hay *hình chiếu*, là ba tập
$$ A_{12} = \{(x, y) : (x, y, z) \in A\} , \quad A_{13} = \{(x, z) : (x, y, z) \in A\} , \quad A_{23} = \{(y, z) : (x, y, z) \in A\} . $$
Một điểm trên sàn có thể có nhiều điểm của $A$ ở phía trên. Vì vậy một hình chiếu không cho cận trên nào cho cỡ của $A$, nhưng hai hình chiếu thì có. Ta biết một điểm $(x, y, z)$ khi biết $(x, y)$ và $(x, z)$, nên $|A| \le 4 \cdot 6 = 24$. Hình chiếu thứ ba hẳn cũng giúp được, nhưng bằng cách nào?

::: example ex:shea-twelve (Mười hai điểm)
Lấy bốn điểm $(0, 0)$, $(0, 1)$, $(0, 2)$, $(1, 0)$ trên sàn, và đặt các điểm ở các độ cao 0, 1 và 2 phía trên mỗi điểm đó. Ta có 12 điểm. Hình chiếu lên mặt phẳng của $x$ và $z$ có $2 \cdot 3 = 6$ điểm, và hình chiếu lên mặt phẳng của $y$ và $z$ có $3 \cdot 3 = 9$ điểm. @fig:shea-shadows cho thấy tập này.
:::

::: figure fig:shea-shadows {fig=p5-shea-shadows width=0.72}
Mười hai điểm của @ex:shea-twelve, được vẽ thành các ô đơn vị, cùng với ba hình chiếu của chúng. Hình chiếu trên sàn có 4 ô, và các hình chiếu trên hai bức tường có 6 và 9 ô.
:::

## Một điểm ngẫu nhiên

Đây là cách làm của chương này. Chọn ngẫu nhiên một điểm $(X, Y, Z)$ của $A$, mỗi điểm với cùng xác suất. Khi đó $H(X, Y, Z) = \log |A|$. Cặp $(X, Y)$ là một điểm ngẫu nhiên của hình chiếu trên sàn. Cặp này không nhất thiết có phân phối đều trên hình chiếu đó, nhưng có nhiều nhất 4 giá trị, nên $H(X, Y) \le \log 4$. Tương tự, $H(X, Z) \le \log 6$ và $H(Y, Z) \le \log 9$.

Bây giờ giả sử ta đã biết rằng bất đẳng thức
$$ 2 H(X, Y, Z) \le H(X, Y) + H(X, Z) + H(Y, Z) $$ {#eq:shea-three}
đúng với mọi bộ ba biến ngẫu nhiên. Bất đẳng thức này nói rằng ba cặp, trong đó mỗi biến có mặt hai lần, có tổng entropy ít nhất bằng hai lần entropy của bộ ba. Khi đó
$$ 2 \log |A| \le \log 4 + \log 6 + \log 9 = \log 216 , $$
và $|A| \le \sqrt{216} = 14.70$. Vậy $A$ có nhiều nhất 14 điểm.

Bất đẳng thức @eq:shea-three là đúng. @sec:shea-han chứng minh nó trong vài dòng, bằng quy tắc dây chuyền và một tính chất của entropy. Trong chứng minh không còn chút hình học nào. Vì vậy chính các dòng này cũng dùng được cho các tam giác trong một đồ thị: khi đó các “điểm” là các bộ ba đỉnh và các “hình chiếu” là các cạnh.

::: example ex:shea-box (Một hình hộp)
Cho $A$ là hình hộp có $2 \cdot 3 \cdot 4 = 24$ điểm, với $x$ thuộc $\{1, 2\}$, $y$ thuộc $\{1, 2, 3\}$ và $z$ thuộc $\{1, 2, 3, 4\}$. Các hình chiếu của $A$ có $6$, $8$ và $12$ điểm, và $\sqrt{6 \cdot 8 \cdot 12} = \sqrt{576} = 24$. Với một hình hộp, cận là chính xác. Các tọa độ của một điểm ngẫu nhiên của hình hộp là độc lập, và khi đó @eq:shea-three là một đẳng thức: cả hai vế đều bằng $2(\log 2 + \log 3 + \log 4)$.
:::

Khuôn mẫu của chương luôn như nhau. Để đếm một tập, hãy chọn một phần tử có phân phối đều trên tập đó. Entropy của phần tử này là lôgarit của cỡ của tập. Tách phần tử thành các phần, chặn entropy của toàn thể bằng entropy của các phần, và chặn mỗi phần bằng lôgarit của số giá trị của phần đó. Chỗ khó nằm ở cách chọn các phần.

::: check chk:shea-opening
1. Ba hình chiếu của một tập trong $\mathbb{Z}^3$ đều có 5 điểm. Bất đẳng thức @eq:shea-three cho cận nào?
2. Tìm một tập có 7 điểm mà cả ba hình chiếu đều có 5 điểm.
3. Hình chiếu trên sàn của một tập có một điểm. Chỉ ra rằng hai hình chiếu kia có cùng cỡ, và so sánh cận từ @eq:shea-three với cỡ của tập.
:::
