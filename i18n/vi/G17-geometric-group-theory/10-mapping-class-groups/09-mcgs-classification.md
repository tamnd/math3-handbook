---
title: "Ba loại lớp ánh xạ"
source: content/G17-geometric-group-theory/10-mapping-class-groups/09-mcgs-classification.md
source_hash: "b3ecba2a"
translator: agent
reviewed_by: ""
---

Điều gì xảy ra nếu ta áp dụng một lớp ánh xạ hết lần này đến lần khác? Trên mặt xuyến, vết cho câu trả lời (@fig:mcgs-classes).

::: proposition prop:mcgs-torus-classes (Các lớp của mặt xuyến) {lean="none: not in Mathlib"}
Cho $M \in \mathrm{SL}(2, \mathbb{Z})$ có vết $t$, và cho $M \neq \pm 1$.

1. Nếu $|t| < 2$, thì $M$ có cấp $3$, $4$ hoặc $6$ tương ứng với $t = -1, 0, 1$.
2. Nếu $|t| = 2$, thì $\pm M$ liên hợp với $T_a^k$ với $k \neq 0$. Vậy $M$ có cấp vô hạn và bảo toàn một hệ số góc.
3. Nếu $|t| > 2$, thì $M$ có các trị riêng $\pm\lambda, \pm\frac1\lambda$ với dấu của $t$, trong đó $\lambda = \frac12(|t| + \sqrt{t^2 - 4}) > 1$ là số vô tỉ. Không lũy thừa $M^k$ nào với $k \neq 0$ bảo toàn một hệ số góc.
:::

::: proof
Theo định lý của Cayley và Hamilton, $M^2 = tM - 1$.

1. Với $t = 0$, ta được $M^2 = -1$. Với $t = \mp 1$, ta được $M^2 \pm M + 1 = 0$, nên $M^3 = \pm 1$.
2. Một trong hai ma trận $\pm M$ có trị riêng $1$, với một vectơ riêng $v \in \mathbb{Z}^2$ có các thành phần không có ước chung. Có $N \in \mathrm{SL}(2, \mathbb{Z})$ biến $v$ thành $\binom10$, và $N(\pm M)N^{-1}$ là một ma trận có định thức $1$ cố định $\binom10$.
3. Công thức này giải phương trình $x^2 - |t|x + 1 = 0$. Vì $(|t| - 1)^2 < t^2 - 4 < t^2$, nghiệm là số vô tỉ. Nếu $M^k$ bảo toàn một hệ số góc, thì nó có một vectơ riêng trong $\mathbb{Z}^2$ với trị riêng $\pm1$. Nhưng các trị riêng của nó là $\pm\lambda^k$ và $\pm\lambda^{-k}$.
:::

::: figure fig:mcgs-classes {fig=g17-mcgs-classes width=1.0}
Hình vuông đơn vị và ảnh của nó dưới ba ma trận. (a) $T_aT_b$ có vết $1$ và cấp $6$. (b) $T_a$ có vết $2$, bảo toàn hệ số góc $\frac10$. (c) $T_aT_b^{-1}$ có vết $3$. Nó giãn một hướng vẽ bằng nét đứt với hệ số $2.618$ và co hướng kia với cùng hệ số.
:::

Trong trường hợp thứ ba, ánh xạ là $(x, y) \mapsto \pm(\lambda x, \lambda^{-1}y)$ trong các tọa độ dọc theo các vectơ riêng. Trên các mặt khác, ta phải cho phép một vài điểm ngoại lệ.

