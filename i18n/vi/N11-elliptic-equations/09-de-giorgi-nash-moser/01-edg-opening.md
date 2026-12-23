---
title: "Câu hỏi của Hilbert"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/01-edg-opening.md
source_hash: "4496239e"
translator: agent
reviewed_by: ""
---

## Một phương trình tuyến tính mà ta biết rất ít

Bài toán thứ mười chín trong danh sách của Hilbert năm 1900 hỏi rằng nghiệm của các bài toán biến phân chính quy có luôn giải tích hay không [@hilbert1902b]. Lấy một hàm trơn $G$ trên $\mathbb{R}^n$ có các đạo hàm cấp hai thỏa mãn
$$ a_0 |\xi|^2 \le D^2 G(p) \, \xi \cdot \xi \le a_1 |\xi|^2 \qquad \text{với mọi } p, \xi \in \mathbb{R}^n . $$ {#eq:edg-convex}
Nếu $u$ làm cực tiểu $\int_U G(\nabla u) \, dx$ trong số mọi hàm có cùng giá trị biên, thì
$$ \operatorname{div} \nabla G(\nabla u) = 0 \quad \text{trong } U . $$ {#eq:edg-euler}
Hàm $u$ có trơn không? Với $G(p) = \frac12 |p|^2$, đây là phương trình Laplace, và câu trả lời là có. Trong trường hợp tổng quát, ta lấy đạo hàm của @eq:edg-euler theo hướng $x_k$. Hàm $v = \partial_k u$ thỏa mãn
$$ \operatorname{div} (A \nabla v) = 0 , \qquad A(x) = D^2 G(\nabla u(x)) . $$ {#eq:edg-linearized}
Đây là một phương trình tuyến tính, và theo @eq:edg-convex nó eliptic đều. Nếu $A$ liên tục Hölder, Chương 6 sẽ cho $v \in C^{1,\gamma}$. Nhưng $A$ trơn đúng bằng mức của $\nabla u$, và đó chính là điều ta muốn chứng minh. Ta biết rằng $\nabla u \in L^2$, nên $A$ đo được và bị chặn. Đó là tất cả.

Các ước lượng của Chương 4 cần một ma trận Lipschitz, và các ước lượng của Chương 6 cần một ma trận liên tục Hölder. Định lý Meyers không cần gì cả. Nó cho $\nabla v \in L^p$ với một $p > 2$ nào đó, và trong mặt phẳng điều này là đủ (@cor:ecz-plane). Với $n \ge 3$ thì không đủ. Vậy ta phải tìm hiểu điều gì đúng với *mọi* ma trận bị chặn $A$.

## Điều gì có thể đúng

::: proposition prop:edg-sharp-exponent (Một nghiệm không trơn hơn)
Cho $0 < a_0 \le a_1$ và $\alpha = \sqrt{a_0 / a_1}$. Có một ma trận đối xứng $A$ trên $\mathbb{R}^n$ thỏa mãn @eq:ewk-elliptic với $a_0$ và $a_1$, sao cho $u = r^\alpha \cos \theta$ là một nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$ trong mỗi hình cầu. Ở đây $r$ và $\theta$ là tọa độ cực trong mặt phẳng của $x_1$ và $x_2$. Gần $0$, hàm $u$ này thuộc $C^{0,\gamma}$ khi và chỉ khi $\gamma \le \alpha$.
:::

::: proof
Gọi $e_r$ và $e_\theta$ là các vectơ đơn vị của tọa độ cực. Chọn $A(x)$ sao cho nó nhân $e_\theta$ với $a_0$, và nhân $e_r$ cùng các vectơ vuông góc với mặt phẳng với $a_1$. Khi đó
$$ A \nabla u = a_1 \alpha \, r^{\alpha - 1} \cos \theta \, e_r - a_0 \, r^{\alpha - 1} \sin \theta \, e_\theta . $$
Với $r > 0$, trường này trơn, và divergence của nó là $(a_1 \alpha^2 - a_0) \, r^{\alpha - 2} \cos \theta = 0$. Ta có $|\nabla u|^2 \le r^{2\alpha - 2}$, một hàm khả tích địa phương, nên $u \in H^1(B)$ với mỗi hình cầu $B$. Cho $\varphi \in C_c^\infty(B)$. Ta lấy tích phân từng phần trên $\{ r > \varepsilon \}$. Tích phân trên $\{ r = \varepsilon \}$ không vượt quá $C \varepsilon \cdot \varepsilon^{\alpha - 1} = C \varepsilon^\alpha \to 0$. Vậy $\int_B A \nabla u \cdot \nabla \varphi \, dx = 0$. Hàm $u$ thuần nhất bậc $\alpha$ theo $(x_1, x_2)$ và trơn ngoài $r = 0$, nên nó thuộc $C^{0,\alpha}$. Không thể có số mũ nào lớn hơn, vì $u = r^\alpha$ trên tia $\theta = 0$.
:::

::: example ex:edg-four (Độ tương phản 4 và độ tương phản 9)
Với $a_0 = 1$ và $a_1 = 4$, số mũ là $\frac12$ (@fig:edg-sharp). Hàm $r^{1/2} \cos \theta$ liên tục, nhưng gradient của nó không bị chặn. Với $a_1 = 9$, số mũ là $\frac13$. Nhiệt chảy dễ dàng dọc theo các tia và khó khăn theo hướng vòng quanh tâm. Vì thế một tia ở phía ấm vẫn ấm tới tận gần tâm, và một phần lớn của sự thay đổi nhiệt độ diễn ra ở gần tâm.
:::

::: figure fig:edg-sharp {fig=n11-edg-sharp width=0.9}
(a) Các đường mức của $u = r^{1/2} \cos \theta$ trong đĩa đơn vị. (b) Ma trận khi $a_0 = 1$ và $a_1 = 4$. Mỗi elip là ảnh của một đường tròn nhỏ qua $A$. Trục dài của nó hướng về tâm, nên $A$ không có giới hạn tại đó.
:::

Vậy tính liên tục Hölder là điều tốt nhất mà ta có thể hy vọng, và số mũ phải tiến tới $0$ nếu $a_1 / a_0 \to \infty$. Trong mặt phẳng, $\sqrt{a_0 / a_1}$ cũng là trường hợp xấu nhất trong số các ma trận đối xứng, theo một định lý của Piccinini và Spagnolo [@piccininispagnolo1972] mà chúng tôi không chứng minh.

Một bước nhảy không phải lúc nào cũng làm mất độ trơn.

::: example ex:edg-wall (Lại là bức tường)
Cho $A = 1$ khi $x_1 < \frac12$ và $A = 4$ khi $x_1 > \frac12$ trong hình vuông đơn vị, với $u = 1$ trên cạnh trái, $u = 0$ trên cạnh phải, và không có dòng chảy qua các cạnh khác. Nghiệm chỉ phụ thuộc vào $x_1$, và nó là nghiệm của @ex:ewk-wall: các độ dốc là $-1.6$ và $-0.4$. Nó là hàm Lipschitz, tức là có số mũ $1$. Một mặt phân cách phẳng làm gãy $\nabla u$ nhưng không gây hại gì hơn. Các điểm kỳ dị trong @fig:edg-opening là những điểm mà các hạt gặp nhau tại góc, và @ex:edg-quadrants tính số mũ của chúng.
:::

::: check chk:edg-opening
1. Trong @prop:edg-sharp-exponent, đổi chỗ $a_0$ và $a_1$ trong định nghĩa của $A$. Bạn được số mũ nào? Điều này có mâu thuẫn với câu cuối của mệnh đề không?
2. Vì sao @prop:edg-sharp-exponent không mâu thuẫn với định lý Meyers? Với những $p$ nào thì $\nabla u \in L^p(B_1)$ nếu $n = 2$?
3. Với $G(p) = \sqrt{1 + |p|^2}$, hãy tính $D^2 G$ khi số chiều là $1$. @eq:edg-convex có đúng không?
:::
