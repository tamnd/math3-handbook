---
title: Dịch con kiểu hữu hạn
source: content/N10-dynamical-systems/08-symbolic-dynamics/03-symb-sft.md
source_hash: "7bf2a8b2"
translator: agent
reviewed_by: ""
---

Ánh xạ logistic ở phần mở đầu dùng mọi dãy gồm $0$ và $1$. Các ánh xạ khác chỉ dùng một số dãy: trong ánh xạ lều với phân hoạch của @sec:symb-markov, sau ký hiệu $2$ luôn là $3$. Mục này nghiên cứu các tập dãy được định nghĩa bởi một danh sách các từ bị cấm, và đếm các điểm tuần hoàn của chúng.

## Dịch con

::: definition def:symb-sft (Dịch con kiểu hữu hạn)
Một **dịch con** là một tập đóng $X \subseteq \Sigma_N$ với $\sigma(X) \subseteq X$; phép dịch của $X$ là thu hẹp của $\sigma$ lên $X$. Với một tập $F$ các từ, gọi $X_F$ là tập các dãy trong đó không có từ nào của $F$ xuất hiện. Nếu $F$ hữu hạn, $X_F$ là một **dịch con kiểu hữu hạn**.

Với một ma trận $A$ cỡ $N \times N$ có các phần tử $0$ và $1$, đặt
$$ \Sigma_A = \{ s \in \Sigma_N : A_{s_i s_{i+1}} = 1 \text{ với mọi } i \ge 0 \} . $$ {#eq:symb-sigma-a}
Đây là $X_F$ với tập $F$ gồm các từ $ij$ độ dài $2$ có $A_{ij} = 0$.
:::

Tập $X_F$ là một dịch con với mọi $F$. Nếu không có từ nào của $F$ xuất hiện trong $s$, thì cũng không có từ nào xuất hiện trong $\sigma(s)$, và phần bù của $X_F$ là hợp của các tập mở $\sigma^{-k}([w])$ với $w \in F$ và $k \ge 0$. Xét một dịch con kiểu hữu hạn có các từ bị cấm độ dài không quá $m + 1$. Nó trở thành một $\Sigma_A$ nào đó nếu ta lấy các ký hiệu của nó là các từ được phép độ dài $m$ của nó, nên các ma trận $A$ mô tả mọi dịch con kiểu hữu hạn. Ta làm việc với $\Sigma_A$, và ta luôn giả sử rằng mọi hàng và mọi cột của $A$ đều chứa một số $1$, để mọi ký hiệu đều có thể có ký hiệu đi sau và có ký hiệu đi trước.

Một ma trận được vẽ thành một đồ thị. Các đỉnh của nó là các ký hiệu, với một cạnh từ $i$ tới $j$ khi $A_{ij} = 1$, tức là khi $j$ có thể đi sau $i$. Các điểm của $\Sigma_A$ là các đường đi vô hạn trong đồ thị, đọc như các dãy đỉnh của chúng. Đồ thị của A2 có một cạnh từ $j$ tới $i$ khi $A_{ij} > 0$; đó là đồ thị của ma trận chuyển vị $A^{\mathsf T}$, với các cạnh đảo chiều, và nó có cùng các đường đi đọc theo chiều ngược lại. Nói riêng, $A$ bất khả quy theo nghĩa của @def:man-irreducible khi và chỉ khi có một đường đi từ mỗi đỉnh tới mỗi đỉnh trong đồ thị của ta, và nguyên thủy khi $A^m > 0$ với một $m$ nào đó.

Ví dụ đơn giản nhất cấm một từ.

::: example ex:symb-golden-mean (Phép dịch tỉ số vàng)
**Phép dịch tỉ số vàng** là dịch con $\Sigma_A$ của $\Sigma_2$ với
$$ A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} , $$
tức là tập các dãy trong đó từ $11$ không xuất hiện. Đồ thị của nó có một khuyên tại $0$, một cạnh từ $0$ tới $1$ và một cạnh quay lại (@fig:symb-graphs). Đa thức đặc trưng của $A$ là $t^2 - t - 1$, với các nghiệm $\varphi = (1 + \sqrt5)/2$, tỉ số vàng, và $-1/\varphi$. Đây là nguồn gốc của tên gọi.
:::

