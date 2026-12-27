---
title: "Không có bất đẳng thức nào thừa"
source: content/C7-combinatorial-optimization/06-matching-polytope/05-mpol-facets.md
source_hash: "4c834fbf"
translator: agent
reviewed_by: ""
---

Bây giờ sáu người chơi có thể ghép cặp tùy ý, nên đồ thị là $K_6$. Có $5 \cdot 3 \cdot 1 = 15$ cặp ghép hoàn hảo. Bao nhiêu trong số đó tránh cặp 12? Cặp 12 nằm trong ba cặp ghép, mỗi cặp ghép ứng với một cách ghép bốn người chơi còn lại. Vậy có 12 cặp ghép tránh nó. Bao nhiêu cặp ghép có đúng một cạnh giữa $\{1, 2, 3\}$ và $\{4, 5, 6\}$? Có $3 \cdot 3 = 9$ cách chọn cạnh này; khi đó hai cạnh kia đã được xác định. Sáu cặp ghép còn lại có ba cạnh như thế.

Vậy bất đẳng thức $x_{12} \ge 0$ chặt tại 12 góc của $\operatorname{PM}(K_6)$, và bất đẳng thức lát cắt lẻ của $\{1, 2, 3\}$ chặt tại 9 góc. Các mặt này có đủ lớn để là mặt tối đa không? Trước hết ta cần số chiều của khối đa diện.

::: proposition prop:mpol-dimension (Số chiều) {lean="none: Mathlib không có đa diện lồi của các cặp ghép"}
Cho $n \ge 4$ là số chẵn. Khi đó $\dim \operatorname{PM}(K_n) = \binom n2 - n$.
:::

::: proof
Đặt $x_e = \frac{1}{n-1}$ trên mỗi cạnh. Mỗi đỉnh có tổng 1, và $x_e > 0$. Một lát cắt có $3 \le \lvert U \rvert \le n - 3$ có ít nhất $3(n-3)$ cạnh. Một tập như thế chỉ tồn tại khi $n \ge 6$, và khi đó $3(n - 3) > n - 1$. Vậy $x$ nằm trong $\operatorname{PM}(K_n)$ theo @thm:mpol-edmonds, và mọi bất đẳng thức này đều không chặt tại $x$. Các ràng buộc chặt tại mọi điểm chỉ là các phương trình của các đỉnh.

Chúng độc lập. Giả sử $\sum_v \alpha_v x(\delta(v)) = 0$ với mọi $x \in \mathbb{R}^E$. Hệ số của cạnh $uv$ là $\alpha_u + \alpha_v = 0$. Với ba đỉnh $u, v, w$, ta được $\alpha_u = -\alpha_v = \alpha_w = -\alpha_u$, nên mọi số đều bằng 0. Hạng là $n$, và @lem:pldy-dimension cho điều phải chứng minh.
:::

Với $K_4$, số chiều là $6 - 4 = 2$, đúng với tam giác của @ex:mpol-k4. Với $K_6$, số chiều là $15 - 6 = 9$.

## Các mặt tối đa với đồ thị đầy đủ

::: theorem thm:mpol-facets (Các mặt tối đa của đa diện cặp ghép hoàn hảo) {lean="none: Mathlib không có đa diện lồi của các cặp ghép"}
Cho $n \ge 6$ là số chẵn. Các mặt tối đa của $\operatorname{PM}(K_n)$ là các mặt

1. $x_e = 0$, một mặt cho mỗi cạnh $e$;
2. $x(\delta(U)) = 1$, một mặt cho mỗi cặp $\{U, V \setminus U\}$ gồm hai tập lẻ, mỗi tập có ít nhất ba đỉnh.

Tất cả các mặt tối đa này đều khác nhau. Số mặt tối đa là $\binom n2 + 2^{n-2} - n$.
:::

::: proof
Theo @thm:mpol-edmonds, các phương trình và các bất đẳng thức của hai danh sách mô tả $\operatorname{PM}(K_n)$. Vậy mỗi mặt tối đa được cho bởi một trong các bất đẳng thức này (@thm:pldy-facets, dùng với các tọa độ của bao afin). Ta phải chứng minh rằng mỗi bất đẳng thức cho một mặt tối đa và không có hai bất đẳng thức nào cho cùng một mặt.

Gọi $r$ là một trong các bất đẳng thức và $F$ là mặt của nó. Ta chứng minh hai khẳng định.

