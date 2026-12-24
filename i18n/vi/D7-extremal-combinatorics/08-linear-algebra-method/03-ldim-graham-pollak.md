---
title: "Định lý Graham và Pollak"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/03-ldim-graham-pollak.md
source_hash: "04449b7b"
translator: agent
reviewed_by: ""
---

## Cắt một đồ thị đầy đủ thành các mảnh hai phía

Hãy lấy mọi cạnh tại đỉnh 1 của $K_n$. Chúng tạo thành một [[complete-bipartite-graph|đồ thị hai phía đầy đủ]] có hai phía $\{1\}$ và $\{2, \dots, n\}$. Xóa các cạnh này, rồi lấy mọi cạnh còn lại tại đỉnh 2. Sau $n - 1$ bước, không còn cạnh nào. Vậy các cạnh của $K_n$ được chia thành $n - 1$ hình sao. Các phía cũng có thể lớn hơn. Mảnh thứ nhất có thể dùng một nửa số đỉnh cho mỗi phía, và khi đó nó có khoảng một nửa tổng số cạnh. Ta có thể dùng ít hơn $n - 1$ mảnh không?

Ở đây, một *biclique* của $K_n$ được cho bởi hai tập đỉnh $X$ và $Y$ khác rỗng và rời nhau, và nó có tất cả $\lvert X \rvert \lvert Y \rvert$ cạnh giữa hai tập đó. Một *phân tích* của $K_n$ thành các biclique là một danh sách $(X_1, Y_1), \dots, (X_m, Y_m)$ sao cho mỗi cạnh của $K_n$ nằm trong đúng một biclique của danh sách. @fig:ldim-graham-pollak cho thấy hai phân tích của $K_5$.

::: figure fig:ldim-graham-pollak {fig=d7-ldim-graham-pollak width=1}
Hai phân tích của $K_5$ thành bốn biclique. Mỗi hình cho thấy một biclique được tô màu, và bốn hình của một hàng hợp lại có mỗi cạnh đúng một lần. Ở trên: bốn hình sao có $4, 3, 2, 1$ cạnh. Ở dưới: $K_{2,3}$ giữa $\{1, 2\}$ và $\{3, 4, 5\}$, cạnh $12$, hình sao từ 3 đến $\{4, 5\}$, và cạnh $45$. Phân tích thứ hai bắt đầu bằng một mảnh lớn hơn, nhưng không tiết kiệm được mảnh nào.
:::

Vậy một đồ thị đầy đủ có nhiều phân tích khác nhau. Một tập $V$ có $n \ge 2$ đỉnh có thể được cắt thành hai phần bằng một biclique, rồi mỗi phần lại có thể được cắt tiếp. Cách này luôn cho $n - 1$ mảnh, vì mỗi lần cắt làm số phần tăng thêm một, từ 1 đến $n$. Cũng có những phân tích khác, không sinh ra từ các lần cắt.

::: example ex:ldim-k4 (Ba hình sao, không sinh ra từ các lần cắt)
Hãy lấy các đỉnh $1, 2, 3, 4$ và ba hình sao, mỗi hình sao có hai cạnh: từ 1 đến $\{2, 3\}$, từ 2 đến $\{3, 4\}$, và từ 4 đến $\{1, 3\}$. Chúng có các cạnh $12, 13$, rồi $23, 24$, rồi $14, 34$. Mỗi cạnh trong sáu cạnh của $K_4$ xuất hiện một lần. Không hình sao nào chứa mọi cạnh giữa hai phần của $\{1, 2, 3, 4\}$, nên phân tích này không bắt đầu bằng một lần cắt. Nó cũng có $3 = n - 1$ mảnh.
:::

::: theorem thm:ldim-graham-pollak (Graham-Pollak)
Cho $n \ge 2$. Mỗi phân tích của $K_n$ thành các biclique có ít nhất $n - 1$ biclique, và có một phân tích với đúng $n - 1$ biclique.
:::

Đây là **định lý Graham-Pollak** [@grahampollak1971]. Chứng minh sau đây là của Tverberg [@tverberg1982]. Nó viết đồ thị dưới dạng một đa thức bậc hai.

::: proof
Các hình sao ở trên cho $n - 1$ biclique. Để chứng minh cận dưới, cho $(X_1, Y_1), \dots, (X_m, Y_m)$ là một phân tích của $K_n$ với các đỉnh $1, \dots, n$. Gán cho mỗi đỉnh $i$ một số thực $x_i$. Mỗi cặp $i < j$ nằm trong đúng một biclique, nên

