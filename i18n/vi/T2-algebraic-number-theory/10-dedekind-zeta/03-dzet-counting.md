---
title: "Đếm các điểm dàn"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/03-dzet-counting.md
source_hash: "cca6084d"
translator: agent
reviewed_by: ""
---

Có bao nhiêu điểm của một dàn nằm trong một vật thể lớn? Phỏng đoán đầu tiên là thể tích chia cho đối thể tích. Trong @sec:geon-first-uses điều này đã chứng tỏ rằng có một điểm nào đó. Bây giờ ta cần số các điểm và một cận cho sai số.

## Các vật thể có biên hiền

Sai số đến từ biên, nên biên không được quá hoang dã. Với $x \in \mathbb{R}^n$, cho $\lVert x \rVert$ là độ dài Euclid.

::: definition def:dzet-lipschitz-boundary (Biên Lipschitz)
Một tập bị chặn $D \subset \mathbb{R}^n$ có một **biên Lipschitz** nếu có hữu hạn ánh xạ $\varphi_1, \dots, \varphi_J \colon [0,1]^{n-1} \to \mathbb{R}^n$ mà các ảnh của chúng cùng nhau chứa biên $\partial D$. Các ánh xạ phải là ánh xạ Lipschitz: có một hằng số $L$ với $\lVert \varphi_j(x) - \varphi_j(y) \rVert \leq L\lVert x - y \rVert$ với mọi $j$ và mọi $x, y$.
:::

::: lean def:dzet-lipschitz-boundary
:::

Với $n = 1$, hình lập phương $[0,1]^0$ là một điểm, và điều kiện nói rằng $\partial D$ hữu hạn. Một đĩa có biên Lipschitz với $J = 1$ và $\varphi_1(x) = (\cos 2\pi x, \sin 2\pi x)$. Mỗi đa giác cũng vậy, với một ánh xạ cho mỗi cạnh.

Một tập như vậy có thể tích theo nghĩa của @sec:geon-minkowski. Để thấy điều này, chia $[0,1]^{n-1}$ thành $k^{n-1}$ hình lập phương có cạnh $1/k$. Với $n \geq 2$, ảnh của một hình lập phương nhỏ có đường kính nhiều nhất là $L\sqrt{n-1}/k$, nên nó nằm trong một hình lập phương có cạnh $2L\sqrt{n}/k$. Cùng nhau, các hình lập phương này có thể tích $Jk^{n-1}(2L\sqrt n/k)^n$, tiến tới $0$ khi $k \to \infty$. Vậy $\partial D$ có thể tích không, và $D$ đo được Jordan (N2, @def:jordan-measurable). Với $n = 1$, biên hữu hạn, và điều tương tự đúng.

## Phép đếm

Với $t > 0$, cho $tD = \{ tx : x \in D \}$.

::: theorem thm:dzet-lattice-count (Các điểm dàn trong một vật thể lớn) {lean="none: Mathlib có giới hạn, nhưng không có số hạng sai số"}
Cho $D \subset \mathbb{R}^n$ là một tập bị chặn có biên Lipschitz, và cho $\Lambda$ là một dàn trong $\mathbb{R}^n$. Khi đó có một hằng số $C$ sao cho với mọi số thực $t \geq 1$
$$ \left\lvert \#(\Lambda \cap tD) - \frac{v(D)}{\operatorname{covol}(\Lambda)}\,t^n \right\rvert \leq C\,t^{n-1} . $$
:::

::: proof
*Một phép đưa về.* Cho $\Lambda = B\mathbb{Z}^n$ với một ma trận khả nghịch $B$. Ánh xạ $B^{-1}$ đưa $\Lambda \cap tD$ tới $\mathbb{Z}^n \cap tB^{-1}D$. Tập $B^{-1}D$ có biên Lipschitz với các ánh xạ $B^{-1}\varphi_j$, và thể tích của nó là $v(D)/\lvert\det B\rvert = v(D)/\operatorname{covol}(\Lambda)$. Vậy ta có thể giả sử $\Lambda = \mathbb{Z}^n$.

*Các ô.* Với $z \in \mathbb{Z}^n$, cho $W_z = z + [0,1)^n$. Các ô này rời nhau và lấp đầy $\mathbb{R}^n$. Cho $N_1$ là số các ô nằm trong $tD$, và cho $N_2$ là số các ô gặp $tD$. Một ô nằm trong $tD$ có đỉnh $z$ của nó trong $tD$, và một điểm $z \in tD$ nằm trong một ô gặp $tD$. Vậy số các điểm dàn trong $tD$ nằm giữa $N_1$ và $N_2$. Thể tích $v(tD) = v(D)t^n$ cũng nằm giữa $N_1$ và $N_2$. Do đó hai số khác nhau nhiều nhất là $N_2 - N_1$.

