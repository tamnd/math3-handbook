---
title: "Thuật toán tham lam"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/06-mtd-greedy.md
source_hash: "eb0aca51"
translator: agent
reviewed_by: ""
---

Gán cho mỗi phần tử một trọng số, và tìm một cơ sở có trọng số lớn nhất. Thuật toán tham lam lặp đi lặp lại việc lấy phần tử nặng nhất còn thêm được, và không bao giờ quay lại. Mục này chứng minh rằng thuật toán luôn thành công trên một matroid, và matroid là những họ duy nhất mà trên đó thuật toán luôn thành công. Vậy thuật toán tham lam là cách mô tả thứ năm của matroid.

## Thuật toán

Cho $E$ là một tập hữu hạn và $\mathcal{I}$ là một họ các tập con của $E$ có (I1) và (I2). Một *trọng số* là một ánh xạ $w : E \to \mathbb{R}$, và $w(A) = \sum_{e \in A} w(e)$. Một phần tử tối đại của $\mathcal{I}$ cũng được gọi là một cơ sở.

::: algorithm alg:mtd-greedy (Thuật toán tham lam)
Đầu vào: một họ $\mathcal{I}$ có (I1) và (I2), cho bởi một phép thử thuộc họ, và một trọng số $w$ trên $E = \{e_1, \dots, e_n\}$, với các tên được chọn sao cho $w(e_1) \ge w(e_2) \ge \dots \ge w(e_n)$.

1. Đặt $X = \emptyset$.
2. Với $i = 1, 2, \dots, n$: nếu $X \cup \{e_i\} \in \mathcal{I}$, thay $X$ bằng $X \cup \{e_i\}$.
3. Trả về $X$.
:::

Kết quả $X$ là một cơ sở: một phần tử $e_i$ không được lấy thì có $X_i \cup \{e_i\} \notin \mathcal{I}$ với tập $X_i \subseteq X$ tại thời điểm đó, nên $X \cup \{e_i\} \notin \mathcal{I}$ theo (I2). Thuật toán thực hiện $n$ phép thử thuộc họ sau một lần sắp xếp. Khi các trọng số bằng nhau, mọi thứ tự giữa chúng đều được phép.

Trong Go, thuật toán chỉ gồm vài dòng. Hàm `Greedy` của gói `examples/D13/matroid` nhận phép thử thuộc họ dưới dạng một hàm và xét các phần tử có trọng số bằng nhau theo thứ tự số hiệu của chúng.

```go file=examples/D13/matroid/matroid.go region=greedy
order := make([]int, n)
for i := range order {
    order[i] = i
}
slices.SortStableFunc(order, func(i, j int) int { return cmp.Compare(w[j], w[i]) })
var x Set
for _, e := range order {
    if indep(x | 1<<e) {
        x |= 1 << e
    }
}
return x
```