::: definition def:mcgs-pseudo-anosov (Lớp ánh xạ giả Anosov)
Cho $S$ là mặt đóng. Một cấu trúc phẳng trên $S$ gồm một tập hữu hạn $Q \subset S$ và các bản đồ từ $S \setminus Q$ đến $\mathbb{R}^2$ mà các phép đổi bản đồ có dạng $v \mapsto \pm v + w$. Quanh một điểm của $Q$, góc là $k\pi$ với $k \geq 3$, và tại các điểm đánh dấu, $k = 1$ hoặc $k = 2$ cũng được phép. Một **lớp ánh xạ giả Anosov** chứa một phép đồng phôi bảo toàn $Q$ và có dạng $(x, y) \mapsto \pm(\lambda x, \lambda^{-1}y) + w$ với $\lambda > 1$ trong các bản đồ của một cấu trúc phẳng. Số $\lambda$ là *hệ số giãn* của nó.
:::

Vậy các ma trận với $|t| > 2$ là các lớp giả Anosov của mặt xuyến, với $\lambda$ của mệnh đề là hệ số giãn.

::: example ex:mcgs-four-points (Mặt cầu có bốn điểm đánh dấu)
Ánh xạ $x \mapsto -x$ của $\mathbb{T}$ cố định bốn điểm với $2x = 0$. Thương là một mặt cầu có bốn điểm đánh dấu, và $\mathbb{T}$ phủ nó hai lần bên ngoài các điểm này. Cho $\bar a$ và $\bar b$ là ảnh của các đường thẳng $v = \frac14$ và $u = \frac14$. Chúng cắt nhau hai lần, và $i(\bar a, \bar b) = 2$. Nghịch ảnh của $\bar a$ gồm các đường thẳng $v = \frac14$ và $v = \frac34$. Vậy phép xoắn $T_{\bar a}$ nâng thành hai phép xoắn dọc theo các đường cong song song. Nâng này có dạng $(u, v) \mapsto (u + \varphi(v), v)$, với $\varphi$ là hàm lẻ và $\varphi(v + 1) = \varphi(v) + 2$. Di chuyển $\varphi(v)$ trên một đoạn thẳng đến $2v$. Mọi ánh xạ trên đường đi này giao hoán với $x \mapsto -x$ và cố định bốn điểm, vì $\varphi(0) = 0$ và $\varphi(\frac12) = 1$. Vậy $T_{\bar a}$ được cảm sinh bởi $T_a^2$, và tương tự $T_{\bar b}$ được cảm sinh bởi $T_b^2$. Do đó $T_{\bar a}T_{\bar b}^{-1}$ được cảm sinh bởi $T_a^2T_b^{-2} = \begin{pmatrix} 5 & 2 \\ 2 & 1 \end{pmatrix}$. Các bản đồ của mặt xuyến cho một cấu trúc phẳng trên mặt cầu, với góc $\pi$ tại mỗi điểm trong bốn điểm. Vậy tích này là giả Anosov, và hệ số giãn của nó là $3 + 2\sqrt2 = 5.828$.
:::

Một lớp ánh xạ $f$ là *tuần hoàn* nếu $f^k = 1$ với một $k \geq 1$. Nó là *khả quy* nếu có một tập hữu hạn khác rỗng gồm các đường cong cốt yếu, rời nhau, đôi một không đẳng luân, được $f$ hoán vị sai khác đẳng luân.

::: theorem thm:mcgs-nielsen-thurston (Nielsen, Thurston; phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
Cho $S$ là mặt đóng và $\chi(S \setminus P) < 0$. Mỗi lớp trong $\operatorname{Mod}(S)$ là tuần hoàn, khả quy hoặc giả Anosov. Một lớp giả Anosov không tuần hoàn và cũng không khả quy.
:::

Thurston đã công bố định lý này cùng với một chứng minh hình học [@thurston1988]. Các chứng minh dùng những công cụ mà ta không có, chẳng hạn không gian các cấu trúc hyperbolic trên $S$ [@farbmargalit2012].

::: check chk:mcgs-classification
1. Lớp $\begin{pmatrix} 3 & 2 \\ 4 & 3 \end{pmatrix}$ thuộc loại nào? Tính hệ số giãn của nó.
2. Cho $a, b$ là các đường cong cốt yếu rời nhau trên $S_2$. Lớp $T_aT_b$ thuộc loại nào?
:::
