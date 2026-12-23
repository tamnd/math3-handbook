---
title: "Bổ đề Blichfeldt và định lý Minkowski"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/03-geon-minkowski.md
source_hash: "5db69d2f"
translator: agent
reviewed_by: ""
---

## Những tập nào có thể tích

Trong chương này, thể tích là thể tích $v(S)$ của N2, tức là một tích phân Riemann. Một tập $S \subseteq \mathbb{R}^n$ *có thể tích* khi nó bị chặn và biên của nó có thể tích không (N2, @def:jordan-measurable). Ta dùng bốn quy tắc.

1. Nếu $S$ và $T$ có thể tích thì $S \cup T$ và $S \cap T$ cũng có. Nếu $S$ và $T$ rời nhau thì $v(S \cup T) = v(S) + v(T)$ (N2, @prop:volume-additive). Nếu $S \subseteq T$ thì $T \setminus S$ cũng có thể tích, nên $v(S) \leq v(T)$.
2. Một phép tịnh tiến không làm đổi thể tích.
3. Nếu $A$ là một ma trận khả nghịch thì $v(AS) = \lvert\det A\rvert\,v(S)$ (N2, @thm:linear-change-volume). Nói riêng $v(tS) = t^nv(S)$ với $t > 0$.
4. Một tập lồi bị chặn có thể tích.

Quy tắc 1 đúng cho hợp, giao và hiệu vì biên của chúng nằm trong hợp của hai biên. Quy tắc 2 đúng vì một phép tịnh tiến đưa các hộp tới các hộp có cùng các cạnh. Quy tắc 4 cần một chứng minh. Nhắc lại rằng một tập $C$ là [[convex-set|lồi]] khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó.

::: proof
Chứng minh quy tắc 4. Cho $C$ bị chặn và lồi. Với $n = 1$, tập $C$ là rỗng, một điểm hoặc một khoảng. Cho $n \geq 2$. Nếu $C$ nằm trong một siêu phẳng thì $C$ và biên của nó nằm trong một phần bị chặn của đồ thị một hàm tuyến tính của $n - 1$ tọa độ. Vậy biên có thể tích không (N2, @prop:content-zero-graph). Nếu không, $C$ chứa $n + 1$ điểm không cùng nằm trong một siêu phẳng, và do đó nó chứa đơn hình có các đỉnh đó. Đơn hình này có các điểm trong. Sau một phép tịnh tiến, hình cầu tâm $0$ bán kính $\rho > 0$ nằm trong $C$.

Cho $\bar C$ là bao đóng và $C^\circ$ là phần trong của $C$, và cho $\lambda > 1$. Ta khẳng định rằng $\lambda^{-1}\bar C \subseteq C^\circ$. Cho $x \in \bar C$, và chọn $x' \in C$ với $\lvert x - x' \rvert < \frac12(\lambda - 1)\rho$. Với một vectơ $h$ có $\lvert h \rvert < \frac12(1 - \lambda^{-1})\rho$ ta có
$$ \lambda^{-1}x + h = \lambda^{-1}x' + (1 - \lambda^{-1})u, \qquad u = \frac{\lambda^{-1}(x - x') + h}{1 - \lambda^{-1}}, \quad \lvert u \rvert < \rho . $$
Đây là một điểm của đoạn thẳng giữa $x' \in C$ và $u \in C$. Vậy một hình cầu quanh $\lambda^{-1}x$ nằm trong $C$.

Tập $\lambda^{-1}\bar C$ là compact, nên nó có khoảng cách dương tới phần bù của $C^\circ$. Vậy các hình lập phương đóng của một lưới mịn mà gặp nó đều nằm trong $C^\circ$. Cho $W$ là hợp của các hình lập phương này. Khi đó $\bar C \subseteq \lambda W$, và biên của $C$ nằm trong $\lambda W$ nhưng không nằm trong $W$. Hiệu của $\lambda W$ và $W \subseteq \lambda W$ được phủ bởi hữu hạn hộp có tổng thể tích $v(\lambda W) - v(W) = (\lambda^n - 1)v(W)$. Ở đây $v(W)$ nhiều nhất là thể tích của một hộp cố định chứa $C$. Vậy tổng thể tích nhỏ tùy ý khi $\lambda$ gần $1$, và biên có thể tích không.
:::

