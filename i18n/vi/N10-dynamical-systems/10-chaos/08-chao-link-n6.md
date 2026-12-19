---
title: Số chiều Hausdorff
source: content/N10-dynamical-systems/10-chaos/08-chao-link-n6.md
source_hash: "67c5faa0"
translator: agent
reviewed_by: ""
---

## Độ đo và số chiều Hausdorff {#sec:chao-hausdorff link=N6}

Số chiều đếm hộp phủ một tập bằng các mảnh cùng một kích thước. Số chiều của Hausdorff, từ N6, Chương 13, cho phép các kích thước thay đổi, và đó là số chiều mà lý thuyết độ đo dùng. Với $s \ge 0$ và $\eta > 0$ đặt
$$ \mathcal{H}^s_\eta(X) = \inf \Bigl\{ \sum_i (\operatorname{diam} U_i)^s : X \subseteq \bigcup_i U_i , \ \operatorname{diam} U_i \le \eta \Bigr\} , $$
lấy trên các phép phủ đếm được, và đặt $\mathcal{H}^s(X) = \lim_{\eta \to 0} \mathcal{H}^s_\eta(X)$, độ đo Hausdorff $s$ chiều. Khi $s$ tăng, $\mathcal{H}^s(X)$ nhảy từ $\infty$ xuống $0$ tại một giá trị, đó là số chiều Hausdorff $\dim_H X$.

Một phép phủ bằng $N(\varepsilon)$ hình lập phương cạnh $\varepsilon$ là một trong các phép phủ trong cận dưới đúng, với các đường kính $\sqrt d \, \varepsilon$. Vậy $\mathcal{H}^s_\eta(X) \le N(\varepsilon) (\sqrt d\, \varepsilon)^s$, đại lượng này tiến tới $0$ khi $s > \dim_B X$, và
$$ \dim_H X \le \dim_B X $$
mỗi khi số chiều đếm hộp tồn tại. Bất đẳng thức có thể chặt. Một tập đếm được có $\mathcal{H}^s = 0$ với mọi $s > 0$, nên tập $\{ 0, 1, \frac12, \frac13, \ldots \}$ có số chiều Hausdorff $0$ và số chiều đếm hộp $\frac12$. Với tập hút của các phép đồng dạng có các ảnh rời nhau, như tập Cantor, hai số chiều trùng nhau: $\dim_H C = \log 2 / \log 3$. Chứng minh cận dưới cần một phân phối khối lượng trên $C$, mà N6 cung cấp.

Móng ngựa của Chương 9 là tích của hai tập Cantor, một tập theo hướng ổn định và một tập theo hướng không ổn định. Khi ánh xạ móng ngựa là affine trên hai dải của nó, mỗi tập được dựng từ hai mảnh với một tỉ số cố định, $r$ theo một hướng và $q$ theo hướng kia. Khi đó cả hai số chiều của tập bất biến đều bằng
$$ \frac{\log 2}{\log(1/r)} + \frac{\log 2}{\log(1/q)} , $$
số này nhỏ hơn $2$ khi $r, q < \frac12$. Với một móng ngựa không affine, các tốc độ thay đổi từ điểm này sang điểm khác, và số chiều là nghiệm của một phương trình lấy trung bình của chúng, điều này cần các độ đo của N6.
