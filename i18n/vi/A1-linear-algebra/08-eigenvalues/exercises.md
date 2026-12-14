---
title: Bài tập
source: content/A1-linear-algebra/08-eigenvalues/exercises.md
source_hash: "e307f2e5"
translator: agent
reviewed_by: ""
---

::: exercise exr:eig-find-two {level=1}
Tìm các trị riêng và một vectơ riêng ứng với mỗi trị riêng.

1. $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$
2. $\begin{bmatrix} 5 & -2 \\ 6 & -2 \end{bmatrix}$
3. $\begin{bmatrix} 0 & 1 \\ -2 & 3 \end{bmatrix}$

Kiểm tra mỗi đáp số bằng $A\mathbf{v} = \lambda\mathbf{v}$, và so sánh tổng và tích các trị riêng với vết và định thức.
:::

::: exercise exr:eig-test-vectors {level=1}
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix}$. Trong các vectơ $(1, 1, 0)$, $(1, -1, 0)$, $(0, 0, 1)$ và $(1, 0, 0)$, vectơ nào là vectơ riêng của $A$, và ứng với trị riêng nào? Tìm một cơ sở và số chiều của không gian riêng $E_3$.
:::

::: exercise exr:eig-charpoly-three {level=1}
Tìm đa thức đặc trưng và các trị riêng của mỗi ma trận sau. Dùng @eq:eig-charpoly-small cho ma trận thứ hai.

1. $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ 0 & 0 & 6 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 0 & 6 \\ 1 & 0 & -11 \\ 0 & 1 & 6 \end{bmatrix}$
:::

::: exercise exr:eig-from-trace-det {level=1}
1. Một ma trận $2 \times 2$ có vết bằng 5 và định thức bằng 6. Tìm các trị riêng của nó.
2. Tìm một ma trận $2 \times 2$ không phải ma trận tam giác có các trị riêng 3 và $-1$.
3. Một ma trận $3 \times 3$ có các trị riêng 2, 2 và $-1$. Tìm $\operatorname{tr} A$ và $\det A$. $A$ có khả nghịch không?
:::

::: exercise exr:eig-diagonalize-two {level=1}
Chéo hóa $A = \begin{bmatrix} 1 & 4 \\ 1 & 1 \end{bmatrix}$. Dùng phép phân tích để tìm công thức cho $A^k$, và kiểm tra nó với $A^3$ tính bằng hai phép nhân ma trận.
:::

::: exercise exr:eig-complex-two {level=1}
Tìm các trị riêng phức của $A = \begin{bmatrix} 1 & -2 \\ 1 & 3 \end{bmatrix}$ và mô-đun của chúng. Tìm một vectơ riêng ứng với trị riêng $2 - i$, và viết $A = PCP^{-1}$ như trong @prop:eig-real-form. Kiểm tra $AP = PC$.
:::

::: exercise exr:eig-polynomial {level=2}
Cho $A\mathbf{v} = \lambda\mathbf{v}$, và cho $q(t) = c_0 + c_1 t + \dots + c_m t^m$ là một đa thức. Viết $q(A) = c_0 I + c_1 A + \dots + c_m A^m$.

1. Chứng minh rằng $q(A)\mathbf{v} = q(\lambda)\mathbf{v}$.
2. Tìm các trị riêng của $A^3 - 2A + I$ với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
3. Chứng minh rằng nếu $A^2 = A$ thì mỗi trị riêng của $A$ bằng 0 hoặc 1.
:::

::: exercise exr:eig-transpose {level=2}
1. Chứng minh rằng $A$ và $A^{\mathsf T}$ có cùng đa thức đặc trưng.
2. Tìm các vectơ riêng của $A^{\mathsf T}$ với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, và so sánh chúng với các vectơ riêng của $A$.
3. Chứng minh rằng mỗi vectơ riêng của $A^{\mathsf T}$ ứng với 5 vuông góc với mỗi vectơ riêng của $A$ ứng với 2.
:::

::: exercise exr:eig-nilpotent {level=2}
Một ma trận vuông $N$ là lũy linh nếu $N^k = 0$ với một $k \ge 1$ nào đó.

1. Chứng minh rằng 0 là trị riêng duy nhất của một ma trận lũy linh.
2. Chứng minh rằng một ma trận lũy linh khác không thì không chéo hóa được.
3. Tìm $p_N$ với $N = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$, và kiểm tra rằng $N^3 = 0$.
:::

