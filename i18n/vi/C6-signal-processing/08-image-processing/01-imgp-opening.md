---
title: "Bức ảnh là một bảng số"
source: content/C6-signal-processing/08-image-processing/01-imgp-opening.md
source_hash: "75e0c25c"
translator: agent
reviewed_by: ""
---

Một bức ảnh chụp đen trắng là một bảng số, mỗi số ứng với một hình vuông nhỏ.

::: definition def:imgp-image (Ảnh số)
Một **ảnh số** có $M$ hàng và $N$ cột là một hàm thực $f$ trên các cặp $(i, j)$ với $0 \le i < M$ và $0 \le j < N$. Số $f[i,j]$ là mức xám ở hàng $i$, đếm từ trên xuống, và cột $j$, đếm từ trái sang. Mỗi cặp $(i, j)$ là một **điểm ảnh**.
:::

::: lean def:imgp-image
:::

Ở đây $0$ thường là màu đen, còn $1$ hoặc $255$ là màu trắng. *Biểu đồ tần số* của một ảnh đếm xem mỗi mức xám có bao nhiêu điểm ảnh. Nó không giữ lại vị trí của các điểm ảnh.

## Mặt nạ

Một bộ lọc trong mặt phẳng thay mỗi giá trị bằng một tổng có trọng số của các giá trị lân cận. Các trọng số tạo thành *mặt nạ* $h[k,l]$ với $|k| \le a$ và $|l| \le b$. Đầu ra là
$$ g[i,j] = \sum_{k=-a}^{a} \sum_{l=-b}^{b} h[k,l] \, f[i-k, \, j-l] . $$ {#eq:imgp-filter}
Đây là tích chập của @def:ltis-convolution với hai chỉ số. Gần mép ảnh, tổng này cần các điểm ảnh nằm ngoài ảnh. Ở đó ta lấy giá trị của điểm ảnh gần nhất. Vì vậy một mặt nạ có tổng $1$ giữ nguyên mọi ảnh hằng.

Phép lấy trung bình của $3 \times 3$ điểm ảnh có chín phần tử $\frac19$. Mặt nạ có một hàng $(\frac12, 0, -\frac12)$ cho $\frac12 (f[i, j+1] - f[i, j-1])$. Giá trị này là $0$ ở nơi bức ảnh không đổi dọc theo hàng, và lớn ở nơi mức xám thay đổi dọc theo hàng. @fig:imgp-masks cho thấy tác dụng của ba mặt nạ.

::: figure fig:imgp-masks {fig=c6-imgp-masks width=0.95}
Từ trái sang phải: một bức ảnh có $64 \times 64$ điểm ảnh, trung bình của $5 \times 5$ điểm ảnh, bộ lọc Gauss có độ rộng $2$ (@sec:imgp-gaussian), và hiệu dọc theo hàng. Trong bức ảnh cuối, $0$ là màu xám.
:::

## Hai lượt thay cho một lượt

::: definition def:imgp-separable (Bộ lọc tách biến)
Mặt nạ $h$ là tách biến nếu $h[k,l] = u[k] \, v[l]$ với hai vectơ $u$ và $v$. Bộ lọc có mặt nạ này là một **bộ lọc tách biến**.
:::

::: lean def:imgp-separable
:::

Viết dưới dạng ma trận, $h = u v^{\mathsf T}$ là một cột nhân với một hàng, như trong @fig:imgp-separable. Trung bình của $3 \times 3$ điểm ảnh có $u = v = \frac13 (1, 1, 1)$.

::: figure fig:imgp-separable {fig=c6-imgp-separable width=0.6}
Mặt nạ của bộ lọc Gauss có độ rộng $1$ là một cột nhân với một hàng. Ô vuông sẫm là trọng số lớn.
:::

::: proposition prop:imgp-separable (Mặt nạ tách biến có hạng 1) {lean="none: thư viện này chỉ có một chiều, từ tách được đến hạng 1, chưa có chiều ngược lại"}
Một mặt nạ khác $0$ là tách biến khi và chỉ khi ma trận của nó có hạng $1$. Nếu $h = u v^{\mathsf T}$, bộ lọc có mặt nạ $h$ chính là bộ lọc với hàng $v^{\mathsf T}$, tiếp theo là bộ lọc với cột $u$.
:::

Phần thứ nhất là một tính chất của ma trận. Với phần thứ hai, hãy lấy tổng theo $l$ trước trong @eq:imgp-filter:
$$ g[i,j] = \sum_k u[k] \Big( \sum_l v[l] \, f[i-k, \, j-l] \Big) . $$ {#eq:imgp-two-passes}
Bạn làm phần chi tiết, kể cả ở mép ảnh, trong @exr:imgp-separable. Với $p$ hàng và $q$ cột, hai lượt tốn $p + q$ phép nhân cho mỗi điểm ảnh, còn tính tổng trực tiếp tốn $pq$. Với $9 \times 9$ thì đó là $18$ thay cho $81$.

Một mặt nạ hạng $r$ là tổng của $r$ mặt nạ tách biến, nên $r$ cặp lượt như vậy là đủ. Mặt nạ
$$ \begin{pmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{pmatrix} $$ {#eq:imgp-laplace-mask}
của toán tử Laplace rời rạc có hạng $2$. Nó là hiệu bậc hai $(1, -2, 1)$ dọc theo các hàng cộng với hiệu như vậy dọc theo các cột.

::: check chk:imgp-opening
1. Một ảnh có $M = 480$ hàng và $N = 640$ cột. Nó có bao nhiêu điểm ảnh, và điểm ảnh nào ở góc dưới bên trái?
2. Mặt nạ nào dời bức ảnh sang phải một điểm ảnh?
3. Trung bình của $15 \times 15$ điểm ảnh tốn bao nhiêu phép nhân cho mỗi điểm ảnh khi tính trực tiếp, và bao nhiêu khi dùng bộ lọc tách biến?
:::
