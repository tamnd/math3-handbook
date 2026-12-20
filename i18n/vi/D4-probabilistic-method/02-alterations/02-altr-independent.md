---
title: Tập độc lập
source: content/D4-probabilistic-method/02-alterations/02-altr-independent.md
source_hash: "3ba52f97"
translator: agent
reviewed_by: ""
---

Một đồ thị có ít cạnh thì có một [[independent-set|tập độc lập]] lớn. Một tập đỉnh ngẫu nhiên là một khởi đầu tốt: nếu nó đủ nhỏ, nó chứa ít cạnh. Sau đó ta bỏ một đầu mút của mỗi cạnh nằm trong tập, và phần còn lại là độc lập.

::: theorem thm:altr-independent (Tập độc lập bằng phép xóa)
Cho $G$ là một đồ thị có $n$ đỉnh và bậc trung bình $d \ge 1$. Khi đó
$$ \alpha(G) \ge \frac{n}{2d} . $$
:::

::: proof
Đồ thị có $m = nd/2$ cạnh. Cho $0 < p \le 1$, và đưa mỗi đỉnh vào một tập $S$ với xác suất $p$, độc lập với các đỉnh khác. Đặt $X = \lvert S \rvert$, và gọi $Y$ là số cạnh có cả hai đầu mút trong $S$. Mỗi đỉnh nằm trong $S$ với xác suất $p$, và mỗi cạnh có cả hai đầu mút trong $S$ với xác suất $p^2$. Theo tính tuyến tính của kỳ vọng,
$$ \mathbb{E}[X - Y] = np - m p^2 = np - \frac{nd}{2} p^2 . $$
Lấy $p = 1/d$, giá trị này không vượt quá 1. Khi đó $\mathbb{E}[X - Y] = n/d - n/(2d) = n/(2d)$. Vậy với một kết cục nào đó, $X - Y \ge n/(2d)$. Cố định một tập $S$ như vậy, và bỏ một đầu mút của mỗi cạnh nằm trong $S$. Có nhiều nhất $Y$ đỉnh bị bỏ. Tập còn lại có ít nhất $X - Y \ge n/(2d)$ đỉnh, và không cạnh nào có cả hai đầu mút trong nó.
:::

Lựa chọn $p = 1/d$ là tốt nhất cho chứng minh này. Hàm $np - ndp^2/2$ của $p$ đạt giá trị lớn nhất tại nơi đạo hàm $n - ndp$ của nó bằng không, tức là tại $p = 1/d$. @fig:altr-independent cho thấy hai bước trên một đồ thị nhỏ.

::: figure fig:altr-independent {fig=d4-altr-independent width=1}
Một đồ thị có 16 đỉnh và 24 cạnh, nên $d = 3$. (a) Một tập ngẫu nhiên $S$ với $p = 1/3$, tô màu nhấn, và ba cạnh nằm trong $S$, vẽ đậm. (b) Một đầu mút của mỗi cạnh đậm bị bỏ (đỉnh rỗng). Bốn đỉnh còn lại tạo thành một tập độc lập.
:::

D3 đã chứng minh một cận tốt hơn. Theo định lý Caro và Wei (@thm:tur-caro-wei),
$$ \alpha(G) \ge \sum_{v} \frac{1}{\deg(v) + 1} \ge \frac{n}{d + 1} , $$
và bước thứ hai là @cor:tur-independence. Với $d$ lớn, cận này gần gấp đôi cận của @thm:altr-independent. Hợp của $n/(d + 1)$ bản sao rời nhau của $K_{d + 1}$ cho thấy $n/(d + 1)$ là tốt nhất có thể. Định lý Turán (@thm:tur-turan) là cùng điều đó cho đồ thị bù. Một đồ thị không có $K_{r + 1}$ có nhiều nhất bằng số cạnh của đồ thị Turán, và đồ thị bù của đồ thị Turán là hợp của các clique.

Vậy tại sao lại dùng chứng minh yếu hơn? Nó chỉ cần trung bình của hai số đếm, và nó áp dụng được ở những nơi chưa biết lập luận thứ tự nào. @exr:altr-hypergraph-independent cho phiên bản với các tập ba đỉnh, và chứng minh về chu vi vòng ở @sec:altr-girth loại bỏ các chu trình theo cùng cách.

::: example ex:altr-independent-small (Hai đồ thị nhỏ)
Đồ thị Petersen có $n = 10$ và $d = 3$. @thm:altr-independent cho $\alpha \ge 10/6$, nên $\alpha \ge 2$, và chặn của Caro và Wei cho $\alpha \ge 10/4$, nên $\alpha \ge 3$. Giá trị thực là $\alpha = 4$. Chu trình $C_{12}$ có $d = 2$. Hai cận cho 3 và 4, còn giá trị thực là 6. Các cận yếu với những đồ thị này vì chúng đúng cho mọi đồ thị, và hợp các bản sao của $K_{d+1}$ là trường hợp xấu nhất.
:::

Một tập độc lập của $G$ là một [[clique|clique]] của đồ thị bù $\overline{G}$, vì hai đỉnh kề nhau trong $\overline{G}$ khi và chỉ khi chúng không kề nhau trong $G$. Vậy @thm:altr-independent cũng cho một clique của $\overline{G}$ có ít nhất $n/(2d)$ đỉnh. @exr:altr-lean-complement phát biểu điều này trong Lean.

::: check chk:altr-independent
1. Chứng minh dùng $d \ge 1$ ở đâu?
2. Một đồ thị có 1000 đỉnh và 3000 cạnh. @thm:altr-independent và chặn của Caro và Wei cho gì về $\alpha(G)$?
3. Trong chứng minh, vì sao hai cạnh nằm trong $S$ có chung một đỉnh có thể chỉ tốn một lần bỏ?
:::
