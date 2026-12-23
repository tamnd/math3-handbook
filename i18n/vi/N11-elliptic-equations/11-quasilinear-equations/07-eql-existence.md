---
title: "Màng trên các miền lồi"
source: content/N11-elliptic-equations/11-quasilinear-equations/07-eql-existence.md
source_hash: "df5b058f"
translator: agent
reviewed_by: ""
---

## Định lý

Bây giờ ta kết hợp bốn bước.

::: theorem thm:eql-minimal-surface (Bài toán Dirichlet cho màng xà phòng)
Giả sử $U$ trơn và lồi đều với bán kính $R$, và $g \in C^\infty(\bar U)$. Khi đó có đúng một hàm $u \in C^2(U) \cap C(\bar U)$ với
$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} = 0 \ \text{ trong } U , \qquad u = g \ \text{ trên } \partial U . $$
Hàm này trơn trên $\bar U$, và $|\nabla u| \le K = \sup_U |\nabla g| + R \sup_U |D^2 g|$. Đồ thị của nó có diện tích nhỏ hơn đồ thị của mọi hàm khác $v \in C^1(\bar U)$ với $v = g$ trên $\partial U$.
:::

::: proof
*Sự tồn tại.* Đặt $G(p) = \sqrt{1 + |p|^2}$. Phương trình có dạng @eq:eql-divergence, và $a_{ij} = \partial_{ij} G$ thỏa mãn @def:eql-quasilinear. Lấy $t \in [0, 1]$ và giả sử $u \in C^2(\bar U)$ là một nghiệm của phương trình với $u = tg$ trên $\partial U$. Áp dụng @cor:eql-gradient-bound cho hàm $tg$, ta được $|\nabla u| \le tK \le K$. Theo @thm:eql-gradient-holder, $\lVert u \rVert_{C^{1,\gamma}(\bar U)} \le C$ với $\gamma$ và $C$ không phụ thuộc vào $t$. Đây là giả thiết @eq:eql-gradient-bound của @thm:eql-reduction. Vậy có đúng một nghiệm với $t = 1$, và nghiệm này trơn trên $\bar U$.

*Diện tích nhỏ nhất.* Hàm $G$ lồi ngặt, nên
$$ G(\nabla v) \ge G(\nabla u) + \nabla G(\nabla u) \cdot \nabla (v - u) , $$
với đẳng thức chỉ tại những điểm mà $\nabla v = \nabla u$. Hàm $v - u$ thuộc $C^1(\bar U)$ và bằng $0$ trên $\partial U$. Theo định lý divergence, $\int_U \nabla G(\nabla u) \cdot \nabla (v - u) \, dx = - \int_U (v - u) \operatorname{div} \nabla G(\nabla u) \, dx = 0$. Vậy $\mathcal{A}(v) \ge \mathcal{A}(u)$. Nếu hai diện tích bằng nhau thì $\nabla v = \nabla u$ trong $U$. Khi đó hàm $v - u$ là hằng số trên mỗi thành phần của $U$, và nó bằng $0$ trên $\partial U$. Vậy $v = u$.
:::

Ta đã tìm được cực tiểu mà không cần một dãy cực tiểu hóa. Phương pháp trực tiếp của Chương 3 gặp khó khăn ở đây: diện tích chỉ kiểm soát $\int |\nabla u| \, dx$, và $W^{1,1}(U)$ không phản xạ. Một dãy cực tiểu hóa có thể tiến tới một hàm có bước nhảy. Ước lượng tiên nghiệm thay cho tính compact còn thiếu.

Trong phần thứ nhất, ta không hề dùng dạng đặc biệt của $G$.

::: corollary cor:eql-divergence-type (Các mật độ khác)
Giả sử $U$ trơn và lồi đều, $G$ như trong @eq:eql-divergence, và $g \in C^\infty(\bar U)$. Khi đó bài toán $\operatorname{div} \nabla G(\nabla u) = 0$ trong $U$, $u = g$ trên $\partial U$ có đúng một nghiệm $u \in C^2(U) \cap C(\bar U)$. Nghiệm này trơn trên $\bar U$ với $|\nabla u| \le K$, và trong mọi $v \in C^1(\bar U)$ với $v = g$ trên $\partial U$, tích phân $\int_U G(\nabla v) \, dx$ nhỏ nhất khi $v = u$.
:::

::: proof
Chứng minh của @thm:eql-minimal-surface chỉ dùng việc $D^2 G$ xác định dương và trơn.
:::

Hệ quả này không đòi hỏi cận nào của $D^2 G$ trên toàn bộ $\mathbb{R}^n$. Chẳng hạn $G(p) = e^{|p|^2}$ được phép, với $D^2 G = e^{|p|^2} (2I + 4 p \, p^{\mathsf T})$. Ma trận này tăng nhanh hơn mọi lũy thừa của $|p|$, và tỉ số của các giá trị riêng của nó không có cận. Nghiệm không bao giờ gặp các $p$ lớn. Trong @thm:edg-smooth ta đã phải giả thiết các cận @eq:edg-convex. Ở đây ta không cần chúng, nhờ miền lồi và các dữ liệu trơn.

