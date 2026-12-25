---
title: "Tập giới hạn"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/02-pbt-limit-sets.md
source_hash: "9b0154ce"
translator: agent
reviewed_by: ""
---

Các ví dụ của @sec:pbt-cycles gợi ra câu hỏi của chương này: một nghiệm đi về đâu khi $t \to \infty$? Trong mặt phẳng, khi nghiệm còn bị chặn, câu trả lời rất ngắn. Nó đi tới một điểm cân bằng, tới một quỹ đạo đóng, hoặc tới một chuỗi các điểm cân bằng nối với nhau bởi các quỹ đạo. Công cụ làm cho câu hỏi chính xác là tập các điểm mà nghiệm quay lại gần ở những thời điểm muộn tùy ý.

## Tập giới hạn $\omega$

::: definition def:pbt-omega-limit (Tập giới hạn)
Cho $\boldsymbol{\xi} \in W$ là một điểm có nghiệm tồn tại với mọi $t \ge 0$. **Tập giới hạn $\omega$** $\omega(\boldsymbol{\xi})$ là tập các điểm $\mathbf{q}$ mà có các thời điểm $t_k \to \infty$ với $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$. Khi nghiệm tồn tại với mọi $t \le 0$, **tập giới hạn $\alpha$** $\alpha(\boldsymbol{\xi})$ là tập các điểm $\mathbf{q}$ với $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$ với một dãy thời điểm $t_k \to -\infty$ nào đó.
:::

::: lean def:pbt-omega-limit
:::

Chương 10 đã dùng tập giới hạn $\omega$ để chứng minh nguyên lý LaSalle. Các tên gọi đến từ chữ cái đầu và chữ cái cuối của bảng chữ cái Hy Lạp: $\alpha$ cho quá khứ xa và $\omega$ cho tương lai xa. Tập giới hạn $\alpha$ của $\boldsymbol{\xi}$ đối với $\mathbf{f}$ là tập giới hạn $\omega$ đối với trường đảo ngược $-\mathbf{f}$, có dòng là $\varphi_{-t}$, nên mỗi sự kiện về $\omega$ cho một sự kiện về $\alpha$.

Một dạng tương đương là
$$ \omega(\boldsymbol{\xi}) = \bigcap_{s \ge 0} \overline{ \{ \varphi_t(\boldsymbol{\xi}) : t \ge s \} } , $$ {#eq:pbt-omega-intersection}
vì một điểm nằm trong bao đóng của mỗi phần đuôi đúng khi nghiệm đến gần nó tùy ý ở những thời điểm muộn tùy ý. Đây là định nghĩa được dùng trong Mathlib, ở đó `omegaLimit atTop ϕ s` là giao, lấy trên các tập của bộ lọc `atTop`, của các bao đóng của các ảnh.

Tập giới hạn chỉ phụ thuộc vào quỹ đạo: $\omega(\varphi_s(\boldsymbol{\xi})) = \omega(\boldsymbol{\xi})$ với mỗi $s$, vì dịch các thời điểm $t_k$ đi $s$ thì chúng vẫn dần tới vô cùng. Ba loại ví dụ dễ tính.

- Nếu $\boldsymbol{\xi}$ là một điểm cân bằng thì $\omega(\boldsymbol{\xi}) = \{ \boldsymbol{\xi} \}$. Nếu $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$ thì $\omega(\boldsymbol{\xi}) = \{ \mathbf{p} \}$.
- Nếu $\boldsymbol{\xi}$ nằm trên một quỹ đạo tuần hoàn $\Gamma$ thì $\omega(\boldsymbol{\xi}) = \alpha(\boldsymbol{\xi}) = \Gamma$: mỗi điểm $\varphi_s(\boldsymbol{\xi})$ là giới hạn của $\varphi_{s + kT}(\boldsymbol{\xi})$.
- Trong @ex:pbt-polar, mọi $\boldsymbol{\xi} \ne \mathbf{0}$ có $\omega(\boldsymbol{\xi}) = \Gamma$, là đường tròn đơn vị. Góc chạy qua mọi giá trị vô số lần trong khi bán kính dần tới $1$. Với $0 < |\boldsymbol{\xi}| < 1$ ta còn có $\alpha(\boldsymbol{\xi}) = \{ \mathbf{0} \}$, và với $|\boldsymbol{\xi}| > 1$ nghiệm rời khỏi mọi tập bị chặn sau một thời gian âm hữu hạn, nên $\alpha(\boldsymbol{\xi})$ không xác định.

Khi nghiệm không bị chặn, $\omega(\boldsymbol{\xi})$ có thể rỗng: với $x' = 1$ mọi nghiệm đều dần tới vô cùng. Theo @lem:lyap-limit-set, một nghiệm ở lại trong một tập compact $K \subseteq W$ với $t \ge 0$ có tập giới hạn khác rỗng, compact, chứa trong $K$, và bất biến, và nghiệm dần tới tập đó. Không sự kiện nào trong số này cần đến mặt phẳng. Còn một tính chất nữa đúng trong mọi số chiều.

::: theorem thm:pbt-limit-set (Tập giới hạn thì liên thông) {lean="none: thư viện này chỉ có việc tập giới hạn khác rỗng và nằm trong `K`, chưa có tính liên thông của nó"}
Cho nghiệm của $\boldsymbol{\xi}$ nằm trong một tập compact $K \subseteq W$ với mọi $t \ge 0$. Khi đó $\omega(\boldsymbol{\xi})$ là một tập con khác rỗng, compact, liên thông và bất biến của $K$, và $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \omega(\boldsymbol{\xi})) \to 0$ khi $t \to \infty$.
:::