## Bổ đề Blichfeldt

::: lemma lem:geon-blichfeldt (Bổ đề Blichfeldt)
Cho $\Lambda$ là một dàn trong $\mathbb{R}^n$, và cho $S \subseteq \mathbb{R}^n$ là một tập có thể tích. Giả sử rằng

1. $v(S) > \operatorname{covol}(\Lambda)$, hoặc
2. $S$ compact và $v(S) \geq \operatorname{covol}(\Lambda)$.

Khi đó $S$ chứa hai điểm khác nhau $x$ và $y$ với $x - y \in \Lambda$.
:::

::: proof
1. Cho $P$ là ô của một cơ sở của $\Lambda$. Theo @eq:geon-tiling, $S$ là hợp rời của các mảnh $S_\lambda = S \cap (\lambda + P)$ với $\lambda \in \Lambda$. Các tập $S$ và $P$ bị chặn, nên chỉ hữu hạn mảnh khác rỗng. Dời mỗi mảnh vào $P$, và đặt $T_\lambda = S_\lambda - \lambda \subseteq P$ (@fig:geon-blichfeldt). Theo các quy tắc 1 và 2,
$$ \sum_\lambda v(T_\lambda) = \sum_\lambda v(S_\lambda) = v(S) > \operatorname{covol}(\Lambda) = v(P) . $$
Nếu các tập $T_\lambda$ rời nhau thì hợp của chúng sẽ là một tập con của $P$ có thể tích lớn hơn $P$. Vậy có một điểm $p$ nằm trong $T_\lambda$ và $T_\mu$ với $\lambda \neq \mu$. Các điểm $x = p + \lambda$ và $y = p + \mu$ nằm trong $S$, và $x - y = \lambda - \mu$ nằm trong $\Lambda$ và khác $0$.
2. Với $k \geq 1$, tập $(1 + \frac1k)S$ thỏa mãn điều kiện 1, theo quy tắc 3. Vậy có $x_k, y_k \in S$ với $\lambda_k = (1 + \frac1k)(x_k - y_k) \in \Lambda$ và $\lambda_k \neq 0$. Mọi $\lambda_k$ nằm trong một tập bị chặn, nên chúng có hữu hạn giá trị, và một giá trị $\lambda$ xuất hiện với vô hạn $k$. Với các $k$ này, các điểm $x_k$ có một dãy con có giới hạn $x \in S$, vì $S$ compact. Khi đó $y_k = x_k - \lambda/(1 + \frac1k)$ tiến tới $y = x - \lambda$ dọc theo dãy con, và $y \in S$.
:::

::: lean lem:geon-blichfeldt
:::

::: figure fig:geon-blichfeldt {fig=t2-geon-blichfeldt width=0.85}
Một đĩa có diện tích $1.33$ và dàn $\mathbb{Z}^2$. Bên trái, các ô cắt đĩa thành các mảnh. Bên phải, mọi mảnh được dời vào một ô. Tổng diện tích của chúng lớn hơn $1$, nên một số mảnh chồng lên nhau, trong miền tô đậm. Một điểm ở đó đến từ hai điểm của đĩa có hiệu nằm trong $\mathbb{Z}^2$.
:::

## Định lý Minkowski

Một tập $C$ là *đối xứng* khi $-x \in C$ với mọi $x \in C$. Một tập lồi đối xứng khác rỗng chứa $0$, trung điểm của $x$ và $-x$.

::: theorem thm:geon-minkowski (Định lý Minkowski về vật lồi)
Cho $\Lambda$ là một dàn trong $\mathbb{R}^n$, và cho $C \subseteq \mathbb{R}^n$ bị chặn, lồi và đối xứng với
$$ v(C) > 2^n\operatorname{covol}(\Lambda) . $$
Khi đó $C$ chứa một điểm của $\Lambda$ khác $0$.
:::

