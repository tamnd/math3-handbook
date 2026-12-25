---
title: "Tiêu chuẩn Mahler"
source: content/G12-lie-groups/12-lattices/05-mahl-criterion.md
source_hash: "bf8bf221"
translator: agent
reviewed_by: ""
---

Trong hai mục trước, nhóm đã cho sẵn và ta nghiên cứu thương. Bây giờ ta quay sang các điểm của thương: chúng là các dàn trong $\mathbb{R}^n$, và ta hỏi khi nào một tập các dàn bị chặn.

::: definition def:mahl-space-of-lattices (Không gian các dàn)
[[space-of-lattices|**Không gian các dàn đơn modula**]] là $X_n = SL(n, \mathbb{R})/SL(n, \mathbb{Z})$. Điểm $g\,SL(n, \mathbb{Z})$ là dàn $g\mathbb{Z}^n$. Với $\Lambda \in X_n$, cho $\ell(\Lambda)$ là độ dài của một vectơ khác không ngắn nhất của $\Lambda$.
:::

::: lean def:mahl-space-of-lattices
:::

Từ *đơn modula* ở đây có nghĩa là đối thể tích bằng $1$. Tôpô là tôpô của thương: $\Lambda_k \to \Lambda$ khi và chỉ khi có các cơ sở của $\Lambda_k$ hội tụ đến một cơ sở của $\Lambda$. Điều này suy ra từ các lát cắt địa phương của @thm:gsub-quotient. Theo @thm:mahl-finite-volume, không gian $X_n$ có một độ đo xác suất $SL(n, \mathbb{R})$-bất biến duy nhất. Ta viết $\lambda_1$ cho nó. Một *dàn ngẫu nhiên* là một điểm ngẫu nhiên của $X_n$ với phân phối này.

