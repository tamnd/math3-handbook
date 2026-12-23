---
title: "Bài tập"
source: content/D4-probabilistic-method/11-derandomization/exercises.md
source_hash: "ed26d57d"
translator: agent
reviewed_by: ""
---

::: exercise exr:drnd-cycle-hand {level=1}
Chạy @alg:drnd-max-cut trên chu trình $C_5$, với các đỉnh theo thứ tự dọc theo chu trình. Cho biết các phía, trung bình có điều kiện sau mỗi bước và kích thước của lát cắt. Lát cắt đó có phải là một lát cắt lớn nhất không?
:::

::: exercise exr:drnd-sat-hand {level=1}
Chạy @alg:drnd-max-sat trên bốn mệnh đề tuyển $x_1 \lor x_2$, $\neg x_1 \lor x_2$, $x_1 \lor \neg x_2$ và $\neg x_1 \lor \neg x_2$. Chứng minh rằng không có phép gán nào thỏa cả bốn, nên cận $(1 - 2^{-k}) m$ không thể cải thiện được với $k = 2$.
:::

::: exercise exr:drnd-tic-tac-toe {level=1}
Trong trò chơi Maker-Breaker trên bàn cờ 3 nhân 3 với 8 đường thẳng làm tập thắng, tính $\Phi_0$ và hàm thế sau khi Maker chiếm ô giữa. Tại sao không áp dụng được @thm:drnd-erdos-selfridge? Chứng minh rằng Maker thắng.
:::

::: exercise exr:drnd-ramsey-small {level=1}
Tính cận của @prop:drnd-ramsey-coloring với $k = 3$ và $n = 5$, và tìm một phép tô màu $K_5$ không có tam giác đơn sắc nào. Cận bằng bao nhiêu với $n = 6$?
:::

::: exercise exr:drnd-poly-size {level=1}
Với $p = 7$ và $k = 3$, không gian của @thm:drnd-polynomial-space có bao nhiêu điểm? So sánh với cận của @thm:drnd-sample-lower cho 7 biến.
:::

::: exercise exr:drnd-greedy-bad {level=2}
Cho $t \ge 2$ chẵn, và cho $G$ là $K_{t,t}$ với các phần $x_1, \dots, x_t$ và $y_1, \dots, y_t$, bỏ đi các cạnh $x_i y_i$. Chạy @alg:drnd-max-cut với thứ tự $x_1, y_1, x_2, y_2, \dots$. Chứng minh rằng nó cắt $t^2/2$ trong số $t(t-1)$ cạnh, trong khi có một lát cắt chứa mọi cạnh.
:::

::: exercise exr:drnd-weighted-cut {level=2}
Cho mỗi cạnh $e$ của một đồ thị có một trọng số $c_e \ge 0$, với tổng $C$. Sửa @alg:drnd-max-cut để nó tìm một lát cắt có trọng số ít nhất $C/2$, và chứng minh điều đó.
:::

::: exercise exr:drnd-breaker-first {level=2}
Cho Breaker đi trước. Chứng minh rằng Breaker thắng nếu $\sum_{A} 2^{-\lvert A \rvert} < 1$. Tìm một họ có tổng bằng 1 mà trên đó Maker thắng.
:::

::: exercise exr:drnd-property-b {level=2}
Cho $H$ là một siêu đồ thị $k$-đều với $k \ge 2$ và ít hơn $2^{k-1}$ cạnh. Dùng phương pháp kỳ vọng có điều kiện để tìm một phép tô 2 màu các đỉnh của nó không có cạnh đơn sắc nào (@def:fmm-property-b). Thời gian chạy là bao nhiêu?
:::

::: exercise exr:drnd-small-sets {level=2}
Cho mỗi tập $S_1, \dots, S_m \subseteq [n]$ có nhiều nhất $s \ge 1$ điểm. Sửa chứng minh của @thm:drnd-set-balancing để tìm một phép tô màu với $\lvert \chi(S_i) \rvert < \sqrt{2 s \ln(2m)}$ với mọi $i$.
:::