$$ \sum_{i < j} x_i x_j = \sum_{k=1}^{m} \Bigl( \sum_{i \in X_k} x_i \Bigr) \Bigl( \sum_{j \in Y_k} x_j \Bigr) \quad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:ldim-tverberg}

Giả sử $m \le n - 2$. Hãy xét các phương trình tuyến tính

$$ \sum_{i \in X_k} x_i = 0 \quad (k = 1, \dots, m), \qquad x_1 + \dots + x_n = 0 . $$

Đây là $m + 1 \le n - 1$ phương trình với $n$ ẩn, và các vế phải bằng 0. Theo @cor:more-unknowns, có một nghiệm thực $x \ne 0$. Với $x$ này, vế phải của @eq:ldim-tverberg bằng 0. Vậy

$$ 0 = \Bigl( \sum_i x_i \Bigr)^2 = \sum_i x_i^2 + 2 \sum_{i < j} x_i x_j = \sum_i x_i^2 . $$

Một tổng các bình phương của các số thực chỉ bằng 0 khi mọi số đó bằng 0. Điều này mâu thuẫn với $x \ne 0$. Vậy $m \ge n - 1$.
:::

Chứng minh này đếm các phương trình, nên một phương trình cho mỗi biclique là đủ. Nó chỉ dùng phía $X_k$. Bước cuối cần một trường có thứ tự: trên $\mathbb{F}_2$, một vectơ khác không có thể có $\sum x_i^2 = 0$.

::: pitfall pit:ldim-odd-cover (Cần điều kiện đúng một lần)
Giả sử mỗi cạnh phải nằm trong một số lẻ biclique, thay vì trong đúng một biclique. Khi đó @eq:ldim-tverberg chỉ đúng modulo 2, và cận $n - 1$ không còn đúng. Tám đỉnh của $K_8$ có thể được phủ theo cách này bằng 4 biclique, như @exr:ldim-odd-cover cho thấy. Nếu mỗi cạnh chỉ cần nằm trong ít nhất một biclique, thì $\lceil \log_2 n \rceil$ biclique là đủ. Hãy viết các đỉnh thành các từ gồm 0 và 1, và cho biclique thứ $k$ nối các từ khác nhau ở vị trí $k$.
:::

Phát biểu này chỉ chứa các số nguyên, nhưng các chứng minh ngắn được biết đến nhiều nhất đều dùng đại số tuyến tính. Graham và Pollak đi đến câu hỏi này từ các mạng điện thoại. Hai ông muốn gán cho mỗi đỉnh của một đồ thị một địa chỉ, sao cho khoảng cách của hai đỉnh có thể đọc được từ hai địa chỉ. Với $K_n$, các địa chỉ như vậy có $m$ chữ cái cũng chính là $m$ biclique.

Dạng ma trận của chứng minh cũng có ích. Gọi $A$ là ma trận có số 1 cho mỗi cặp $i \ne j$ và số 0 trên đường chéo, tức là $A = J - I$. Mỗi biclique $k$ cho một ma trận $B_k$ có số 1 tại $(i, j)$ nếu $i \in X_k$ và $j \in Y_k$. Ma trận này có hạng 1. Ta có $A = \sum_k (B_k + B_k^{\mathsf T})$, một tổng của $2m$ ma trận có hạng 1. Điều này chỉ cho $2m \ge \operatorname{rank} A = n$, nên $m \ge n/2$. Nhân tử 2 còn thiếu có được nhờ các bình phương. Nói theo trị riêng, ma trận $A$ có trị riêng $-1$ với bội $n - 1$, còn mỗi ma trận $B_k + B_k^{\mathsf T}$ chỉ có một trị riêng âm. Dạng trị riêng là dạng mở rộng được cho các đồ thị khác.

::: check chk:ldim-graham-pollak
1. Trong chứng minh, tại sao ta thêm phương trình $x_1 + \dots + x_n = 0$?
2. Một phân tích của $K_{10}$ bắt đầu bằng một biclique có 5 đỉnh ở mỗi phía. Tổng cộng nó phải có ít nhất bao nhiêu mảnh?
3. Hãy tìm một vectơ khác không $x \in \mathbb{F}_2^3$ với $\sum_i x_i = 0$ và $\sum_i x_i^2 = 0$.
:::
