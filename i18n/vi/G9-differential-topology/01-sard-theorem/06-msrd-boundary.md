---
title: "Giá trị chính quy và biên"
source: content/G9-differential-topology/01-sard-theorem/06-msrd-boundary.md
source_hash: "8d4ed993"
translator: agent
reviewed_by: ""
---

Từ đây trở đi mọi ánh xạ đều trơn, và định lý Sard ở dạng của G4 là đủ (@thm:pou-sard).

::: corollary cor:msrd-dense (Các giá trị chính quy trù mật) {lean="none: Mathlib không có giá trị chính quy của ánh xạ giữa các đa tạp"}
Cho $N$ là một đa tạp trơn, và cho $f_j \colon M_j \to N$ với $j = 1, 2, \dots$ là đếm được các ánh xạ trơn từ các đa tạp trơn. Tập các điểm của $N$ là giá trị chính quy của mọi $f_j$ trù mật trong $N$, và các điểm còn lại có độ đo không. Nếu một ánh xạ $f \colon M \to N$ là [[proper-map|ánh xạ riêng]] thì tập các giá trị chính quy của nó còn là tập mở.
:::

::: proof
Các giá trị tới hạn của mỗi $f_j$ có độ đo không, và hợp đếm được của chúng cũng vậy. Một tập có độ đo không có phần bù trù mật. Cho $f$ là ánh xạ riêng. Ở gần một điểm mà $df_p$ là toàn ánh, có một định thức con của ma trận Jacobi khác $0$, nên $df$ vẫn là toàn ánh. Do đó các điểm tới hạn tạo thành một tập đóng. Một ánh xạ riêng vào một đa tạp là ánh xạ đóng (@prop:tcpt-proper-closed), nên các giá trị tới hạn tạo thành một tập đóng.
:::

Nếu $M$ compact thì mọi ánh xạ đều là ánh xạ riêng. Nếu $f$ không phải là ánh xạ riêng, tập các giá trị chính quy không nhất thiết là tập mở: xem @chk:msrd-boundary.

## Nghịch ảnh trong một đa tạp có biên

Cho $X$ là một đa tạp trơn $m$ chiều có biên và $f \colon X \to N$ là một ánh xạ trơn vào một đa tạp $n$ chiều không có biên. Trong một bản đồ ở gần một điểm biên, $f$ là thu hẹp lên nửa không gian $\mathbb{H}^m$ của một ánh xạ trơn trên một tập mở của $\mathbb{R}^m$ (@def:smf-half-space). Ánh xạ $\partial f$ là thu hẹp của $f$ lên $\partial X$, một đa tạp có số chiều $m - 1$ (@thm:smf-boundary-manifold; với $m = 1$ đây là một tập rời rạc). Một giá trị $c$ là chính quy đối với $f$ nếu $df_p$ là toàn ánh với mỗi $p \in f^{-1}(c)$, kể cả khi $p \in \partial X$.

::: theorem thm:msrd-preimage-boundary (Nghịch ảnh có biên) {lean="none: Mathlib không có định lý nào về nghịch ảnh của giá trị chính quy"}
Cho $c \in N$ là một giá trị chính quy của $f$ và của $\partial f$. Khi đó $S = f^{-1}(c)$ là tập rỗng hoặc là một đa tạp trơn có biên có số chiều $m - n$. Nó là một tập con đóng của $X$, và $\partial S = S \cap \partial X$.
:::

::: proof
Tập $S$ đóng vì $f$ liên tục. Nếu $n = 0$ thì $S$ là hợp của các thành phần liên thông của $X$. Cho $n \geq 1$. Ở phần trong của $X$, khẳng định là @thm:sie-regular-level-set: ở gần mỗi điểm của $S$ có các tọa độ $x$ của $X$ mà trong đó $S$ được cho bởi $x^1 = \dots = x^n = 0$.

