---
title: Ma trận M
source: content/C3-numerical-linear-algebra/09-classical-iteration/02-cit-m-matrices.md
source_hash: "ad032c53"
translator: agent
reviewed_by: ""
---

Ma trận 5 điểm có đường chéo dương, các phần tử ngoài đường chéo $\le 0$, và một nghịch đảo với các phần tử dương. Các sự kiện về dấu này đủ để chứng minh rằng Jacobi và Gauss-Seidel hội tụ. Ta viết $B \ge C$ khi $b_{ij} \ge c_{ij}$ với mọi $i, j$, và $x > 0$ khi mọi phần tử của vectơ $x$ đều dương.

## Ma trận không âm

Định lý Perron-Frobenius của A2 (@thm:man-perron-frobenius) dành cho các ma trận bất khả quy. Ta cần ba sự kiện yếu hơn cho mọi ma trận không âm.

::: lemma lem:cit-nonnegative (Ma trận không âm) {lean="none: ba phần là định lý Perron và Frobenius cho ma trận không âm cùng các hệ quả của nó, và Mathlib không có định lý Perron-Frobenius"}
Cho $B \ge 0$ là một ma trận vuông.

1. $\rho(B)$ là một trị riêng của $B$ với một vectơ riêng $v \ge 0$, $v \ne 0$.
2. Nếu $0 \le B \le C$ thì $\rho(B) \le \rho(C)$.
3. Nếu $x > 0$ và $Bx < sx$ với một số $s$ thì $\rho(B) < s$.
:::

::: proof
1. Cho $E$ là ma trận toàn số một. Với $\varepsilon > 0$, ma trận $B + \varepsilon E$ dương, nên nó bất khả quy, và nó có một vectơ riêng $x_\varepsilon > 0$ ứng với $\rho(B + \varepsilon E)$, với tổng các phần tử bằng 1. Các vectơ này nằm trong một tập compact, nên một dãy $\varepsilon_j \to 0$ cho $x_{\varepsilon_j} \to v$ với $v \ge 0$ và tổng các phần tử bằng 1. Các trị riêng phụ thuộc liên tục vào các phần tử, nên $\rho(B + \varepsilon_j E) \to \rho(B)$, và giới hạn của các phương trình trị riêng là $Bv = \rho(B) v$.

2. Từ $0 \le B \le C$ ta được $0 \le B^{k} \le C^{k}$, nên $\lVert B^{k} \rVert_\infty \le \lVert C^{k} \rVert_\infty$. Lấy căn bậc $k$ và cho $k \to \infty$ trong công thức Gelfand (@thm:man-gelfand).

3. Cho $X$ là ma trận đường chéo với các phần tử của $x$. Ma trận $X^{-1} B X \ge 0$ có các tổng hàng $(Bx)_i / x_i < s$, nên $\lVert X^{-1} B X \rVert_\infty < s$. Các ma trận đồng dạng có cùng bán kính phổ, và $\rho \le \lVert \cdot \rVert_\infty$.
:::

## Ma trận Z và ma trận M

::: definition def:cit-m-matrix (Ma trận M)
Một ma trận vuông thực $A$ là một **ma trận Z** nếu $a_{ij} \le 0$ với mọi $i \ne j$. Nó là một **ma trận M** nếu $A = sI - B$ với $B \ge 0$ và $s > \rho(B)$.
:::

::: lean def:cit-m-matrix
:::

Mọi ma trận M là một ma trận Z. Ma trận 5 điểm là $4I - B$, trong đó $B$ có một số 1 cho mỗi cặp điểm kề nhau, và $\rho(B) = 4 \cos \pi h < 4$ theo @eq:cit-jacobi-eig. Vậy nó là một ma trận M.

::: theorem thm:cit-m-matrix (Ba dạng của một ma trận M) {lean="none: chứng minh dùng các tính chất Perron-Frobenius của lem:cit-nonnegative, mà Mathlib không có, và chúng cũng chưa được phát biểu ở đây"}
Với một ma trận Z $A$, các điều sau tương đương.

1. $A$ là một ma trận M.
2. $A$ khả nghịch và $A^{-1} \ge 0$.
3. Có một vectơ $x > 0$ với $Ax > 0$.
:::

::: proof
(1) suy ra (2). Viết $A = s(I - B/s)$ với $\rho(B/s) < 1$. Chuỗi Neumann (@prop:man-neumann) cho $A^{-1} = s^{-1} \sum_{k \ge 0} (B/s)^{k}$, một tổng của các ma trận không âm.

