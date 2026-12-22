---
title: "Các đường thẳng cắt bốn đường thẳng"
source: content/G7-algebraic-varieties/10-grassmannians/01-grsm-opening.md
source_hash: "49634b08"
translator: agent
reviewed_by: ""
---

## Bốn đường thẳng trong tọa độ

Ba đường thẳng trong không gian đôi một không cắt nhau có nhiều đường cắt chung, tức là các đường thẳng cắt cả ba đường. Có bao nhiêu đường trong số đó cũng cắt một đường thẳng thứ tư?

Ta tính một ví dụ. Viết các điểm của $\mathbb{P}^3$ là $[u_0 : u_1 : v_0 : v_1]$, hay $[u : v]$ với hai vectơ $u, v \in k^2$ không cùng bằng $0$. Cho $A$ là một ma trận $2 \times 2$ trên $k$. Bốn đường thẳng là
$$ L_1 : u = 0 , \qquad L_2 : v = 0 , \qquad L_3 : u = v , \qquad L_4 : u = Av . $$ {#eq:grsm-model}
Mỗi đường trong số đó được cho bởi hai phương trình tuyến tính.

::: example ex:grsm-golden (Hai đường cắt chung và tỉ số vàng)
Cho $L$ là một đường thẳng cắt $L_1$, $L_2$ và $L_3$. Nó có một điểm $[0 : b]$ trên $L_1$ và một điểm $[a : 0]$ trên $L_2$, với $a, b \ne 0$. Hai điểm này khác nhau, nên $L$ gồm các điểm $[sa : tb]$. Một trong số đó nằm trên $L_3$, nên $sa = tb$ với một $(s, t) \ne (0, 0)$ nào đó. Do đó $a$ và $b$ tỉ lệ với nhau, và ta có thể lấy $b = a$. Vậy
$$ L = T_a = \{ [sa : ta] : [s : t] \in \mathbb{P}^1 \} , \qquad a \in k^2 , \ a \ne 0 . $$ {#eq:grsm-transversal}
Ngược lại, mỗi $T_a$ cắt $L_1$, $L_2$ và $L_3$, tại các điểm có $s = 0$, có $t = 0$ và có $s = t$.

Đường thẳng $T_a$ cắt $L_4$ khi và chỉ khi $sa = tAa$ với một $(s, t) \ne (0, 0)$ nào đó. Với $t = 0$ điều này cho cả $s = 0$, nên $t \ne 0$. Do đó điều kiện nói rằng $a$ là một [[eigenvector|vectơ riêng]] của $A$, với trị riêng $s/t$. Vậy các đường cắt chung của bốn đường thẳng ứng với các đường thẳng riêng của $A$.

Lấy
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix} . $$
Đa thức đặc trưng của nó là $x^2 - x - 1$. Trên $\mathbb{R}$ nó có hai nghiệm $\varphi = (1 + \sqrt 5)/2$, tức là tỉ số vàng, và $1 - \varphi = -1/\varphi$. Các vectơ riêng là $(\varphi, 1)$ và $(1 - \varphi, 1)$. Vậy có đúng hai đường thẳng cắt cả bốn đường thẳng (@fig:grsm-opening). Các tọa độ của chúng cần đến $\sqrt 5$, mặc dù các phương trình của bốn đường thẳng chỉ có các hệ số $0$, $1$ và $-1$.
:::

Các ma trận khác cho những câu trả lời khác. Với
$$ A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} $$
đa thức đặc trưng là $x^2 + 1$. Trên $\mathbb{R}$ không có đường cắt chung nào. Trên $\mathbb{C}$ có hai đường, với các trị riêng $i$ và $-i$. Vậy một hình trong không gian thực có thể không cho thấy đường nào ở nơi thật ra có hai đường. Với một ma trận vô hướng $A$ mọi vectơ khác không đều là vectơ riêng, và có vô hạn đường cắt chung.

## Một không gian các đường thẳng

Vì sao con số này phải hữu hạn, và vì sao là hai? Một đường thẳng trong không gian có bốn tham số. Nói chung nó được cho bởi các điểm mà tại đó nó cắt hai mặt phẳng cố định, và mỗi điểm này có hai tọa độ. Cắt một đường thẳng cho trước là một điều kiện. Vậy bốn điều kiện phải để lại hữu hạn đường thẳng. Đây chỉ là một phỏng đoán, và nó có thể sai, như các ma trận vô hướng cho thấy.

Để biến nó thành một chứng minh ta cần một đa tạp có các điểm là các đường thẳng của $\mathbb{P}^3$. Đó là đa tạp Grassmann của hai mục tiếp theo, một siêu mặt bậc $2$ trong $\mathbb{P}^5$. Cắt một đường thẳng cho trước là một phương trình tuyến tính trên nó. Bốn phương trình tuyến tính trong $\mathbb{P}^5$ nói chung để lại một đường thẳng, và một đường thẳng thường cắt một siêu mặt bậc $2$ tại hai điểm. Trong @sec:grsm-four-lines ta biến điều này thành một định lý.

::: check chk:grsm-opening
1. Cho $A$ là ma trận đường chéo với các phần tử $2$ và $3$, và cho $\operatorname{char} k = 0$. Tìm hai đường cắt chung của các đường thẳng @eq:grsm-model và các điểm mà tại đó chúng cắt $L_4$.
2. Với những $A$ nào thì các đường thẳng $L_3$ và $L_4$ cắt nhau? Với những $A$ nào thì $L_1$ và $L_4$ cắt nhau?
3. Cho $\operatorname{char} k = 5$ và cho $A$ là ma trận của @ex:grsm-golden. Có bao nhiêu đường thẳng cắt cả bốn đường thẳng?
:::
