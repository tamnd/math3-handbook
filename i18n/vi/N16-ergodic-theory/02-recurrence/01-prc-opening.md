---
title: "Bức ảnh trở lại"
source: content/N16-ergodic-theory/02-recurrence/01-prc-opening.md
source_hash: "eab40902"
translator: agent
reviewed_by: ""
---

## Một hoán vị của các điểm ảnh

Ánh xạ con mèo là ánh xạ $T(x, y) = (2x + y, \, x + y)$ của xuyến $\mathbb{T}^2$ (@def:sst-cat-map). Ma trận của nó $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ có định thức $1$, nên ma trận nghịch đảo cũng có các phần tử nguyên. Vậy $T$ hoán vị các điểm $(i/N, j/N)$, tức các điểm ảnh của ta.

Với mỗi hoán vị của một tập hữu hạn, có một lũy thừa là phép đồng nhất. Vì vậy mỗi bức ảnh đều trở lại, muộn nhất là sau số $t \ge 1$ nhỏ nhất có $A^t \equiv I$ modulo $N$. Đó là chu kỳ của ánh xạ con mèo trên lưới, và N10 tính được nó (@alg:sst-cat-period). Với $N = 124$ nó là $15$, với $N = 128$ nó là $96$, và với $N = 150$ nó là $300$. Trong @fig:prc-periods không chu kỳ nào lớn hơn $3N$, và chu kỳ chỉ bằng $3N$ với $N = 10$, $50$ và $250$.

::: figure fig:prc-periods {fig=n16-prc-periods width=0.95}
Chu kỳ của ánh xạ con mèo trên lưới $N \times N$ điểm ảnh với $N \le 300$. Đường nét đứt là $3N$.
:::

## Không bức ảnh nào trên xuyến trở lại

Bây giờ cho bức ảnh là một tập $E$ trên chính xuyến, với $0 < m(E) < 1$ theo độ đo Lebesgue $m$. Chương 4 chứng minh rằng $m(E \cap T^{-n}E)$ dần tới $m(E)^2$, và rằng không $T^n$ nào với $n \ge 1$ đưa $E$ về đúng tập ấy, kể cả khi cho phép sai khác một tập không.

Một điểm có trở lại không? Các điểm có tọa độ hữu tỉ thì có, vì chúng nằm trên một lưới. Đó là tất cả các điểm tuần hoàn (@prop:sst-cat-periodic), và chúng tạo thành một tập không.

Điều còn lại là sự quay lại *gần* điểm xuất phát. Một điểm ảnh là một hình vuông nhỏ $S$. Với $x \in S$, có một $n \ge 1$ với $T^n x \in S$ hay không? Mục sau trả lời là có, với hầu mọi $x$, và vô hạn lần, cho mọi ánh xạ bảo toàn một độ đo hữu hạn. Sau đó ta hỏi một lần quay lại mất trung bình bao lâu, và những điểm đầu tiên của $S$ quay lại sớm đến đâu. Ta cũng hỏi một điểm có thể ở gần điểm xuất phát của nó tại tất cả các thời điểm $n, 2n, \dots, kn$ hay không.

::: check chk:prc-opening
1. Tìm bằng tay chu kỳ của ánh xạ con mèo trên lưới với $N = 2$.
2. Vì sao một bức ảnh với $N = 150$ có thể trở lại sau ít hơn $300$ bước?
:::
