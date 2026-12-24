---
title: "Mọi vectơ thưa cùng một lúc"
source: content/P8-high-dimensional-probability/11-applications/06-aps-isometry.md
source_hash: "c84b9eb4"
translator: agent
reviewed_by: ""
---

Một máy ảnh hoặc một máy quét có một ma trận $A$ dùng cho mọi tín hiệu. Khi đó ta cần một ma trận khôi phục được mọi vectơ thưa, kể cả vectơ được chọn sau $A$. Một điều kiện đủ là $A$ gần như giữ nguyên độ dài của mọi vectơ thưa. Các phần tử không nhất thiết phải là Gauss.

::: theorem thm:aps-isometry (Tính đẳng cự hạn chế của ma trận ngẫu nhiên) {lean="none: chuẩn dưới Gauss không có trong Mathlib"}
Cho $A$ là một ma trận $m \times n$ có các phần tử độc lập với kỳ vọng $0$ và phương sai $1$, và có chuẩn $\psi_2$ không vượt quá $K$. Cho $1 \le s \le n$ và $0 < \delta \le 1$. Có các hằng số tuyệt đối $c, C > 0$ sao cho với
$$ m \ge C K^4 \delta^{-2} s \log \frac{en}s $$ {#eq:aps-isometry-m}
các bất đẳng thức
$$ (1 - \delta) \lvert x \rvert \le \frac1{\sqrt m} \lvert Ax \rvert \le (1 + \delta) \lvert x \rvert \qquad \text{với mọi vectơ } s\text{-thưa } x \in \mathbb{R}^n $$ {#eq:aps-isometry}
đúng với xác suất ít nhất là $1 - 2e^{-c \delta^2 m/K^4}$.
:::

::: proof
Cho $J$ là một tập gồm $s$ tọa độ và $A_J$ là ma trận gồm các cột của $A$ có chỉ số trong $J$. Các hàng của $A_J$ độc lập và đẳng hướng trong $\mathbb{R}^s$. Theo chứng minh của @prop:rvd-product, chuẩn $\psi_2$ của các hàng này không vượt quá $\frac{4}{\sqrt3} K$. Vậy @cor:rmn-isometry áp dụng cho $A_J$ cần
$$ m \ge 144 \Big( \frac{4K}{\sqrt3} \Big)^4 \frac{(\sqrt s + t)^2}{\delta^2} = \frac{4096 K^4 (\sqrt s + t)^2}{\delta^2} . $$
Đặt $t^2 = \delta^2 m/(16384 K^4)$, và lấy $C = 32768$ trong @eq:aps-isometry-m. Khi đó $t^2 \ge 2s \log(en/s) \ge 2s$. Vì $(\sqrt s + t)^2 \le 2s + 2t^2 \le 3t^2$, điều kiện đối với $m$ được thỏa mãn. Vậy xác suất để @eq:aps-isometry không đúng với một $x$ nào đó có giá trong $J$ không vượt quá $2e^{-t^2}$.

Có $\binom ns \le (en/s)^s$ tập $J$ (@exr:gcp-sparse), và mỗi vectơ $s$-thưa có giá nằm trong một trong các tập này. Theo cận hợp, xác suất thất bại không vượt quá $2 \exp( s \log(en/s) - t^2 ) \le 2 e^{-t^2/2}$. Đây là khẳng định cần chứng minh với $c = 1/32768$.
:::

Với cận hợp trên các giá, ta mất một số hạng $s \log(en/s)$ trong số mũ. Nếu không hạn chế giá thì số hạng bị mất có cỡ $n$, như khi dùng một lưới trên toàn bộ mặt cầu. Trong @fig:aps-isometry, các giá trị lớn nhất và nhỏ nhất trên mọi giá nằm xa $1$ hơn khi $s$ lớn hơn. Với ma trận đầy đủ và $m \le n$, giá trị nhỏ nhất sẽ là $0$ hoặc gần $0$.

::: figure fig:aps-isometry {fig=p8-aps-isometry width=0.75}
Giá trị kỳ dị lớn nhất và nhỏ nhất của $\frac1{\sqrt m} A_J$ trên mọi tập $J$ gồm $s$ cột, theo $m$, với một ma trận Gauss có $n = 40$ cột, trong đó $m$ hàng đầu tiên được dùng. Nét liền: $s = 1$. Nét đứt: $s = 2$. Nét chấm: $s = 3$. Trục hoành bắt đầu từ $20$, và đường nằm ngang nét chấm có độ cao $1$.
:::

Tính đẳng cự bảo đảm việc khôi phục nhờ một lập luận với các khối tọa độ. Bước này không dùng đến xác suất.

::: theorem thm:aps-isometry-recovery (Tính đẳng cự bảo đảm việc khôi phục) {lean="none: không có trong Mathlib"}
Cho $A$ thỏa mãn @eq:aps-isometry với $\delta \le \frac16$ cho mọi vectơ có nhiều nhất $3s$ tọa độ khác $0$. Khi đó mỗi vectơ $s$-thưa $x \in \mathbb{R}^n$ là nghiệm duy nhất của @eq:aps-program với $b = Ax$.
:::

::: proof
Cho $x$ là $s$-thưa. Theo @prop:aps-kernel, ta phải chứng minh rằng $h \in \ker A \cap D_x$ bằng $0$. Nếu $n \le 3s$ thì $0 = \lvert Ah \rvert \ge \sqrt m (1 - \delta) \lvert h \rvert$. Bây giờ giả sử $n > 3s$.

*Các khối.* Cho $J$ là một tập gồm $s$ tọa độ chứa giá của $x$. Với một tập $I$, cho $h_I$ là vectơ có các tọa độ của $h$ trong $I$ và có $0$ ở các tọa độ khác. Theo @eq:aps-cone-l1
$$ \sum_{j \notin J} \lvert h_j \rvert \le \sum_{j \in J} \lvert h_j \rvert , \qquad \text{tức là} \quad \lVert h_{J^c} \rVert_1 \le \lVert h_J \rVert_1 . $$ {#eq:aps-null-space}
Ta sắp xếp các tọa độ ngoài $J$ theo thứ tự giảm dần của $\lvert h_j \rvert$. Cho $J_1$ là $2s$ tọa độ đầu tiên, $J_2$ là $2s$ tọa độ tiếp theo, và cứ như vậy. Khối cuối cùng có thể nhỏ hơn. Đặt $I = J \cup J_1$, là một tập gồm $3s$ tọa độ.

*Phần còn lại nhỏ.* Với $k \ge 2$, mỗi số $\lvert h_j \rvert$ với $j \in J_k$ không vượt quá trung bình của $2s$ số của $J_{k-1}$. Vậy $\lvert h_{J_k} \rvert \le \sqrt{2s} \cdot \frac1{2s} \lVert h_{J_{k-1}} \rVert_1$, và theo @eq:aps-null-space
$$ \sum_{k \ge 2} \lvert h_{J_k} \rvert \le \frac1{\sqrt{2s}} \lVert h_{J^c} \rVert_1 \le \frac1{\sqrt{2s}} \lVert h_J \rVert_1 \le \frac1{\sqrt2} \lvert h_J \rvert \le \frac1{\sqrt2} \lvert h_I \rvert . $$

*Kết luận.* Tất cả các vectơ này là $3s$-thưa, nên
$$ 0 = \frac1{\sqrt m} \lvert Ah \rvert \ge (1 - \delta) \lvert h_I \rvert - (1 + \delta) \sum_{k \ge 2} \lvert h_{J_k} \rvert \ge \Big( 1 - \delta - \frac{1 + \delta}{\sqrt2} \Big) \lvert h_I \rvert . $$
Với $\delta \le \frac16$, nhân tử cuối cùng không nhỏ hơn $0.008$, nên $h_I = 0$. Các số $\lvert h_j \rvert$ lớn nhất ngoài $J$ nằm trong $J_1$ và bằng $0$, nên $h = 0$.
:::

Chứng minh này đúng với mỗi $\delta < 3 - 2\sqrt2 = 0.171\ldots$, và các chứng minh khác cho phép những số lớn hơn. Kết hợp hai định lý, nếu $3s \le n$ và $m \ge C K^4 s \log(en/s)$ thì với xác suất ít nhất là $1 - 2e^{-cm/K^4}$, một ma trận khôi phục được mọi vectơ $s$-thưa. Cỡ của $m$ chính là cỡ trong @lem:aps-descent-width cho một vectơ. Cuốn C6 định nghĩa số $\delta$ tốt nhất của một ma trận, gọi là hằng số đẳng cự hạn chế, và dùng số này cho các ma trận cho trước.

::: example ex:aps-uniform-cost (Các hằng số)
Với một ma trận Gauss, @exr:aps-supports thay $C$ bằng một số nhỏ. Tuy vậy, với $n = 1000$, $s = 10$ và $\delta = \frac16$ cho $30$ tọa độ, điều kiện trong bài tập đó cần nhiều hơn $17000$ hàng, tức là nhiều hơn $n$. Định lý của mục trước cần $176$ hàng. Tính đẳng cự là một khẳng định về cỡ của $m$, khi $n$ lớn và $s/n$ nhỏ.
:::

::: check chk:aps-isometry
1. Vì sao để khôi phục các vectơ $s$-thưa, ta cần tính đẳng cự cho nhiều hơn $s$ tọa độ?
2. Chứng minh của @thm:aps-isometry dùng việc các phần tử của một hàng độc lập ở chỗ nào?
3. Cho $m < 2s \le n$. Bất đẳng thức @eq:aps-isometry có thể đúng với một $\delta < 1$ cho mọi vectơ $2s$-thưa không?
:::