*Khẳng định 1: $n$ phương trình và phương trình của $r$ là độc lập.* Giả sử tổ hợp với các hệ số $\alpha_v$ của các đỉnh và $\beta$ của $r$ bằng 0. Nếu $r$ là $x_{ab} \ge 0$, hãy nhìn các cạnh khác $ab$. Có ít nhất ba đỉnh ngoài $a$ và $b$, và như trước, mọi $\alpha_v$ của các đỉnh này đều bằng 0. Khi đó cũng có $\alpha_a = \alpha_b = 0$, nhờ một cạnh tới một đỉnh thứ ba, và $\beta = 0$. Nếu $r$ thuộc về lát cắt của $U$, hãy nhìn các cạnh bên trong $U$. Vì $\lvert U \rvert \ge 3$, mọi $\alpha_v$ có $v \in U$ đều bằng 0. Điều tương tự đúng với $V \setminus U$, và do đó $\beta = 0$.

*Khẳng định 2: với mỗi bất đẳng thức $s$ khác trong hai danh sách, có một cặp ghép hoàn hảo nằm trên $F$ mà tại đó $s$ không chặt.* Khi đó, tại trung bình của mọi cặp ghép hoàn hảo trên $F$, mọi bất đẳng thức khác đều không chặt. Vậy trên $F$, chỉ có các phương trình và $r$ luôn luôn chặt. Theo Khẳng định 1 và @lem:pldy-dimension, số chiều của $F$ là $\binom n2 - n - 1$, và $F$ là một mặt tối đa. Từ đó cũng suy ra $s$ có một mặt khác với mặt của $r$.

Trước hết, giả sử $r$ là $x_{ab} \ge 0$. Ta cần các cặp ghép hoàn hảo không có $ab$.

- *$s$ là $x_f \ge 0$.* Ta muốn $f$ nằm trong cặp ghép. Nếu $f$ có một đầu là $a$ hoặc $b$ thì cặp ghép hoàn hảo nào có $f$ cũng được. Nếu không, ngoài $a$, $b$ và hai đầu của $f$ còn lại ít nhất hai đỉnh. Nối $a$ với một trong các đỉnh ấy, và chọn phần còn lại tùy ý.
- *$s$ là lát cắt của $W$.* Ta muốn có ba cạnh trong $\delta(W)$. Nếu cần, hãy đổi $W$ với phần bù của nó để $a \in W$. Nối $a$ với một đỉnh nằm ngoài $W$ và khác $b$, và chọn thêm hai cạnh trong $\delta(W)$ sao cho ba cạnh đôi một không có đầu chung. Ở mỗi phía còn lại một số chẵn đỉnh. Ghép chúng bên trong mỗi phía.

Bây giờ giả sử $r$ là lát cắt của $U$. Ta cần các cặp ghép hoàn hảo có đúng một cạnh trong $\delta(U)$.

- *$s$ là $x_f \ge 0$.* Nếu $f \in \delta(U)$, lấy $f$ và ghép phần còn lại bên trong mỗi phía. Nếu $f$ nằm trong một trong hai phía thì phía này có một đỉnh thứ ba. Nối đỉnh này với phía kia, lấy $f$, và ghép phần còn lại bên trong mỗi phía.
- *$s$ là lát cắt của $W$.* Ta muốn có ba cạnh trong $\delta(W)$. Hai tập $U$ và $W$ chia $V$ thành bốn phần. Gọi $a, b, c, d$ là cỡ của $U \cap W$, $U \setminus W$, $W \setminus U$ và phần còn lại. Vì $a + b$, $a + c$ và $c + d$ lẻ, $a$ và $d$ có cùng tính chẵn lẻ, còn $b$ và $c$ có tính chẵn lẻ kia. Nếu cần, hãy thay $W$ bằng phần bù của nó để $a$ và $d$ lẻ. Vì $W \ne U$, các số $b$ và $c$ không cùng bằng 0. Nếu cần, hãy thay cả hai tập bằng phần bù của chúng để $b \ge 2$. Ta gọi tên một cạnh theo các phần chứa hai đầu của nó. Nếu $a \ge 3$, lấy hai cạnh $ab$ và một cạnh $ad$. Nếu $a = 1$ thì $c \ge 2$, vì $\lvert W \rvert = a + c \ge 3$. Lấy một cạnh thuộc mỗi loại $ab$, $bc$, $cd$. Trong cả hai trường hợp, ba cạnh nằm trong $\delta(W)$, và đúng một cạnh trong số đó nằm trong $\delta(U)$. Trong mỗi phần còn lại một số chẵn đỉnh. Ghép chúng bên trong mỗi phần.