::: theorem thm:mtd-greedy (Rado và Edmonds) {lean="none: Mathlib has no greedy algorithm for matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $\mathcal{I}$ là một họ các tập con của một tập hữu hạn $E$ có (I1) và (I2). Các khẳng định sau tương đương.

1. $(E, \mathcal{I})$ là một matroid.
2. Với mọi trọng số $w : E \to \mathbb{R}$ và mọi thứ tự giữa các trọng số bằng nhau, thuật toán tham lam trả về một cơ sở $X$ sao cho $w(X) \ge w(B)$ với mọi cơ sở $B$.
3. Khẳng định 2 đúng với mọi trọng số có giá trị trong đoạn $[0, 1]$.

Nếu $(E, \mathcal{I})$ là một matroid và $w \ge 0$, thì ta cũng có $w(X) \ge w(I)$ với mọi $I \in \mathcal{I}$.
:::

::: proof
Khẳng định 2 kéo theo khẳng định 3. Ta chứng minh rằng 1 kéo theo 2, và 3 kéo theo 1.

Từ 1 đến 2. Đặt $E_i = \{e_1, \dots, e_i\}$ với $i = 0, \dots, n$, và viết $w_i = w(e_i)$. Trước hết ta chỉ ra rằng $X \cap E_i$ là một cơ sở của $E_i$ với mọi $i$. Tập này độc lập. Nếu $e_j \in E_i$ không được lấy, thì $(X \cap E_{j-1}) \cup \{e_j\}$ phụ thuộc, nên $e_j \in \operatorname{cl}(X \cap E_{j-1}) \subseteq \operatorname{cl}(X \cap E_i)$. Vậy $E_i \subseteq \operatorname{cl}(X \cap E_i)$, và $r(E_i) = r(X \cap E_i) = \lvert X \cap E_i \rvert$ theo đẳng thức $r(\operatorname{cl}(A)) = r(A)$ ở đầu chứng minh của @thm:mtd-closure. Bây giờ cho $Y$ là một tập độc lập bất kỳ. Khi đó $\lvert Y \cap E_i \rvert \le r(E_i) = \lvert X \cap E_i \rvert$. Ta lấy tổng từng phần: một phần tử $e_k$ của $Y$ nằm trong $E_i$ khi và chỉ khi $i \ge k$, và $w_k = \sum_{i=k}^{n-1} (w_i - w_{i+1}) + w_n$. Vậy
$$ w(Y) = \sum_{i=1}^{n-1} (w_i - w_{i+1}) \, \lvert Y \cap E_i \rvert + w_n \lvert Y \rvert . $$ {#eq:mtd-abel}
Trừ công thức này cho $Y$ khỏi cùng công thức đó cho $X$:
$$ w(X) - w(Y) = \sum_{i=1}^{n-1} (w_i - w_{i+1}) \bigl( \lvert X \cap E_i \rvert - \lvert Y \cap E_i \rvert \bigr) + w_n \bigl( \lvert X \rvert - \lvert Y \rvert \bigr) . $$
Mỗi thừa số $w_i - w_{i+1}$ ít nhất là 0, và mỗi biểu thức trong ngoặc ít nhất là 0. Nếu $Y$ là một cơ sở, thì $\lvert X \rvert = \lvert Y \rvert$ theo @prop:mtd-bases, số hạng cuối bằng 0, và $w(X) \ge w(Y)$. Nếu $Y$ chỉ độc lập và $w \ge 0$, thì $w_n \ge 0$ và $\lvert X \rvert = r(E) \ge \lvert Y \rvert$, và ta lại có $w(X) \ge w(Y)$.

Từ 3 đến 1. Giả sử (I3) không đúng: có $I, J \in \mathcal{I}$ với $\lvert I \rvert < \lvert J \rvert$, và $I \cup \{e\} \notin \mathcal{I}$ với mọi $e \in J \setminus I$. Vì $\lvert I \setminus J \rvert < \lvert J \setminus I \rvert$, ta có thể chọn một số $t$ với
$$ \frac{\lvert I \setminus J \rvert}{\lvert J \setminus I \rvert} < t < 1 . $$
Đặt $w(e) = 1$ với $e \in I$, $w(e) = t$ với $e \in J \setminus I$, và $w(e) = 0$ trong các trường hợp còn lại. Thuật toán tham lam xét các phần tử của $I$ trước và lấy hết chúng, theo (I2). Sau đó nó xét các phần tử của $J \setminus I$. Nó không lấy phần tử nào trong số đó, vì $X \cup \{e\} \supseteq I \cup \{e\}$ không thuộc $\mathcal{I}$. Sau đó chỉ còn các phần tử có trọng số 0. Vậy kết quả $X$ có $w(X) = \lvert I \rvert$. Nhưng $J$ nằm trong một cơ sở $B$ nào đó, và
$$ w(B) \ge w(J) = \lvert I \cap J \rvert + t \, \lvert J \setminus I \rvert > \lvert I \cap J \rvert + \lvert I \setminus J \rvert = \lvert I \rvert = w(X) . $$
Vậy khẳng định 3 không đúng với trọng số này.
:::

Trong chứng minh từ 3 đến 1, các trọng số bằng nhau bên trong $I$, bên trong $J \setminus I$ và bên ngoài $I \cup J$. Một thay đổi nhỏ làm cho chúng khác nhau hết, và chứng minh vẫn đúng. Định lý này bắt nguồn từ Rado [@rado1957], người chứng minh rằng lựa chọn tham lam là tốt nhất trên một matroid, và từ Edmonds [@edmonds1971], người chứng minh chiều ngược lại và biến thuật toán thành một công cụ của tối ưu hóa. Một khẳng định mạnh hơn, theo từng phần tử, là của Gale [@gale1968], và @exr:mtd-greedy-bottleneck chứng minh khẳng định đó.

::: example ex:mtd-greedy-path (Tham lam trên các cặp ghép)
Với các cặp ghép @eq:mtd-bad-list của đường đi $y\,x\,z$, lấy $w(x) = 3$ và $w(y) = w(z) = 2$. Thuật toán tham lam lấy $x$ và sau đó không thể lấy $y$ hay $z$, nên nó trả về $\{x\}$ với trọng số 3. Cơ sở $\{y, z\}$ có trọng số 4. Chứng minh từ 3 đến 1 với $I = \{x\}$ và $J = \{y, z\}$ đòi hỏi $1/2 < t < 1$, và cho cùng một bức tranh.
:::

## Cây khung

Cho $G$ là một đồ thị liên thông với một trọng số trên các cạnh. Các cơ sở của $M(G)$ là các cây khung, và $X \cup \{e\}$ là một rừng khi và chỉ khi hai đầu mút của $e$ nằm trong hai thành phần khác nhau của $X$. Vậy thuật toán tham lam, áp dụng cho $M(G)$, có dạng: *sắp xếp các cạnh từ nặng nhất đến nhẹ nhất, và giữ mỗi cạnh mà hai đầu mút chưa được nối bởi các cạnh đã giữ*. Theo @thm:mtd-greedy, thuật toán trả về một cây khung có trọng số lớn nhất. Đây là thuật toán Kruskal [@kruskal1956], chạy từ cạnh nặng nhất. Trong D1 (@alg:kruskal), thuật toán Kruskal chạy từ cạnh nhẹ nhất và tìm một [[minimum-spanning-tree|cây khung nhỏ nhất]]; @exr:mtd-greedy-min chỉ ra rằng đó là cùng một định lý. Nếu $G$ không liên thông, thuật toán trả về một cây khung có trọng số lớn nhất trong mỗi thành phần. @fig:mtd-greedy cho thấy một lần chạy.

::: figure fig:mtd-greedy {fig=d13-mtd-greedy width=0.85}
Bên trái: một đồ thị liên thông có năm đỉnh và bảy cạnh, với một trọng số trên mỗi cạnh. Bên phải: thuật toán tham lam cho trọng số lớn nhất. Thuật toán xét các cạnh theo thứ tự trọng số $8, 7, 6, 5, 4, 3, 2$. Nó giữ các cạnh nét đậm $8, 7, 5, 3$ và loại các cạnh nét đứt $6$, $4$ và $2$, vì mỗi cạnh đó sẽ khép một chu trình với các cạnh đã giữ trước đó. Cây có trọng số 23, là trọng số lớn nhất của một cây khung.
:::

## Công việc có hạn chót

Một máy phải làm một số công việc, mỗi công việc trong một đơn vị thời gian, ở các khe thời gian $1, 2, 3, \dots$. Công việc $j$ có một hạn chót $d_j$, là một số nguyên dương, và một lợi nhuận $w_j$ mà ta chỉ thu được nếu công việc được làm ở một khe $t \le d_j$. Gọi một tập $A$ các công việc là *đúng hạn* nếu các công việc của nó có thể được làm ở các khe khác nhau, mỗi công việc không muộn hơn hạn chót của nó. Với một tập $A$ và một số nguyên $t \ge 0$, gọi $N_t(A)$ là số công việc $j \in A$ có $d_j \le t$.

::: proposition prop:mtd-jobs (Công việc có hạn chót) {lean="none: Mathlib has no matroid of jobs with deadlines at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Một tập $A$ các công việc là đúng hạn khi và chỉ khi $N_t(A) \le t$ với mọi $t \ge 1$. Các tập công việc đúng hạn là các tập độc lập của một matroid.
:::

::: proof
Nếu $A$ đúng hạn, thì các công việc của nó có hạn chót không quá $t$ dùng các khe khác nhau trong số $1, \dots, t$, nên $N_t(A) \le t$. Ngược lại, cho $N_t(A) \le t$ với mọi $t$. Liệt kê các công việc của $A$ là $j_1, \dots, j_m$ với $d_{j_1} \le \dots \le d_{j_m}$, và làm $j_k$ ở khe $k$. Các công việc $j_1, \dots, j_k$ đều có hạn chót không quá $d_{j_k}$, nên $k \le N_{d_{j_k}}(A) \le d_{j_k}$, và $j_k$ đúng hạn.

Điều kiện $N_t(A) \le t$ cho ngay (I1) và (I2), vì $N_t$ chỉ có thể giảm khi bỏ bớt công việc. Với (I3), cho $I$ và $J$ đúng hạn với $\lvert I \rvert < \lvert J \rvert$. Gọi $D$ là hạn chót lớn nhất, và gọi $k$ là số nguyên lớn nhất trong $\{0, 1, \dots, D\}$ có $N_k(J) \le N_k(I)$. Số $k$ tồn tại vì $N_0(J) = N_0(I) = 0$, và $k < D$ vì $N_D(J) = \lvert J \rvert > \lvert I \rvert = N_D(I)$. Vậy $N_t(J) > N_t(I)$ với $k < t \le D$, và điều đó cũng đúng với $t > D$. Số công việc của $J$ có hạn chót lớn hơn $k$ là $\lvert J \rvert - N_k(J)$, và số này lớn hơn $\lvert I \rvert - N_k(I)$, là số tương ứng của $I$. Vậy có một công việc $x \in J \setminus I$ với $d_x > k$. Bây giờ kiểm tra $I \cup \{x\}$. Với $t < d_x$, $N_t(I \cup \{x\}) = N_t(I) \le t$. Với $t \ge d_x$, ta có $t > k$, nên $N_t(I \cup \{x\}) = N_t(I) + 1 \le N_t(J) \le t$. Vậy $I \cup \{x\}$ đúng hạn.
:::

::: example ex:mtd-jobs (Bốn công việc)
Bốn công việc có hạn chót và lợi nhuận lần lượt là $a$: $(2, 8)$, $b$: $(1, 6)$, $c$: $(2, 5)$, $d$: $(3, 3)$. Thuật toán tham lam lấy $a$, rồi lấy $b$, vì $\{a, b\}$ đúng hạn với $b$ ở khe 1 và $a$ ở khe 2. Nó loại $c$, vì $N_2(\{a, b, c\}) = 3 > 2$. Nó lấy $d$, vì $\{a, b, d\}$ có $N_1 = 1$, $N_2 = 2$, $N_3 = 3$. Lịch là $b, a, d$ với lợi nhuận 17. Các cơ sở của matroid này là $abd$, $acd$ và $bcd$, với lợi nhuận lần lượt là 17, 16 và 14, nên 17 là lớn nhất, đúng như @thm:mtd-greedy bảo đảm. Vì $w \ge 0$, không tập đúng hạn nào thu được nhiều hơn.
:::

::: check chk:mtd-greedy

1. Chạy thuật toán tham lam trên matroid của @sec:mtd-opening với $w(a) = 5$, $w(b) = 4$, $w(c) = 3$, $w(d) = 2$, $w(e) = 1$. Sau đó đổi $w(c)$ thành $6$ và chạy lại.
2. Trong @ex:mtd-jobs, đổi hạn chót của $d$ thành $2$. Bây giờ những tập nào đúng hạn, và thuật toán tham lam trả về gì?
3. Vì sao chứng minh từ 1 đến 2 cần $w \ge 0$ cho phép so sánh với mọi tập độc lập, nhưng không cần cho phép so sánh với các cơ sở?
:::