## Một mặt có công thức tường minh

::: example ex:eql-scherk (Mặt Scherk)
Trong hình vuông $|x| < \frac\pi2$, $|y| < \frac\pi2$, đặt
$$ u(x, y) = \log \frac{\cos y}{\cos x} . $$ {#eq:eql-scherk}
Khi đó $u_x = \tan x$, $u_y = - \tan y$, $u_{xy} = 0$, $u_{xx} = 1 + \tan^2 x$ và $u_{yy} = - (1 + \tan^2 y)$. Vậy @eq:eql-lagrange đúng:
$$ (1 + \tan^2 y)(1 + \tan^2 x) - (1 + \tan^2 x)(1 + \tan^2 y) = 0 . $$
Đĩa đơn vị nằm trong hình vuông này. Vậy $u$ là nghiệm của @thm:eql-minimal-surface trên đĩa ứng với giá trị biên của chính nó. Độ dốc lớn nhất đạt được tại $(\pm 1, 0)$ và $(0, \pm 1)$, và nó bằng $\tan 1 = 1.557$. Tại đó $|D^2 u|$ cũng lớn nhất, với giá trị $1 + \tan^2 1 = 3.426$. Với $g = u$, cận của định lý là $K = 4.983$. Độ dốc thật sự nhỏ hơn cận này khoảng $3$ lần. @fig:eql-scherk vẽ mặt này.
:::

::: figure fig:eql-scherk {fig=n11-eql-scherk width=0.95}
Mặt Scherk. (a) Các đường mức của @eq:eql-scherk trong hình vuông. Hai đường chéo có độ cao $0$. Tại các cạnh thẳng đứng $u \to +\infty$, và tại các cạnh nằm ngang $u \to -\infty$. Đường tròn nét đứt là biên của đĩa đơn vị. (b) Giá trị biên trên đường tròn đơn vị theo góc. Đường chấm chấm là $\frac12 (x^2 - y^2)$, phần bậc $2$ của $u$.
:::

Hình này cho thấy nhiều hơn những gì ví dụ cần. Trên toàn bộ hình vuông, $u$ là một nghiệm với giá trị biên vô hạn. Một hàm điều hòa không thể có tính chất này trên cả một cạnh của hình vuông. Giả sử có một hàm điều hòa tiến tới $+\infty$ trên một cạnh. Lấy một nửa đĩa tại cạnh này, và gọi $\omega > 0$ là hàm điều hòa trong nửa đĩa, bằng $1$ trên phần thẳng và bằng $0$ trên phần tròn. Theo nguyên lý cực đại, hàm đang xét không nhỏ hơn $N \omega - M$ với mỗi $N$, với cùng một số $M$. Vậy nó phải vô hạn trong nửa đĩa. Với phương trình mặt cực tiểu, các nghiệm như thế tồn tại, vì một màng dốc chỉ kéo với lực $1$ trên mỗi đơn vị độ dài.

## Dữ liệu chỉ liên tục

@thm:eql-minimal-surface đòi hỏi các dữ liệu trơn. Bây giờ giả sử $g$ liên tục trên $\partial U$. Khi đó có các hàm $g_j \in C^\infty(\bar U)$ hội tụ đều tới $g$ trên $\partial U$. Theo @cor:eql-unique, các màng $u_j$ thỏa mãn $\max |u_i - u_j| = \max_{\partial U} |g_i - g_j|$, nên chúng hội tụ đều trên $\bar U$ tới một hàm $u$ với $u = g$ trên $\partial U$. Hàm $u$ có phải là nghiệm của phương trình không? Các cận $K_j$ có thể tiến tới vô cực. Nhưng cận bên trong @eq:eql-interior-bound, áp dụng cho $u_j$ cộng với một hằng số, đúng trong mỗi hình cầu bên trong $U$ với một số không phụ thuộc vào $j$. Khi đó bước đầu tiên trong chứng minh của @thm:eql-gradient-holder và các ước lượng Schauder chặn mọi đạo hàm ở bên trong, và $u$ là một nghiệm trơn trong $U$. Vậy trên một miền trơn và lồi đều, bài toán Dirichlet có nghiệm với mọi $g$ liên tục. Điều duy nhất ta chưa chứng minh ở đây là cận bên trong, và @exr:eql-interior-bound chứng minh nó.

::: check chk:eql-existence
1. Bước nào trong bốn bước không còn đúng trên hình vành khăn $1 < |x| < 2$?
2. Giả sử $U$ là một đĩa và $g$ chỉ phụ thuộc vào $x_1$. Màng có phải là một hàm chỉ của $x_1$ không?
3. Định lý chỉ so sánh $u$ với các đồ thị. Hãy nêu ý tưởng vì sao không mặt nào khác với cùng đường cong biên có diện tích nhỏ hơn. Hãy dùng trường vectơ $\big( - \frac{\nabla u}{W}, \frac1W \big)$ trên $U \times \mathbb{R}$.
4. Hàm $u$ của @ex:eql-scherk có thuộc $H^1$ của hình vuông không?
:::
