---
title: Lời giải
source: content/A1-linear-algebra/08-eigenvalues/solutions.md
source_hash: "b33b20e0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eig-eigenvectors
1. Có. $\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}(1, -1) = (2, -2) = 2(1, -1)$, nên trị riêng là 2.
2. Theo @prop:eig-powers, $A^4\mathbf{v} = 3^4\mathbf{v} = 81\mathbf{v}$ và $(A - 5I)\mathbf{v} = (3 - 5)\mathbf{v} = -2\mathbf{v}$.
3. Phép đối xứng giữ nguyên mọi vectơ trên trục $x$, nên $(1, 0)$ là một vectơ riêng ứng với 1. Nó đảo hướng mọi vectơ trên trục $y$, nên $(0, 1)$ là một vectơ riêng ứng với $-1$. Ma trận là $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$.
:::

::: answer chk:eig-charpoly
1. Vết bằng 3 và định thức bằng $2 - 6 = -4$, nên $p(\lambda) = \lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1)$. Các trị riêng là 4 và $-1$.
2. Vết bằng $1 + 1 + 3 = 5$ và định thức bằng $1 \cdot 1 \cdot 3 = 3$, theo @thm:trace-det-eigenvalues.
3. Ma trận là tam giác trên, nên theo @prop:eig-triangular các trị riêng của nó là 2, $-1$ và 5.
:::

::: answer chk:eig-eigenspaces
1. Với $5I$, ma trận $5I - 5I = 0$ có hạng 0, nên $E_5 = \mathbb{R}^2$. Với $\begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$, ma trận $A - 5I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có hạng 1, và $E_5$ là trục $x$.
2. Không. Theo @prop:eig-union-independent, tổng số chiều của các không gian riêng tối đa là 3, còn $2 + 2 + 2 = 6$.
3. Không. Nếu $A(\mathbf{u} + \mathbf{v}) = \mu(\mathbf{u} + \mathbf{v})$ thì $2\mathbf{u} + 7\mathbf{v} = \mu\mathbf{u} + \mu\mathbf{v}$, nên $(2 - \mu)\mathbf{u} + (7 - \mu)\mathbf{v} = \mathbf{0}$. Theo @thm:eigenvectors-independent, cả hai hệ số đều bằng 0, nên $\mu = 2$ và $\mu = 7$, điều này không thể xảy ra.
:::

::: answer chk:eig-diagonalization
1. Các trị riêng là 1 và 3. Với 1, $A - I = \begin{bmatrix} 0 & 2 \\ 0 & 2 \end{bmatrix}$ cho $(1, 0)$. Với 3, $A - 3I = \begin{bmatrix} -2 & 2 \\ 0 & 0 \end{bmatrix}$ cho $(1, 1)$. Vậy $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và $D = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. Kiểm tra: $AP = \begin{bmatrix} 1 & 3 \\ 0 & 3 \end{bmatrix} = PD$.
2. Có. Ma trận có ba trị riêng phân biệt, nên áp dụng được @cor:distinct-eigenvalues.
3. $A^2 = PD^2P^{-1} = PIP^{-1} = I$.
:::

::: answer chk:eig-multiplicities
1. Trị riêng duy nhất là 3, với bội đại số 3. Ma trận $A - 3I$ chỉ có một hàng khác không là $(0, 1, 0)$, nên hạng của nó là 1 và bội hình học là 2. Vì $2 < 3$, ma trận không chéo hóa được.
2. Theo @thm:multiplicity-bound, nó bằng 1 hoặc 2.
3. Với mọi $b$. Các trị riêng 1 và 4 phân biệt, nên áp dụng được @cor:distinct-eigenvalues.
:::

::: answer chk:eig-complex
1. Vết bằng 2 và định thức bằng 2, nên $\lambda^2 - 2\lambda + 2 = 0$ và $\lambda = 1 \pm i$. Mô-đun là $\sqrt{2}$, và các acgumen là $\pm 45^\circ$. Ma trận bằng $\sqrt{2}$ nhân với phép quay góc $45^\circ$.
2. Trị riêng thứ ba là $1 - i$, theo @prop:eig-conjugate. Vết bằng $2 + (1 + i) + (1 - i) = 4$ và định thức bằng $2(1 + i)(1 - i) = 4$.
3. Nếu các trị riêng không thực, chúng sẽ là một cặp $\lambda, \bar{\lambda}$ có tích $\lambda\bar{\lambda} = |\lambda|^2 \ge 0$. Nhưng tích này bằng $\det A < 0$. Vậy chúng là số thực, và vì tích của chúng âm nên một trị riêng dương và một trị riêng âm.
:::

