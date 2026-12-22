---
title: Bài tập
source: content/D4-probabilistic-method/05-local-lemma/exercises.md
source_hash: "ed9befb7"
translator: agent
reviewed_by: ""
---

::: exercise exr:lll-symmetric-numbers {level=1}
Một siêu đồ thị 10-đều có mỗi cạnh gặp không quá 100 cạnh khác. Hãy kiểm tra @eq:lll-property-b. Giá trị $d$ lớn nhất mà @thm:lll-property-b cho phép với $k = 10$ là bao nhiêu, và với $k = 11$ là bao nhiêu?
:::

::: exercise exr:lll-3sat-dependencies {level=1}
Với những $d$ nào thì @thm:lll-ksat áp dụng được cho một công thức 3-SAT? Chứng minh trực tiếp rằng một công thức 3-SAT trong đó mỗi mệnh đề tuyển có chung biến với không quá một mệnh đề tuyển khác thì thỏa được.
:::

::: exercise exr:lll-union-fails {level=1}
Cho $k \ge 5$, và cho $H$ là một siêu đồ thị $k$-đều có $m \ge 2^{k - 1}$ cạnh trong đó mỗi cạnh gặp không quá $2^{k - 3}$ cạnh khác. Chứng minh rằng cận hợp của @thm:fmm-property-b-lower không chứng minh được gì cho $H$, nhưng @thm:lll-property-b cho tính chất B. Chứng minh rằng với $d = 2^{k - 2}$, điều kiện @eq:lll-property-b không thỏa mãn với mọi $k$.
:::

::: exercise exr:lll-ramsey-numbers {level=1}
Tìm $n$ lớn nhất thỏa mãn @eq:lll-ramsey với $k = 10$ và với $k = 20$. So sánh với các giá trị của @ex:lll-ramsey-twenty, và giải thích sự khác biệt.
:::

::: exercise exr:lll-even-cycle-regular {level=1}
Trong một đồ thị có hướng, mỗi đỉnh có bậc ra $\delta$ và bậc vào $\delta$. Tìm $\delta$ nhỏ nhất để @eq:lll-even-cycle đúng với $\Delta = \delta$.
:::

::: exercise exr:lll-erdos-lovasz-condition {level=2}
Cho $d \ge 1$. Cho $A_1, \dots, A_n$ có một đồ thị phụ thuộc của các biến cố với bậc lớn nhất không vượt quá $d$, và cho $\mathbb{P}(A_i) \le p$ với mỗi $i$, trong đó $4 p d \le 1$. Chứng minh rằng $\mathbb{P}\big( \bigcap_i A_i^c \big) > 0$ từ @thm:lll-general với $x_i = 2p$.
:::

::: exercise exr:lll-property-b-degree {level=2}
Cho $H$ là một siêu đồ thị $k$-đều trong đó mỗi đỉnh nằm trong không quá $\Delta \ge 1$ cạnh. Chứng minh rằng $H$ có tính chất B khi $e \, (k (\Delta - 1) + 1) \le 2^{k - 1}$. Với $k = 10$, hãy tìm $\Delta$ lớn nhất như vậy.
:::

::: exercise exr:lll-ksat-variable-degree {level=2}
Cho $k \ge 2$. Chứng minh rằng một công thức $k$-SAT trong đó mỗi biến xuất hiện trong không quá $2^k/(ek)$ mệnh đề tuyển thì thỏa được.
:::

::: exercise exr:lll-vdw-colors {level=2}
Cho $W(r, k)$ là số $n$ nhỏ nhất sao cho mỗi cách tô $[n]$ bằng $r$ màu đều có một cấp số cộng $k$ số hạng đơn sắc (@thm:van-der-waerden). Hãy điều chỉnh chứng minh của @prop:lll-van-der-waerden để chỉ ra rằng $W(r, k) > \lfloor r^{k - 1} (k - 1)/(e k^2) \rfloor$ với $r \ge 2$ và $k \ge 2$.
:::

