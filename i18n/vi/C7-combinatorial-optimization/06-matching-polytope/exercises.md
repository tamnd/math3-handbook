---
title: "Bài tập"
source: content/C7-combinatorial-optimization/06-matching-polytope/exercises.md
source_hash: "1866def7"
translator: agent
reviewed_by: ""
---

::: exercise exr:mpol-quarter {level=1}
Viết ma trận $4 \times 4$ có mọi phần tử bằng $\frac14$ thành một tổ hợp lồi của bốn ma trận hoán vị. Vì sao ba ma trận là không đủ?
:::

::: exercise exr:mpol-fractional-triangle {level=1}
Cho $P$ là tập mọi $x \ge 0$ trong $\mathbb{R}^3$ có $x_1 + x_2 \le 1$, $x_1 + x_3 \le 1$ và $x_2 + x_3 \le 1$. Chứng minh rằng $P$ có đúng năm góc của @fig:mpol-triangle.
:::

::: exercise exr:mpol-five-cycle {level=1}
Viết bất đẳng thức bông hoa của tập mọi đỉnh của một chu trình có năm đỉnh. Góc nào của bài toán quy hoạch với $x \ge 0$ và $x(\delta(v)) \le 1$ vi phạm nó? Những cặp ghép nào nằm trên mặt của nó, và mặt ấy có phải là một mặt tối đa không?
:::

::: exercise exr:mpol-square-slack {level=1}
Viết ma trận độ hở của một hình vuông có cạnh 1. Chứng minh rằng hạng của nó là 3 và hạng không âm của nó là 4.
:::

::: exercise exr:mpol-neighbors {level=2}
Cho $G$ là một đồ thị không có cạnh song song, và cho $M$ và $N$ là hai cặp ghép hoàn hảo khác nhau. Chứng minh rằng đoạn thẳng từ $\chi^M$ đến $\chi^N$ là một mặt của $\operatorname{PM}(G)$ khi và chỉ khi $M \cup N$ chứa đúng một chu trình.
:::

::: exercise exr:mpol-birkhoff-count {level=2}
Chứng minh rằng mỗi ma trận ngẫu nhiên kép cỡ $n \times n$ là một tổ hợp lồi của nhiều nhất $(n-1)^2 + 1$ ma trận hoán vị.
:::

::: exercise exr:mpol-regular {level=2}
Cho $r \ge 1$, và cho $G$ là một đồ thị không có khuyên, trong đó mỗi đỉnh có $r$ cạnh và số đỉnh là chẵn. Giả sử mỗi lát cắt $\delta(U)$ với $\lvert U \rvert$ lẻ có ít nhất $r$ cạnh. Chứng minh rằng mỗi cạnh của $G$ nằm trong một cặp ghép hoàn hảo.
:::

::: exercise exr:mpol-cubic {level=2}
Cho $G$ là một đồ thị không có khuyên trong đó mỗi đỉnh có ba cạnh, và không có cạnh nào là cầu. Dùng điểm $x_e = \frac13$ để chứng minh rằng mỗi cạnh nằm trong một cặp ghép hoàn hảo. Vậy định lý Petersen (@thm:match-petersen) suy ra từ định lý Edmonds.
:::

::: exercise exr:mpol-half-integral {level=2}
Cho $G$ là một đồ thị không có khuyên, và cho $x$ là một góc của $\{x \in \mathbb{R}^E : x \ge 0, \ x(\delta(v)) = 1 \ (v \in V)\}$. Chứng minh rằng mọi thành phần của $x$ là 0, $\frac12$ hoặc 1, và các cạnh có giá trị $\frac12$ tạo thành các chu trình lẻ đôi một không có đỉnh chung.
:::

::: exercise exr:mpol-two-forms {level=2}
1. Giả sử $x(\delta(v)) = 1$ với mỗi đỉnh $v$, và $U$ là một tập lẻ. Chứng minh rằng $x(\delta(U)) \ge 1$ đúng khi và chỉ khi $x(E[U]) \le \frac12(\lvert U \rvert - 1)$.
2. Bây giờ chỉ giả sử $x \ge 0$ và $x(\delta(v)) \le 1$. Bất đẳng thức nào trong hai bất đẳng thức kéo theo bất đẳng thức kia? Đưa ra một phản ví dụ cho chiều ngược lại.
:::

