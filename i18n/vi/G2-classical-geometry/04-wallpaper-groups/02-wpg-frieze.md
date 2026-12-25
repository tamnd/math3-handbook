---
title: Bảy nhóm diềm
source: content/G2-classical-geometry/04-wallpaper-groups/02-wpg-frieze.md
source_hash: "e27a0165"
translator: agent
reviewed_by: ""
---

Một đường viền trên tường, một hàng dấu chân trên cát và đường trang trí dọc theo đỉnh một ngôi đền Hy Lạp lặp lại theo một hướng. @fig:wpg-friezes cho thấy bảy đường viền như vậy, mỗi đường gồm các bản sao của một lá cờ. Một số đường có thể lật lại, một số có phép quay nửa vòng, và một số có phép đối xứng trượt. Ta chứng tỏ rằng không có loại nào khác.

::: figure fig:wpg-friezes {fig=g2-wpg-friezes width=0.95}
Bảy nhóm diềm. Mỗi hàng là quỹ đạo của một lá cờ dưới tác động của nhóm. Tên theo Conway nằm bên trái. Bên phải là tên quốc tế và ký hiệu orbifold. Các lá cờ màu xám là ảnh qua gương của các lá cờ có màu.
:::

::: definition def:wpg-frieze-group (Nhóm diềm)
Một **nhóm diềm** là một nhóm rời rạc các phép đẳng cự $G$ có tập các vectơ tịnh tiến là $\Lambda = \mathbb{Z}\mathbf{u}$ với một vectơ $\mathbf{u} \ne 0$.
:::

::: lean def:wpg-frieze-group
:::

Nhóm của hàng trên cùng trong @fig:wpg-friezes được sinh bởi $\tau_{(1, 0)}$. Nó là một nhóm diềm. Nhóm của bàn cờ trong @ex:wpg-chessboard không phải là một nhóm diềm, vì nó có hai phép tịnh tiến độc lập. Các nhóm hữu hạn của @thm:ipl-leonardo cũng không phải là nhóm diềm.

Cho $G$ là một nhóm diềm. Ta liên hợp $G$ bởi một phép đồng dạng $x \mapsto kQx$, với $k > 0$ và $Q$ là một ma trận quay, biến $\mathbf{u}$ thành $(1, 0)$. Theo @prop:ipl-conjugation, nhóm liên hợp lại là một nhóm các phép đẳng cự, và các phép tịnh tiến của nó là các lũy thừa của $\tau = \tau_{(1, 0)}$. Vậy từ đây trở đi $\Lambda = \mathbb{Z}(1, 0)$. Như trong @prop:ipl-o2, ta viết $S_0 = \operatorname{diag}(1, -1)$ và $S_{\pi/2} = \operatorname{diag}(-1, 1)$ cho các ma trận phản xạ qua trục $x$ và qua trục $y$.

Theo @prop:wpg-point-group-acts, mỗi $A$ thuộc $G_0$ biến $\Lambda$ lên $\Lambda$, nên $A(1, 0) = (\pm 1, 0)$. Các ma trận của $O(2)$ có tính chất này là $I$, $-I$, $S_0$ và $S_{\pi/2}$. Chúng tạo thành một nhóm $V$ có bốn phần tử, và $G_0$ là một trong năm nhóm con $\{I\}$, $\{I, -I\}$, $\{I, S_0\}$, $\{I, S_{\pi/2}\}$ và $V$ của nó. Bây giờ ta tìm các phần tử ứng với mỗi ma trận.

- Một phần tử $h(x) = -x + b$ là phép quay nửa vòng quanh $b/2$.
- Một phần tử $r(x) = S_{\pi/2}x + b$ có $r^2 = \tau_{S_{\pi/2}b + b} = \tau_{(0, 2b_2)}$. Phần tử này thuộc $T$ chỉ khi $b_2 = 0$, và khi đó $r$ là phép phản xạ qua đường thẳng đứng $x = b_1/2$.
- Một phần tử $s(x) = S_0 x + b$ có $s^2 = \tau_{(2b_1, 0)}$, nên $2b_1$ là một số nguyên. Nếu $b_1$ là một số nguyên thì $\tau^{-b_1}s$ là phép phản xạ qua đường thẳng nằm ngang $y = b_2/2$. Nếu $b_1$ là một số nguyên cộng $1/2$ thì $s$ là một phép đối xứng trượt dọc theo đường thẳng đó, và không có phần tử nào với ma trận $S_0$ là một phép phản xạ.