::: exercise exr:lll-sharpness {level=2}
Cho $d \ge 1$. Tìm $d + 1$ biến cố, mỗi biến cố có xác suất $1/(d + 1)$, có một đồ thị phụ thuộc của các biến cố với bậc lớn nhất $d$, sao cho luôn có một biến cố trong số đó xảy ra. Kết luận rằng trong @eq:lll-symmetric, không thể thay thừa số $e$ bằng 1.
:::

::: exercise exr:lll-resample-compute {level=2 compute=true}
Chạy @alg:lll-hypergraph-coloring 100 lần trên các siêu đồ thị 8-đều ngẫu nhiên với $m = 100, 200, 400, 800, 1600$ cạnh trên $2m$ đỉnh, trong đó mỗi đỉnh nằm trong không quá 6 cạnh. Tìm bậc lớn nhất $d$ của đồ thị phụ thuộc của các biến cố, kiểm tra @eq:lll-property-b, và so sánh số trung bình các lần lấy mẫu lại với $m/d$ và với $m \cdot 2^{-7}$.
:::

::: exercise exr:lll-lean-exp {level=2 lean=true}
Trong Lean với Mathlib, chứng minh $1 - x \le e^{-x}$ với $x$ thực, và suy ra $(1 + 1/d)^d \le e$ với mỗi số tự nhiên $d \ge 1$. Đây là bất đẳng thức đứng sau chứng minh của @cor:lll-symmetric.
:::

::: exercise exr:lll-conditional {level=3}
Cho $A_1, \dots, A_n$ và $x_1, \dots, x_n$ thỏa mãn các giả thiết của @thm:lll-general. Cho $B$ là một biến cố và $T \subseteq [n]$ sao cho $B$ độc lập toàn phần với $\{A_j : j \notin T\}$. Chứng minh rằng
$$ \mathbb{P}\Big( B \;\Big|\; \bigcap_{i=1}^{n} A_i^c \Big) \le \mathbb{P}(B) \prod_{j \in T} (1 - x_j)^{-1} . $$
:::

::: exercise exr:lll-list-coloring-resampling {level=3}
Dưới các giả thiết của @thm:lll-list-coloring trên một đồ thị có $n$ đỉnh, chứng minh rằng thuật toán lấy mẫu lại tìm ra một $L$-tô màu sau trung bình không quá $n/2$ lần lấy mẫu lại.
:::

::: exercise exr:lll-even-cycle-mod-k {level=3}
Cho $k \ge 2$, và cho $D$ là một đồ thị có hướng hữu hạn có bậc ra nhỏ nhất $\delta \ge 1$ và bậc vào lớn nhất $\Delta$. Chứng minh rằng nếu $e \, (\Delta \delta + 1) (1 - 1/k)^{\delta} \le 1$ thì $D$ có một chu trình có hướng với độ dài là một bội của $k$.
:::

::: exercise exr:lll-witness-path {level=3}
Lấy một biến cố $A$ với $\mathbb{P}(A) = p < 1$. Mô tả các cây chứng kiến, tìm phân phối của số lần lấy mẫu lại, và chứng minh rằng cận của @thm:lll-moser-tardos với $x = p$ là chính xác. Điều gì thay đổi với hai biến cố trên hai tập biến rời nhau?
:::

::: exercise exr:lll-erdos-lovasz-paper {level=4 source=erdoslovasz1975}
Đọc bài báo của Erdős và Lovász. Tìm dạng của bổ đề địa phương trong đó, và điều kiện trên siêu đồ thị mà nó cho để có tính chất B. So sánh điều kiện đó với @thm:lll-property-b.
:::

::: exercise exr:lll-moser-tardos-paper {level=4 source=mosertardos2010}
Đọc bài báo của Moser và Tardos. Giải thích vì sao quy tắc chọn biến cố không làm thay đổi cận, và bài báo chặn số vòng của dạng song song của thuật toán như thế nào.
:::