::: exercise exr:drnd-lean-step {level=2 lean=true}
Trong Lean 4 với Mathlib, chứng minh rằng $a \le (x + y)/2$ kéo theo $a \le x$ hoặc $a \le y$ với các số thực. Sau đó chứng minh bước này cho một tập hữu hạn khác rỗng các lựa chọn bằng `Finset.exists_le_of_le_expect`: nếu $a$ không vượt quá trung bình của $f$ trên $s$, thì $a \le f(i)$ với một $i \in s$ nào đó.
:::

::: exercise exr:drnd-compute-cut {level=2 compute=true}
Với các chương trình trong `examples/D4/derandom`, lấy ngẫu nhiên 50 đồ thị trên 20 đỉnh với xác suất cạnh $1/2$. So sánh các lát cắt của `MaxCut` và `EnumerationCut`, lát cắt tốt nhất trong 20 lát cắt ngẫu nhiên, và một lát cắt lớn nhất. Mỗi phương pháp cách lát cắt lớn nhất bao xa?
:::

::: exercise exr:drnd-three-wise {level=3}
Cho $b \ge 2$, và cho $B_1, \dots, B_{b+1}$ là các bit đều độc lập. Chứng minh rằng $2^b$ bit $Y_S$ của @eq:drnd-parity, với các tập $S \subseteq [b+1]$ có $1 \in S$, độc lập 3-bộ. So sánh kích thước không gian của chúng với cận của @thm:drnd-sample-lower.
:::

::: exercise exr:drnd-biased {level=3}
Trong một trò chơi lệch, Maker chiếm một điểm rồi Breaker chiếm $q \ge 1$ điểm, lần lượt như vậy. Chứng minh rằng Breaker thắng nếu $\sum_A (1 + q)^{-\lvert A \rvert} < 1/(1 + q)$. Dùng hàm thế với các số hạng $(1 + q)^{-f(A)}$.
:::

::: exercise exr:drnd-kwise-sat {level=3}
Cho $\varphi$ là một công thức 3-SAT với $n$ biến và $m$ mệnh đề tuyển. Chứng minh rằng nếu các giá trị của các biến là các bit đều độc lập 3-bộ thì số trung bình các mệnh đề tuyển được thỏa là $7m/8$. Dùng @exr:drnd-three-wise, tìm một phép gán thỏa ít nhất $7m/8$ mệnh đề tuyển bằng một phép tìm kiếm trên $O(n)$ điểm.
:::

::: exercise exr:drnd-full-independence {level=3}
Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên độc lập trên một không gian hữu hạn, và cho $X_j$ nhận $s_j \ge 2$ giá trị với xác suất dương. Chứng minh rằng không gian có ít nhất $s_1 s_2 \cdots s_n$ điểm có xác suất dương. So sánh với @thm:drnd-sample-lower với $k = n$.
:::

::: exercise exr:drnd-lattice {level=4 source=raghavan1988}
Cho $A$ là một ma trận $m \times n$ có các phần tử trong $[0, 1]$, và cho $p \in [0, 1]^n$. Bằng một hàm ước lượng bi quan, tìm $q \in \{0, 1\}^n$ với $\lvert \sum_j a_{ij} (q_j - p_j) \rvert < \sqrt{n \ln(4m)/2}$ với mọi $i$. Dùng bổ đề Hoeffding, $\mathbb{E} e^{\lambda Z} \le e^{\lambda^2 (b - a)^2/8}$ với $Z$ có trung bình 0 và các giá trị trong $[a, b]$ (@lem:lln-hoeffding-lemma).
:::

::: exercise exr:drnd-cube-lines {level=4 source=erdosselfridge1973}
Cho $k \ge 2$ và $d \ge 1$. Trong trò chơi $k$ ô liên tiếp trên bàn cờ $[k]^d$, các tập thắng là các đường thẳng gồm $k$ điểm. Chứng minh rằng có $((k+2)^d - k^d)/2$ đường thẳng. Suy ra rằng Breaker thắng nếu $(k+2)^d - k^d < 2^k$, và tìm $k$ nhỏ nhất mà điều này cho với $d = 2$ và với $d = 3$.
:::