::: theorem thm:wpg-seven-friezes (Bảy nhóm diềm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi nhóm diềm liên hợp qua một phép đồng dạng với đúng một trong bảy nhóm của bảng. Mỗi nhóm của bảng được sinh bởi $\tau = \tau_{(1, 0)}$ và các ánh xạ ở cột cuối.

| Tên | Quốc tế | Orbifold | $G_0$ | Phần tử sinh ngoài $\tau$ |
| --- | --- | --- | --- | --- |
| nhảy lò cò | p1 | $\infty\infty$ | $\{I\}$ | không có |
| bước | p11g | $\infty\times$ | $\{I, S_0\}$ | $x \mapsto S_0 x + (1/2, 0)$ |
| đi ngang | p1m1 | ${*}\infty\infty$ | $\{I, S_{\pi/2}\}$ | $x \mapsto S_{\pi/2} x$ |
| nhảy lò cò xoay | p2 | $22\infty$ | $\{I, -I\}$ | $x \mapsto -x$ |
| đi ngang xoay | p2mg | $2{*}\infty$ | $V$ | $x \mapsto S_{\pi/2} x$, $x \mapsto S_0 x + (1/2, 0)$ |
| nhảy chụm | p11m | $\infty{*}$ | $\{I, S_0\}$ | $x \mapsto S_0 x$ |
| nhảy chụm xoay | p2mm | ${*}22\infty$ | $V$ | $x \mapsto S_{\pi/2} x$, $x \mapsto S_0 x$ |
:::

::: proof
Sau phép liên hợp thứ nhất, $\Lambda = \mathbb{Z}(1, 0)$, và theo @prop:wpg-exact-sequence, $G$ được sinh bởi $\tau$ và, với mỗi ma trận của $G_0$, một phần tử có ma trận đó. Một phép liên hợp tiếp theo bởi một phép tịnh tiến $\tau_{\mathbf{c}}$ giữ nguyên $\tau$ và, theo @prop:ipl-conjugation, dời mỗi tâm, mỗi gương và mỗi trục trượt đi $\mathbf{c}$. Ta xét lần lượt năm nhóm điểm.

$G_0 = \{I\}$: khi đó $G = \langle \tau \rangle$, nhóm **nhảy lò cò**.

$G_0 = \{I, -I\}$: $G$ có một phép quay nửa vòng. Dời tâm của nó về $O$. Khi đó $G$ được sinh bởi $\tau$ và $x \mapsto -x$, nhóm **nhảy lò cò xoay**.

$G_0 = \{I, S_{\pi/2}\}$: $G$ có một phép phản xạ qua một đường thẳng đứng. Dời đường thẳng này về trục $y$. Ta được nhóm **đi ngang**.

$G_0 = \{I, S_0\}$: $G$ có một phép phản xạ hoặc một phép đối xứng trượt với trục nằm ngang, và nó có một phần tử $S_0 x + b$ với $b_1 = 0$ hoặc $b_1 = 1/2$. Dời trục về trục $x$, để $b_2 = 0$. Với $b_1 = 0$ đó là nhóm **nhảy chụm**, và với $b_1 = 1/2$ là nhóm **bước**.

$G_0 = V$: theo danh sách ở trên, $G$ có một phép phản xạ qua một đường thẳng đứng. Dời nó về trục $y$. Một phép tịnh tiến thẳng đứng giữ nguyên trục $y$, nên ta cũng có thể dời trục nằm ngang của các phần tử có ma trận $S_0$ về trục $x$. Như trước, $G$ chứa $x \mapsto S_0 x$ (nhóm **nhảy chụm xoay**) hoặc $x \mapsto S_0 x + (1/2, 0)$ (nhóm **đi ngang xoay**).

Bảy nhóm này không liên hợp với nhau. Một phép đồng dạng $x \mapsto kQx + \mathbf{c}$ liên hợp các phần tuyến tính bởi $Q$, và nó biến phép phản xạ thành phép phản xạ và phép đối xứng trượt thành phép đối xứng trượt. Nó biến hướng của $\Lambda$ thành hướng của $\Lambda$ mới, nên nó giữ nguyên góc giữa một gương hoặc một trục trượt và các phép tịnh tiến. Nhóm điểm, cùng với hướng của các ma trận phản xạ của nó so với $\Lambda$, phân biệt mọi nhóm, trừ nhóm bước với nhóm nhảy chụm và nhóm đi ngang xoay với nhóm nhảy chụm xoay. Trong mỗi cặp này, nhóm thứ hai có một phép phản xạ qua một đường thẳng nằm ngang, còn nhóm thứ nhất không có.
:::

Các tên nhảy lò cò, bước, đi ngang, nhảy chụm (hop, step, sidle, jump) và các dạng xoay của chúng lấy từ cuốn sách của Conway, Burgiel và Goodman-Strauss [@conway2008]. Chúng mô tả dấu chân của một người đi dọc theo đường viền. Tên quốc tế được đọc như sau: chữ p, rồi đối xứng theo hướng cắt ngang đường viền, rồi đối xứng theo một hướng dọc theo nó. Ở đó, $m$ là một gương, $g$ là một trục trượt, $1$ là không có gì và $2$ là một phép quay nửa vòng. Ký hiệu orbifold là chủ đề của @sec:wpg-recognize.

::: example ex:wpg-frieze-zigzag (Một đường viền răng cưa)
Lấy đường viền tạo bởi các đoạn thẳng từ $(k, 0)$ đến $(k + 1/2, 1)$ và từ $(k + 1/2, 1)$ đến $(k + 1, 0)$ với mọi số nguyên $k$, một đường răng cưa. Các phép tịnh tiến là các lũy thừa của $\tau$. Các đường thẳng đứng $x = k/2$ qua các đỉnh trên và các đỉnh dưới là gương, nên $S_{\pi/2} \in G_0$. Phép quay nửa vòng quanh trung điểm $(1/4, 1/2)$ của một đoạn thẳng biến đoạn đó thành chính nó và biến đường răng cưa thành chính nó, nên $-I \in G_0$. Khi đó $G_0 = V$. Ánh xạ $(x, y) \mapsto (x + 1/2, 1 - y)$ đưa mỗi đỉnh dưới $(k, 0)$ đến đỉnh trên $(k + 1/2, 1)$ và mỗi đỉnh trên đến một đỉnh dưới, nên nó biến đường răng cưa thành chính nó; nó là một phép đối xứng trượt dọc theo đường thẳng $y = 1/2$. Các phần tử khác có ma trận $S_0$ là phép đối xứng trượt này rồi tiếp theo một lũy thừa của $\tau$, nên mỗi phần tử trượt một đoạn bằng một số nguyên cộng $1/2$, và không phần tử nào là một phép phản xạ. Vậy nhóm là nhóm đi ngang xoay p2mg.
:::

::: pitfall pit:wpg-frieze-isomorphic
Bảy nhóm diềm là bảy nhóm sai khác một phép liên hợp, không phải sai khác một đẳng cấu. Là các nhóm trừu tượng, nhóm nhảy lò cò và nhóm bước đều là nhóm cyclic vô hạn: nhóm bước được sinh bởi phép đối xứng trượt $\gamma$ của nó, với $\gamma^2 = \tau$. Nhóm đi ngang, nhóm nhảy lò cò xoay và nhóm đi ngang xoay đều đẳng cấu với nhóm nhị diện vô hạn. Phép phân loại đếm các cách một nhóm có thể nằm trong mặt phẳng, không đếm các nhóm trừu tượng.
:::

::: check chk:wpg-frieze
1. Nhóm diềm nào là nhóm của đường viền gồm các chữ cái $\ldots$ D D D $\ldots$ xếp thành hàng?
2. Nhóm diềm nào là nhóm của đường viền $\ldots$ N N N $\ldots$?
3. $x \mapsto S_0 x + (1/3, 0)$ có thuộc một nhóm diềm với $\Lambda = \mathbb{Z}(1, 0)$ không?
:::