::: proof
Mọi điều trừ tính liên thông là @lem:lyap-limit-set. Viết $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$ và $\Omega = \omega(\boldsymbol{\xi})$. Giả sử $\Omega = A \cup B$ với $A$, $B$ khác rỗng, đóng và rời nhau. Cả hai đều compact, nên $d = \operatorname{dist}(A, B) > 0$. Đặt $g(\mathbf{y}) = \operatorname{dist}(\mathbf{y}, A)$, một hàm liên tục với $g = 0$ trên $A$ và $g \ge d$ trên $B$.

Nghiệm đến gần $A$ và đến gần $B$ ở những thời điểm muộn tùy ý. Vậy có các thời điểm $s_1 < t_1 < s_2 < t_2 < \cdots \to \infty$ với $g(\mathbf{x}(s_k)) < d/2$ và $g(\mathbf{x}(t_k)) > d/2$. Theo định lý giá trị trung gian có một $\tau_k \in (s_k, t_k)$ với $g(\mathbf{x}(\tau_k)) = d/2$. Các điểm $\mathbf{x}(\tau_k)$ nằm trong $K$, nên có một dãy con hội tụ tới một $\mathbf{q}$ nào đó. Khi đó $\mathbf{q} \in \Omega$ và $g(\mathbf{q}) = d/2$. Nhưng $g = 0$ trên $A$ và $g \ge d$ trên $B$, nên $\mathbf{q} \notin A \cup B = \Omega$. Đây là một mâu thuẫn.
:::

Tính compact là quan trọng. Trong @exr:pbt-connected một nghiệm trong dải $|x| < 1$ cuộn quanh những vòng ngày càng dài, vươn ngày càng xa lên trên và xuống dưới dải. Tập giới hạn $\omega$ của nó là cặp đường thẳng $x = \pm 1$, tập này không liên thông. Nghiệm ở đó không bị chặn.

## Ba bức tranh

@fig:pbt-omega cho thấy ba loại tập giới hạn xuất hiện trong mặt phẳng. Bên trái nghiệm xoắn vào một điểm tiêu ổn định, và $\omega(\boldsymbol{\xi})$ là một điểm. Ở giữa nó xoắn tới một chu trình giới hạn. Bên phải nó xoắn ra ngoài về phía biên của hình vuông $Q = [0, \pi]^2$, và tập giới hạn là toàn bộ biên: bốn điểm yên ngựa ở các góc và bốn cạnh nối chúng.