*Các ô trên biên.* Số $N_2 - N_1$ đếm các ô gặp $tD$ và không nằm trọn trong $tD$. Một ô như vậy có một điểm trong $tD$ và một điểm ở ngoài. Đoạn thẳng nối chúng nằm trong ô, vì ô là lồi, và nó chứa một điểm của biên của $tD$. Vậy ô gặp $t\,\partial D$, và nó gặp ảnh của một ánh xạ $t\varphi_j$ nào đó.

*Có bao nhiêu ô gặp biên.* Cho $k = \lfloor t \rfloor$, nên $k \geq 1$ và $t/k \leq 2$. Chia $[0,1]^{n-1}$ thành $k^{n-1}$ hình lập phương có cạnh $1/k$. Ảnh của một hình lập phương nhỏ qua $t\varphi_j$ có đường kính nhiều nhất là
$$ tL\,\frac{\sqrt{n-1}}{k} \leq 2L\sqrt{n-1} = \delta . $$
Trong một tập có đường kính nhiều nhất là $\delta$, mỗi tọa độ nhận các giá trị trong một khoảng có độ dài $\delta$. Các phần nguyên của những giá trị này là nhiều nhất $\delta + 2$ số nguyên khác nhau. Vậy tập đó gặp nhiều nhất $(\delta + 2)^n$ ô. Do đó
$$ N_2 - N_1 \leq J \cdot k^{n-1} \cdot (\delta + 2)^n \leq J(\delta + 2)^n\,t^{n-1} , $$
và $C = J(\delta + 2)^n$ không phụ thuộc vào $t$.
:::

@fig:dzet-count cho thấy chứng minh. Định lý không có điều kiện nào về vị trí của $0$, và $D$ không nhất thiết lồi. Với $t$ nhỏ, cận có thể sai: nếu $0 \in D$ thì $0 \in tD$ với mọi $t$, nhưng với $n \geq 2$ vế phải tiến tới $0$.

::: figure fig:dzet-count {fig=t2-dzet-count width=0.6}
Một elip có tâm $0$ và các điểm của $\mathbb{Z}^2$ bên trong nó. Các ô tô đậm gặp đường cong. Mọi ô khác nằm ở trong hoặc ở ngoài, và chúng không gây ra sai số. Khi vật thể lớn lên $t$ lần, số các ô tô đậm tăng như $t$, và diện tích tăng như $t^2$.
:::

::: example ex:dzet-discs (Các điểm trong một đĩa)
Cho $D$ là đĩa đơn vị và $\Lambda = \mathbb{Z}^2$. Số các điểm $(x, y)$ với $x^2 + y^2 \leq t^2$ và diện tích $\pi t^2$ là

| $t$ | $5$ | $10$ | $20$ | $100$ |
| --- | --- | --- | --- | --- |
| số điểm | $81$ | $317$ | $1257$ | $31417$ |
| $\pi t^2$ | $78.5\ldots$ | $314.1\ldots$ | $1256.6\ldots$ | $31415.9\ldots$ |

Các hiệu nhỏ hơn cận $Ct$ rất nhiều. Có thể chứng minh chúng nhỏ đến đâu là một câu hỏi mở nổi tiếng, bài toán đường tròn của Gauss. Với chúng ta, số mũ $n - 1 < n$ là đủ. @exr:dzet-disc tìm bằng tay một hằng số cho đĩa.
:::

Không thể bỏ giả thiết về biên. Tập $D$ các số hữu tỉ trong $[0,1]$ bị chặn, và nó không có thể tích. Với một số nguyên $t$, có $t + 1$ số nguyên trong $tD$, nhưng với $t$ vô tỉ thì chỉ có số nguyên $0$.

::: check chk:dzet-counting
1. Đếm các điểm của $\mathbb{Z}^2$ trong hình vuông $[0, t]^2$ với số thực $t \geq 1$, và tìm một hằng số $C$ cho @thm:dzet-lattice-count.
2. Định lý cho số hạng chính nào với các điểm của dàn $\Lambda = \{ (x, y) \in \mathbb{Z}^2 : x \equiv y \pmod 2 \}$ trong đĩa bán kính $t$?
3. Chứng minh dùng $t \geq 1$ ở đâu?
:::