(2) suy ra (3). Cho $e$ là vectơ toàn số một và $x = A^{-1} e \ge 0$. Nếu $x_i = 0$ thì hàng $i$ của $A^{-1} \ge 0$ bằng không, điều này không thể xảy ra với một ma trận khả nghịch. Vậy $x > 0$, và $Ax = e > 0$.

(3) suy ra (1). Cho $s$ là phần tử đường chéo lớn nhất của $A$ và $B = sI - A$. Khi đó $B \ge 0$, vì $A$ là một ma trận Z. Điều kiện $Ax > 0$ nói rằng $Bx < sx$, và @lem:cit-nonnegative cho $\rho(B) < s$.
:::

Điều kiện 3 dễ kiểm tra nhất. Với một ma trận Z có đường chéo dương và chéo trội ngặt, vectơ toàn số một cho $Ax > 0$ (@exr:cit-dominant-m). Ma trận 5 điểm chỉ chéo trội yếu: một hàng bên trong của $A e$ bằng 0. Vectơ $x$ với các phần tử $\sin(i\pi h) \sin(j\pi h)$ dùng được, vì nó là một vectơ riêng với $Ax = (8 \sin^{2}(\pi h/2)) x > 0$ theo @prop:itm-laplacian-eigen.

Điều kiện 2 là một nguyên lý cực đại rời rạc: nếu $Au = f$ và $f \ge 0$ thì $u \ge 0$. Với phương trình Poisson, một nguồn không âm cho một nghiệm không âm.

::: proposition prop:cit-five-point-m (Ma trận 5 điểm) {lean="none: chứng minh cần phép thử ma trận M của thm:cit-m-matrix và tính bất khả quy của ma trận năm điểm, và cả hai đều chưa được phát biểu ở đây"}
Ma trận 5 điểm của lưới $m \times m$ là một ma trận M, và mọi phần tử của nghịch đảo của nó đều dương.
:::

::: proof
Ta đã thấy $A = 4I - B$ với $\rho(B) < 4$. Theo chứng minh của @thm:cit-m-matrix, $A^{-1} = \frac{1}{4} \sum_{k} (B/4)^{k}$. Phần tử $(B^{k})_{ij}$ là số đường đi độ dài $k$ từ điểm $i$ đến điểm $j$ dọc theo các cạnh của lưới. Lưới liên thông, nên với mọi $i, j$ có một lũy thừa với $(B^{k})_{ij} > 0$.
:::

@fig:cit-m-matrix cho thấy $A$ và $A^{-1}$ với $m = 3$.

::: figure fig:cit-m-matrix {fig=c3-cit-m-matrix width=0.85}
Ma trận 5 điểm của lưới $3 \times 3$, $n = 9$. (a) Mẫu dấu: 4 trên đường chéo (màu nhấn) và $-1$ cho 24 phần tử ứng với các điểm kề nhau (màu xám). (b) Nghịch đảo dưới dạng bản đồ nhiệt: mọi phần tử đều dương, từ $3/224 \approx 0.013$ đến $3/8$ ở tâm.
:::

Phản ví dụ: ma trận Z $\begin{pmatrix} 1 & -2 \\ -2 & 1 \end{pmatrix}$ không phải là một ma trận M. Nghịch đảo của nó là $\frac{1}{3} \begin{pmatrix} -1 & -2 \\ -2 & -1 \end{pmatrix}$, và với $x > 0$, vectơ $Ax = (x_1 - 2x_2, x_2 - 2x_1)$ không thể có hai phần tử dương.

## Ma trận không âm trong A2 {#sec:cit-link-a2 link=A2}

A2 chứng minh định lý Perron-Frobenius cho các ma trận [[irreducible-matrix|bất khả quy]] (@def:man-irreducible), với một vectơ riêng dương ứng với [[perron-root|nghiệm Perron]]. @lem:cit-nonnegative là giới hạn của nó cho mọi ma trận không âm: vectơ riêng có thể có các phần tử bằng không. Mục 3 của bổ đề là một nửa của các cận Collatz-Wielandt (@cor:man-collatz-wielandt). Một ma trận M $sI - B$ với $B$ bất khả quy có nghịch đảo với các phần tử dương, theo lập luận của @prop:cit-five-point-m.

::: check chk:cit-m-matrices
1. $\begin{pmatrix} 3 & -1 \\ -2 & 3 \end{pmatrix}$ có phải là một ma trận M không? Cho $s$, $B$ và $\rho(B)$.
2. Vì sao một ma trận M có đường chéo dương?
3. Nghịch đảo của một ma trận M có luôn dương ở mọi phần tử không?
:::