::: exercise exr:mpol-edge-cover {level=2}
Cho $G$ là một đồ thị không có khuyên trong đó mỗi đỉnh có ít nhất một cạnh. *Đa diện phủ cạnh* là bao lồi của các vectơ $\chi^F$ của mọi [[edge-cover|phủ cạnh]] $F$ (@def:gmat-edge-cover).

1. Chứng minh rằng mỗi điểm của nó thỏa $0 \le x_e \le 1$ và, với mỗi tập lẻ $U$, $x(E[U]) + x(\delta(U)) \ge \frac12 (\lvert U \rvert + 1)$.
2. Giả sử $G$ là đồ thị hai phía. Chứng minh rằng $0 \le x_e \le 1$ và $x(\delta(v)) \ge 1$ với mỗi $v$ mô tả đa diện lồi này.
3. Chứng minh rằng với một tam giác, hệ của phần 1 mô tả đa diện lồi này. Tập lẻ $V$ cắt bỏ góc nào?

(Hệ của phần 1 đúng với mỗi đồ thị [@schrijver2003, Chapter 27].)
:::

::: exercise exr:mpol-rank-side {level=2}
Cho $S$ là một ma trận không âm có $p$ hàng và $q$ cột. Chứng minh rằng $\operatorname{rank}(S) \le \operatorname{rk}_+(S) \le \min(p, q)$. Bất đẳng thức thứ hai cho hai cận nào của $\operatorname{xc}(P)$?
:::

::: exercise exr:mpol-isolation {level=3}
Chứng minh bổ đề cô lập của Mục 6.9. Với một phần tử $e$, hãy cố định trọng số của mọi phần tử khác, và cho $w_e$ tăng. Chứng minh rằng có nhiều nhất một giá trị $\alpha_e$ của $w_e$ mà với nó, có cả một tập nhẹ nhất chứa $e$ lẫn một tập nhẹ nhất không chứa $e$. Điều gì suy ra nếu có hai tập cùng nhẹ nhất?
:::

::: exercise exr:mpol-join-from-matching {level=3}
Suy ra @thm:mpol-t-join từ @thm:mpol-edmonds. Giả sử $x$ thỏa @eq:mpol-join-system, và $N \ge 4$ là một số chẵn có $x_e \le N/16$ với mỗi $e$. Thay mỗi cạnh $uv$ bằng $N$ cạnh giữa các đỉnh mới, đôi một không có đầu chung. Với mỗi đỉnh $v$ của $G$, gọi $C_v$ là tập các đầu mới tại $v$, và thêm một đỉnh $v^*$ nếu $v \in T$. Nối hai đỉnh bất kỳ của $C_v$ với nhau. Gọi đồ thị mới là $G'$.

1. Chứng minh rằng mỗi cặp ghép hoàn hảo của $G'$ cho một $T$-nối $J$ của $G$, sao cho mỗi cạnh của $J$ có ít nhất một trong $N$ bản sao của nó nằm trong cặp ghép.
2. Cho mỗi bản sao của $e$ giá trị $x_e / N$. Tìm các giá trị dương cho các cạnh bên trong $C_v$ sao cho tổng tại mỗi đỉnh của $G'$ là 1. (Hãy thử $\alpha + \beta_p + \beta_q$ cho cạnh $pq$.)
3. Chứng minh rằng điểm mới thỏa mọi bất đẳng thức lát cắt lẻ của $G'$, và hoàn thành chứng minh.
:::

::: exercise exr:mpol-tree-extension {level=3}
Cho $G = (V, E)$ là một đồ thị liên thông có $n$ đỉnh, không có khuyên và không có cạnh song song. Với mỗi đỉnh $k$ và mỗi cạnh $ij$, lấy hai ẩn $\lambda_{kij} \ge 0$ và $\lambda_{kji} \ge 0$, và các phương trình
$$ x_{ij} = \lambda_{kij} + \lambda_{kji}, \qquad \sum_{j} \lambda_{kij} = 1 \ (i \ne k), \qquad \sum_j \lambda_{kkj} = 0 . $$
Các tổng lấy trên các đỉnh kề $j$ của $i$ và của $k$. Chứng minh rằng đây là một mô tả mở rộng của đa diện cây khung với $O(n^3)$ bất đẳng thức.
:::

