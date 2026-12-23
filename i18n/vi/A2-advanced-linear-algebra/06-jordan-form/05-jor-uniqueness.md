---
title: Tính duy nhất và sự đồng dạng
source: content/A2-advanced-linear-algebra/06-jordan-form/05-jor-uniqueness.md
source_hash: "9132e07a"
translator: agent
reviewed_by: ""
---

Một cơ sở Jordan có nhiều lựa chọn, nhưng các khối thì không. Hạng của các lũy thừa của $T - \lambda$ đếm được chúng. Với mỗi $\lambda$ thuộc $F$ và $k \geq 0$, đặt
$$ r_k(\lambda) = \operatorname{rank} (T - \lambda)^k, \qquad r_0(\lambda) = n. $$
Các số này chỉ phụ thuộc vào $T$, không phụ thuộc vào cơ sở.

::: theorem thm:jor-uniqueness (Tính duy nhất của dạng Jordan)
Cho $J$ là một dạng Jordan của $T$, cho $\lambda$ thuộc $F$ và $k \geq 1$. Số khối của $J$ có trị riêng $\lambda$ và cỡ ít nhất $k$ là
$$ r_{k-1}(\lambda) - r_k(\lambda), $$
và số khối có cỡ đúng bằng $k$ là $r_{k-1}(\lambda) - 2 r_k(\lambda) + r_{k+1}(\lambda)$. Vậy hai dạng Jordan của $T$ có cùng các khối, và chỉ khác nhau ở thứ tự.
:::

::: proof
Ma trận $(J - \lambda I)^k$ là chéo khối, với các khối $J_{k_j}(\mu_j - \lambda)^k$. Hạng của nó là tổng các hạng của chúng. Nếu $\mu_j \neq \lambda$, khối khả nghịch, và hạng của nó là $k_j$ với mọi $k$. Nếu $\mu_j = \lambda$, khối là $N_{k_j}^k$, đưa $e_i$ tới $e_{i-k}$ với $i > k$ và tới $0$ với $i \leq k$. Vậy hạng của nó là $\max(k_j - k, 0)$. Trong hiệu $r_{k-1}(\lambda) - r_k(\lambda)$, các khối khả nghịch triệt tiêu nhau. Một khối với $\mu_j = \lambda$ đóng góp $\max(k_j - k + 1, 0) - \max(k_j - k, 0)$, bằng $1$ nếu $k_j \geq k$ và bằng $0$ nếu không. Điều này chứng minh công thức thứ nhất. Công thức thứ hai là công thức thứ nhất với $k$ trừ đi công thức thứ nhất với $k + 1$.
:::

::: lean thm:jor-uniqueness
:::

Với một $N$ lũy linh, định lý nói lại điều mà @prop:jor-dot-rows nói: hàng $k$ của biểu đồ điểm có $r_{k-1} - r_k$ điểm. Dãy hạng $r_0(\lambda), r_1(\lambda), \dots$ giảm dần, và dừng tại $n - a_\lambda$, trong đó $a_\lambda$ là bội đại số của $\lambda$. Các hiệu của nó cũng giảm dần, vì số khối có cỡ ít nhất $k$ giảm dần theo $k$.

::: example ex:jor-uniqueness (Các ma trận ở phần mở đầu)
Với $N_1$ và $N_2$ ở phần mở đầu chương, hạng của các lũy thừa là $4, 2, 0$ và $4, 1, 0$. Với $N_1$ biểu đồ điểm có các hàng $2$ và $2$ điểm, nên $N_1 = J_2(0) \oplus J_2(0)$. Với $N_2$ nó có các hàng $3$ và $1$ điểm, nên $N_2 = J_2(0) \oplus J_1(0) \oplus J_1(0)$. Hai ma trận có dạng Jordan khác nhau.
:::

Vì các ma trận đồng dạng có cùng các hạng, chúng có cùng dạng Jordan. Điều ngược lại cũng đúng, vì một ma trận đồng dạng với mỗi dạng Jordan của nó. Điều này trả lời câu hỏi về sự đồng dạng ở phần mở đầu.

::: theorem thm:jor-similarity (Phép kiểm tra đồng dạng) {lean="none: chứng minh cần dạng Jordan của cả hai ma trận và một cầu nối từ hạng của ma trận sang hạng của toán tử, và nó dài"}
Cho $A$ và $B$ là các ma trận cỡ $n \times n$ trên $F$ có đa thức đặc trưng tách thành các nhân tử bậc nhất trên $F$. Các điều sau tương đương.

1. $A$ và $B$ đồng dạng.
2. $A$ và $B$ có cùng dạng Jordan, không kể thứ tự các khối.
3. $\chi_A = \chi_B$, và $\operatorname{rank} (A - \lambda I)^k = \operatorname{rank} (B - \lambda I)^k$ với mỗi nghiệm $\lambda$ của $\chi_A$ và mỗi $k$ từ $1$ đến $n$.
:::

::: proof
Nếu $B = P^{-1} A P$, thì $(B - \lambda I)^k = P^{-1} (A - \lambda I)^k P$, nên các hạng bằng nhau, và các đa thức đặc trưng cũng vậy. Điều này cho 1 ⇒ 3. Khi có 3, @thm:jor-uniqueness đọc ra cùng các khối từ cùng các hạng, và các nghiệm của $\chi_A$ là các trị riêng duy nhất. Điều này cho 3 ⇒ 2. Khi có 2, $A$ và $B$ đều đồng dạng với cùng một ma trận Jordan $J$, nên chúng đồng dạng với nhau. Điều này cho 2 ⇒ 1.
:::