::: exercise exr:eig-projection {level=2}
Cho $P$ là ma trận cỡ $n \times n$ với $P^2 = P$.

1. Chứng minh rằng mỗi vectơ $\mathbf{x}$ là tổng của $P\mathbf{x}$ và $\mathbf{x} - P\mathbf{x}$, rằng $P\mathbf{x}$ thuộc $E_1$ khi nó khác không, và rằng $\mathbf{x} - P\mathbf{x}$ thuộc $E_0$ khi nó khác không.
2. Suy ra rằng $P$ chéo hóa được, và $\operatorname{tr} P = \operatorname{rank} P$.
3. Kiểm tra phần 2 với phép chiếu $\frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ của @ex:eig-gallery.
:::

::: exercise exr:eig-double-root {level=2}
Giả sử phương trình $\lambda^2 - p\lambda - q = 0$ có nghiệm kép $r \neq 0$, tức là $p = 2r$ và $q = -r^2$.

1. Chứng minh rằng $a_k = r^k$ và $a_k = k\,r^k$ đều là nghiệm của $a_{k+2} = p\,a_{k+1} + q\,a_k$.
2. Chứng minh rằng mọi nghiệm đều có dạng $a_k = (c_1 + c_2 k)\,r^k$.
3. Giải $a_{k+2} = 4a_{k+1} - 4a_k$ với $a_0 = 0$ và $a_1 = 1$, và so sánh với @ex:eig-repeated-root.
:::

::: exercise exr:eig-two-state {level=2}
Cho $0 < a, b < 1$ và $M = \begin{bmatrix} 1 - a & b \\ a & 1 - b \end{bmatrix}$. Tổng các phần tử trên mỗi cột của $M$ bằng 1.

1. Chứng minh rằng các trị riêng của $M$ là 1 và $1 - a - b$, và tìm một vectơ riêng ứng với mỗi trị riêng.
2. Chứng minh rằng $|1 - a - b| < 1$, và tìm giới hạn của $M^k\mathbf{x}$ khi $k \to \infty$ với $\mathbf{x} = (1, 0)$.
3. Với $a = 0.1$ và $b = 0.3$, hãy tính giới hạn đó. Chương 9 gọi một ma trận như vậy là ma trận Markov.
:::

::: exercise exr:eig-defective-family {level=3}
Với những số $a$, $b$, $c$ nào thì $A = \begin{bmatrix} 1 & a & b \\ 0 & 1 & c \\ 0 & 0 & 2 \end{bmatrix}$ chéo hóa được? Trong mỗi trường hợp, hãy cho biết cả hai bội của mỗi trị riêng.
:::

::: exercise exr:eig-commuting {level=3 lean=true}
Cho $A$ và $B$ là các ma trận cỡ $n \times n$ với $AB = BA$, và $A$ có $n$ trị riêng thực phân biệt.

1. Chứng minh rằng $B$ biến mỗi không gian riêng của $A$ vào chính nó.
2. Chứng minh rằng mỗi vectơ riêng của $A$ là một vectơ riêng của $B$.
3. Suy ra rằng có một ma trận $P$ chéo hóa được cả $A$ và $B$.
:::

::: exercise exr:eig-shifted-power {level=3 compute=true}
Cho $G = \begin{bmatrix} 0.95 & 0.05 \\ 0.05 & 0.95 \end{bmatrix}$, với các trị riêng 1 và 0.9.

1. Viết một chương trình cho phương pháp lũy thừa, hoặc dùng chương trình của @sec:power-method. Đếm số bước từ $\mathbf{x}_0 = (1, 0)$ cho đến khi thành phần thứ hai của $\mathbf{x}_k$ cách 1 không quá $10^{-8}$.
2. Thay vào đó, chạy phương pháp trên $G - 0.85I$. Giải thích vì sao cần ít bước hơn, và dự đoán số bước từ tỉ số của các trị riêng.
3. Điều gì xảy ra với $G - 0.95I$? Hãy giải thích bằng các trị riêng.
:::

::: exercise exr:eig-cayley-hamilton {level=3 lean=true}
1. Chứng minh rằng mọi ma trận $2 \times 2$ đều thỏa mãn $A^2 - (\operatorname{tr} A)A + (\det A)I = 0$.
2. Dùng phần 1 để viết $A^{-1}$ thành một tổ hợp của $A$ và $I$ khi $\det A \neq 0$, và kiểm tra với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
3. Cho $A$ là một ma trận chéo hóa được cỡ $n \times n$. Chứng minh rằng $p_A(A) = 0$, với ký hiệu của @exr:eig-polynomial.
:::

