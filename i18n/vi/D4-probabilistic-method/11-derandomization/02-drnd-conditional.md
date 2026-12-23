---
title: "Phương pháp"
source: content/D4-probabilistic-method/11-derandomization/02-drnd-conditional.md
source_hash: "9a6a9a9a"
translator: agent
reviewed_by: ""
---

Mục này phát biểu phương pháp ở dạng tổng quát và áp dụng nó cho các công thức và các phép tô màu $K_n$.

## Bước tổng quát

Cho $\Omega = \Omega_1 \times \dots \times \Omega_n$ là một tích các không gian xác suất hữu hạn, với $n \ge 1$ và xác suất tích, nên các tọa độ $\omega_1, \dots, \omega_n$ độc lập. Với các giá trị $a_1, \dots, a_j$, gọi $A(a_1, \dots, a_j)$ là biến cố $\{\omega_1 = a_1, \dots, \omega_j = a_j\}$, với $A() = \Omega$.

::: definition def:drnd-conditional-method (Phương pháp kỳ vọng có điều kiện) {lean="none: an algorithm on probability spaces; algorithms are not modeled"}
Cho $X \colon \Omega \to \mathbb{R}$ là một biến ngẫu nhiên trên một tích $\Omega = \Omega_1 \times \dots \times \Omega_n$ các không gian xác suất hữu hạn. **Phương pháp kỳ vọng có điều kiện** lần lượt chọn $a_1 \in \Omega_1, \dots, a_n \in \Omega_n$. Ở bước $j$, trong các giá trị $a$ với $\mathbb{P}(\omega_j = a) > 0$, nó lấy một giá trị làm cực đại
$$ \mathbb{E}[X \mid A(a_1, \dots, a_{j-1}, a)] , $$
và nó trả về điểm $(a_1, \dots, a_n)$. Để làm $X$ nhỏ, nó lấy một giá trị làm cực tiểu trung bình này.
:::

