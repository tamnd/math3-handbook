---
title: "Có rất nhiều hàm Morse"
source: content/G9-differential-topology/06-morse-theory/03-mrse-existence.md
source_hash: "ed6eedf0"
translator: agent
reviewed_by: ""
---

Chiếc vòng nằm là một ngoại lệ. Mục này chứng tỏ rằng một thay đổi tuyến tính nhỏ biến mỗi hàm thành một hàm Morse. Sau đó ta tách các giá trị tới hạn, và xét các đa tạp có biên.

## Các thay đổi tuyến tính

::: theorem thm:mrse-existence (Hầu hết mọi thay đổi tuyến tính cho một hàm Morse) {lean="none: Mathlib không có hàm Morse"}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con không có biên, compact hoặc không compact, và cho $f \colon M \to \mathbb{R}$ là một hàm trơn. Với $\mathbf{a} \in \mathbb{R}^N$, đặt $l_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \cdot \mathbf{x}$. Tập tất cả các $\mathbf{a}$ mà $f + l_{\mathbf{a}}|_M$ không phải là một hàm Morse có độ đo không trong $\mathbb{R}^N$.
:::

::: proof
Đặt $n = \dim M$. Với $n = 0$, mỗi hàm đều là một hàm Morse. Giả sử $n \geq 1$ và $p \in M$. Các vi phân $dx_1, \dots, dx_N$ sinh ra không gian đối ngẫu của $T_pM$, nên $n$ vi phân trong số đó tạo thành một cơ sở của nó. Theo định lý hàm ngược, $n$ tọa độ tương ứng của $\mathbb{R}^N$ cho một bản đồ của $M$ trên một lân cận $U$ của $p$. Có một họ đếm được các tập $U$ như thế phủ $M$, vì $M$ thỏa tiên đề đếm được thứ hai. Vậy chỉ cần chứng tỏ rằng tập $S$ tất cả các $\mathbf{a}$ mà $f + l_{\mathbf{a}}$ có một điểm tới hạn suy biến trong $U$ có độ đo không.

Sau một hoán vị, giả sử $x_1, \dots, x_n$ là bản đồ trên $U$, với ảnh là một tập mở $\Omega \subseteq \mathbb{R}^n$. Trên $U$ ta xem $f$ và $x_{n+1}, \dots, x_N$ là các hàm của $\mathbf{u} = (x_1, \dots, x_n) \in \Omega$. Viết $\mathbf{a} = (\mathbf{b}, \mathbf{c})$ với $\mathbf{b} \in \mathbb{R}^n$ và $\mathbf{c} \in \mathbb{R}^{N-n}$. Cố định $\mathbf{c}$ và đặt $g = f + c_1 x_{n+1} + \dots + c_{N-n} x_N$. Khi đó
$$ f + l_{\mathbf{a}} = g(\mathbf{u}) + \mathbf{b} \cdot \mathbf{u} . $$
Một điểm $\mathbf{u}$ là điểm tới hạn khi và chỉ khi $\nabla g(\mathbf{u}) = -\mathbf{b}$. Ma trận Hesse tại đó là đạo hàm của ánh xạ $\nabla g \colon \Omega \to \mathbb{R}^n$. Vậy có một điểm tới hạn suy biến khi và chỉ khi $-\mathbf{b}$ là một giá trị tới hạn của $\nabla g$. Theo định lý Sard (@thm:msrd-morse-sard), tập các $\mathbf{b}$ này có độ đo không.

Vậy mỗi lát cắt của $S$ ứng với một $\mathbf{c}$ cố định có độ đo không. Xét tập tất cả các $(\mathbf{u}, \mathbf{a}) \in \Omega \times \mathbb{R}^N$ mà tại đó gradient của $f + l_{\mathbf{a}}$ và định thức của ma trận Hesse của nó đều bằng $0$. Tập $S$ là ảnh của tập này qua phép chiếu lên $\mathbb{R}^N$. Tập này đóng trong $\Omega \times \mathbb{R}^N$, nên nó là một hợp đếm được của các tập compact. Do đó $S$ cũng là một hợp như thế, và @lem:msrd-slices chứng tỏ rằng $S$ có độ đo không. Với $N = n$ thì không có $\mathbf{c}$, và định lý Sard là đủ.
:::

Với $f = 0$, định lý nói rằng độ cao là một hàm Morse với hầu hết mọi hướng mà ta chọn làm hướng lên trên. Với chiếc vòng của @ex:mrse-torus chỉ có hai hướng không thỏa mãn, là hai hướng dọc theo trục của nó.

