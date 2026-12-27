---
title: "Dạng toàn phương bất kỳ"
source: content/C7-combinatorial-optimization/11-semidefinite/06-sdpr-quadratic.md
source_hash: "be15afa4"
translator: agent
reviewed_by: ""
---

## Ba dấu

Ta hãy làm cho dạng toàn phương
$$ x^{\mathsf T} A x = 2 (x_1 + x_2)^2 + 2 (x_1 + x_3)^2 + 4 (x_2 - x_3)^2 , \qquad A = \begin{bmatrix} 4 & 2 & 2 \\ 2 & 6 & -4 \\ 2 & -4 & 6 \end{bmatrix} $$ {#eq:sdpr-form}
lớn nhất có thể với các dấu $x_i = \pm 1$. Mỗi bình phương bằng 0 hoặc 4. Hai bình phương đầu muốn cả ba dấu bằng nhau, còn bình phương thứ ba muốn $x_2 \neq x_3$. Các dấu $(1, 1, -1)$ cho $8 + 0 + 16 = 24$, và các dấu bằng nhau cho 16. Giá trị lớn nhất là 24.

Khi thay các dấu bằng các vectơ đơn vị, giá trị là
$$ \sum_{i,j} a_{ij} \, v_i \cdot v_j = 16 + 4 v_1 \cdot v_2 + 4 v_1 \cdot v_3 - 8 v_2 \cdot v_3 = 25 - \lVert 2 v_2 + 2 v_3 - v_1 \rVert^2 . $$
Vậy nó nhiều nhất là 25. Nó bằng 25 khi $v_1 = 2(v_2 + v_3)$, tức là khi $v_2 \cdot v_3 = -\frac78$ và $v_1 \cdot v_2 = v_1 \cdot v_3 = \frac14$, và có các vectơ như vậy trong mặt phẳng.

Lát cắt lớn nhất là một trường hợp của bài toán này. Theo @eq:sdpr-laplacian, nó là dạng toàn phương với $A = \frac14 L$, và với $w \ge 0$ ma trận này nửa xác định dương. Nói chung, một ma trận nửa xác định dương $A$ có thể có các phần tử $a_{ij} > 0$ và các phần tử $a_{ij} < 0$ ở ngoài đường chéo. Khi đó chứng minh của Mục 11.3 không còn dùng được: nó so sánh hai vế theo từng cạnh, và việc này cần cùng một dấu ở mọi chỗ.

## Tích của các dấu

Cho $x_i$ là dấu của $g \cdot v_i$ với một vectơ ngẫu nhiên $g$. Tích $x_i x_j$ bằng $-1$ với xác suất $\frac{\theta_{ij}}{\pi}$ và bằng 1 trong trường hợp còn lại. Vậy
$$ \mathbb{E}[x_i x_j] = 1 - \frac{2 \theta_{ij}}{\pi} = \frac2\pi \Bigl( \frac\pi2 - \arccos(v_i \cdot v_j) \Bigr) = \frac2\pi \arcsin(v_i \cdot v_j) . $$ {#eq:sdpr-arcsine}
Ở gần 0, giá trị của hàm arcsin gần bằng đối số của nó. Trong ví dụ, mặt phẳng ngẫu nhiên cho giá trị kỳ vọng $16 + \frac2\pi (8 \arcsin\frac14 + 8 \arcsin\frac78) = 22.71\ldots$, khoảng 91 phần trăm của 25.

Để so sánh $\arcsin(v_i \cdot v_j)$ với $v_i \cdot v_j$ cho mọi cặp cùng một lúc, ta dùng chuỗi lũy thừa của arcsin. Nó chứa các lũy thừa của các phần tử của một ma trận, và với các lũy thừa này có một định lý của Schur.

::: lemma lem:sdpr-schur (Schur) {lean="none: phát biểu này là Matrix.PosSemidef.hadamard trong Mathlib"}
Cho $A$ và $B$ là các ma trận nửa xác định dương cỡ $n \times n$. Khi đó ma trận có các phần tử $a_{ij} b_{ij}$ nửa xác định dương.
:::

::: proof
Theo @prop:sdpr-gram, có các vectơ với $a_{ij} = u_i \cdot u_j$ và $b_{ij} = v_i \cdot v_j$. Khi đó
$$ a_{ij} b_{ij} = \sum_{k} u_i(k) u_j(k) \cdot \sum_{l} v_i(l) v_j(l) = \sum_{k, l} \bigl( u_i(k) v_i(l) \bigr) \bigl( u_j(k) v_j(l) \bigr) . $$
Đây là tích trong của hai vectơ dài: vectơ của $i$ có các tọa độ $u_i(k) v_i(l)$ với mọi cặp $(k, l)$. Vậy ma trận này là một bảng các tích trong, và @prop:sdpr-gram cho khẳng định.
:::

Đây không phải là tích ma trận: $AB$ thậm chí không nhất thiết đối xứng.

::: theorem thm:sdpr-nesterov (Nesterov) {lean="none: Mathlib không có thuật toán xấp xỉ"}
Cho $A$ là một ma trận nửa xác định dương cỡ $n \times n$, và cho $v_1, \dots, v_n$ là các vectơ đơn vị có giá trị $Z = \sum_{i,j} a_{ij} \, v_i \cdot v_j$. Khi đó các dấu $x$ của phép làm tròn bằng siêu phẳng ngẫu nhiên có
$$ \mathbb{E}[x^{\mathsf T} A x] = \frac2\pi \sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j) \ge \frac2\pi Z . $$
Nếu các vectơ có giá trị lớn nhất của bài toán quy hoạch vectơ, thì giá trị kỳ vọng này ít nhất là $\frac2\pi$ lần giá trị lớn nhất của $x^{\mathsf T} A x$ trên mọi $x \in \{-1, 1\}^n$.
:::

::: proof
Đẳng thức này là @eq:sdpr-arcsine, cả với $i = j$, khi đó hai vế bằng 1.

*Chuỗi.* Với $-1 < t < 1$, arcsin là tích phân của $(1 - s^2)^{-1/2}$ từ 0 đến $t$. Chuỗi nhị thức (@thm:binomial-series) và phép lấy tích phân từng số hạng (@prop:ps-integrate) cho
$$ \arcsin t = \sum_{k=0}^{\infty} c_k t^{2k+1} , \qquad c_k = \frac{1}{4^k (2k+1)} \binom{2k}{k} > 0 , \qquad c_0 = 1 . $$ {#eq:sdpr-series}
Ta cũng cần $t = \pm 1$. Với $0 < t < 1$, một tổng riêng $\sum_{k \le K} c_k t^{2k+1}$ nhiều nhất là $\arcsin t < \frac\pi2$. Cho $t$ tiến đến 1: $\sum_{k \le K} c_k \le \frac\pi2$ với mỗi $K$. Vậy $\sum_k c_k$ hội tụ, và theo tiêu chuẩn Weierstrass (@thm:weierstrass-m-test), chuỗi hội tụ đều trên $[-1, 1]$. Tổng của nó liên tục ở đó và trùng với arcsin ở bên trong, nên nó cũng trùng với arcsin tại hai đầu.

*Ma trận.* Cho $X$ là ma trận có các phần tử $x_{ij} = v_i \cdot v_j$, và cho $Y$ có các phần tử $\arcsin(x_{ij}) - x_{ij}$. Theo @eq:sdpr-series, $y_{ij} = \sum_{k \ge 1} c_k x_{ij}^{2k+1}$. Với mỗi $k$, ma trận có các phần tử $x_{ij}^{2k+1}$ nửa xác định dương, khi dùng @lem:sdpr-schur $2k$ lần. Các tổng với các thừa số $c_k > 0$ và các giới hạn giữ tính chất này, vì $z^{\mathsf T} Y z \ge 0$ là một điều kiện đóng. Vậy $Y \succeq 0$.

*Kết thúc.* Hai ma trận nửa xác định dương có $\langle A, Y \rangle \ge 0$, như trong phần 1 của @thm:ipm-sdp-duality. Điều này nói rằng $\sum_{i,j} a_{ij} \arcsin(v_i \cdot v_j) \ge Z$. Câu cuối đúng vì các dấu là các vectơ đơn vị trong một chiều, nên $Z$ ít nhất bằng giá trị lớn nhất trên các dấu.
:::

Con số này là $\frac2\pi = 0.6366\ldots$, nhỏ hơn $\alpha_{\mathrm{GW}}$. Đây là cái giá cho các ma trận có phần tử thuộc cả hai dấu. Trong ví dụ, định lý bảo đảm $15.9$ và giá trị trung bình là $22.7$. @exr:sdpr-two-over-pi cho thấy bằng một chứng minh có hướng dẫn rằng $\frac2\pi$ là tốt nhất có thể với phép làm tròn này.

Điều kiện $A \succeq 0$ là cần thiết. Cạm bẫy với các trọng số âm trong Mục 11.3 là một dạng toàn phương không nửa xác định, và ở đó không tỉ số nào đúng.

::: check chk:sdpr-quadratic
1. Cho $A$ là ma trận có mọi phần tử bằng 1. Tìm giá trị lớn nhất trên các dấu và trên các vectơ. Phép làm tròn bằng siêu phẳng ngẫu nhiên cho gì với các vectơ tối ưu?
2. Hai số hạng đầu của chuỗi là $t + \frac{t^3}{6}$. Tính chúng với $t = \frac14$, và so sánh với $\arcsin\frac14 = 0.25268\ldots$
:::
