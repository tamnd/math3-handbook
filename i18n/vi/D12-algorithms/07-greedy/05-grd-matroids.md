---
title: "Matroid"
source: content/D12-algorithms/07-greedy/05-grd-matroids.md
source_hash: "0f2acf2e"
translator: agent
reviewed_by: ""
---

## Tính độc lập và trao đổi

Thuật toán Kruskal và quy tắc thời điểm kết thúc sớm nhất có chung một khuôn mẫu. Cả hai duyệt các phần tử theo một thứ tự cố định và giữ một phần tử nếu tập đã giữ vẫn “tốt”. Với thuật toán Kruskal, một tập cạnh là tốt nếu nó là một rừng. Tại sao khuôn mẫu này cho một tối ưu với các rừng nhưng không với mọi họ tập tốt? Câu trả lời là một tiên đề trao đổi, mà các rừng thỏa mãn. Whitney tìm ra nó năm 1935 trong tính độc lập tuyến tính của các vectơ và trong các rừng của đồ thị [@whitney1935].

::: definition def:grd-matroid (Matroid)
Một **matroid** là một cặp $M = (E, \mathcal{I})$ gồm một tập hữu hạn $E$, gọi là tập nền, và một họ $\mathcal{I}$ các tập con của $E$, gọi là các tập độc lập, với ba tính chất:

1. $\emptyset \in \mathcal{I}$;
2. nếu $J \in \mathcal{I}$ và $I \subseteq J$, thì $I \in \mathcal{I}$;
3. nếu $I, J \in \mathcal{I}$ và $|I| < |J|$, thì có một phần tử $e \in J \setminus I$ với $I \cup \{e\} \in \mathcal{I}$.

Một cặp có các tính chất 1 và 2 là một hệ độc lập. Tính chất 3 là tiên đề trao đổi.
:::

::: lean def:grd-matroid
:::

Các cột của một ma trận tạo thành một matroid, với các tập cột độc lập tuyến tính là các tập độc lập. Khi đó tiên đề trao đổi là bổ đề trao đổi Steinitz của đại số tuyến tính. Một ví dụ thứ hai không có cấu trúc gì cả. Matroid đều $U_{k,n}$ có $n$ phần tử, và các tập độc lập của nó là các tập có nhiều nhất $k$ phần tử. Tiên đề trao đổi đúng, vì có thể thêm bất kỳ phần tử nào của $J \setminus I$ vào $I$ khi $|I| < |J| \le k$.

::: definition def:grd-graphic-matroid (Matroid đồ thị)
**Matroid đồ thị** $M(G)$ của một đồ thị $G = (V, E)$ có tập nền $E$, và một tập cạnh là độc lập nếu nó là một [[forest|rừng]], tức là nếu nó không chứa chu trình nào.
:::

::: lean def:grd-graphic-matroid
:::

::: proposition prop:grd-graphic-is-matroid (Các rừng tạo thành một matroid) {lean="none: tiên đề trao đổi cho các rừng cần đếm số thành phần của một rừng, và chứng minh dài"}
Với mỗi đồ thị $G$, matroid đồ thị $M(G)$ là một matroid.
:::

::: proof
Tập rỗng là một rừng, và mỗi tập con của một rừng là một rừng. Với tiên đề trao đổi, cho $I$ và $J$ là các rừng với $|I| < |J|$. Một rừng có $k$ cạnh trên $n$ đỉnh của $G$ có $n - k$ cây. Giả sử mỗi cạnh của $J$ có cả hai đầu trong cùng một cây của $I$. Khi đó mỗi cây của $(V, J)$ nằm bên trong một cây của $(V, I)$, nên $(V, J)$ có ít nhất bằng số cây của $(V, I)$. Tức là $n - |J| \ge n - |I|$, mâu thuẫn với $|I| < |J|$. Vậy một cạnh $e \in J$ nào đó nối hai cây khác nhau của $I$. Cạnh này không nằm trong $I$, và $I \cup \{e\}$ là một rừng.
:::

@fig:grd-matroid-exchange cho thấy chứng minh trên sáu đỉnh. Mỗi cạnh của $J$ khép một chu trình với $I$ thì nằm bên trong một cây của $I$, và có một cạnh của $J$ không như vậy.

