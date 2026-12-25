---
title: "Đếm các hàm có cực điểm cho trước"
source: content/G6-riemann-surfaces/06-riemann-roch/01-rroc-examples.md
source_hash: "c2d6dc07"
translator: agent
reviewed_by: ""
---

Cố định một điểm $\infty$ trên một mặt Riemann compact và chỉ cho phép cực điểm tại đó, với cấp không quá $n$. Số các hàm độc lập tăng theo $n$. Trong ba ví dụ, ta biết số đó với mọi $n$.

Trong chương này, $X$ là một mặt Riemann compact giống $g$, và $K$ là một ước chính tắc trên $X$.

## Ba bảng

Trên $\mathbb{P}^1$, không gian $L(n \infty)$ gồm các đa thức bậc không quá $n$ (@prop:divl-sphere-spaces). Trên một xuyến $\mathbb{C}/\Lambda$, các hàm $1, \wp, \wp', \dots$ sinh ra $L(n [0])$ (@prop:divl-torus-spaces). Trên $y^2 = x^5 - 1$, một mặt giống $2$, các đơn thức $x^i y^j$ với $j \leq 1$ và $2i + 5j \leq n$ lập thành một cơ sở của $L(n \infty)$ (@prop:divl-hyperelliptic-basis). Số chiều của các không gian này như sau.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $l(n \infty)$ trên $\mathbb{P}^1$, $g = 0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| $l(n [0])$ trên $\mathbb{C}/\Lambda$, $g = 1$ | $1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $l(n \infty)$ trên $y^2 = x^5 - 1$, $g = 2$ | $1$ | $1$ | $2$ | $2$ | $3$ | $4$ | $5$ |

Ở hàng thứ nhất, hiệu $l(D) - \deg D$ luôn bằng $1$. Ở hàng thứ hai, hiệu đó bằng $1$ khi $n = 0$ và bằng $0$ khi $n \geq 1$. Ở hàng thứ ba, nó lần lượt là $1, 0, 0, -1, -1, -1, -1$. Trong mỗi hàng, nó dừng lại ở $1 - g$. Vậy giống, một con số đến từ tôpô, có thể đọc ra từ các hàm. Trong các bảng, số chiều $l(D)$ không bao giờ nhỏ hơn $\deg D + 1 - g$, và phần dôi
$$ l(D) - (\deg D + 1 - g) $$ {#eq:rroc-excess}
ở hàng thứ ba là $2, 1, 1, 0, 0, 0, 0$. Nó lớn khi $n$ nhỏ và bằng $0$ khi $n$ lớn.

## Bậc là chưa đủ

Trên $\mathbb{P}^1$, số $l(D)$ chỉ phụ thuộc vào $\deg D$. Trên một xuyến, điều này đúng khi $\deg D \neq 0$. Ở giống $2$, nó sai với nhiều bậc hơn.

::: example ex:rroc-degree-two (Bậc 2 ở giống 2)
Trên $y^2 = x^5 - 1$, đặt $Q_0 = (1, 0)$. Hàm $x$ nằm trong $L(2 \infty)$, nên $l(2 \infty) = 2$. Ta tính $l(Q_0 + \infty)$. Hàm $x - 1$ có một không điểm cấp $2$ tại $Q_0$ và một cực điểm cấp $2$ tại $\infty$. Với $f \in L(Q_0 + \infty)$, tích $f \cdot (x - 1)$ không có cực điểm ngoài $\infty$, có một cực điểm cấp không quá $3$ tại $\infty$, và có một không điểm tại $Q_0$. Theo bảng, tích đó có dạng $a + b x$ với $a, b \in \mathbb{C}$, và $a + b = 0$. Vậy $f \cdot (x - 1) = b (x - 1)$, và $f = b$ là hằng số. Do đó $l(Q_0 + \infty) = 1$, mặc dù $2 \infty$ và $Q_0 + \infty$ có cùng bậc.
:::

Vậy một công thức cho $l(D)$ cần một số hạng thứ hai nhìn thấy nhiều thông tin về $D$ hơn là bậc của nó. Trong bảng, số hạng này bằng $0$ khi bậc lớn.

## Phép đếm của Riemann

Năm 1857, Riemann đếm các hằng số trong một hàm có cực điểm cho trước. Cho $p_1, \dots, p_m$ là các điểm phân biệt của $X$, và cho phép một cực điểm đơn tại mỗi điểm. Cho $\sigma_i$ là một vi phân có cực điểm kép tại $p_i$, thặng dư $0$, và không có cực điểm nào khác (@thm:hodg-singularities), và cho $\omega_1, \dots, \omega_g$ là một cơ sở của $\Omega(X)$. Nếu $f$ có cực điểm không vượt quá các cực điểm được phép, thì
$$ df = c_1 \sigma_1 + \dots + c_m \sigma_m + b_1 \omega_1 + \dots + b_g \omega_g $$ {#eq:rroc-riemann-count}
với các số $c_i$ và $b_j$, vì có thể chọn vế phải có cùng các cực điểm như $df$, và hiệu của chúng là chỉnh hình. Ngược lại, vế phải là $df$ của một hàm $f$ khi và chỉ khi $2g$ chu kỳ của nó bằng $0$. Các hằng số $c_i$, $b_j$ và hằng số tích phân là $m + g + 1$ số, còn các chu kỳ cho $2g$ phương trình tuyến tính. Vậy có ít nhất
$$ m + g + 1 - 2g = m + 1 - g $$
hằng số còn tự do. Phép đếm là chính xác khi các phương trình độc lập. Chúng không nhất thiết độc lập, và khi đó có nhiều hằng số tự do hơn. Số các phương trình phụ thuộc chính là số hạng thứ hai.

Mục 6.2 thực hiện phép đếm này cho mọi ước hữu hiệu. Các Mục 6.3 và 6.4 xác định số hạng thứ hai. Số hạng đó là $l(K - D)$. Câu trả lời là định lý Riemann-Roch
$$ l(D) - l(K - D) = \deg D + 1 - g , $$
đúng với mọi ước $D$ trên $X$. Trên $y^2 = x^5 - 1$, ta có thể lấy $K = 2 \infty$ (@eq:divl-dx). Khi đó $l(K - n \infty) = l((2 - n) \infty)$ bằng $2, 1, 1, 0, 0, \dots$ với $n = 0, 1, 2, 3, 4, \dots$, và đó chính là danh sách các phần dôi.

::: check chk:rroc-examples
1. Trên một xuyến, tìm phần dôi @eq:rroc-excess với $D = n [0]$, $n \geq 0$, và so sánh nó với $l(-n [0])$.
2. Trên $y^2 = x^5 - 1$, chứng minh rằng $l(Q_0 + Q_1) = 1$ với hai điểm phân biệt $Q_0, Q_1$ có $y = 0$. Hãy nhân với $(x - x(Q_0))(x - x(Q_1))$.
3. Trong phép đếm của Riemann, lấy $m = 1$ và $g = 1$. Trên một xuyến, có bao nhiêu trong $2$ phương trình chu kỳ là độc lập?
:::
