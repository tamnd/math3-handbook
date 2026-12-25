---
title: "Mặt sóng"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/01-phj-opening.md
source_hash: "6fb19a19"
translator: agent
reviewed_by: ""
---

Cho $K \subset \mathbb{R}^n$ là một tập đóng khác rỗng. Lửa xuất phát trên $K$ và di chuyển với tốc độ $1$ sẽ tới $x$ sau thời gian
$$ d_K(x) = \min_{y \in K} |x - y| , $$ {#eq:phj-distance}
tức là khoảng cách từ $x$ tới $K$. Cực tiểu này tồn tại, vì chỉ những điểm của $K$ nằm trong một hình cầu đóng quanh $x$ là đáng kể. Hàm này thỏa mãn phương trình nào?

::: proposition prop:phj-distance (Phương trình của khoảng cách) {lean="none: thư viện này chỉ có việc khoảng cách là hàm Lipschitz, chưa có việc gradient của nó có độ dài `1`"}
Hàm $d_K$ là Lipschitz với hằng số $1$. Nếu $x \notin K$ và $d_K$ khả vi tại $x$ thì $|\nabla d_K(x)| = 1$. Khi đó có đúng một điểm $y \in K$ gần $x$ nhất, và $\nabla d_K(x) = \frac{x - y}{|x - y|}$.
:::

::: proof
Cận Lipschitz là @prop:ms-distance-to-set-lipschitz. Nó cho $|\nabla d_K(x)| \le 1$ tại mỗi điểm khả vi.

Cho $y$ là một điểm gần nhất, đặt $r = |x - y| = d_K(x) > 0$ và $e = \frac{x - y}{r}$. Với $0 < h < r$, điểm $x - he$ cách $y$ một khoảng $r - h$, nên $d_K(x - he) \le r - h$. Do đó $d_K(x) - d_K(x - he) \ge h$. Chia cho $h$ rồi cho $h \to 0$, ta được $\nabla d_K(x) \cdot e \ge 1$. Theo bất đẳng thức Cauchy-Schwarz, $|\nabla d_K(x)| \ge 1$, nên nó bằng $1$, và dấu bằng trong bất đẳng thức đó cho $\nabla d_K(x) = e$. Vậy gradient xác định $y = x - re$.
:::

::: definition def:phj-eikonal (Phương trình eikonal)
Cho $c$ là một hàm liên tục dương trên một tập mở $U \subseteq \mathbb{R}^n$. Phương trình
$$ |\nabla u(x)| = \frac{1}{c(x)} $$ {#eq:phj-eikonal}
là **phương trình eikonal** với tốc độ $c$.
:::

::: lean def:phj-eikonal
:::

Tên gọi này đến từ chữ Hy Lạp có nghĩa là hình ảnh, vì trong quang học phương trình chi phối các mặt sóng ánh sáng. Một mặt sóng ánh sáng đi qua $x$ với tốc độ $c(x)$ dọc theo pháp tuyến của nó, tại thời điểm $u(x)$. Theo mệnh đề trên, $d_K$ không khả vi tại bất kỳ điểm $x \notin K$ nào có hai điểm gần nhất.

::: example ex:phj-disc (Bên trong một đường tròn)
Cho $K$ là đường tròn đơn vị. Khi đó $d_K(x) = \big| 1 - |x| \big|$. Bên ngoài hình tròn đóng, hàm này là $|x| - 1$, một hàm trơn. Bên trong, nó là $1 - |x|$, với một điểm gãy tại tâm, nơi mọi điểm của đường tròn đều gần nhất. Không có lựa chọn nào khác tránh được điểm gãy. Cho $u$ thuộc lớp $C^1$ trong hình tròn mở, liên tục trên hình tròn đóng và bằng $0$ trên đường tròn. Khi đó $u$ có một cực đại hoặc một cực tiểu tại một điểm bên trong (@thm:extreme-value-rn). Tại đó $\nabla u = 0$, nên $|\nabla u| = 1$ không đúng.
:::

Vậy bài toán biên cho $|\nabla u| = 1$ trong hình tròn không có nghiệm $C^1$. Nếu ta chỉ đòi hỏi phương trình đúng tại hầu hết mọi điểm thì lại có quá nhiều nghiệm.

::: example ex:phj-zigzag (Quá nhiều nghiệm)
Xét $|u'| = 1$ trên $(-1, 1)$ với $u(\pm 1) = 0$. Khoảng cách tới biên là $1 - |x|$. Nhưng mọi hàm răng cưa với các hệ số góc $1$ và $-1$, bắt đầu và kết thúc tại $0$, đều thỏa mãn phương trình, trừ tại các điểm gãy của nó. Hàm khoảng cách chỉ có một điểm gãy hướng lên. Mọi hàm răng cưa khác đều có một điểm gãy hướng xuống.
:::

Vậy chương này đặt ra hai câu hỏi. Ở đâu có nghiệm trơn, và nó đi xa được đến đâu? Làm sao thác triển nó với các điểm gãy, và điều gì chọn ra cách thác triển đúng?

::: check chk:phj-opening
1. Cho $K = \{(1, 0), (-1, 0)\}$ trong mặt phẳng. Hàm $d_K$ không khả vi ở đâu?
2. Một mặt sóng di chuyển với tốc độ $c = 2$ và xuất phát từ đường thẳng $x_2 = 0$. Hãy tìm $u$ khi $x_2 > 0$, và kiểm tra @eq:phj-eikonal.
:::