::: figure fig:grd-matroid-exchange {fig=d12-grd-matroid-exchange width=0.95}
Tiên đề trao đổi cho các rừng. (a) Một rừng $I$ có hai cạnh, và do đó có bốn cây. (b) Một rừng $J$ có bốn cạnh. Cạnh $04$ của nó khép một chu trình với $I$, và nó được vẽ nét đứt. Các cạnh $12$, $34$ và $45$ nối hai cây của $I$. (c) Rừng $I + e$ với cạnh $e = 12$.
:::

Không phải hệ độc lập nào cũng là một matroid. Trong đường đi $a, b, c, d$, lấy các cặp ghép, tức các tập cạnh không có đầu chung, làm các tập độc lập. Các cặp ghép $I = \{bc\}$ và $J = \{ab, cd\}$ có $|I| < |J|$, nhưng không thể thêm $ab$ hay $cd$ vào $I$.

## Cơ sở và hạng

::: definition def:grd-matroid-base (Cơ sở và hạng)
Một **cơ sở của matroid** là một tập độc lập tối đại: không thể thêm phần tử nào vào nó. Hạng $r(A)$ của một tập $A \subseteq E$ là kích thước lớn nhất của một tập con độc lập của $A$.
:::

::: lean def:grd-matroid-base
:::

Mọi cơ sở của một matroid có cùng kích thước. Thật vậy, nếu $B$ và $B'$ là các cơ sở với $|B| < |B'|$, tiên đề trao đổi sẽ cho một phần tử của $B'$ có thể thêm vào $B$, nên $B$ sẽ không tối đại. Cùng lập luận đó bên trong một tập $A$ cho thấy mọi tập con độc lập tối đại của $A$ có $r(A)$ phần tử. Trong matroid đồ thị của một đồ thị liên thông, các cơ sở là các cây khung, và hạng của $E$ là $n - 1$. Trong $U_{k,n}$, các cơ sở là các tập có $k$ phần tử.

## Thuật toán tham lam của một matroid

Mỗi phần tử $e$ nhận một trọng số $w(e) \ge 0$, và trọng số của một tập là tổng các trọng số của các phần tử của nó. Ta tìm một tập độc lập có trọng số lớn nhất. Vì các trọng số không âm, ta có thể tìm một cơ sở có trọng số lớn nhất. Thuật toán tham lam thử các phần tử theo thứ tự giảm dần của trọng số.

::: algorithm alg:grd-matroid-greedy (Thuật toán tham lam của một hệ độc lập)
Đầu vào: một hệ độc lập $(E, \mathcal{I})$ với một phép thử tính độc lập, và các trọng số $w(e) \ge 0$.

1. sắp xếp các phần tử sao cho $w(e_1) \ge w(e_2) \ge \dots \ge w(e_m)$
2. đặt $A = \emptyset$
3. với $i = 1, \dots, m$:
4. $\quad$ nếu $A \cup \{e_i\} \in \mathcal{I}$: thêm $e_i$ vào $A$
5. trả về $A$
:::

```go file=examples/D12/greedy/matroid.go region=matroid-greedy
var chosen []int
for _, x := range order { // the elements by decreasing weight
    if indep(append(slices.Clone(chosen), x)) { // keep x if the set stays independent
        chosen = append(chosen, x)
    }
}
```

Hàm Go `MatroidGreedy` nhận phép thử tính độc lập dưới dạng một hàm. Với matroid đồ thị, hàm `Forest` thử một tập cạnh bằng union-find. Thuật toán Kruskal cho cây khung nhỏ nhất là thuật toán tham lam này trên $M(G)$ với các trọng số $c - w(e)$, trong đó $c$ là một hằng số lớn hơn mọi $w(e)$. Mọi cây khung có $n - 1$ cạnh, nên một cơ sở có trọng số lớn nhất $c(n - 1) - w(T)$ là một cây khung có trọng số nhỏ nhất $w(T)$. Với $U_{2,5}$ và các trọng số $3, 9, 1, 7, 5$, thuật toán giữ các phần tử có trọng số 9 và 7, hai phần tử nặng nhất.

Định lý tiếp theo nói rằng tiên đề trao đổi chính là điều mà tham lam cần.