Cho $p \in S \cap \partial X$. Lấy một bản đồ của $X$ với $p \mapsto 0 \in \mathbb{H}^m$ và một bản đồ của $N$ với $c \mapsto 0 \in \mathbb{R}^n$. Trong các bản đồ này $f$ là thu hẹp của một ánh xạ trơn $F \colon O \to \mathbb{R}^n$ trên một tập mở $O \ni 0$ của $\mathbb{R}^m$. Đạo hàm của $\partial f$ tại $0$ gồm $m - 1$ cột đầu của $DF(0)$. Đạo hàm này là toàn ánh vì $c$ là một giá trị chính quy của $\partial f$. Vậy $n \leq m - 1$, và sau một hoán vị của $x^1, \dots, x^{m-1}$, $n$ cột đầu tạo thành một ma trận khả nghịch. Khi đó ánh xạ
$$ \Phi(x) = \bigl( F^1(x), \dots, F^n(x), \, x^{n+1}, \dots, x^m \bigr) $$ {#eq:msrd-boundary-chart}
có đạo hàm khả nghịch tại $0$, nên nó là một vi phôi từ một lân cận của $0$ lên một tập mở (@thm:inverse-function). Nó không làm thay đổi tọa độ cuối $x^m$. Vì vậy nó đưa các điểm với $x^m \geq 0$ tới các điểm cũng thỏa mãn điều kiện này, và nó cho một bản đồ mới của $X$ tại $p$. Trong bản đồ này $S$ là tập
$$ y^1 = \dots = y^n = 0 , \qquad y^m \geq 0 . $$
Các tọa độ $(y^{n+1}, \dots, y^m)$ là một bản đồ của $S$ lên một tập mở của $\mathbb{H}^{m-n}$. Các điểm biên của $S$ là các điểm với $y^m = 0$, và đó là các điểm nằm trong $\partial X$. Mọi bản đồ này đều là thu hẹp của các bản đồ của $X$ lên các mặt phẳng tọa độ, nên các ánh xạ chuyển là trơn. Không gian $S$ là Hausdorff và thỏa tiên đề đếm được thứ hai vì nó là không gian con của $X$.
:::

Tại một điểm biên, tính chính quy của $\partial f$ kéo theo tính chính quy của $f$. Điều ngược lại sai, và điều kiện cho $\partial f$ là cần thiết.

::: example ex:msrd-touching (Một tập mức chạm vào biên)
Cho $X = \mathbb{H}^2$ là nửa mặt phẳng $y \geq 0$, và đặt $f(x, y) = y + x^2$. Đạo hàm $(2x, 1)$ không bao giờ bằng $0$, nên $0$ là một giá trị chính quy của $f$. Nhưng $\partial f(x) = x^2$, và $0$ là một giá trị tới hạn của $\partial f$. Tập $f^{-1}(0)$ là điểm $(0, 0)$, một đa tạp có số chiều $0$. Theo định lý thì số chiều phải là $1$. Với $f(x, y) = y - x^2$, nghịch ảnh của $0$ là một parabol không có điểm biên, mặc dù nó gặp $\partial X$ tại gốc tọa độ.
:::

Áp dụng @cor:msrd-dense cho $f$ trên phần trong của $X$ và cho $\partial f$, ta thấy hầu hết mọi $c \in N$ thỏa mãn cả hai điều kiện. Các Chương 2 đến 4 dùng định lý theo cách này.

::: proposition prop:msrd-sublevel (Các tập mức dưới) {lean="none: Mathlib không có định lý nào về nghịch ảnh của giá trị chính quy"}
Cho $M$ là một đa tạp trơn $n$ chiều không có biên với $n \geq 1$, và cho $c$ là một giá trị chính quy của một hàm trơn $f \colon M \to \mathbb{R}$. Khi đó $M_c = \{ p \in M : f(p) \leq c \}$ là tập rỗng hoặc là một đa tạp trơn $n$ chiều có biên, và $\partial M_c = f^{-1}(c)$.
:::

::: proof
Tập $f < c$ mở trong $M$, nên nó là một đa tạp $n$ chiều. Cho $f(p) = c$. Trong một bản đồ tại $p$ có một đạo hàm riêng của $f$ khác $0$, chẳng hạn $\partial f/\partial x^n$. Theo định lý hàm ngược, các hàm $x^1, \dots, x^{n-1}, c - f$ là các tọa độ của $M$ ở gần $p$. Trong các tọa độ này $M_c$ được cho bởi điều kiện tọa độ cuối ít nhất là $0$. Vậy chúng cho một bản đồ của $M_c$ lên một tập mở của $\mathbb{H}^n$, và bản đồ này đưa các điểm với $f = c$ vào $\partial\mathbb{H}^n$. Mọi bản đồ này đều là thu hẹp của các bản đồ của $M$ lên $M_c$, nên các ánh xạ chuyển là trơn. Không gian $M_c$ là Hausdorff và thỏa tiên đề đếm được thứ hai vì nó là không gian con của $M$.
:::

Nếu chính $M$ có biên và biên này gặp $f^{-1}(c)$ thì các góc có thể xuất hiện: hãy lấy đĩa đóng và hàm $y$ với $c = 0$. Các Chương 6 và 7 tránh điều này: ở đó $f$ không đổi trên mỗi thành phần liên thông của biên.

::: check chk:msrd-boundary
1. Hãy tìm một hàm trơn trên $\mathbb{R}$ có các giá trị tới hạn trù mật trong $\mathbb{R}$. Vì sao tập các giá trị chính quy của nó không phải là tập mở?
2. Cho $X$ là đĩa đơn vị đóng và $f(x, y) = x$. Với những $c$ nào thì $f^{-1}(c)$ là một đa tạp có biên là $f^{-1}(c) \cap \partial X$?
3. Cho $f \colon M \to \mathbb{R}$ là một ánh xạ riêng và trơn với $f \geq 0$. Hãy chứng tỏ $M_c$ compact với mỗi $c$.
:::
