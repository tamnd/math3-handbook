---
title: Tập mở và tính liên tục
source: content/N3-real-analysis/05-continuous-maps/02-mcont-open-preimage.md
source_hash: "3259f123"
translator: agent
reviewed_by: ""
---

Với một ánh xạ $f \colon X \to Y$ và một tập $V \subseteq Y$, nghịch ảnh của $V$ là tập
$$ f^{-1}(V) = \{ x \in X : f(x) \in V \} . $$
Ký hiệu này không đòi hỏi $f$ có ánh xạ ngược. Nghịch ảnh tôn trọng các phép toán trên tập: nghịch ảnh của một hợp là hợp của các nghịch ảnh, điều tương tự đúng với các giao, và $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$. Ảnh giữ các hợp nhưng không nhất thiết giữ các giao hay các phần bù.

::: theorem thm:mcont-open-preimage (Tính liên tục qua các tập mở)
Với một ánh xạ $f \colon X \to Y$ giữa các không gian mêtric, các điều sau là tương đương.

1. Ánh xạ $f$ liên tục.
2. Với mỗi tập mở $V$ của $Y$, nghịch ảnh $f^{-1}(V)$ mở trong $X$.
3. Với mỗi tập đóng $F$ của $Y$, nghịch ảnh $f^{-1}(F)$ đóng trong $X$.
:::

::: proof
*(1) suy ra (2).* Cho $V$ mở trong $Y$ và cho $x \in f^{-1}(V)$. Vì $f(x) \in V$ và $V$ mở, một hình cầu $B(f(x), \varepsilon)$ nào đó nằm trong $V$. Theo tính liên tục tại $x$, một hình cầu $B(x, \delta)$ nào đó có ảnh nằm trong $B(f(x), \varepsilon)$, nên $B(x, \delta) \subseteq f^{-1}(V)$. Vậy mỗi điểm của $f^{-1}(V)$ có một hình cầu quanh nó nằm trong $f^{-1}(V)$, và tập này mở.

*(2) suy ra (1).* Cho $x \in X$ và $\varepsilon > 0$. Hình cầu $V = B(f(x), \varepsilon)$ là mở, nên $f^{-1}(V)$ là một tập mở chứa $x$. Một hình cầu $B(x, \delta)$ nào đó nằm trong nó, và điều này nói rằng $f(B(x, \delta)) \subseteq B(f(x), \varepsilon)$.

*(2) tương đương với (3).* Một tập là đóng khi và chỉ khi phần bù của nó là mở, và $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$.
:::

::: lean thm:mcont-open-preimage
:::

Định lý cho một cách nhanh để thấy một tập là mở hay đóng: viết nó dưới dạng một nghịch ảnh. Với một hàm liên tục $g \colon X \to \mathbb{R}$ và một số $c$, tập $\{ x : g(x) < c \}$ là nghịch ảnh của khoảng mở $(-\infty, c)$, nên nó mở. Các tập $\{ x : g(x) \le c \}$ và $\{ x : g(x) = c \}$ là nghịch ảnh của các tập đóng, nên chúng đóng. Đặc biệt, tập không điểm của một hàm liên tục là đóng.

::: example ex:mcont-preimage-sets (Các tập cho bởi bất đẳng thức)
1. Đường tròn đơn vị $\{ (x, y) : x^2 + y^2 = 1 \}$ đóng trong $\mathbb{R}^2$, và tập $\{ (x, y) : xy > 1 \}$ là mở, vì $x^2 + y^2$ và $xy$ liên tục.
2. Tập các ma trận thực $2 \times 2$ có định thức $0$ là đóng trong $\mathbb{R}^4$. Các ma trận khả nghịch tạo thành một tập mở.
3. Trong $C[0, 1]$ với $d_\infty$, tập các $f$ với $f(\tfrac12) > 0$ là mở, theo @ex:mcont-evaluation. Trong $C[0, 1]$ với $d_1$, cùng tập đó không mở: cho $f(\tfrac12) > 0$ và $c = f(\tfrac12) + 1$, và cho $g_n$ là các hàm lều của @ex:mcont-evaluation quanh $t = \tfrac12$. Khi đó $d_1(f - c g_n, f) \le c/n$, nên mỗi hình cầu quanh $f$ chứa một $f - c g_n$ nào đó, và $(f - c g_n)(\tfrac12) = -1$.
:::

@fig:mcont-preimage cho thấy một nghịch ảnh qua một ánh xạ của mặt phẳng. Ánh xạ là $f(z) = z^2$, theo số phức, và tập mở $V$ là một hình tròn quanh $1$. Nghịch ảnh của nó có hai mảnh, vì $z$ và $-z$ có cùng bình phương. Cả hai mảnh đều mở.