::: theorem thm:grd-rado-edmonds (Rado và Edmonds) {lean="none: thư viện này có matroid, nhưng không có thuật toán tham lam trên một hệ tập có trọng số"}
Cho $(E, \mathcal{I})$ là một hệ độc lập. @alg:grd-matroid-greedy trả về một tập độc lập có trọng số lớn nhất với mọi cách chọn trọng số $w \ge 0$ khi và chỉ khi $(E, \mathcal{I})$ là một matroid.
:::

::: proof
Cho $(E, \mathcal{I})$ là một matroid, và cho $G = \{g_1, \dots, g_k\}$ là đầu ra, theo thứ tự mà thuật toán thêm các phần tử. Tập $G$ độc lập. Nó là một cơ sở. Giả sử $G \cup \{e\}$ độc lập. Tập $A \cup \{e\}$ mà thuật toán đã thử với $e$ là một tập con của nó, nên nó độc lập theo tính chất 2, và $e$ đã được thêm vào. Cho $B = \{b_1, \dots, b_k\}$ là một cơ sở bất kỳ, với $w(b_1) \ge \dots \ge w(b_k)$. Ta chứng minh rằng $w(g_r) \ge w(b_r)$ với mỗi $r$, để tham lam luôn dẫn trước.

Giả sử không phải vậy, và cho $r$ là chỉ số nhỏ nhất với $w(g_r) < w(b_r)$. Áp dụng tiên đề trao đổi cho $I = \{g_1, \dots, g_{r-1}\}$ và $J = \{b_1, \dots, b_r\}$. Ta được một phần tử $b_j \in J \setminus I$ với $I \cup \{b_j\}$ độc lập, và $w(b_j) \ge w(b_r) > w(g_r)$. Vậy thuật toán đã thử $b_j$ trước $g_r$. Tại thời điểm đó $A$ là một tập con của $I$, nên $A \cup \{b_j\}$ độc lập, và thuật toán đã thêm $b_j$. Khi đó $b_j$ là một $g_s$ nào đó với $w(g_s) > w(g_r)$, nên $s < r$ và $b_j \in I$. Đây là một mâu thuẫn. Vậy $w(G) \ge w(B)$ với mỗi cơ sở $B$. Mỗi tập độc lập nằm trong một cơ sở, cơ sở này nặng ít nhất bằng nó, vì $w \ge 0$. Vậy $G$ có trọng số lớn nhất.

Bây giờ giả sử hệ độc lập không thỏa mãn tiên đề trao đổi. Có các tập độc lập $I$ và $J$ với $|I| < |J|$ sao cho $I \cup \{e\}$ phụ thuộc với mỗi $e \in J \setminus I$. Cho $k = |I|$, khi đó $k \ge 1$, vì một tập $\{e\} \subseteq J$ độc lập theo tính chất 2. Đặt $w(e) = k + 2$ trên $I$, $w(e) = k + 1$ trên $J \setminus I$, và $w(e) = 0$ ở những chỗ khác. Thuật toán trước hết thử các phần tử của $I$ và thêm tất cả chúng. Sau đó nó thử các phần tử của $J \setminus I$ và loại tất cả chúng. Đầu ra của nó nặng $k(k + 2) = k^2 + 2k$. Nhưng $J$ nặng ít nhất $(k + 1)^2 = k^2 + 2k + 1$. Vậy tham lam không tối ưu với các trọng số này.
:::

Với các cặp ghép của đường đi $a, b, c, d$, chứng minh với $I = \{bc\}$, $J = \{ab, cd\}$ và $k = 1$ cho các trọng số $w(bc) = 3$ và $w(ab) = w(cd) = 2$. Tham lam chỉ giữ $bc$, với trọng số 3, trong khi $\{ab, cd\}$ nặng 4. Các cặp ghép có trọng số lớn nhất cần các phương pháp khác, mà Chương 9 và D13 có đề cập.

::: check chk:grd-matroids
1. Họ mọi tập con của $E$ có phải là một matroid không? Các cơ sở của nó là gì?
2. Trong $K_4$, matroid đồ thị có bao nhiêu cơ sở, và hạng của nó là bao nhiêu?
3. Chạy @alg:grd-matroid-greedy trên $U_{2,4}$ với các trọng số $4, 1, 3, 2$.
:::