*Hàm $f + l_{\mathbf{a}}$ gần $f$ đến mức nào?* Trên một tập con compact của $M$, mọi đạo hàm của $l_{\mathbf{a}}$ đến một cấp cho trước tiến tới $0$ khi $\mathbf{a}$ tiến tới $\mathbf{0}$. Vậy trên một $M$ compact có các hàm Morse ở gần $f$ theo mỗi khoảng cách $d_r$ của Chương 2. Theo @cor:trnv-generic, mỗi hàm đủ $C^2$-gần một hàm Morse trên một $M$ compact cũng là một hàm Morse. Trên một $M$ không compact, hàm $l_{\mathbf{a}}$ có thể không bị chặn, và ta chỉ có phép xấp xỉ trên các tập con compact.

::: figure fig:mrse-tilt {fig=g9-mrse-tilt width=0.95}
Các đường mức của độ cao trên mặt xuyến, trong các tọa độ $u$ và $v$ của @eq:mrse-torus. (a) Chiếc vòng nằm có hai đường tròn gồm các điểm tới hạn. (b) Sau khi nghiêng với $\sin\alpha = 0.15$ và $r/R = 0.4$, có bốn điểm tới hạn, với các chỉ số ghi trên hình.
:::

::: corollary cor:mrse-proper (Bình phương khoảng cách) {lean="none: Mathlib không có hàm Morse"}
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con không có biên và là một tập con đóng. Với hầu hết mọi $\mathbf{p} \in \mathbb{R}^N$, hàm $L_{\mathbf{p}}(\mathbf{x}) = |\mathbf{x} - \mathbf{p}|^2$ trên $M$ là một hàm Morse riêng với các giá trị trong $[0, \infty)$. Nói riêng, mỗi đa tạp không có biên đều có một hàm Morse riêng và bị chặn dưới.
:::

::: proof
Ta có $L_{\mathbf{p}} = |\mathbf{x}|^2 + l_{\mathbf{a}}(\mathbf{x}) + |\mathbf{p}|^2$ với $\mathbf{a} = -2\mathbf{p}$. Áp dụng @thm:mrse-existence cho $f = |\mathbf{x}|^2$, ta thấy hàm này là một hàm Morse với hầu hết mọi $\mathbf{p}$. Tập $L_{\mathbf{p}} \leq c$ trong $M$ đóng và bị chặn trong $\mathbb{R}^N$, nên nó compact. Theo @thm:msrd-whitney, mỗi đa tạp không có biên vi phôi với một $M$ như thế.
:::

## Các giá trị tới hạn khác nhau

::: lemma lem:mrse-distinct (Dời các giá trị tới hạn) {lean="none: Mathlib không có hàm Morse"}
Cho $f$ là một hàm Morse với hữu hạn điểm tới hạn $p_1, \dots, p_k$, cho $U_i$ là một lân cận của $p_i$, và cho $\varepsilon > 0$. Khi đó có một hàm Morse $g$ với $|f - g| < \varepsilon$, có cùng các điểm tới hạn với cùng các chỉ số, sao cho $g(p_1), \dots, g(p_k)$ đôi một khác nhau. Hơn nữa $g = f$ bên ngoài $U_1 \cup \dots \cup U_k$, và $g - f$ không đổi ở gần mỗi $p_i$.
:::

::: proof
Ta thay đổi giá trị tại một điểm tới hạn $p = p_i$ và giữ nguyên các giá trị còn lại. Trong một bản đồ tại $p$, lấy hai quả cầu $B_1 \subset B_2$ quanh $p$, với $\overline{B_2}$ compact, nằm trong $U_i$ và không chứa điểm tới hạn nào khác. Cho $\beta$ là một hàm trơn với các giá trị trong $[0, 1]$, bằng $1$ trên một lân cận của $\overline{B_1}$ và bằng $0$ bên ngoài một tập con compact của $B_2$. Trên tập compact $\overline{B_2} \setminus B_1$, độ dài của $df$ trong bản đồ ít nhất là một số $m > 0$ nào đó, còn độ dài của $d\beta$ không vượt quá một số $K$ nào đó. Lấy $c$ với $|c| < \varepsilon/k$ và $|c| K < m$. Hàm $f + c\beta$ không có điểm tới hạn trong $\overline{B_2} \setminus B_1$. Trong $B_1$ hàm này khác $f$ một hằng số, nên ở đó $p$ là điểm tới hạn duy nhất của nó, với cùng dạng Hesse. Giá trị của nó tại $p$ là $f(p) + c$, và ta có thể chọn $c$ sao cho giá trị này khác hữu hạn giá trị tới hạn còn lại. Hãy làm như vậy lần lượt với $p_1, \dots, p_k$.
:::

## Các đa tạp có biên

Chương 7 cắt một đa tạp có biên thành các mảnh. Để làm việc đó, chương ấy cần một hàm không đổi trên mỗi phần của biên.