::: answer chk:eig-recurrences
1. Với $\mathbf{u}_k = (a_{k+1}, a_k)$, ta có $A = \begin{bmatrix} 3 & -2 \\ 1 & 0 \end{bmatrix}$ và $p_A(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$. Các trị riêng là 1 và 2.
2. $a_k = c_1 + c_2 2^k$ với $c_1 + c_2 = 1$ và $c_1 + 2c_2 = 3$. Vậy $c_2 = 2$, $c_1 = -1$ và $a_k = 2^{k+1} - 1$. Kiểm tra: $a_2 = 3 \cdot 3 - 2 \cdot 1 = 7 = 2^3 - 1$.
3. Hệ thức truy hồi chính là quy tắc Fibonacci, với cùng ma trận $F$, nên tốc độ tăng do $\varphi \approx 1.618$ quyết định. Thật ra $L_k = \varphi^k + \psi^k$.
:::

::: answer chk:eig-power
1. $A\mathbf{x}_0 = (2, 1)$, chuẩn hóa thành $(1, 0.5)$. Sau đó $A\mathbf{x}_1 = (2, 0.5)$, chuẩn hóa thành $(1, 0.25)$. Phương pháp tìm ra trị riêng 2 với vectơ riêng $(1, 0)$, và thành phần thứ hai giảm một nửa sau mỗi bước, với tỉ số $1/2$.
2. Tỉ số là $9/10$, và $0.9^k = 10^{-3}$ khi $k = 3/\log_{10}(10/9) \approx 66$ bước.
3. Một số gần 2 nhưng khác 2, chẳng hạn $\sigma = 1.9$. Chính giá trị $\sigma = 2$ làm $B - 2I$ suy biến, và hệ ở bước 3 không có nghiệm duy nhất. Với $\sigma = 1.9$, khoảng cách đến các trị riêng 1, 2, 4 là 0.9, 0.1 và 2.1, và tỉ số là $0.1/0.9 \approx 0.11$.
:::

## Bài tập

::: solution exr:eig-find-two
1. $p(\lambda) = \lambda^2 - 4\lambda + 3 = (\lambda - 3)(\lambda - 1)$. Với 3: $(1, 1)$. Với 1: $(1, -1)$. Tổng là $4 = \operatorname{tr} A$ và tích là $3 = \det A$.
2. $p(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$. Với 1: $A - I = \begin{bmatrix} 4 & -2 \\ 6 & -3 \end{bmatrix}$ cho $(1, 2)$, và $A(1, 2) = (1, 2)$. Với 2: $A - 2I = \begin{bmatrix} 3 & -2 \\ 6 & -4 \end{bmatrix}$ cho $(2, 3)$, và $A(2, 3) = (4, 6)$. Tổng là 3 và tích là 2.
3. Lại là $p(\lambda) = \lambda^2 - 3\lambda + 2$, với các trị riêng 1 và 2. Với 1: $(1, 1)$, và $A(1, 1) = (1, 1)$. Với 2: $(1, 2)$, và $A(1, 2) = (2, 4)$.
:::

::: solution exr:eig-test-vectors
$A(1, 1, 0) = (3, 3, 0)$, nên $(1, 1, 0)$ là một vectơ riêng ứng với 3. $A(1, -1, 0) = (-1, 1, 0)$, một vectơ riêng ứng với $-1$. $A(0, 0, 1) = (0, 0, 3)$, một vectơ riêng ứng với 3. $A(1, 0, 0) = (1, 2, 0)$ không phải là bội của $(1, 0, 0)$, nên đây không phải là vectơ riêng. Ma trận $A - 3I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng 1, nên $E_3$ có số chiều 2, với cơ sở $(1, 1, 0)$, $(0, 0, 1)$.
:::

::: solution exr:eig-charpoly-three
1. Ma trận là tam giác, nên $p(\lambda) = (\lambda - 1)(\lambda - 4)(\lambda - 6)$ và các trị riêng là 1, 4 và 6.
2. Vết bằng 6. Các định thức con chính cấp 2 là $M_{11} = 0 \cdot 6 - (-11) \cdot 1 = 11$, $M_{22} = 0 \cdot 6 - 6 \cdot 0 = 0$ và $M_{33} = 0 \cdot 0 - 0 \cdot 1 = 0$, có tổng bằng 11. Khai triển theo hàng thứ nhất, $\det A = 6 \cdot (1 \cdot 1 - 0 \cdot 0) = 6$. Vậy $p(\lambda) = \lambda^3 - 6\lambda^2 + 11\lambda - 6 = (\lambda - 1)(\lambda - 2)(\lambda - 3)$, với các trị riêng 1, 2 và 3. Ma trận này là một ma trận đồng hành của đa thức, như trong @sec:recurrences.
:::

::: solution exr:eig-from-trace-det
1. $\lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$, nên các trị riêng là 2 và 3.
2. Một đáp án là $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Vết của nó bằng 2 và định thức bằng $-3$, nên $p(\lambda) = \lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$.
3. $\operatorname{tr} A = 2 + 2 - 1 = 3$ và $\det A = 2 \cdot 2 \cdot (-1) = -4$. Vì $\det A \neq 0$, ma trận khả nghịch.
:::

::: solution exr:eig-diagonalize-two
Vết bằng 2 và định thức bằng $-3$, nên các trị riêng là 3 và $-1$. Với 3, $A - 3I = \begin{bmatrix} -2 & 4 \\ 1 & -2 \end{bmatrix}$ cho $(2, 1)$. Với $-1$, $A + I = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$ cho $(2, -1)$. Vậy
$$ P = \begin{bmatrix} 2 & 2 \\ 1 & -1 \end{bmatrix} , \quad D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix} , \quad P^{-1} = \frac{1}{4}\begin{bmatrix} 1 & 2 \\ 1 & -2 \end{bmatrix} , $$
và
$$ A^k = PD^kP^{-1} = \frac{1}{4}\begin{bmatrix} 2 \cdot 3^k + 2(-1)^k & 4 \cdot 3^k - 4(-1)^k \\ 3^k - (-1)^k & 2 \cdot 3^k + 2(-1)^k \end{bmatrix} . $$
Với $k = 3$, công thức này cho $\begin{bmatrix} 13 & 28 \\ 7 & 13 \end{bmatrix}$. Tính bằng phép nhân, $A^2 = \begin{bmatrix} 5 & 8 \\ 2 & 5 \end{bmatrix}$ và $A^3 = A^2A = \begin{bmatrix} 13 & 28 \\ 7 & 13 \end{bmatrix}$.
:::

::: solution exr:eig-complex-two
Vết bằng 4 và định thức bằng $3 + 2 = 5$, nên $\lambda^2 - 4\lambda + 5 = 0$ và $\lambda = 2 \pm i$, với mô-đun $\sqrt{5}$. Với $\lambda = 2 - i$, hàng thứ hai của $A - \lambda I = \begin{bmatrix} -1 + i & -2 \\ 1 & 1 + i \end{bmatrix}$ cho $v_1 = -(1 + i)v_2$, nên $\mathbf{v} = (-1 - i, 1)$. Khi đó $\mathbf{x} = (-1, 1)$, $\mathbf{y} = (-1, 0)$, $a = 2$, $b = 1$, và
$$ P = \begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix} , \qquad C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} . $$
Cả $AP$ và $PC$ đều bằng $\begin{bmatrix} -3 & -1 \\ 2 & -1 \end{bmatrix}$.
:::