*Phép đếm.* Có $2^{n-1}$ tập lẻ, nên có $2^{n-2}$ cặp gồm một tập lẻ và phần bù của nó. Trong đó, $n$ cặp có một tập một đỉnh là các phương trình.
:::

::: example ex:mpol-k6 (Sáu đỉnh)
Với $n = 6$, định lý cho $15 + 10 = 25$ mặt tối đa. Gói `matchpoly` lập danh sách 15 cặp ghép hoàn hảo và tính số chiều của mặt của mỗi bất đẳng thức. Mỗi cạnh trong 15 cạnh cho một mặt có 12 góc và số chiều 8. Mỗi cách chia trong 10 cách chia thành $3 + 3$ cho một mặt có 9 góc và số chiều 8. @fig:mpol-k6 cho thấy cả hai loại. Số mặt tối đa tăng nhanh: với $n = 20$, nó là 262314. Điều này không làm cho bài toán trở nên khó. Chương 5 giải bài toán mà không cần danh sách, và Mục 6.7 tìm một bất đẳng thức bị vi phạm mà không cần nó.
:::

::: figure fig:mpol-k6 {fig=c7-mpol-k6 width=0.95}
Hai loại mặt tối đa với $K_6$. Bên trái: một cặp ghép không có cạnh vẽ bằng nét chấm, một trong 12 cặp ghép trên mặt tối đa của cạnh này. Ở giữa: một cặp ghép có đúng một cạnh đi qua đường nét đứt, một trong 9 cặp ghép trên mặt tối đa của lát cắt này. Bên phải: một cặp ghép có ba cạnh đi qua đường ấy. Nó không nằm trên mặt tối đa này.
:::

Với $n = 4$, không có lát cắt nào thuộc loại thứ hai. Trên tam giác $\operatorname{PM}(K_4)$, ta có $x_{12} = x_{34}$, nên hai cạnh 12 và 34 cho cùng một mặt tối đa. Có ba mặt tối đa chứ không phải sáu.

## Đa diện cặp ghép của một đồ thị

Với một đồ thị không đầy đủ, một số bất đẳng thức là thừa. Trong một tam giác, bất đẳng thức $x_1 + x_2 \le 1$ suy ra từ $x_1 + x_2 + x_3 \le 1$ và $x_3 \ge 0$. Với đa diện cặp ghép, có một câu trả lời chính xác. Nó có số chiều đầy đủ $\lvert E \rvert$, vì nó chứa 0 và mọi vectơ đơn vị. Vậy mỗi mặt tối đa ứng với một bất đẳng thức duy nhất, sai khác một thừa số.

::: theorem thm:mpol-general-facets (Pulleyblank và Edmonds) {lean="none: Mathlib không có đa diện lồi của các cặp ghép"}
Cho $G$ là một đồ thị không có khuyên và không có cạnh song song. Các mặt tối đa của $\operatorname{M}(G)$ được xác định bởi

1. $x_e \ge 0$, với mỗi cạnh $e$;
2. $x(\delta(v)) \le 1$, với mỗi đỉnh $v$ có ít nhất ba đỉnh kề, hoặc có đúng hai đỉnh kề và hai đỉnh này không kề nhau, và $x_e \le 1$ với mỗi cạnh $e$ là một thành phần của $G$;
3. $x(E[U]) \le \frac12 (\lvert U \rvert - 1)$, với mỗi tập $U$ có $\lvert U \rvert \ge 3$ sao cho $G[U]$ là [[factor-critical-graph|tới hạn nhân tử]] (@def:gmat-factor-critical) và vẫn liên thông khi ta xóa một đỉnh bất kỳ.
:::

Kết quả này là của [@pulleyblankedmonds1974]. Trong @exr:mpol-general-facets, bạn chứng minh định lý theo từng bước. Ta không dùng nó ở chỗ nào khác.

::: check chk:mpol-facets
1. Có bao nhiêu cặp ghép hoàn hảo của $K_8$ nằm trên mặt tối đa $x_{12} = 0$?
2. Trong chứng minh, các đỉnh của $K_6$ được chia bởi $U = \{1, 2, 3\}$ và $W = \{1, 4, 5\}$. Tìm các phần và một cặp ghép hoàn hảo có một cạnh trong $\delta(U)$ và ba cạnh trong $\delta(W)$.
3. Đa diện cặp ghép của một đường đi có các cạnh 12 và 23 có những mặt tối đa nào?
4. Vì sao $\operatorname{PM}(K_2)$ là một ngoại lệ của @prop:mpol-dimension?
:::