::: figure fig:mcont-preimage {fig=n3-mcont-preimage width=0.95}
Ánh xạ $f(z) = z^2$ của mặt phẳng, viết bằng số phức. Bên phải là hình tròn mở $V$ bán kính $0.8$ quanh $1$. Bên trái là nghịch ảnh $f^{-1}(V)$ của nó, tập các $z$ với $|z^2 - 1| < 0.8$. Nó gồm hai mảnh mở, một mảnh quanh $1$ và một mảnh quanh $-1$.
:::

Ảnh của các tập mở không nhất thiết mở, và ảnh của các tập đóng không nhất thiết đóng. Hàm $x \mapsto x^2$ ánh xạ khoảng mở $(-1, 1)$ lên $[0, 1)$, tập này không mở trong $\mathbb{R}$. Hàm $x \mapsto e^x$ ánh xạ tập đóng $\mathbb{R}$ lên $(0, \infty)$, tập này không đóng. Vậy định lý chỉ nói về nghịch ảnh.

## Tính liên tục chỉ phụ thuộc vào các tập mở

Các điều kiện (2) và (3) của @thm:mcont-open-preimage không nhắc tới các mêtric, chỉ nhắc tới các tập mở và các tập đóng. Vậy hai mêtric có cùng các tập mở cho cùng các ánh xạ liên tục.

::: corollary cor:mcont-equivalent-metrics (Các mêtric tương đương cho cùng các ánh xạ liên tục)
Cho $d$ và $d'$ là các mêtric tương đương trên $X$ (@def:mtop-equivalent-metrics), và cho $e$ và $e'$ là các mêtric tương đương trên $Y$. Một ánh xạ $f \colon X \to Y$ liên tục theo $d$ và $e$ khi và chỉ khi nó liên tục theo $d'$ và $e'$. Hai mêtric $d$ và $d'$ trên $X$ là tương đương khi và chỉ khi ánh xạ đồng nhất từ $(X, d)$ vào $(X, d')$ và ánh xạ ngược của nó đều liên tục.
:::

::: proof
Khẳng định thứ nhất suy ra từ (2) của @thm:mcont-open-preimage, vì các tập mở là như nhau. Với khẳng định thứ hai, ánh xạ đồng nhất từ $(X, d)$ vào $(X, d')$ liên tục khi và chỉ khi mỗi tập $d'$-mở, chính là nghịch ảnh của nó, là $d$-mở. Cùng với ánh xạ ngược, hai mêtric có cùng các tập mở.
:::

Chẳng hạn, các mêtric $d_1$, $d_2$ và $d_\infty$ trên $\mathbb{R}^m$ cho cùng các ánh xạ liên tục. Trên $C[a, b]$, các mêtric $d_1$ và $d_\infty$ không tương đương. Theo @eq:ms-l1-uniform, ánh xạ đồng nhất từ $(C[a, b], d_\infty)$ vào $(C[a, b], d_1)$ là liên tục. Ánh xạ ngược của nó không liên tục, vì phép lấy giá trị tại một điểm liên tục theo $d_\infty$ và không liên tục theo $d_1$.

## Ánh xạ trên các không gian con

Cho $A \subseteq X$ mang mêtric cảm sinh. Thu hẹp của một ánh xạ liên tục $f \colon X \to Y$ lên $A$ là liên tục, vì các hình cầu của $A$ là các hình cầu của $X$ cắt bớt xuống $A$. Theo ngôn ngữ tập mở, nghịch ảnh của một tập mở $V$ qua thu hẹp là $A \cap f^{-1}(V)$, tập này mở trong $A$ theo @prop:mtop-relatively-open.

Một ánh xạ $f \colon X \to Y$ là liên tục trên một tập $A \subseteq X$ khi thu hẹp của nó lên $A$ là liên tục. Điều này yếu hơn tính liên tục tại mỗi điểm của $A$. Hàm bằng $1$ trên $\mathbb{Q}$ và bằng $0$ ở chỗ khác là liên tục trên $\mathbb{Q}$, vì nó là hằng ở đó, và nó không liên tục tại điểm nào của $\mathbb{R}$.

::: check chk:mcont-open-preimage
1. Chứng minh rằng tập các điểm $(x, y, z)$ của $\mathbb{R}^3$ với $x + y + z = 1$ và $x, y, z \ge 0$ là đóng.
2. Tìm một hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}$ và một tập đóng bị chặn $F$ sao cho $f^{-1}(F)$ không bị chặn.
3. Tập các $f \in C[0, 1]$ với $\int_0^1 f > 0$ có mở theo $d_1$ không? Theo $d_\infty$ thì sao?
:::