::: proof
Tập $\frac12C$ có thể tích $2^{-n}v(C) > \operatorname{covol}(\Lambda)$. Theo @lem:geon-blichfeldt, có các điểm khác nhau $x, y \in \frac12C$ với $x - y \in \Lambda$. Các điểm $2x$ và $2y$ nằm trong $C$. Theo tính đối xứng, $-2y$ nằm trong $C$. Trung điểm của $2x$ và $-2y$ là $x - y$, và nó nằm trong $C$ vì $C$ lồi.
:::

::: lean thm:geon-minkowski
:::

Đây là **định lý Minkowski về vật lồi**, và bổ đề được gọi là **bổ đề Blichfeldt**. Tập $\frac12C$ là đĩa bán kính $\rho$ của @sec:geon-opening. Đặt một bản tịnh tiến của $\frac12C$ quanh mỗi điểm của dàn, ta được bức tranh với các đĩa chồng lên nhau. Trong @fig:geon-minkowski, tập này là một hình elip.

::: figure fig:geon-minkowski {fig=t2-geon-minkowski width=0.72}
Một dàn có đối thể tích $5$ và một hình elip tâm $0$ có diện tích $20.4$, lớn hơn $4 \cdot 5$ một chút. Định lý cho một điểm của dàn khác $0$ trong nó. Theo tính đối xứng, điểm đối của nó cũng ở đó.
:::

::: corollary cor:geon-compact (Các vật compact)
Nếu $C$ compact, lồi và đối xứng thì $v(C) \geq 2^n\operatorname{covol}(\Lambda)$ là đủ trong @thm:geon-minkowski.
:::

::: proof
Tập $\frac12C$ compact, nên phần 2 của @lem:geon-blichfeldt áp dụng được, và phần còn lại của chứng minh là như cũ.
:::

::: lean cor:geon-compact
:::

Trong @exr:geon-compact, bạn suy ra hệ quả từ chính định lý.

::: pitfall pit:geon-hypotheses (Mỗi giả thiết đều cần)
Hình vuông mở $-1 < x, y < 1$ lồi và đối xứng với diện tích $4 = 2^2\operatorname{covol}(\mathbb{Z}^2)$, và điểm duy nhất của $\mathbb{Z}^2$ trong nó là $0$ (@fig:geon-sharp). Vậy bất đẳng thức ngặt là cần đối với một tập không compact, và nhân tử $2^n$ không thể nhỏ hơn. Hình chữ nhật $0.1 \leq x \leq 0.9$, $-100 \leq y \leq 100$ lồi, và diện tích của nó là $160$. Nó không đối xứng, và nó không chứa điểm nào của $\mathbb{Z}^2$. Một hình vuông lớn quanh $0$, bỏ đi các đĩa nhỏ quanh các điểm của $\mathbb{Z}^2$ khác $0$, là đối xứng. Nó không lồi.
:::

::: figure fig:geon-sharp {fig=t2-geon-sharp width=0.75}
Bên trái, hình vuông mở cạnh $2$ có diện tích $4$, và điểm duy nhất của $\mathbb{Z}^2$ trong nó là $0$. Mọi điểm của dàn ở gần nó nằm trên biên. Bên phải, các hình vuông mở cạnh $1$ quanh các điểm của $\mathbb{Z}^2$ không chồng lên nhau, và cùng nhau chúng lấp đầy mặt phẳng, chỉ trừ các đường thẳng.
:::

::: check chk:geon-minkowski
1. Bán kính $r$ của một đĩa tâm $0$ phải lớn đến đâu để định lý cho một điểm của $\mathbb{Z}^2$ khác $0$ trong nó? So sánh với sự thật.
2. Đoạn thẳng từ $(-10, -10\sqrt2)$ tới $(10, 10\sqrt2)$ lồi, đối xứng và dài. Nó có chứa một điểm của $\mathbb{Z}^2$ khác $0$ không?
3. Cho $S$ có thể tích lớn hơn $\operatorname{covol}(\Lambda)$. Chứng tỏ rằng một bản tịnh tiến nào đó của $S$ chứa ít nhất hai điểm của $\Lambda$.
:::