::: solution exr:eig-polynomial
1. Theo @prop:eig-powers, $A^j\mathbf{v} = \lambda^j\mathbf{v}$ với mỗi $j$, và $I\mathbf{v} = \mathbf{v}$. Vậy $q(A)\mathbf{v} = \sum_j c_jA^j\mathbf{v} = \sum_j c_j\lambda^j\mathbf{v} = q(\lambda)\mathbf{v}$.
2. Với $q(t) = t^3 - 2t + 1$, các vectơ riêng $(1, 1)$ và $(1, -2)$ của $A$ cho các trị riêng $q(5) = 116$ và $q(2) = 5$. Kiểm tra: $A^3 - 2A + I = \begin{bmatrix} 79 & 37 \\ 74 & 42 \end{bmatrix}$ có vết $121 = 116 + 5$.
3. Đặt $q(t) = t^2 - t$. Khi đó $q(A) = A^2 - A = 0$. Với một vectơ riêng $\mathbf{v}$, phần 1 cho $\mathbf{0} = q(A)\mathbf{v} = (\lambda^2 - \lambda)\mathbf{v}$. Vì $\mathbf{v} \neq \mathbf{0}$, ta có $\lambda^2 = \lambda$, nên $\lambda = 0$ hoặc $\lambda = 1$.
:::