Phép kiểm tra không cần cơ sở nào. Nó cần các trị riêng và một số hạng, và trên $\mathbb{Q}$ cả hai đều tính được chính xác. Các hạng với $k > a_\lambda$ không cho thêm gì, vì đến lúc đó dãy đã dừng.

::: algorithm alg:jor-structure (Cấu trúc Jordan từ các hạng)
1. với mỗi trị riêng $\lambda$
2. | tính $r_0 = n$, $r_1 = \operatorname{rank}(A - \lambda I)$, $r_2, \dots$ cho đến khi hai hạng liên tiếp bằng nhau
3. | với $k = 1, 2, \dots$, có $r_{k-1} - r_k$ khối $J_\cdot(\lambda)$ cỡ ít nhất $k$
4. | vậy có $(r_{k-1} - r_k) - (r_k - r_{k+1})$ khối cỡ đúng bằng $k$
5. nếu tổng các cỡ với mọi $\lambda$ nhỏ hơn $n$, thì $\chi_A$ không tách được trên trường, và dừng
6. trả về các khối
:::

Gói `examples/A2/jordan` chạy thuật toán này trên $\mathbb{Q}$, với các hạng chính xác từ `examples/A2/minpoly`. Bước trung tâm là việc đếm cỡ các khối từ dãy hạng.

```go file=examples/A2/jordan/jordan.go region=structure
// atLeast[k] = r_{k-1} - r_k is the number of blocks of size at least k (k >= 1).
atLeast := make([]int, len(r)+1)
for k := 1; k < len(r); k++ {
    atLeast[k] = r[k-1] - r[k]
}
var sizes []int
for k := len(r) - 1; k >= 1; k-- {
    for range atLeast[k] - atLeast[k+1] { // blocks of size exactly k
        sizes = append(sizes, k)
    }
}
```

::: example ex:jor-rank-data (Một dạng Jordan từ các hạng)
Một ma trận $A$ cỡ $7 \times 7$ có $\chi_A = (x - 1)^5 (x + 3)^2$. Với $\lambda = 1$, hạng của $(A - I)^k$ là $7, 4, 3, 2, 2$. Với $\lambda = -3$, hạng của $(A + 3I)^k$ là $7, 6, 5, 5$. Với $\lambda = 1$, các hiệu $3, 1, 1$ cho biết: ba khối cỡ ít nhất $1$, một khối cỡ ít nhất $2$, một khối cỡ ít nhất $3$. Vậy các khối là $J_3(1)$, $J_1(1)$ và $J_1(1)$, với $3 + 1 + 1 = 5$. Với $\lambda = -3$ các hiệu $1, 1$ cho một khối $J_2(-3)$. Vậy
$$ A \sim J_3(1) \oplus J_1(1) \oplus J_1(1) \oplus J_2(-3), \qquad m_A = (x - 1)^3 (x + 3)^2. $$
:::

Với các ma trận lũy linh, định lý đếm các lớp đồng dạng. Một ma trận lũy linh cỡ $n \times n$ có một trị riêng duy nhất là $0$, và các khối của nó có cỡ $k_1 \geq k_2 \geq \dots$ với tổng bằng $n$: một [phân hoạch]{.idx} của $n$. Mỗi phân hoạch đều xuất hiện, làm các cỡ khối của một ma trận Jordan, và các phân hoạch khác nhau cho các ma trận không đồng dạng.

::: corollary cor:jor-nilpotent-classes (Các lớp lũy linh và các phân hoạch) {lean="none: Mathlib có các phân hoạch của n, nhưng không có liên hệ của chúng với các lớp đồng dạng của ma trận lũy linh"}
Các lớp đồng dạng của các ma trận lũy linh cỡ $n \times n$ trên một trường $F$ tương ứng một một với các phân hoạch của $n$. Số lớp là $p(n)$, số phân hoạch của $n$, và nó không phụ thuộc vào $F$.
:::

Với $n = 4$ có $p(4) = 5$ lớp, đó là năm ma trận của @fig:jor-opening. Với $n = 1, \dots, 7$ các số này là $1, 2, 3, 5, 7, 11, 15$. Biểu đồ điểm làm lộ ra một tương ứng thứ hai: các cột cho cỡ các khối, và các hàng cho các số $r_{k-1} - r_k$. Mỗi phân hoạch của $n$ là danh sách độ dài các hàng của đúng một biểu đồ, nên dữ liệu hạng của một ma trận lũy linh là một cách khác để gọi tên lớp của nó.

::: pitfall pit:jor-charmin (Đa thức đặc trưng và đa thức tối tiểu là chưa đủ)
Với $n \leq 3$, các đa thức $\chi_A$ và $m_A$ quyết định dạng Jordan, nên chúng quyết định sự đồng dạng. Từ $n = 4$ thì không: $N_1$ và $N_2$ ở phần mở đầu có chung cả hai. Lý do là $\chi_A$ cho tổng các cỡ khối ứng với mỗi $\lambda$, còn $m_A$ cho cỡ lớn nhất. Với $n \leq 3$ hai số này xác định phân hoạch. Với $4 = 2 + 2 = 2 + 1 + 1$ thì không.
:::

::: check chk:jor-uniqueness
Hai ma trận $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ và $\begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ có đồng dạng không? Hãy dùng hạng của $A - I$.
:::
