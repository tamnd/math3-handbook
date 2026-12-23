---
title: Tính chéo hóa được
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/06-minp-diagonalizable.md
source_hash: "1a11516e"
translator: agent
reviewed_by: ""
---

A1 xét tính chéo hóa được bằng cách đếm vectơ riêng: một ma trận chéo hóa được khi bội hình học của mỗi trị riêng bằng bội đại số của nó (A1, @cor:eig-diagonalizable-multiplicities). Đa thức tối tiểu cho một phép thử không cần đến vectơ riêng.

::: theorem thm:minp-diagonalizable (Tính chéo hóa được) {lean="none: Mathlib không có toán tử chéo hóa được theo nghĩa có một cơ sở gồm các vectơ riêng"}
Một toán tử $T$ trên một không gian hữu hạn chiều trên $F$ chéo hóa được đúng khi đa thức tối tiểu của nó tách thành các nhân tử bậc nhất trên $F$ với các nghiệm phân biệt:
$$ m_T = (x - \lambda_1)(x - \lambda_2) \cdots (x - \lambda_k), \qquad \lambda_i \neq \lambda_j \text{ với } i \neq j. $$
:::

::: proof
Cho $T$ có một cơ sở gồm các vectơ riêng, và gọi $\lambda_1, \dots, \lambda_k$ là các trị riêng phân biệt của nó. Đặt $p = (x - \lambda_1) \cdots (x - \lambda_k)$. Với một vectơ riêng $v$ có trị riêng $\lambda_j$, các nhân tử của $p(T)$ giao hoán với nhau, và $(T - \lambda_j I) v = 0$, nên $p(T) v = 0$. Do đó $p(T)$ bằng không trên một cơ sở, và $p(T) = 0$. Vậy $m_T$ chia hết $p$, và nó có các nghiệm phân biệt. Nó nhận mỗi $\lambda_j$ làm nghiệm theo @thm:minp-minimal-polynomial, nên thực ra $m_T = p$.

Ngược lại, cho $m_T = (x - \lambda_1) \cdots (x - \lambda_k)$ với các $\lambda_i$ phân biệt. Các nhân tử $x - \lambda_i$ bất khả quy và phân biệt, và mỗi nhân tử có số mũ $1$. Theo @thm:minp-primary-decomposition, $V$ là tổng trực tiếp của các không gian $\ker(T - \lambda_i I)$, chính là các không gian riêng. Ghép các cơ sở của các không gian riêng lại, ta được một cơ sở của $V$ gồm các vectơ riêng.
:::

::: example ex:minp-diagonalizable (Ba phép thử)
1. Một phép chiếu $P$ thỏa $P^2 = P$, nên $m_P$ chia hết $x^2 - x = x(x - 1)$. Đa thức này có các nghiệm phân biệt, nên mọi phép chiếu đều chéo hóa được, với các trị riêng $0$ và $1$.
2. Nếu $F$ không có đặc số $2$, một ma trận với $A^2 = I$ chéo hóa được: $m_A$ chia hết $x^2 - 1 = (x - 1)(x + 1)$, và $1 \neq -1$.
3. Phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ có $m = (x - 1)^2$, với một nghiệm lặp. Nó không chéo hóa được (@fig:minp-roots).
4. Phép quay một góc vuông có $m = x^2 + 1$. Trên $\mathbb{R}$ đa thức này không tách thành các nhân tử bậc nhất, nên phép quay không chéo hóa được trên $\mathbb{R}$. Trên $\mathbb{C}$ nó bằng $(x - i)(x + i)$, và phép quay chéo hóa được trên $\mathbb{C}$.
:::

::: pitfall pit:minp-char-two (Đặc số 2)
Trên $\mathbb{F}_2$, ma trận $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ thỏa $A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} = I$. Nhưng $x^2 - 1 = (x + 1)^2$ trên $\mathbb{F}_2$, nên $m_A = (x + 1)^2$, và $A$ không chéo hóa được. Phép thử của phần 2 cần $1 \neq -1$.
:::