::: solution exr:eig-transpose
1. $\lambda I - A^{\mathsf T} = (\lambda I - A)^{\mathsf T}$, và theo @prop:det-transpose hai ma trận này có cùng định thức.
2. $A^{\mathsf T} = \begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$. Với 5: $A^{\mathsf T} - 5I = \begin{bmatrix} -1 & 2 \\ 1 & -2 \end{bmatrix}$ cho $(2, 1)$. Với 2: $A^{\mathsf T} - 2I = \begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ cho $(1, -1)$. Các trị riêng giống như của $A$, nhưng các vectơ riêng thì không.
3. $(2, 1) \cdot (1, -2) = 0$. Tổng quát, giả sử $A^{\mathsf T}\mathbf{w} = 5\mathbf{w}$ và $A\mathbf{v} = 2\mathbf{v}$. Khi đó $5\,\mathbf{w} \cdot \mathbf{v} = (A^{\mathsf T}\mathbf{w}) \cdot \mathbf{v} = \mathbf{w} \cdot A\mathbf{v} = 2\,\mathbf{w} \cdot \mathbf{v}$, nên $\mathbf{w} \cdot \mathbf{v} = 0$.
:::

::: solution exr:eig-nilpotent
1. Nếu $N\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \neq \mathbf{0}$ thì $\mathbf{0} = N^k\mathbf{v} = \lambda^k\mathbf{v}$, nên $\lambda = 0$. Và 0 đúng là một trị riêng, vì $(\det N)^k = \det N^k = 0$ làm $N$ suy biến (@prop:eig-zero-singular).
2. Nếu $N = PDP^{-1}$ thì các phần tử trên đường chéo của $D$ là trị riêng của $N$, nên $D = 0$ theo phần 1, và $N = P0P^{-1} = 0$.
3. $N$ là ma trận tam giác với các số 0 trên đường chéo, nên $p_N(\lambda) = \lambda^3$. Khi đó $N^2 = \begin{bmatrix} 0 & 0 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ và $N^3 = N^2N = 0$.
:::

::: solution exr:eig-projection
1. Đẳng thức $\mathbf{x} = P\mathbf{x} + (\mathbf{x} - P\mathbf{x})$ là hiển nhiên. Khi đó $P(P\mathbf{x}) = P^2\mathbf{x} = P\mathbf{x}$, và $P(\mathbf{x} - P\mathbf{x}) = P\mathbf{x} - P^2\mathbf{x} = \mathbf{0}$.
2. Theo phần 1, các không gian riêng $E_1$ và $E_0$ cùng nhau sinh ra $\mathbb{R}^n$ (nếu một trong hai là $\{\mathbf{0}\}$ thì không gian kia là toàn bộ $\mathbb{R}^n$). Theo @prop:eig-union-independent, ghép các cơ sở của chúng lại cho một danh sách độc lập, nên chúng tạo thành một cơ sở của $\mathbb{R}^n$, và $P$ chéo hóa được. Khi đó $\operatorname{tr} P$ là tổng các trị riêng, tức là $\dim E_1$. Mỗi $P\mathbf{x}$ thuộc $E_1$, và mỗi $\mathbf{y}$ thuộc $E_1$ đều bằng $P\mathbf{y}$, nên $E_1$ là không gian cột của $P$, và $\dim E_1 = \operatorname{rank} P$.
3. Vết bằng $\frac{4}{5} + \frac{1}{5} = 1$, và hạng bằng 1, vì cột thứ hai bằng một nửa cột thứ nhất.
:::

