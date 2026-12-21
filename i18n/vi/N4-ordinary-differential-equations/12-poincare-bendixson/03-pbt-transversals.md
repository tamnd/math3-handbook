---
title: "Đoạn cắt ngang"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/03-pbt-transversals.md
source_hash: "1964763a"
translator: agent
reviewed_by: ""
---

Mặt phẳng đi vào lý thuyết qua một sự kiện: một quỹ đạo cắt một đoạn thẳng hai lần thì cắt mặt phẳng làm hai, và nó không thể cắt ngược lại. Mục này chứng minh sự kiện đó bằng định lý đường cong Jordan. Công cụ là một đoạn thẳng ngắn mà trường cắt qua ở mọi nơi theo cùng một hướng.

## Những đoạn thẳng mà trường cắt qua

::: definition def:pbt-transversal (Đoạn cắt ngang)
Cho $\mathbf{p} \in W$ và cho $\mathbf{v} \in \mathbb{R}^2$ là một vectơ đơn vị. Đoạn thẳng mở $L = \{ \mathbf{p} + s \mathbf{v} : a < s < b \}$ với $a < b$ là một **đoạn cắt ngang** nếu bao đóng $\bar L$ của nó nằm trong $W$ và $\mathbf{f}(\mathbf{x})$ không song song với $\mathbf{v}$ tại bất kỳ $\mathbf{x} \in \bar L$ nào. Nói riêng, $\mathbf{f}$ không có không điểm trên $\bar L$.
:::

::: lean def:pbt-transversal
:::

Cho $\mathbf{n}$ là một pháp tuyến đơn vị của $\mathbf{v}$. Hàm $\mathbf{n} \cdot \mathbf{f}$ liên tục và không có không điểm trên đoạn $\bar L$, mà đoạn này liên thông, nên hàm có một dấu cố định ở đó. Ta chọn $\mathbf{n}$ với $\mathbf{n} \cdot \mathbf{f} > 0$ trên $\bar L$, và gọi nửa mặt phẳng mở $\{ \mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) > 0 \}$ là *phía dương* của $L$ và nửa kia là *phía âm*. Dọc theo một nghiệm, $\frac{d}{dt} \, \mathbf{n} \cdot (\mathbf{x}(t) - \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\mathbf{x}(t))$, đại lượng này dương khi $\mathbf{x}(t) \in \bar L$. Vậy mọi quỹ đạo gặp $L$ đều cắt nó từ phía âm sang phía dương.

Mỗi điểm $\mathbf{z}$ không phải điểm cân bằng nằm trên một đoạn cắt ngang. Lấy $\mathbf{n} = \mathbf{f}(\mathbf{z}) / \lVert \mathbf{f}(\mathbf{z}) \rVert$ và $\mathbf{v}$ vuông góc với nó. Khi đó $\mathbf{n} \cdot \mathbf{f}(\mathbf{z}) > 0$, và do tính liên tục $\mathbf{n} \cdot \mathbf{f} > 0$ trên đoạn đóng $\{ \mathbf{z} + s \mathbf{v} : |s| \le \delta \}$ với một $\delta > 0$ nhỏ.

## Hộp dòng

Gần một điểm của một đoạn cắt ngang, dòng trông giống một họ đường thẳng song song, tất cả đều cắt $L$ theo cùng một hướng.

::: lemma lem:pbt-flow-box (Hộp dòng)
Cho $L = \{ \mathbf{p} + s \mathbf{v} : a < s < b \}$ là một đoạn cắt ngang và $a < s_0 < b$. Ánh xạ $\Psi(s, u) = \varphi_u(\mathbf{p} + s \mathbf{v})$ là một vi phôi lớp $C^1$ từ một hình chữ nhật $R = (s_0 - \delta, s_0 + \delta) \times (-\delta, \delta)$ lên một lân cận mở $U$ của $\mathbf{q}_0 = \mathbf{p} + s_0 \mathbf{v}$, với mỗi $\delta > 0$ đủ nhỏ. Nó biến đoạn $u = 0$ của $R$ vào $L$ và nửa $u > 0$ của $R$ vào phía dương của $L$. Nó biến các đường thẳng đứng của $R$ thành các mảnh quỹ đạo, được đi theo hướng $u$ tăng. Hơn nữa:

1. Các thời điểm mà một nghiệm gặp $L$ là cô lập: mỗi thời điểm như vậy có một lân cận không chứa thời điểm nào khác.
2. Nếu $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}_0$ với các thời điểm $t_k \to \infty$, thì có các thời điểm $t_k' \to \infty$ với $\varphi_{t_k'}(\boldsymbol{\xi}) \in L$ và $\varphi_{t_k'}(\boldsymbol{\xi}) \to \mathbf{q}_0$.
:::

::: proof
Dòng thuộc lớp $C^1$ trên miền xác định mở của nó (@thm:dep-differentiable), nên $\Psi$ thuộc lớp $C^1$ gần $(s_0, 0)$. Các đạo hàm riêng của nó tại $(s_0, 0)$ là $\partial_s \Psi = \mathbf{v}$ và $\partial_u \Psi = \mathbf{f}(\mathbf{q}_0)$, chúng độc lập tuyến tính vì $L$ là một đoạn cắt ngang. Định lý hàm ngược (@thm:inverse-function) cho một lân cận của $(s_0, 0)$, chứa một hình chữ nhật nhỏ $R$, trên đó $\Psi$ là một vi phôi lên một tập mở. Ta cũng lấy $\delta$ nhỏ đến mức $\Psi(s, u)$ nằm ở phía dương của $L$ đúng khi $u > 0$; điều này đúng vì $\frac{\partial}{\partial u} \mathbf{n} \cdot (\Psi(s, u) - \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\Psi(s, u)) > 0$ gần $(s_0, 0)$ và hàm triệt tiêu tại $u = 0$. Các khẳng định về các đường thẳng đúng theo định nghĩa của $\Psi$ và tính chất dòng.

Với 1, cho $\varphi_{t_0}(\boldsymbol{\xi}) \in L$. Hàm $g(t) = \mathbf{n} \cdot (\varphi_t(\boldsymbol{\xi}) - \mathbf{p})$ triệt tiêu tại $t_0$ và $g'(t_0) = \mathbf{n} \cdot \mathbf{f}(\varphi_{t_0}(\boldsymbol{\xi})) > 0$. Vậy $g \ne 0$ trên một lân cận thủng của $t_0$, và không có lần cắt nào khác qua đường thẳng chứa $L$ xảy ra ở đó.

Với 2, $\mathbf{x}_k = \varphi_{t_k}(\boldsymbol{\xi})$ nằm trong $U$ khi $k$ lớn. Viết $\mathbf{x}_k = \Psi(s_k, u_k)$, với $(s_k, u_k) \to (s_0, 0)$ vì $\Psi^{-1}$ liên tục. Khi đó $\varphi_{-u_k}(\mathbf{x}_k) = \mathbf{p} + s_k \mathbf{v} \in L$, và ta lấy $t_k' = t_k - u_k$.
:::

@fig:pbt-transversal cho thấy một hộp dòng của hệ van der Pol và các điểm cắt của một quỹ đạo với một đoạn cắt ngang. Các điểm cắt trong hình (b) lần lượt dịch ra ngoài, và mục tiếp theo chứng minh rằng điều này luôn xảy ra.

::: figure fig:pbt-transversal {fig=n4-pbt-transversal panels=2 width=1.0}
Các đoạn cắt ngang của hệ van der Pol @eq:pbt-van-der-pol với $\mu = 0.2$. (a) Một hộp dòng tại $\mathbf{z} = (1, 1)$: đoạn $L$ (màu nhấn) vuông góc với $\mathbf{f}(\mathbf{z}) = (1, -1)$, và trường (mũi tên) cùng các quỹ đạo ở gần cắt qua nó theo cùng một hướng. (b) Quỹ đạo từ $(0.3, 0)$ cắt nửa dương của trục $x$ tại $\mathbf{q}_1, \mathbf{q}_2, \dots$ với $x = 0.548, 0.941, 1.409, 1.759$, theo thứ tự tăng.
:::

## Các điểm cắt là đơn điệu

Một đoạn cắt ngang $L$ được sắp thứ tự theo tham số $s$ của nó. Ta nói $\mathbf{q}_2$ nằm *giữa* $\mathbf{q}_1$ và $\mathbf{q}_3$ trên $L$ nếu tham số của nó nằm ngặt giữa tham số của hai điểm kia. Hai thời điểm mà một nghiệm gặp $L$ là *liên tiếp* nếu nghiệm không gặp $L$ giữa hai thời điểm đó.

::: theorem thm:pbt-monotone (Các điểm cắt đơn điệu)
Cho một nghiệm $\mathbf{x}(t)$ gặp một đoạn cắt ngang $L$ tại các thời điểm liên tiếp $t_1 < t_2 < t_3$, tại các điểm $\mathbf{q}_i = \mathbf{x}(t_i)$. Khi đó hoặc $\mathbf{q}_1 = \mathbf{q}_2 = \mathbf{q}_3$, và nghiệm tuần hoàn, hoặc $\mathbf{q}_2$ nằm giữa $\mathbf{q}_1$ và $\mathbf{q}_3$ trên $L$.
:::

::: proof
Nếu $\mathbf{q}_1 = \mathbf{q}_2$ thì nghiệm tuần hoàn và $t_2 - t_1$ là một bội của chu kỳ $T$ của nó. Thời điểm $t_1 + T$ là một lần cắt trong $(t_1, t_2]$, nên nó là $t_2$. Tương tự $t_3 = t_2 + T$, và $\mathbf{q}_3 = \mathbf{q}_2$.

Cho $\mathbf{q}_1 \ne \mathbf{q}_2$, với các tham số $s_1 < s_2$; trường hợp $s_1 > s_2$ cũng vậy khi thay $\mathbf{v}$ bằng $-\mathbf{v}$. Cung $\mathbf{x}([t_1, t_2])$ không có điểm kép. Nếu $\mathbf{x}(\sigma) = \mathbf{x}(\sigma')$ với $t_1 \le \sigma < \sigma' \le t_2$ thì nghiệm sẽ tuần hoàn với một chu kỳ $T \le t_2 - t_1$, và như trên $t_2 = t_1 + T$ và $\mathbf{q}_2 = \mathbf{q}_1$. Cung chỉ gặp $\bar L$ ở hai đầu, vì các thời điểm là liên tiếp. Vậy cung cùng với đoạn $[\mathbf{q}_1, \mathbf{q}_2]$ của $L$ là một đường cong đóng đơn $C$, như trong @fig:pbt-jordan. Theo định lý đường cong Jordan (@thm:jordan-curve), $\mathbb{R}^2 \setminus C$ gồm hai tập mở liên thông, và $C$ là biên của mỗi tập.

*Hai phía của đoạn thẳng.* Cho $\mathbf{m}$ là một điểm của đoạn mở $(\mathbf{q}_1, \mathbf{q}_2)$, và cho $B$ là một hình tròn tâm $\mathbf{m}$ không gặp cung compact. Khi đó $B \setminus C$ là hợp của hai nửa hình tròn mở, mỗi nửa ở một phía của $L$, và mỗi nửa nằm trong một thành phần. Cả hai thành phần đều gặp $B$, vì $\mathbf{m}$ nằm trên biên của mỗi thành phần. Vậy hai nửa hình tròn nằm trong hai thành phần khác nhau. Các nửa hình tròn quanh những điểm gần nhau của đoạn thẳng chồng lên nhau, nên thành phần chứa nửa hình tròn phía dương là như nhau với mọi $\mathbf{m}$. Gọi nó là $D$, và gọi thành phần kia là $E$.

*Gần hai đầu.* Lấy một hộp dòng $\Psi$ của @lem:pbt-flow-box tại $\mathbf{q}_2$, nhỏ đến mức $s_1 < s_2 - \delta$ và cung $\mathbf{x}([t_1, t_2 - \delta])$ không gặp $U$. Trong tọa độ $(s, u)$, đường cong $C$ gặp hộp ở mảnh thẳng đứng $\{ s = s_2, u \le 0 \}$, là phần cuối của cung, và ở mảnh nằm ngang $\{ u = 0, s \le s_2 \}$. Phần còn lại của hộp là góc phần tư mở $\{ s < s_2, u < 0 \}$ và một tập liên thông chứa phía dương của đoạn thẳng, nên nó nằm trong $D$. Tập này chứa $\{ s = s_2, u > 0 \}$, nên $\mathbf{x}(t) \in D$ khi $t$ lớn hơn $t_2$ một chút. Tương tự, tại $\mathbf{q}_1$ đường cong $C$ gặp một hộp nhỏ ở $\{ s = s_1, u \ge 0 \}$ và $\{ u = 0, s \ge s_1 \}$. Góc phần tư mở $\{ s > s_1, u > 0 \}$ nằm trong $D$, và phần còn lại của hộp, chứa phía âm của đoạn thẳng, nằm trong $E$. Nói riêng, các điểm của $L$ có tham số nhỏ hơn $s_1$ một chút nằm trong $E$, và $\mathbf{x}(t)$ với $t$ nhỏ hơn $t_1$ một chút cũng vậy.

*Nghiệm ở lại trong $D$.* Giả sử $\mathbf{x}(t) \notin D$ với một $t > t_2$ nào đó, và cho $t^*$ là thời điểm nhỏ nhất sau $t_2$ với $\mathbf{x}(t^*) \in C$. Nó tồn tại vì $\mathbf{x}(t) \in D$ khi $t$ lớn hơn $t_2$ một chút và $D$ mở với biên $C$. Nếu $\mathbf{x}(t^*)$ nằm trên cung thì $\mathbf{x}(t^*) = \mathbf{x}(\sigma)$ với $\sigma \in [t_1, t_2]$, và $\mathbf{x}(t^* - r) = \mathbf{x}(\sigma - r)$ với mọi $r$. Với $r > 0$ nhỏ, vế trái không nằm trên $C$, nên $\sigma - r \notin [t_1, t_2]$, và $\sigma = t_1$. Vậy trong mọi trường hợp $\mathbf{x}(t^*)$ nằm trên đoạn $[\mathbf{q}_1, \mathbf{q}_2]$, và nó không phải là $\mathbf{q}_2$, điểm nằm trên cung với $\sigma = t_2$. Ngay trước $t^*$ nghiệm ở phía âm của $L$. Nếu $\mathbf{x}(t^*)$ nằm trong đoạn mở thì các điểm ở phía âm gần nó nằm trong $E$. Nếu $\mathbf{x}(t^*) = \mathbf{q}_1$ thì $\mathbf{x}(t^* - r) = \mathbf{x}(t_1 - r) \in E$ với $r > 0$ nhỏ. Cả hai đều mâu thuẫn với $\mathbf{x}(t) \in D$ khi $t_2 < t < t^*$. Vậy $\mathbf{x}(t) \in D$ với mọi $t > t_2$.

*Lần cắt thứ ba.* Điểm $\mathbf{q}_3$ nằm trong $D \cap L$. Tập $L \setminus [\mathbf{q}_1, \mathbf{q}_2]$ gồm hai khoảng mở với các tham số $s < s_1$ và $s > s_2$. Mỗi khoảng liên thông và không gặp $C$, nên nó nằm trong một thành phần. Khoảng thứ nhất chứa các điểm của $E$, nên nó nằm trong $E$. Do đó $s_3 > s_2$.
:::

::: figure fig:pbt-jordan {fig=n4-pbt-jordan width=0.7}
Chứng minh của @thm:pbt-monotone cho hệ van der Pol với $\mu = 0.3$ và đoạn cắt ngang $L$ trên nửa dương của trục $x$. Cung từ $\mathbf{q}_1$ tới $\mathbf{q}_2$ và đoạn $[\mathbf{q}_1, \mathbf{q}_2]$ tạo thành đường cong đóng $C$. Phần bên trong $E$ của $C$ được tô bóng. Trường cắt đoạn thẳng theo hướng đi xuống, ra khỏi $E$ vào thành phần bên ngoài $D$, nên quỹ đạo sau $\mathbf{q}_2$ ở lại trong $D$, và điểm cắt tiếp theo $\mathbf{q}_3$ nằm xa hơn $\mathbf{q}_2$.
:::

Thứ tự của các thời điểm cắt và thứ tự trên $L$ khớp nhau theo nghĩa sau: các điểm cắt của một nghiệm không tuần hoàn tạo thành một dãy đơn điệu ngặt trên $L$. Một quỹ đạo tuần hoàn gặp $L$ tại chỉ một điểm, vì các điểm cắt của nó lặp lại theo chu kỳ và đơn điệu.

::: proposition prop:pbt-one-crossing (Tập giới hạn gặp một đoạn cắt ngang một lần)
Cho $L$ là một đoạn cắt ngang.

1. Một quỹ đạo tuần hoàn gặp $L$ tại nhiều nhất một điểm.
2. Nếu nghiệm của $\boldsymbol{\xi}$ tồn tại với $t \ge 0$ thì $\omega(\boldsymbol{\xi})$ gặp $L$ tại nhiều nhất một điểm.
:::

::: proof
1. Cho nghiệm tuần hoàn gặp $L$. Các thời điểm cắt tạo thành một tập bất biến dưới phép dịch đi chu kỳ $T$. Theo @lem:pbt-flow-box tập này rời rạc, nên một chu kỳ chứa hữu hạn thời điểm như vậy, và các điểm cắt lặp lại với chu kỳ $T$. Theo @thm:pbt-monotone dãy các điểm cắt đơn điệu hoặc hằng. Một dãy đơn điệu mà lặp lại thì là hằng.

2. Cho $\mathbf{y}_1 \ne \mathbf{y}_2$ là các điểm của $\omega(\boldsymbol{\xi}) \cap L$. Theo @lem:pbt-flow-box nghiệm gặp $L$ ở những thời điểm muộn tùy ý gần $\mathbf{y}_1$ và gần $\mathbf{y}_2$. Các thời điểm cắt là cô lập, nên chúng tạo thành một dãy tăng $t_1 < t_2 < \cdots$ với $t_k \to \infty$. Theo @thm:pbt-monotone các tham số $s_k$ của các điểm cắt đơn điệu, nên chúng hội tụ trong $[a, b]$, và mọi dãy con có cùng giới hạn. Nhưng một dãy con của các điểm cắt dần tới $\mathbf{y}_1$ và một dãy con khác dần tới $\mathbf{y}_2$, mâu thuẫn.
:::

::: check chk:pbt-transversals
1. Đoạn $\{ (s, 0) : 0 < s < 2 \}$ có phải là một đoạn cắt ngang của $x' = y$, $y' = -x + y$ không? Của $x' = x$, $y' = y$ thì sao?
2. Qua những điểm nào của mặt phẳng thì không có đoạn cắt ngang?
3. Trong chứng minh của @thm:pbt-monotone, vì sao nghiệm không gặp lại cung sau $t_2$?
:::