::: corollary cor:mrse-cobordism (Một hàm Morse giữa hai biên) {lean="none: Mathlib không có hàm Morse và không có vành cổ của một biên"}
Cho $X$ là một đa tạp compact với $\partial X = V \sqcup V'$, trong đó $V$ và $V'$ vừa mở vừa đóng trong $\partial X$ và có thể rỗng. Khi đó có một hàm Morse $f \colon X \to [0, 1]$ với $f^{-1}(0) = V$ và $f^{-1}(1) = V'$, không có điểm tới hạn trên một lân cận của $\partial X$. Hàm này có hữu hạn điểm tới hạn, và các giá trị của nó tại các điểm này đôi một khác nhau.
:::

::: proof
*Một hàm với các giá trị biên đúng.* Cho $\kappa \colon \partial X \times [0, 1) \to X$ là một vành cổ (@thm:tubn-collar). Các tập $O = \kappa(V \times [0, 1))$, $O' = \kappa(V' \times [0, 1))$ và $X \setminus \partial X$ là các tập mở và phủ $X$. Cho $(\psi, \psi', \psi_0)$ là một phân hoạch đơn vị ứng với phủ này. Với tọa độ $s$ của vành cổ, đặt
$$ g = \psi \, s + \psi' \, (1 - s) + \tfrac12 \psi_0 . $$
Giá của $\psi_0$ và giá của $\psi'$ không gặp tập compact $V$, nên $\psi = 1$ ở gần $V$. Tương tự $\psi' = 1$ ở gần $V'$. Vậy có một $\delta \in (0, 1)$ với $g = s$ trên $\kappa(V \times [0, \delta])$ và $g = 1 - s$ trên $\kappa(V' \times [0, \delta])$. Bên ngoài $\partial X$, giá trị của $g$ là một trung bình của các số trong $(0, 1)$, nên nó nằm trong $(0, 1)$.

*Các điểm tới hạn không suy biến.* Theo @thm:msrd-whitney, ta có thể xem $X \setminus \partial X$ là một đa tạp con của một $\mathbb{R}^N$ nào đó. Với $0 < t \leq \delta$, đặt $K_t = X \setminus \kappa(\partial X \times [0, t))$, một tập con compact của $X \setminus \partial X$. Cho $\beta$ là một hàm trơn trên $X$ với các giá trị trong $[0, 1]$, bằng $1$ trên $K_{\delta/2}$ và bằng $0$ bên ngoài $K_{\delta/4}$. Đặt $f = g + \beta l_{\mathbf{a}}$.

- Trên $\kappa(\partial X \times [0, \delta/4))$ ta có $f = g$, và $dg \neq 0$.
- Trên tập compact $\kappa(\partial X \times [\delta/4, \delta/2])$, độ dài của $dg$ theo một mêtric Riemann nào đó có một cận dưới dương. Khi $\mathbf{a}$ nhỏ, độ dài của $d(\beta l_{\mathbf{a}})$ nhỏ hơn cận này. Vậy $df \neq 0$ ở đó.
- Trên $K_{\delta/2}$ ta có $f = g + l_{\mathbf{a}}$. Theo @thm:mrse-existence, các điểm tới hạn của hàm này không suy biến với hầu hết mọi $\mathbf{a}$.

Trên tập compact $K_{\delta/4}$, các giá trị của $g$ có khoảng cách dương đến $0$ và $1$, và khi $\mathbf{a}$ nhỏ, điều này cũng đúng với $f$. Vậy một $\mathbf{a}$ nhỏ nằm ngoài một tập có độ đo không cho mọi tính chất, trừ tính chất cuối cùng. Các điểm tới hạn đều cô lập và nằm trong tập compact $K_{\delta/2}$, nên chỉ có hữu hạn điểm. Bây giờ @lem:mrse-distinct, với $\varepsilon$ nhỏ và với các lân cận $U_i$ nằm trong $X \setminus \partial X$, tách các giá trị ra.
:::

Với $\partial X = \emptyset$, hệ quả này cho một hàm Morse trên một đa tạp đóng với các giá trị tới hạn khác nhau. Nếu $X \neq \emptyset$ và $V = \emptyset$ thì $f$ đạt giá trị nhỏ nhất ở phần trong, tại một điểm tới hạn chỉ số $0$. Nếu $V$ và $V'$ đều khác rỗng thì có thể có những hàm không có điểm tới hạn nào, chẳng hạn trên $V \times [0, 1]$. Mục sau chứng tỏ rằng đây là ví dụ duy nhất.

::: check chk:mrse-existence
1. Cho $M$ là parabol $y = x^2$ trong mặt phẳng. Với những hướng $(a, b)$ nào thì $ax + by$ là một hàm Morse trên $M$?
2. Trên mặt cầu $S^2 \subset \mathbb{R}^3$, những hàm tuyến tính nào không phải là hàm Morse? Hãy so sánh với chiếc vòng.
3. Tại sao chứng minh của @cor:mrse-cobordism dùng $\beta$, mà không dùng $g + l_{\mathbf{a}}$ trên cả $X$?
:::