::: solution exr:eig-double-root
1. Với $a_k = r^k$: $p\,r^{k+1} + q\,r^k = r^k(2r^2 - r^2) = r^{k+2}$. Với $a_k = k\,r^k$: $p(k + 1)r^{k+1} + qk\,r^k = r^{k+2}(2k + 2 - k) = (k + 2)r^{k+2}$.
2. Theo phần 1 và tính tuyến tính, $(c_1 + c_2 k)r^k$ là một nghiệm với mọi $c_1, c_2$. Cho trước $a_0$ và $a_1$, chọn $c_1 = a_0$ và $c_2 = a_1/r - a_0$ để hai số hạng đầu khớp nhau. Bằng quy nạp theo $k$, một nghiệm được xác định bởi hai số hạng đầu của nó, nên nó bằng $(c_1 + c_2 k)r^k$.
3. Ở đây $r = 2$, $c_1 = 0$ và $c_2 = \frac{1}{2}$, nên $a_k = k\,2^{k-1}$, như trong @ex:eig-repeated-root.
:::

::: solution exr:eig-two-state
1. $M(b, a) = ((1 - a)b + ab, ab + (1 - b)a) = (b, a)$, nên $(b, a)$ là một vectơ riêng ứng với 1. $M(1, -1) = (1 - a - b, a - 1 + b) = (1 - a - b)(1, -1)$, nên $(1, -1)$ là một vectơ riêng ứng với $1 - a - b$. Hai trị riêng này cũng có tổng bằng vết $2 - a - b$.
2. Vì $0 < a + b < 2$, ta có $-1 < 1 - a - b < 1$. Viết $(1, 0) = \frac{1}{a + b}(b, a) + \frac{a}{a + b}(1, -1)$. Theo @prop:eig-recurrence, $M^k(1, 0) = \frac{1}{a + b}(b, a) + \frac{a}{a + b}(1 - a - b)^k(1, -1)$, và vectơ này tiến tới $\frac{1}{a + b}(b, a)$.
3. Giới hạn là $\frac{1}{0.4}(0.3, 0.1) = (0.75, 0.25)$.
:::

::: solution exr:eig-defective-family
Ma trận là tam giác, nên $p_A(t) = (t - 1)^2(t - 2)$. Trị riêng 2 có cả hai bội đều bằng 1. Với trị riêng 1, bội đại số là 2, và $A - I = \begin{bmatrix} 0 & a & b \\ 0 & 0 & c \\ 0 & 0 & 1 \end{bmatrix}$. Nếu $a = 0$, các hàng của nó là bội của $(0, 0, 1)$, hạng bằng 1 và bội hình học bằng 2. Nếu $a \neq 0$, các hàng $(0, a, b)$ và $(0, 0, 1)$ độc lập, hạng bằng 2 và bội hình học bằng 1. Theo @cor:eig-diagonalizable-multiplicities, $A$ chéo hóa được khi và chỉ khi $a = 0$, với mọi $b$ và $c$.
:::

::: solution exr:eig-commuting
1. Giả sử $A\mathbf{v} = \lambda\mathbf{v}$. Khi đó $A(B\mathbf{v}) = BA\mathbf{v} = \lambda B\mathbf{v}$, nên $B\mathbf{v}$ thuộc $E_\lambda(A)$.
2. Mỗi trị riêng của $A$ có bội đại số 1, nên theo @thm:multiplicity-bound mỗi không gian riêng của $A$ là một đường thẳng. Nếu $\mathbf{v}$ là một vectơ riêng của $A$ thì theo phần 1, $B\mathbf{v}$ nằm trên đường thẳng chứa $\mathbf{v}$, nên $B\mathbf{v} = \mu\mathbf{v}$ với một số $\mu$ nào đó. Vì $\mathbf{v} \neq \mathbf{0}$, nó là một vectơ riêng của $B$, có thể ứng với $\mu = 0$.
3. Lấy $P$ có các cột là một cơ sở gồm các vectơ riêng của $A$. Theo phần 2, chúng cũng là vectơ riêng của $B$, nên theo @thm:diagonalizable-criterion cả $P^{-1}AP$ và $P^{-1}BP$ đều là ma trận chéo.
:::

::: hint exr:eig-shifted-power
1. Từ $\mathbf{x}_0 = \frac{1}{2}(1, 1) + \frac{1}{2}(1, -1)$, vectơ $\mathbf{x}_k$ là một bội của $(1 + 0.9^k, 1 - 0.9^k)$, và sai số là $2 \cdot 0.9^k/(1 + 0.9^k)$. Sai số xuống dưới $10^{-8}$ sau 182 bước.
2. Các trị riêng của $G - 0.85I$ là 0.15 và 0.05, với tỉ số $1/3$, và các vectơ riêng không đổi. Sai số vào khoảng $2 \cdot 3^{-k}$, và 18 bước là đủ.
3. $G - 0.95I = 0.05\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ có các trị riêng $0.05$ và $-0.05$, cùng độ lớn. Các vectơ lặp luân phiên giữa $(1, 0)$ và $(0, 1)$, như trong @ex:eig-power-fail.
:::