Hàm $\ell$ liên tục. Thật vậy, với $h \in SL(n, \mathbb{R})$, mọi vectơ $v$ thỏa mãn $|v|/\lVert h^{-1} \rVert \le |hv| \le \lVert h \rVert |v|$. Vì vậy
$$ \lVert h^{-1} \rVert^{-1}\ell(\Lambda) \le \ell(h\Lambda) \le \lVert h \rVert \, \ell(\Lambda) , $$ {#eq:mahl-ell}
và cả hai thừa số dần tới $1$ khi $h \to I$.

::: theorem thm:mahl-mahler (Tiêu chuẩn Mahler) {lean="none: not in Mathlib"}
Một tập con $M$ của $X_n$ có bao đóng compact khi và chỉ khi có một số $r > 0$ sao cho $\ell(\Lambda) \ge r$ với mọi $\Lambda \in M$.
:::

::: proof
Nếu bao đóng của $M$ compact thì hàm dương liên tục $\ell$ có một giá trị nhỏ nhất $r > 0$ trên đó.

Đảo lại, cho $\ell \ge r$ trên $M$. Theo @thm:mahl-siegel, mỗi $\Lambda \in M$ là $g\mathbb{Z}^n$ với $g = kan \in \mathfrak{S}$. Cột thứ nhất $a_1k_1$ của $g$ nằm trong $\Lambda$, nên $a_1 \ge r$. Theo các điều kiện Siegel,
$$ a_i \ge \Big( \frac{\sqrt3}{2} \Big)^{i - 1}a_1 \ge \Big( \frac{\sqrt3}{2} \Big)^{n}r = s \qquad (1 \le i \le n) . $$ {#eq:mahl-lower}
Vì $\prod a_i = 1$, ta cũng có $a_i \le s^{-(n - 1)}$. Vậy $(k, a, n)$ nằm trong một tập con compact của $K \times A \times N$, không phụ thuộc vào $\Lambda$. Ảnh của tập này trong $X_n$ compact và chứa $M$.
:::

Định lý này là [[mahler-criterion|**tiêu chuẩn compact Mahler**]] [@mahler1946]. Nói bằng lời, các dàn của một dãy trong $X_n$ chỉ có thể rời khỏi mọi tập compact theo một cách: chúng chứa các vectơ ngày càng ngắn. Vậy $X_n$ là hợp của các tập compact $\{ \Lambda : \ell(\Lambda) \ge r \}$, và phần còn lại $\{ \ell < r \}$ được gọi là *điểm nhọn*. Với $n = 2$, cơ sở rút gọn có $|v_1| = y^{-1/2}$, nên
$$ \ell(\Lambda) = y^{-1/2} \quad \text{với hình dạng } x + iy \in \mathcal{F} , $$ {#eq:mahl-ell-y}
và điểm nhọn là đầu phía trên của $\mathcal{F}$.

::: example ex:mahl-cusp (Một đường đi vào điểm nhọn)
Cho $\Lambda_t = \operatorname{diag}(1/t, t)\mathbb{Z}^2$ với $t \ge 1$. Các điểm $(m/t, 0)$ ngày càng gần nhau, và các hàng rời xa nhau, với khoảng cách $t$ (@fig:mahl-cusp). Ta có $\ell(\Lambda_t) = 1/t$, và hình dạng là $\tau = it^2$. Dãy $\Lambda_1, \Lambda_2, \dots$ không có điểm giới hạn trong $X_2$. Nếu cố định một hình tròn lớn thì cuối cùng các điểm của $\Lambda_t$ nằm trong đó lấp đầy một đoạn thẳng. Vậy giới hạn của các tập $\Lambda_t$ là một đường thẳng, và đường thẳng này không là một dàn.
:::

::: figure fig:mahl-cusp {fig=g12-mahl-cusp width=1.0}
Các dàn $\operatorname{diag}(1/t, t)\mathbb{Z}^2$ với $t = 1$, $1.5$ và $2.5$. Ô luôn có diện tích $1$. Vectơ ngắn nhất có độ dài $1/t$, và hình dạng đi lên trong $\mathcal{F}$.
:::

::: pitfall pit:mahl-covolume
Tiêu chuẩn này nói về các dàn có đối thể tích cố định. Các dàn $t\mathbb{Z}^n$ với $t \ge 1$ không có vectơ ngắn, nhưng không có tập compact các ma trận nào cho được tất cả các dàn đó. Với các dàn có đối thể tích bất kỳ, ta cần hai cận: $\ell(\Lambda) \ge r$ và một cận trên cho đối thể tích.
:::

::: corollary cor:mahl-systole (Các dàn tốt nhất tồn tại) {lean="none: phát biểu dùng độ dài của một vectơ khác không ngắn nhất của một dàn, mà thư viện này chưa định nghĩa"}
Hàm $\ell$ có một giá trị lớn nhất trên $X_n$, và $1 \le \max\ell \le (4/3)^{(n - 1)/4}$. Với $n = 2$, giá trị lớn nhất là $(4/3)^{1/4} \approx 1.0746$, và chỉ dàn lục giác và các dàn thu được khi xoay nó đạt giá trị này.
:::

::: proof
Tập $\{ \ell \ge 1 \}$ đóng, và nó chứa $\mathbb{Z}^n$. Theo @thm:mahl-mahler, nó compact, nên $\ell$ có một giá trị lớn nhất. Cận trên là @cor:mahl-hermite. Với $n = 2$, dùng @eq:mahl-ell-y. Giá trị $y$ nhỏ nhất trên $\mathcal{F}$ là $\frac{\sqrt3}{2}$, và nó chỉ xuất hiện tại hai đỉnh.
:::

Các quả cầu bán kính $\frac12\ell(\Lambda)$ quanh các điểm của $\Lambda$ không chồng lên nhau. Vậy hệ quả nói rằng trong mọi dàn có một dàn cho cách xếp dày đặc nhất các quả cầu bằng nhau trong $\mathbb{R}^n$ với các tâm là các điểm của một dàn. Tính compact chứng minh rằng dàn này tồn tại, nhưng không tìm ra nó. @fig:mahl-shortest cho thấy $\ell$ trên $\mathcal{F}$.

::: figure fig:mahl-shortest {fig=g12-mahl-shortest width=0.72}
Các đường mức của độ dài $\ell$ của một vectơ ngắn nhất trên $\mathcal{F}$. Giá trị lớn nhất $1.0746$ nằm tại các đỉnh. Phần phía trên mỗi đường là một lân cận của điểm nhọn, và số ở bên phải là tỉ lệ của nó trong mọi dàn.
:::

::: check chk:mahl-criterion
1. Với những $c$ nào, tập $\{ \Lambda \in X_2 : \ell(\Lambda) \ge c \}$ là rỗng?
2. Cho $C \subset SL(n, \mathbb{R})$ compact và $\Lambda \in X_n$. Chứng minh rằng $\ell \ge r > 0$ trên $\{ h\Lambda : h \in C \}$, trước hết bằng @eq:mahl-ell rồi bằng tiêu chuẩn.
3. Hãy nêu một đường đi vào điểm nhọn trong $X_3$ sao cho khoảng cách thứ hai $a_2$ trong dãy các khoảng cách liên tiếp cũng dần tới $0$.
:::