::: exercise exr:eig-gershgorin {level=4 source=gershgorin1931}
Năm 1931, Semyon Gershgorin đưa ra một miền mà các trị riêng của một ma trận phải nằm trong đó. Với một ma trận $A$ cỡ $n \times n$, gọi $R_i = \sum_{j \neq i} |a_{ij}|$ là tổng giá trị tuyệt đối của các phần tử ngoài đường chéo trên hàng $i$. Gọi $D_i$ là hình tròn trong $\mathbb{C}$ có tâm $a_{ii}$ và bán kính $R_i$.

1. Cho $A\mathbf{v} = \lambda\mathbf{v}$ với $\mathbf{v} \neq \mathbf{0}$, và cho $v_i$ là một thành phần của $\mathbf{v}$ có giá trị tuyệt đối lớn nhất. Dùng hàng $i$ của $A\mathbf{v} = \lambda\mathbf{v}$ để chứng minh $|\lambda - a_{ii}| \le R_i$. Vậy mỗi trị riêng nằm trong một trong các hình tròn $D_1, \dots, D_n$.
2. Vẽ các hình tròn với $\begin{bmatrix} 10 & 1 & 0 \\ 1 & 5 & 1 \\ 0 & 1 & 1 \end{bmatrix}$. Chúng cho biết gì về các trị riêng? So sánh với kết quả tính bằng phương pháp lũy thừa và bằng phép lặp nghịch đảo.
3. Một ma trận là chéo trội ngặt nếu $|a_{ii}| > R_i$ với mọi $i$. Chứng minh rằng một ma trận như vậy khả nghịch.
:::

::: exercise exr:eig-ab-ba {level=4 source=hornjohnson2013}
Cho $A$ là ma trận cỡ $m \times n$ và $B$ là ma trận cỡ $n \times m$, với $m \le n$.

1. Kiểm tra đẳng thức giữa các ma trận khối
$$ \begin{bmatrix} AB & 0 \\ B & 0 \end{bmatrix}\begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix} = \begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix}\begin{bmatrix} 0 & 0 \\ B & BA \end{bmatrix} . $$
2. Dùng @prop:similar-charpoly và @exr:block-triangular để suy ra $p_{BA}(t) = t^{n-m}\,p_{AB}(t)$. Vậy $AB$ và $BA$ có cùng các trị riêng khác không, với cùng bội đại số.
3. Cho $\mathbf{u}$ và $\mathbf{w}$ là các vectơ thuộc $\mathbb{R}^n$. Tìm các trị riêng của ma trận $\mathbf{u}\mathbf{w}^{\mathsf T}$ cỡ $n \times n$, và chứng minh rằng $\det(I + \mathbf{u}\mathbf{w}^{\mathsf T}) = 1 + \mathbf{w} \cdot \mathbf{u}$.

Đẳng thức này có trong [@hornjohnson2013, Section 1.3], ở đó nó được dùng để nghiên cứu trị riêng của các tích.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vectơ riêng là gì, bằng một hình vẽ và không dùng công thức. Dùng một sợi dây chun bị kéo căng theo một hướng, hoặc một bức ảnh bị kéo giãn trên màn hình, và tìm các phương không quay.
- Thảo luận với bạn học: một ma trận $2 \times 2$ “điển hình” có chéo hóa được không? Hãy dùng @fig:trace-det-plane và @ex:eig-family, và nói rõ “điển hình” nên có nghĩa là gì.
- Các ma trận $I$ và $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ có cùng các trị riêng, cùng vết và cùng định thức. Hãy thảo luận xem bạn có thể tính những số hay những tính chất nào để phân biệt chúng.
- Một dự án nhỏ: xét một quần thể động vật gồm con non và con trưởng thành. Mỗi năm, mỗi con trưởng thành sinh trung bình $f$ con non, một tỉ lệ $s$ các con non sống sót để trở thành con trưởng thành, và một tỉ lệ $a$ các con trưởng thành sống qua năm đó. Viết mô hình dưới dạng $\mathbf{u}_{k+1} = A\mathbf{u}_k$, tìm tốc độ tăng trưởng như là trị riêng lớn nhất, và tìm các giá trị của $f$ để quần thể tăng.