::: solution exr:eig-cayley-hamilton
1. Với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, ta có $A^2 = \begin{bmatrix} a^2 + bc & ab + bd \\ ac + cd & bc + d^2 \end{bmatrix}$ và $(a + d)A = \begin{bmatrix} a^2 + ad & ab + bd \\ ac + cd & ad + d^2 \end{bmatrix}$. Hiệu của chúng là $(bc - ad)I = -(\det A)I$.
2. Phần 1 cho $A\big((\operatorname{tr} A)I - A\big) = (\det A)I$, nên $A^{-1} = \frac{1}{\det A}\big((\operatorname{tr} A)I - A\big)$. Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, ma trận này là $\frac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$, và $A$ nhân với nó bằng $I$.
3. Giả sử $A = PDP^{-1}$. Khi đó $A^j = PD^jP^{-1}$, nên $p_A(A) = P\,p_A(D)\,P^{-1}$. Ma trận $p_A(D)$ là ma trận chéo với các phần tử $p_A(d_i)$, và chúng bằng 0 vì mỗi $d_i$ là một trị riêng. Vậy $p_A(A) = 0$. Mệnh đề này đúng với mọi ma trận vuông. Đó là định lý Cayley-Hamilton, và phần ghi chú của chương này kể lại lịch sử của nó.
:::

::: hint exr:eig-gershgorin
1. Hàng $i$ cho $(\lambda - a_{ii})v_i = \sum_{j \neq i} a_{ij}v_j$. Lấy độ lớn hai vế, dùng $|v_j| \le |v_i|$, rồi chia cho $|v_i| > 0$.
2. Các hình tròn có tâm 10, 5, 1 và bán kính 1, 2, 1. Trên trục số thực, chúng phủ $[9, 11]$, $[3, 7]$ và $[0, 2]$, và không giao nhau. Các trị riêng tính được vào khoảng $10.197$, $5.045$ và $0.758$, mỗi hình tròn chứa một trị riêng. Lưu ý rằng hình tròn thứ ba chạm 0, nên riêng các hình tròn không chứng minh được rằng ma trận khả nghịch.
3. Nếu $|a_{ii}| > R_i$ với mỗi $i$ thì 0 không nằm trong hình tròn nào, nên 0 không phải là trị riêng. Dùng @prop:eig-zero-singular.
:::

::: hint exr:eig-ab-ba
1. Nhân ra: cả hai vế đều bằng $\begin{bmatrix} AB & ABA \\ B & BA \end{bmatrix}$.
2. Ma trận $S = \begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix}$ có nghịch đảo $\begin{bmatrix} I_m & -A \\ 0 & I_n \end{bmatrix}$, nên hai ma trận khối này đồng dạng. Ma trận thứ nhất là tam giác dưới theo khối với các khối chéo $AB$ và $0_n$, nên đa thức đặc trưng của nó là $t^n p_{AB}(t)$; hãy chuyển vị nó để dùng @exr:block-triangular. Ma trận thứ hai cho $t^m p_{BA}(t)$.
3. Lấy $m = 1$, $A = \mathbf{w}^{\mathsf T}$ và $B = \mathbf{u}$. Khi đó $AB = \mathbf{w} \cdot \mathbf{u}$ có cỡ $1 \times 1$ và $BA = \mathbf{u}\mathbf{w}^{\mathsf T}$, nên $p_{\mathbf{u}\mathbf{w}^{\mathsf T}}(t) = t^{n-1}(t - \mathbf{w} \cdot \mathbf{u})$. Vì $p_{I + M}(t) = \det((t - 1)I - M) = p_M(t - 1)$, các trị riêng của $I + \mathbf{u}\mathbf{w}^{\mathsf T}$ là các số đó cộng thêm 1, với cùng các bội, nên theo @thm:trace-det-eigenvalues định thức bằng $1^{n-1}(1 + \mathbf{w} \cdot \mathbf{u})$.
:::