Ví dụ thứ hai của @fig:symb-graphs là ma trận
$$ B = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix} , $$ {#eq:symb-matrix-b}
có đồ thị gồm một khuyên tại $0$ và chu trình $0 \to 1 \to 2 \to 0$. Trong $\Sigma_B$, sau $1$ luôn là $2$ và sau $2$ luôn là $0$. Đa thức đặc trưng của $B$ là $t^3 - t^2 - 1$.

::: figure fig:symb-graphs {fig=n10-symb-graphs panels=2 width=1.0}
Đồ thị của hai dịch con kiểu hữu hạn. (a) Phép dịch tỉ số vàng với ma trận $A$ của @ex:symb-golden-mean: từ $11$ bị cấm. (b) Phép dịch của ma trận $B$ của @eq:symb-matrix-b. Mỗi đỉnh là một ký hiệu, và một cạnh từ $i$ tới $j$ có nghĩa là $j$ có thể đi sau $i$. Cả hai ma trận đều nguyên thủy: $A^2 > 0$ và $B^4 > 0$.
:::

## Đếm bằng ma trận

Một từ $w_0 \ldots w_{n-1}$ được phép trong $\Sigma_A$ khi $A_{w_i w_{i+1}} = 1$ với $0 \le i < n - 1$, tức là khi nó là một đường đi gồm $n - 1$ cạnh trong đồ thị. Vì mọi đỉnh đều có một cạnh đi ra, mọi từ được phép đều là phần đầu của một điểm của $\Sigma_A$. Phần tử $(A^k)_{ij}$ là tổng của các tích $A_{i v_1} A_{v_1 v_2} \cdots A_{v_{k-1} j}$ trên mọi đỉnh $v_1, \ldots, v_{k-1}$, nên nó đếm các đường đi gồm $k$ cạnh từ $i$ tới $j$. Vậy số $W_n$ các từ được phép độ dài $n$ là tổng các phần tử của $A^{n-1}$.

::: theorem thm:symb-trace (Điểm tuần hoàn và vết)
Cho $A$ là một ma trận gồm các số $0$ và $1$. Với mỗi $n \ge 1$, số điểm $s \in \Sigma_A$ với $\sigma^n(s) = s$ là
$$ N_n = \operatorname{tr} A^n . $$ {#eq:symb-trace}
:::

::: proof
Một điểm với $\sigma^n(s) = s$ là $s = \overline{s_0 \ldots s_{n-1}}$, theo chứng minh của @thm:symb-shift. Nó nằm trong $\Sigma_A$ khi và chỉ khi mọi cặp liên tiếp của nó đều được phép: $A_{s_0 s_1} = \cdots = A_{s_{n-2} s_{n-1}} = 1$ và $A_{s_{n-1} s_0} = 1$. Đây là các đường đi khép kín $s_0 \to s_1 \to \cdots \to s_{n-1} \to s_0$ gồm $n$ cạnh. Số đường đi khép kín từ $i$ quay về $i$ là $(A^n)_{ii}$, và tổng theo $i$ là $\operatorname{tr} A^n$.
:::

Với phép dịch tỉ số vàng, vết của $A^n$ là $1, 3, 4, 7, 11, 18, 29$ với $n = 1, \ldots, 7$, tức là các số Lucas, và số các từ là các số Fibonacci $W_n = F_{n+2}$: $2, 3, 5, 8, 13, \ldots$. Điểm bất động là $\overline{0}$, và ba điểm có chu kỳ $2$ là $\overline{0}$, $\overline{01}$ và $\overline{10}$. Theo @eq:orb-divisor-sum có $P_n = \sum_{d \mid n} \mu_M(n/d) \operatorname{tr} A^d$ điểm có chu kỳ nguyên tố $n$.

Có thể kiểm tra các con số này bằng một phép tìm kiếm trực tiếp, liệt kê mọi từ trong $N^n$ từ và thử từng cặp. Phép tìm kiếm mất khoảng $n N^n$ bước. Các lũy thừa của $A$ mất $O(N^3 \log n)$ bước bằng cách bình phương liên tiếp, và đó là điều chương trình làm.

::: algorithm alg:symb-count (Từ và điểm tuần hoàn của một dịch con kiểu hữu hạn)
1. đầu vào: một ma trận $A$ cỡ $N \times N$ gồm các số $0$ và $1$ và một độ dài $n \ge 1$
2. tính $A^{n-1}$ và $A^n$ bằng cách bình phương liên tiếp
3. $W_n \leftarrow$ tổng các phần tử của $A^{n-1}$, số từ được phép độ dài $n$
4. $N_n \leftarrow \operatorname{tr} A^n$, số điểm với $\sigma^n(s) = s$
5. với $n$ nhỏ, kiểm tra: liệt kê mọi từ $w$ độ dài $n$, đếm các từ có $A_{w_i w_{i+1}} = 1$ với $i < n - 1$, và trong số đó các từ có $A_{w_{n-1} w_0} = 1$
6. trả về $W_n$ và $N_n$
:::

Hàm `Periodic` của gói Go `shift` tính $N_n$ theo bước 4, `Words` tính $W_n$, và `Search` thực hiện bước 5. Hàm `Prime` áp dụng công thức nghịch đảo Möbius của @eq:orb-divisor-sum.

```go file=examples/N10/shift/shift.go region=count
var t int64
p := Pow(a, n)
for i := range p {
    t += p[i][i]
}
return t
```

Với ma trận $B$ của @eq:symb-matrix-b, cả hai cách đều cho $N_n = 1, 1, 4, 5, 6, 10, 15, 21, \ldots$ với $n = 1, 2, \ldots$. Định lý Cayley-Hamilton cho $B^3 = B^2 + I$, nên $N_n = N_{n-1} + N_{n-3}$ với $n \ge 4$.

::: check chk:symb-sft
1. Viết ra ma trận của dịch con của $\Sigma_3$ trong đó không ký hiệu nào đi ngay sau chính nó, và tìm số điểm bất động của nó.
2. Liệt kê các điểm của $\Sigma_B$ với $\sigma^3(s) = s$, với ma trận $B$ của @eq:symb-matrix-b.
3. Vì sao tập các dãy của $\Sigma_2$ chứa từ $11$ không phải là một dịch con?
:::