::: exercise exr:mpol-general-facets {level=4 source=pulleyblankedmonds1974}
Chứng minh @thm:mpol-general-facets cho một đồ thị $G$ không có khuyên và không có cạnh song song. Hãy dùng việc $\operatorname{M}(G)$ có số chiều $\lvert E \rvert$. Do đó một mặt tối đa chỉ có một bất đẳng thức, sai khác một thừa số, và tổng của hai bất đẳng thức hợp lệ không cho mặt tối đa nào, nếu hai bất đẳng thức ấy không phải là bội của tổng.

1. Chứng minh rằng $x_e \ge 0$ luôn cho một mặt tối đa.
2. Chứng minh rằng $x(\delta(v)) \le 1$ cho một mặt tối đa với các đỉnh và các cạnh trong ý 2 của định lý, và chỉ với chúng.
3. Giả sử bất đẳng thức bông hoa của $U$ với $\lvert U \rvert \ge 3$ cho một mặt tối đa không được cho bởi một đỉnh. Chứng minh rằng $G[U]$ là tới hạn nhân tử và vẫn liên thông khi bỏ đi một đỉnh bất kỳ.
4. Bây giờ giả sử $H = G[U]$ có cả hai tính chất này, và $ax = \beta$ đúng với mọi cặp ghép trên mặt ấy. Chứng minh rằng $a_f = 0$ với mỗi $f \notin E[U]$. Chứng minh rằng $a_{px} = a_{pz}$ nếu có một cặp ghép có $\frac12(\lvert U \rvert - 1)$ cạnh trong $H$ bỏ sót $x$ và chứa $pz$, trong đó $px$ là một cạnh của $H$.
5. Giả sử không phải mọi cạnh của $H$ tại $p$ đều có cùng một $a$. Tách $p$ thành hai đỉnh, một đỉnh có các cạnh mang một giá trị và đỉnh kia có các cạnh còn lại. Dùng công thức Tutte-Berge để tìm ra mâu thuẫn, và hoàn thành chứng minh.
:::

::: exercise exr:mpol-forty-points {level=2 compute=true}
Chọn 40 điểm ngẫu nhiên trong một hình vuông có cạnh 1000, và lấy các khoảng cách, làm tròn lên, làm chi phí. Chạy vòng lặp của Mục 6.9. Nó cần bao nhiêu vòng, nó thêm bao nhiêu bất đẳng thức, và giá trị đầu tiên cách giá trị cuối cùng bao xa? Lặp lại việc này với một vài tập điểm. Hãy nhìn các cạnh có giá trị $\frac12$ trong vòng thứ nhất.
:::

::: exercise exr:mpol-lean-birkhoff {level=3 lean=true}
Mathlib có định lý Birkhoff-von Neumann. Dùng nó trong Lean để chứng minh: nếu $M$ là một ma trận ngẫu nhiên kép cỡ $n \times n$ và $c$ là một bảng chi phí bất kỳ thì có một hoán vị $\sigma$ thỏa $\sum_i c_{i \sigma(i)} \le \sum_{i,j} c_{ij} M_{ij}$.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ hai tam giác trên giấy và đưa cho một người bạn sáu nửa cặp. Hãy hỏi vì sao sáu người chơi không thể chơi như thế, và cùng nhau tìm bất đẳng thức còn thiếu.
- Một ma trận ngẫu nhiên kép là một kế hoạch công bằng cho một tuần. Những mong muốn nào của mọi người bị mất đi khi bạn chia nó thành từng ngày?
- Dự án: Trong lịch thi đấu của một câu lạc bộ nhỏ, mỗi cặp người chơi gặp nhau trong một phần cho trước của mùa giải. Hãy tìm xem lịch đó có là một tổ hợp lồi của các vòng đấu không, hoặc tìm một tập lẻ ngăn cản điều đó.