::: figure fig:pbt-omega {fig=n4-pbt-omega panels=3 width=1.0}
Ba tập giới hạn $\omega$ (màu nhấn). (a) Một điểm tiêu ổn định: một điểm. (b) Chu trình giới hạn của @ex:pbt-polar. (c) Với @eq:pbt-saddle-cycle và $\varepsilon = 0.1$, nghiệm từ $(\pi/2, 1.2)$ cuộn ra ngoài về phía biên của hình vuông, một chu trình gồm bốn điểm yên ngựa và bốn quỹ đạo.
:::

Hệ trong hình (c) là
$$ \mathbf{x}' = J \nabla H - \varepsilon H \nabla H , \qquad H(x, y) = \sin x \sin y , \qquad J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , $$ {#eq:pbt-saddle-cycle}
với $\varepsilon > 0$. Phần đầu của nó là một hệ Hamilton giữ $H$ không đổi, và phần thứ hai đẩy $H$ xuống ở nơi $H > 0$:
$$ \frac{d}{dt} H(\mathbf{x}) = \nabla H \cdot J \nabla H - \varepsilon H \lVert \nabla H \rVert^2 = -\varepsilon H \lVert \nabla H \rVert^2 , $$
vì $\mathbf{v} \cdot J \mathbf{v} = 0$. Các cạnh của $Q$ là bất biến. Chẳng hạn trên cạnh $x = 0$ ta có $H = 0$ và $\nabla H = (\sin y, 0)$, nên $\mathbf{x}' = (0, -\sin y)$, vectơ này tiếp xúc với cạnh. Bên trong $Q$ hàm $H$ dương, với điểm tới hạn duy nhất tại tâm $\mathbf{c} = (\pi/2, \pi/2)$, ở đó $H = 1$.

Lấy $\boldsymbol{\xi}$ trong phần trong của $Q$ với $\boldsymbol{\xi} \ne \mathbf{c}$. Nghiệm ở lại trong tập compact $Q$, vì nó không thể cắt qua các cạnh bất biến, và $H$ giảm dọc theo nghiệm tới một giới hạn $L \ge 0$. Như trong chứng minh của @thm:lyap-lasalle, $H = L$ trên $\omega(\boldsymbol{\xi})$, và $\frac{d}{dt} H = 0$ dọc theo các nghiệm trong $\omega(\boldsymbol{\xi})$, vì tập đó bất biến. Vậy mỗi điểm của $\omega(\boldsymbol{\xi})$ có $H \lVert \nabla H \rVert^2 = 0$. Nếu $L > 0$ thì tập giới hạn sẽ nằm trong $\{ \nabla H = 0 \} \cap Q^\circ = \{ \mathbf{c} \}$, mà tại đó $H = 1 > H(\boldsymbol{\xi})$; điều này không thể xảy ra. Vậy $L = 0$ và $\omega(\boldsymbol{\xi}) \subseteq \partial Q$. Phép tính trong @fig:pbt-omega cho thấy nó là toàn bộ $\partial Q$. Nghiệm đi theo từng cạnh sát các đường phân lưu, chạy qua từng góc, và quay lại gần mọi điểm của biên một lần sau mỗi vòng. Tập giới hạn chứa bốn điểm yên ngựa $(0,0)$, $(\pi, 0)$, $(\pi, \pi)$, $(0, \pi)$ và không phải là một quỹ đạo tuần hoàn. Đây là lý do định lý Poincaré-Bendixson của @sec:pbt-theorem phải loại trừ các điểm cân bằng.

::: check chk:pbt-limit-sets
1. Với hệ tuyến tính $x' = -y$, $y' = x$, $\omega(\boldsymbol{\xi})$ là gì khi $\boldsymbol{\xi} = (1, 0)$?
2. Với $x' = -x$, $y' = y$, những điểm nào có tập giới hạn $\omega$, và tập đó là gì?
3. Tập giới hạn $\omega$ của một nghiệm bị chặn có thể là hợp của hai điểm cân bằng phân biệt và không có gì khác không?
:::