::: figure fig:minp-roots {fig=a2-minp-roots width=0.9}
Hai ma trận có cùng đa thức đặc trưng $(x - 1)^2$ và các đa thức tối tiểu khác nhau. Bên trái: $I$, với $m = x - 1$; mọi đường thẳng đều bất biến. Bên phải: phép trượt $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, với $m = (x - 1)^2$; một lưới điểm di chuyển dọc theo các đường nằm ngang, và chỉ có trục hoành là đường thẳng riêng.
:::

Đa thức tối tiểu của thu hẹp $T|_U$ lên một không gian con bất biến chia hết $m_T$, vì $m_T$ triệt tiêu $T|_U$. Một ước của một tích các nhân tử phân biệt $x - \lambda_i$ lại là một tích như vậy. Điều này cho một chứng minh ngắn của một bổ đề trong Chương 4 (@lem:inv-restriction-diagonalizable).

::: corollary cor:minp-restriction (Thu hẹp) {lean="none: Mathlib có thu hẹp của một toán tử nửa đơn, nhưng không có toán tử chéo hóa được theo nghĩa có một cơ sở gồm các vectơ riêng"}
Nếu $T$ chéo hóa được và $U$ bất biến dưới $T$ thì $T|_U$ chéo hóa được.
:::

## Một phép thử không cần nghiệm

Để áp dụng @thm:minp-diagonalizable, ta phải biết $m_T$ có nghiệm lặp hay không. Ta có thể quyết định điều này mà không cần tìm các nghiệm. Một nghiệm lặp $\lambda$ của $m$, với $m = (x - \lambda)^2 g$, là nghiệm của đạo hàm $m' = 2(x - \lambda) g + (x - \lambda)^2 g'$. Ở đây $m'$ là đạo hàm hình thức, được định nghĩa từ các hệ số bởi $(x^k)' = k x^{k-1}$, và nó tuân theo quy tắc đạo hàm của tích trên mọi trường.

::: proposition prop:minp-squarefree (Nghiệm lặp)
Cho $F$ là $\mathbb{Q}$, $\mathbb{R}$ hoặc $\mathbb{C}$. Một đa thức khác không $m$ trên $F$ có một nghiệm lặp trong $\mathbb{C}$ đúng khi $\gcd(m, m') \neq 1$.
:::

::: proof
Ước chung lớn nhất là như nhau trên $F$ và trên $\mathbb{C}$, vì thuật toán Euclid chạy trên $F$ và cho cùng các số dư trên $\mathbb{C}$. Nếu $m = (x - \lambda)^2 g$ thì $x - \lambda$ chia hết cả $m$ và $m'$. Ngược lại, cho $x - \lambda$ chia hết $m$ và $m'$, và viết $m = (x - \lambda) h$. Khi đó $m' = h + (x - \lambda) h'$, nên $x - \lambda$ chia hết $h$, và $\lambda$ là một nghiệm lặp.
:::

::: lean prop:minp-squarefree
:::

Vậy một ma trận hữu tỉ chéo hóa được trên $\mathbb{C}$ đúng khi $\gcd(m_A, m_A') = 1$. Cả $m_A$ và ước chung lớn nhất đều đến từ các phép tính chính xác trên $\mathbb{Q}$: Krylov và Euclid. Ma trận của phần mở đầu có $m_A = x^2 - 5x - 2$ và $m_A' = 2x - 5$, với số dư hằng $-\tfrac{33}{4}$, nên nó chéo hóa được trên $\mathbb{R}$, với các trị riêng $\tfrac{1}{2}(5 \pm \sqrt{33})$.

::: check chk:minp-diagonalizable
Không tìm vectơ riêng, hãy xét xem ma trận thực nào sau đây chéo hóa được: $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, $\begin{bmatrix} 2 & 5 \\ 0 & 2 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, và một ma trận thực cỡ $3 \times 3$ với $A^3 = A$.
:::