Mỗi biến cố $A(a_1, \dots, a_j)$ của phương pháp có xác suất dương $\prod_{i \le j} \mathbb{P}(\omega_i = a_i)$, nên các trung bình có điều kiện tồn tại (@def:conditional-expectation-value). Đặt $M_j = \mathbb{E}[X \mid A(a_1, \dots, a_j)]$, để $M_0 = \mathbb{E} X$. Viết $A = A(a_1, \dots, a_{j-1})$. Theo tính độc lập $\mathbb{P}(A \cap \{\omega_j = a\}) = \mathbb{P}(A) \, \mathbb{P}(\omega_j = a)$, nên việc tách $\mathbb{E}[X \mid A]$ theo giá trị của $\omega_j$ cho
$$ M_{j-1} = \sum_{a \colon \mathbb{P}(\omega_j = a) > 0} \mathbb{P}(\omega_j = a) \, \mathbb{E}[X \mid A \cap \{\omega_j = a\}] . $$ {#eq:drnd-average}
Các trọng số có tổng bằng 1, nên trung bình có điều kiện lớn nhất ít nhất bằng $M_{j-1}$. Do đó $M_0 \le M_1 \le \dots \le M_n$. Biến cố cuối cùng là một điểm duy nhất $\omega^* = (a_1, \dots, a_n)$, nên $M_n = X(\omega^*)$, và
$$ X(\omega^*) \ge \mathbb{E} X . $$ {#eq:drnd-end}
Tương tự, dạng làm cực tiểu cho $X(\omega^*) \le \mathbb{E} X$. Nếu $X$ đếm các biến cố xấu và $\mathbb{E} X < 1$, phương pháp kết thúc tại một điểm với $X = 0$. @fig:drnd-tree cho thấy phương pháp trên một công thức nhỏ.

::: figure fig:drnd-tree {fig=d4-drnd-tree width=1}
Cây các phép gán bộ phận cho công thức có các mệnh đề tuyển $x_1 \lor x_2 \lor x_3$, $\neg x_1 \lor x_2$, $\neg x_2 \lor \neg x_3$ và $\neg x_1 \lor x_3$. Mỗi nút cho thấy trung bình có điều kiện của số $X$ các mệnh đề tuyển được thỏa, khi biết các giá trị trên đường đi từ gốc; nút con bên trái đặt biến tiếp theo bằng 1. Gốc có $\mathbb{E} X = 25/8$. Phương pháp đi theo đường đậm $x_1 = 0$, $x_2 = 1$, $x_3 = 0$, qua các trung bình $7/2$, $7/2$ và 4, và nó thỏa cả 4 mệnh đề tuyển.
:::

Phương pháp tính nhiều nhất $\sum_j \lvert \Omega_j \rvert$ trung bình có điều kiện. Nếu mỗi trung bình tốn thời gian đa thức thì phương pháp cũng vậy. @fig:drnd-tree cho thấy nó như một lối đi xuống trong cây các phép gán bộ phận.

## Các lát cắt lớn

::: theorem thm:drnd-max-cut (Các lát cắt lớn trong thời gian tuyến tính) {lean="none: the statement is about an algorithm and its running time, which are not modeled"}
Cho $G$ là một đồ thị với $n$ đỉnh và $m$ cạnh. @alg:drnd-max-cut tìm một lát cắt của $G$ với ít nhất $m/2$ cạnh trong thời gian $O(n + m)$.
:::

::: algorithm alg:drnd-max-cut (Một lát cắt lớn bằng kỳ vọng có điều kiện)
1. với $j = 1, \dots, n$: gọi $a$ và $b$ là số láng giềng $v_i$ của $v_j$ với $i < j$ ở phía 0 và ở phía 1
2. đặt $v_j$ ở phía 1 nếu $a > b$, và ở phía 0 trong trường hợp ngược lại
3. trả về các phía
:::

::: proof
Gọi $X$ là kích thước của một lát cắt ngẫu nhiên. Theo @eq:drnd-cut-mean, phía 1 cho $v_j$ cho một trung bình có điều kiện lớn hơn phía 0 một lượng $a - b$. Vậy thuật toán chính là phương pháp của @def:drnd-conditional-method, và theo @eq:drnd-end nó kết thúc tại một lát cắt với ít nhất $\mathbb{E} X = m/2$ cạnh. Bước 1 đọc mỗi danh sách láng giềng một lần, nên thời gian là $O(n + m)$.
:::

Hàm `MaxCut` trong `examples/D4/derandom` chính là thuật toán này. Các đỉnh của nó là $0, \dots, n - 1$, và vòng lặp chính của nó là:

```go file=examples/D4/derandom/derandom.go region=max-cut
side := make([]int, n)
for v := 0; v < n; v++ {
    var count [2]int
    for _, u := range adj[v] {
        if u < v {
            count[side[u]]++
        }
    }
    if count[0] > count[1] {
        side[v] = 1
    }
}
```

Phép kiểm thử chạy nó trên 1000 đồ thị ngẫu nhiên với ít hơn 30 đỉnh và kiểm tra rằng lát cắt có ít nhất $m/2$ cạnh.

## Thỏa phần lớn các mệnh đề tuyển

Như trong Chương 5, một công thức $k$-SAT có các biến Boole $x_1, \dots, x_n$ và các mệnh đề tuyển, mỗi mệnh đề tuyển là phép “hoặc” của $k$ literal trên $k$ biến khác nhau; một literal là $x_i$ hoặc $\neg x_i$. Một phép gán ngẫu nhiên đều vi phạm một mệnh đề tuyển với xác suất $2^{-k}$, nên trung bình nó thỏa $(1 - 2^{-k}) m$ mệnh đề tuyển.

::: theorem thm:drnd-max-sat (Phần lớn các mệnh đề tuyển của một công thức) {lean="none: the statement is about an algorithm and its running time, which are not modeled"}
Cho $k \ge 1$, và cho $\varphi$ là một công thức $k$-SAT với $n$ biến và $m$ mệnh đề tuyển. @alg:drnd-max-sat tìm một phép gán thỏa ít nhất $(1 - 2^{-k}) m$ mệnh đề tuyển của $\varphi$, trong thời gian $O(k n m)$.
:::

::: algorithm alg:drnd-max-sat (Phần lớn các mệnh đề tuyển bằng kỳ vọng có điều kiện)
1. với $j = 1, \dots, n$: đặt $w_+ = w_- = 0$
2. lấy mỗi mệnh đề tuyển $C$ có một literal trên $x_j$ và không có literal đúng nào trên $x_1, \dots, x_{j-1}$. Gọi $u$ là số literal của nó trên $x_{j+1}, \dots, x_n$. Cộng $2^{-u}$ vào $w_+$ nếu $C$ chứa $x_j$, và vào $w_-$ nếu $C$ chứa $\neg x_j$
3. đặt $x_j$ đúng nếu $w_+ \ge w_-$, và sai trong trường hợp ngược lại
4. trả về phép gán
:::

::: proof
Cho các giá trị là các bit cân đối độc lập, và gọi $X$ là số mệnh đề tuyển được thỏa. Cố định các giá trị của $x_1, \dots, x_j$. Một mệnh đề tuyển $C$ không có literal cố định nào đúng và có $u$ literal trên các biến tự do bị vi phạm đúng khi $u$ literal này đều sai. Do đó
$$ \mathbb{P}(C \text{ được thỏa} \mid x_1, \dots, x_j) = \begin{cases} 1 & \text{nếu một literal cố định của } C \text{ đúng,} \\ 0 & \text{nếu mọi literal của } C \text{ đều cố định và sai,} \\ 1 - 2^{-u} & \text{trong các trường hợp khác.} \end{cases} $$ {#eq:drnd-clause-mean}
Trung bình có điều kiện của $X$ là tổng của các số này. Giá trị của $x_j$ chỉ làm thay đổi các số hạng của các mệnh đề tuyển ở bước 2. Lấy một mệnh đề tuyển $C$ như thế cùng với $u$ của nó. Khi literal của $x_j$ trong $C$ đúng, @eq:drnd-clause-mean cho 1, và khi nó sai, công thức cho $1 - 2^{-u}$. Vậy giá trị đúng cho một trung bình có điều kiện lớn hơn một lượng $w_+ - w_-$, và bước 3 chính là phương pháp. Theo @eq:drnd-end, phép gán thỏa ít nhất $(1 - 2^{-k}) m$ mệnh đề tuyển. Bước 2 đọc $km$ literal một lần cho mỗi $j$, nên thời gian là $O(knm)$.
:::

Nếu $m < 2^k$ thì $(1 - 2^{-k}) m > m - 1$, nên phép gán thỏa mọi mệnh đề tuyển. Với các mệnh đề tuyển có độ dài khác nhau, chứng minh cho ít nhất $\sum_C (1 - 2^{-\lvert C \rvert})$ mệnh đề tuyển được thỏa. Hàm `MaxSat` giữ các trọng số dưới dạng số nguyên, nhân với $2^L$ với $L$ là độ dài của mệnh đề tuyển dài nhất. @fig:drnd-maxsat cho thấy nó trên các công thức ngẫu nhiên.

::: figure fig:drnd-maxsat {fig=d4-drnd-maxsat width=1}
Tỉ lệ các mệnh đề tuyển mà @alg:drnd-max-sat thỏa trong các công thức 3-SAT ngẫu nhiên với $n = 50$ biến và $m = 50r$ mệnh đề tuyển, với $r = 1, \dots, 10$. Mỗi mệnh đề tuyển có 3 biến ngẫu nhiên khác nhau, mỗi biến bị phủ định với xác suất $1/2$ (hạt giống 2026). Các chấm cho trung bình của 20 công thức và các thanh cho khoảng giá trị. Đường nét đứt là $7/8$, trung bình của một phép gán ngẫu nhiên. Cả 200 tỉ lệ đều nằm phía trên nó; tỉ lệ thấp nhất là $0.924$, tại $m = 500$.
:::

Trong @fig:drnd-maxsat, tỉ lệ giảm dần về phía $7/8$ khi $m/n$ tăng, nhưng nó vẫn nằm cao hơn khá xa.

## Các phép tô màu có ít clique đơn sắc

Chương 1 đã tính số trung bình các $K_k$ đơn sắc trong một phép tô màu ngẫu nhiên của $K_n$ (@eq:fmm-ramsey-mean). Phương pháp đạt được con số này.

::: proposition prop:drnd-ramsey-coloring (Các phép tô màu $K_n$ bằng kỳ vọng có điều kiện) {lean="none: the statement is about an algorithm and its running time, which are not modeled"}
Cho $2 \le k \le n$. Có một thuật toán tô các cạnh của $K_n$ màu đỏ và màu xanh với nhiều nhất $\binom{n}{k} 2^{1 - \binom{k}{2}}$ bản sao đơn sắc của $K_k$, trong thời gian $O\big( k^3 \binom{n}{k} \big)$. Với $k$ cố định, thời gian này là $O(n^k)$.
:::

::: proof
Tô màu các cạnh $e_1, \dots, e_N$, với $N = \binom{n}{2}$, bằng các đồng xu cân đối độc lập, và gọi $X$ là số tập $k$ đỉnh mà $\binom{k}{2}$ cạnh của nó có cùng một màu. Khi đó $\mathbb{E} X = \binom{n}{k} 2^{1 - \binom{k}{2}}$ theo @eq:fmm-ramsey-mean, và ta áp dụng dạng làm cực tiểu của phương pháp. Cố định các màu của $e_1, \dots, e_j$. Với một tập $k$ phần tử $S$, gọi $r$ và $b$ là số cạnh đỏ và số cạnh xanh của nó trong số các cạnh này, và $f = \binom{k}{2} - r - b$. Khi đó
$$ \mathbb{P}(S \text{ đơn sắc} \mid e_1, \dots, e_j) = \begin{cases} 0 & \text{nếu } r > 0 \text{ và } b > 0, \\ 2^{-f} & \text{nếu đúng một trong } r, b \text{ dương,} \\ 2^{1-f} & \text{nếu } r = b = 0 . \end{cases} $$ {#eq:drnd-clique-mean}
Màu của $e_{j+1}$ chỉ làm thay đổi số này đối với các tập chứa cạnh đó. Lưu $r$ và $b$ cho mọi tập $k$ phần tử. Trên các tập chứa $e_{j+1}$, lấy tổng @eq:drnd-clique-mean khi $e_{j+1}$ màu đỏ và khi nó màu xanh, rồi lấy màu có tổng nhỏ hơn. Đây chính là phương pháp, nên theo @eq:drnd-end phép tô màu có nhiều nhất $\mathbb{E} X$ bản sao $K_k$ đơn sắc. Tổng cộng, các tập được xét $N \binom{n-2}{k-2} = \binom{k}{2} \binom{n}{k}$ lần, mỗi lần trong thời gian $O(k)$, nên thời gian là $O(k^3 \binom{n}{k})$.
:::

Nói đơn giản, một cạnh đỏ làm tăng khả năng của các tập đến lúc đó toàn đỏ và loại bỏ các tập đến lúc đó toàn xanh. Vậy cạnh đó được tô đỏ, trừ khi các tập đỏ, với trọng số $2^{-f}$, nặng hơn các tập xanh.

Nếu $\binom{n}{k} 2^{1 - \binom{k}{2}} < 1$, phép tô màu không có $K_k$ đơn sắc nào, và nó chứng tỏ $R(k, k) > n$. Với $n$ gần $2^{k/2}$, thời gian vào khoảng $n^k = 2^{k^2/2}$; chưa có cách dựng nào trong thời gian đa thức theo $n$ cho các phép tô màu như vậy. @fig:drnd-ramsey cho thấy các số đếm với $k = 4$.

::: figure fig:drnd-ramsey {fig=d4-drnd-ramsey width=1}
Số $K_4$ đơn sắc trong phép tô màu $K_n$ mà phương pháp của @prop:drnd-ramsey-coloring tìm được, với $n = 4, \dots, 24$, các cạnh theo thứ tự từ điển và khi hòa thì chọn màu đỏ. Đường cong là cận $\binom{n}{4}/32$. Phương pháp không tìm thấy $K_4$ đơn sắc nào với $n \le 10$. Tại $n = 17$ nó tìm thấy 23, so với cận $74.375$; tại $n = 24$ nó tìm thấy 180, so với $332.0625$.
:::

Trong @fig:drnd-ramsey, phép tô màu tốt hơn cận khá nhiều. Tuy vậy, vì $R(4, 4) = 18$, một phép tô màu không có $K_4$ đơn sắc tồn tại với $n \le 17$, và phương pháp bỏ lỡ nó với $11 \le n \le 17$.

::: check chk:drnd-conditional
1. Trong @fig:drnd-tree, kiểm tra rằng trung bình $25/8$ ở gốc là trung bình cộng của các trung bình $11/4$ và $7/2$ của hai nút con của nó.
2. Một công thức 2-SAT có 3 mệnh đề tuyển. @alg:drnd-max-sat thỏa ít nhất bao nhiêu mệnh đề tuyển?
3. Trong @prop:drnd-ramsey-coloring với $k = 3$ và $n = 4$, cận là bao nhiêu, và thuật toán bảo đảm điều gì?
:::
