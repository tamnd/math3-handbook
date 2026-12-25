---
title: "Lời giải"
source: content/G9-differential-topology/07-handle-decompositions/solutions.md
source_hash: "0f2438bf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hndl-opening
1. Đĩa có hai dải không xoắn đặt cạnh nhau có ba đường tròn biên. Vậy ta cần ba nắp. Mặt này là một mặt cầu, với $\chi = 1 - 2 + 3 = 2$.
2. Một mép. Một sợi chỉ đặt dọc theo mép đi qua cả bốn cạnh của các dải trước khi trở lại điểm đầu.
3. Với mọi $\lambda$, đó là một quả cầu $D^n$, sau khi các góc được làm tròn. Các viên gạch chỉ khác nhau ở phần biên mà ta dán.
4. Mỗi mặt có một đĩa và một dải, nên $\chi = 1 - 1 = 0$.
:::

::: answer chk:hndl-handles
1. Mặt cầu dán và mặt cầu đai lần lượt là $S^0$ và $S^2$ với chỉ số $1$, $S^1$ và $S^1$ với chỉ số $2$, $S^2$ và $S^0$ với chỉ số $3$.
2. Mệnh đề đó dán dọc theo các thành phần trọn vẹn của biên. Hai đầu của một dải là các đoạn trong các đường tròn biên, và tại đầu mút của các đoạn này, lúc đầu kết quả có các góc.
3. Góc $3\pi/2$: nửa vòng từ phía $W$ và một phần tư vòng từ viên gạch.
4. Trong Bước 2 và trong Bước 3. Trong Bước 2, trường phải đi qua góc đã làm tròn từ trong ra ngoài, và ở đây ta dùng cả $\eta s > 0$ lẫn $\eta t > 0$. Trong Bước 3, một đường dòng đã rời khỏi quai không được quay trở lại.
5. Hai. Theo phần 3 của @prop:hndl-isotopy, các khung pháp tương ứng với các lớp đồng luân của các ánh xạ $S^1 \to \mathrm{O}(1) = \{ \pm 1 \}$. Hai khung pháp này cho cùng một kết quả, vì phép phản xạ $y \mapsto -y$ của $D^1$ mở rộng được lên viên gạch.
:::

::: answer chk:hndl-morse
1. Trên mặt bên $|\mathbf{x}|^2 = \varepsilon$ của tích, ta có $f = c - \varepsilon + |\mathbf{y}|^2$. Giá trị này lớn hơn $c - \varepsilon$ khi $\mathbf{y} \neq \mathbf{0}$, nên chỉ có mặt cầu dán nằm trên mức $c - \varepsilon$. Khi có nhân tử, toàn bộ mặt bên $|x| = 1$ nằm trên mức này, theo @eq:hndl-morse-level.
2. Một $n$-quai. Một thành phần của tập mức là một mặt cầu nhỏ $S^{n-1}$. Thành phần này co lại thành một điểm rồi biến mất.
3. Theo định nghĩa, đó là một tích, $W \cong V \times [0, 1]$.
4. Có. Các quai xuất hiện theo thứ tự của các giá trị tới hạn, và hai hàm Morse có thể có các điểm tới hạn theo các thứ tự khác nhau. @thm:hndl-rearrangement xếp các quai theo thứ tự của các chỉ số.
:::

::: answer chk:hndl-order
1. Ở phép đếm số chiều. Khi $\mu = \lambda + 1$, tổng các số chiều của mặt cầu dán và mặt cầu đai bằng $\dim N$. Một ánh xạ hoành không tránh được mặt cầu đai mà gặp mặt cầu này tại hữu hạn điểm.
2. Nắp trở thành đĩa, đĩa trở thành nắp, và dải trở thành dải. Mặt vẫn là mặt cũ, nên dải lại bị xoắn nửa vòng. Ta được một phân tích có cùng dạng.
3. Quai chỉ số $1$ phải nối quả cầu với vành cổ $V \times [0, 1]$, vì $W$ liên thông. Vậy $V$ liên thông, và $W \cong V \times [0, 1]$ theo @ex:hndl-ball-pair.
4. Không. Trên một đa tạp đóng, hàm của @prop:hndl-function có một cực đại, nên có ít nhất một 3-quai.
:::

::: answer chk:hndl-complex
1. Với mỗi dải bị xoắn nửa vòng, nắp chạy qua dải hai lần theo cùng một hướng. Vậy $D_1 = 0$ và $D_2 = \begin{pmatrix} 2 \\ 2 \end{pmatrix}$ với các định hướng thích hợp. Do đó $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$ và $H_2 = 0$.
2. Dấu tại một giao điểm cần một định hướng của mặt cầu dán và một định hướng của không gian pháp của mặt cầu đai. Các định hướng của các lõi cho cả hai.
3. Ma trận chuyển vị. Theo @eq:hndl-dual-matrix, $D_2^* = (-1)^{\lambda+1} D_2^{\mathsf{T}} = D_2^{\mathsf{T}}$.
4. Ta có $H_2(W) = \mathbb{Z}$, và $H_1(W, \partial W) \cong H^3(W) = 0$ theo @eq:hndl-duality, vì $W$ không có quai chỉ số $3$ và $H_2(W)$ là nhóm tự do.
5. Không. Đặc trưng Euler của đa tạp này là $2 + 3 = 5$, còn theo @eq:hndl-euler-boundary, đặc trưng Euler của một biên là số chẵn.
:::

::: answer chk:hndl-slides
1. Dải $h_i'$ bị xoắn. Ngoài đường đi của chính mình, dải này chạy thêm một lần qua nửa vòng xoắn của $h_j$.
2. Ta có $D_\lambda' D_{\lambda+1}' = D_\lambda P P^{-1} D_{\lambda+1} = D_\lambda D_{\lambda+1} = 0$.
3. Khi đó mỗi biến $v$ và $w$ trong @eq:hndl-finger-chart có ít nhất một tọa độ. Ta có thể quay khung dọc theo cung sao cho một hướng của $v$ và một hướng của $w$ đổi dấu. Định thức giữ nguyên dấu, và mặt cầu $S_i$ đến $B_j$ với định hướng kia.
4. Ma trận $D_1$ nhận thêm một cột gồm các số không, vì hai đầu của 1-quai mới nằm trên cùng một thành phần của các 0-quai. Ma trận $D_2$ nhận thêm một hàng và một cột, với $\pm 1$ ở chỗ hàng và cột này gặp nhau và $0$ ở mọi chỗ khác. Ma trận $D_3$ nhận thêm một hàng, và hàng này bằng $0$ vì $D_2D_3 = 0$.
:::

::: answer chk:hndl-surfaces
1. Hãy đi theo các mép bằng quy tắc của @fig:hndl-surface-edges. Có hai đường tròn biên. Vậy một nắp không đủ. Với hai nắp, $\chi = 1 - 2 + 2 = 1$, và mặt này là $\mathbb{R}P^2$.
2. Theo @lem:hndl-three-bands, mỗi mặt xuyến được tính như hai mặt phẳng xạ ảnh. Vậy đó là $\#^5 \, \mathbb{R}P^2$, với $\chi = -3$.
3. Trong trường hợp mọi dải đều không xoắn. Nếu không có dải $b$ nào có hai chân nằm trên hai đường tròn biên khác nhau của hình vành khăn thì $\partial A$ có ít nhất hai thành phần.
4. Không. Một phép trượt là một vi phôi của đĩa cùng với các dải của nó, và số đường tròn biên là một bất biến.
:::

::: answer chk:hndl-low
1. Hàm này cho một 0-quai và một 3-quai, tức là hai quả cầu và giống $0$. Một cặp chuẩn có các chỉ số $1$ và $2$ cho giống $1$.
2. Hai đĩa được thay bằng một cái ống. Kết quả là một mặt xuyến nếu ống phù hợp với định hướng, và là một chai Klein nếu ống không phù hợp với định hướng.
3. Ta có $\det \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix} = 5$, và một ma trận có một phần tử bằng $1$ thì có đối hạt nhân cyclic. Vậy nhóm này là $\mathbb{Z}/5$.
4. Định thức bằng $0$, vì $H_1(S^2 \times S^1) = \mathbb{Z}$ vô hạn.
5. Theo @eq:hndl-slide-form, ma trận mới là $\begin{pmatrix} \pm 2 & 1 \\ 1 & 0 \end{pmatrix}$. Khung pháp của thành phần di chuyển bây giờ là $\pm 2$.
:::

::: answer chk:hndl-computing
1. Ta có $D_2 = 3 \cdot (1, 2)^{\mathsf{T}}$, và $(1, 2)$ là một phần của một cơ sở của $\mathbb{Z}^2$. Vậy $H_1 = \mathbb{Z}/3 \oplus \mathbb{Z}$, và $h_1 + 2h_2$ sinh ra phần hữu hạn.
2. Hàng của $g_2$. Hàng này trở thành hàng $2$ trừ hàng $1$.
3. Ta không biết. Phần tử này đếm các giao điểm có kèm dấu. Có thể có ba giao điểm với các dấu $+$, $+$, $-$, còn một cặp chuẩn chỉ có một giao điểm. Chương 9 khử các giao điểm thừa, với một số điều kiện.
:::

::: answer chk:hndl-g18-link
1. Đa tạp 4 chiều là tổng liên thông theo biên $W_L \natural W_{L'}$, nên biên mới là $\partial W_L \# \partial W_{L'}$. Ma trận móc nối có các khối $Q_L$ và $Q_{L'}$ trên đường chéo và $0$ ở mọi chỗ khác, vì các nút tách rời nhau thì không móc vào nhau.
:::

## Bài tập

::: solution exr:hndl-annulus-mobius
1. Một đĩa với một dải không xoắn là một hình vành khăn, và một đĩa với một dải xoắn là một dải Möbius. Ta cần một 0-quai, và nếu không có quai thứ hai thì ta chỉ được một đĩa. Vậy số quai nhỏ nhất là hai.
2. Tương đối với một đường tròn $V$, hình vành khăn là một vành cổ của $V$, và không cần quai nào. Bây giờ cho $V$ gồm cả hai đường tròn. Theo @eq:hndl-euler, $0 = c_0 - c_1 + c_2$. Hình vành khăn không có thành phần biên nào nằm ngoài $V$, nên một hàm trên đó có một cực đại ở phần trong và $c_2 \geq 1$. Do đó $c_1 \geq 1$. Một 1-quai và một 2-quai là đủ: hãy lật ngược phân tích của phần 1 (@prop:hndl-dual). Dải nối hai vành cổ, và nắp đậy kín lỗ còn lại.
:::

::: solution exr:hndl-extreme-index
Với chỉ số $0$, mặt cầu dán là tập rỗng và mặt cầu đai là toàn bộ mặt cầu $S^{n-1}$, biên của một quả cầu mới. Khi $n \geq 2$, biên trên có thêm một thành phần mới.

Với chỉ số $n$, mặt cầu dán là $S^{n-1}$ và mặt cầu đai là tập rỗng. Quai phủ kín một thành phần trọn vẹn của biên trên, và thành phần này mất đi.

Khi $n = 1$, mặt cầu $S^0$ gồm hai điểm, nên có hai thành phần xuất hiện hoặc mất đi.
:::

::: solution exr:hndl-count
1. Một đa tạp đóng có số chiều lẻ có $\chi = 0$ (@prop:pdual-odd-euler). Vậy $1 - 5 + c_2 - 1 = 0$ và $c_2 = 5$.
2. Ta có $\chi = 1 + b + 1 = b + 2$. Không có hai chỉ số nào hơn kém nhau $1$, nên mọi ánh xạ $d$ đều bằng $0$. Các nhóm lần lượt là $\mathbb{Z}$, $0$, $\mathbb{Z}^b$, $0$, $\mathbb{Z}$.
3. Theo @thm:hndl-boundary-operator, $H_\lambda$ là một thương của một nhóm con của $\mathbb{Z}^{c_\lambda}$, nên $c_\lambda$ ít nhất bằng hạng của $H_\lambda$. Các hạng này là $1$, $2g$, $1$. Vậy có ít nhất $2g + 2$ quai, và một đĩa với $2g$ dải và một nắp đạt được số này.
:::

::: solution exr:hndl-dual-projective
1. Phân tích đối ngẫu cũng có đúng một quai với mỗi chỉ số. Dải của phân tích này bị xoắn nửa vòng, vì mặt này là $\mathbb{R}P^2$. Vậy theo @ex:hndl-projective-plane, $D_1^* = (0)$ và $D_2^* = (\pm 2)$.
2. Với $n = 2$, công thức sẽ cho $D_2^* = -D_1^{\mathsf{T}} = (0)$ và $D_1^* = D_2^{\mathsf{T}} = (\pm 2)$. Cả hai đẳng thức đều sai. Chứng minh của @eq:hndl-dual-matrix định hướng lõi của quai đối ngẫu nhờ một định hướng của $W$, mà $\mathbb{R}P^2$ không có định hướng nào. Với các hệ số trong $\mathbb{Z}/2$, ta không cần định hướng, và cả bốn ma trận đều bằng $0$.
:::

::: solution exr:hndl-sphere-product
1. Cắt mỗi mặt cầu thành hai đĩa, $S^p = D_-^p \cup D_+^p$ và $S^q = D_-^q \cup D_+^q$. Phần $D_-^p \times D_-^q$ là một quả cầu, đó là 0-quai.

   Phần $D_+^p \times D_-^q$ là một $p$-quai. Mặt cầu dán của nó là $\partial D_-^p \times 0$. Sau bước này ta có $S^p \times D_-^q$, với biên $S^p \times \partial D_-^q$. Phần $D_-^p \times D_+^q$ là một $q$-quai, được gắn dọc theo $D_-^p \times \partial D_+^q$, và mặt cầu dán của nó là $0 \times \partial D_-^q$. Phần cuối $D_+^p \times D_+^q$ được gắn dọc theo toàn bộ biên của nó. Vậy đó là một $(p+q)$-quai.

   Hai mặt cầu dán nằm trong $S^{p+q-1} = \partial(D_-^p \times D_-^q)$. Đó là các mặt cầu $S^{p-1}$ và $S^{q-1}$ trong hai nhân tử của $\mathbb{R}^p \times \mathbb{R}^q$. Chúng là biên của các đĩa $D_-^p \times 0$ và $0 \times D_-^q$, và hai đĩa này gặp nhau tại một điểm, một cách hoành. Vậy hai mặt cầu móc vào nhau một lần, giống như hai đường tròn của vòng móc Hopf khi $p = q = 2$.

2. Đặt $n = p + q$. Đa tạp $S^p \times S^q$ đóng và định hướng được. Đa tạp này cũng liên thông, và có một $n$-quai. Vậy $H_n = \mathbb{Z}$ là hạt nhân của $D_n$, và $D_n = 0$. Vì cùng lý do đó, $D_1 = 0$: có một 0-quai, và $H_0 = \mathbb{Z}$.

   Nếu $\lambda$ khác $1$ và khác $n$ thì $D_\lambda$ chỉ có thể khác $0$ khi $\{ \lambda - 1, \lambda \} = \{ p, q \}$. Khi đó mặt cầu đai của quai chỉ số $\lambda - 1$ và mặt cầu dán của quai kia không gặp nhau. Chẳng hạn, cho $q = p + 1$. Mặt cầu đai của $p$-quai nằm trong $\operatorname{int} D_+^p \times \partial D_-^q$, và mặt cầu dán của $q$-quai nằm trong $D_-^p \times \partial D_-^q$. Khi $p = q + 1$, hãy đổi chỗ hai nhân tử.

   Vậy đồng điều là tự do, với một phần tử sinh trong mỗi bậc $0$, $p$, $q$ và $p + q$. Khi $p = q$, điều này có nghĩa là ta được $\mathbb{Z}^2$ trong bậc $p$.
:::

::: solution exr:hndl-torus-slope
1. Gọi $S$ là đường cong đã cho. Các số $p$ và $q$ nguyên tố cùng nhau, nên $(p, q)$ là một cột của một ma trận trong $\mathrm{GL}_2(\mathbb{Z})$. Ma trận này cho một vi phôi của mặt xuyến biến $S^1 \times 1$ thành $S$. Vậy khi cắt mặt xuyến dọc theo $S$, ta được một hình vành khăn. Quai chỉ số $2$ đậy kín hai đầu của hình vành khăn này bằng hai đĩa, nên $\partial W$ là một mặt cầu.
2. Đa tạp $W$ có một 0-quai, một 1-quai và một 2-quai. Theo @thm:svk-attach-cell, $\pi_1(W) = \mathbb{Z}/p$. Khi $p = 0$, nhóm này là $\mathbb{Z}$. Các ma trận là $D_1 = (0)$ và $D_2 = (p)$. Vậy $H_2(W) = 0$ khi $p \geq 1$ và $H_2(W) = \mathbb{Z}$ khi $p = 0$.
3. Dán một 3-quai vào mặt cầu $\partial W$. Quai chỉ số $2$ và quai chỉ số $3$ hợp thành một xuyến đặc thứ hai có kinh tuyến là $S$. Theo @ex:hndl-lens-matrices, đa tạp đóng này là $S^3$ khi $p = 1$ và là không gian thấu kính $L(p, q)$ khi $p \geq 2$. Khi $p = 0$, đường cong $S$ là một kinh tuyến của $V$, và theo @ex:tubn-solid-tori ta được $S^2 \times S^1$. Vậy $W$ là đa tạp đóng này bỏ đi một quả cầu mở. Với $S^3$, phần còn lại là một quả cầu, theo nhận xét sau @cor:tubn-disc-complement.
:::

::: solution exr:hndl-surface-one-disc
Lấy một phân tích của mặt thành các đĩa, các dải và các nắp. Gọi $\Gamma$ là đồ thị có một đỉnh cho mỗi đĩa và một cạnh cho mỗi dải.

*Đồ thị liên thông.* Mỗi nắp được dán dọc theo một đường tròn, nên khi bỏ các nắp đi, mặt vẫn liên thông. Hợp của các đĩa và các dải liên thông khi và chỉ khi $\Gamma$ liên thông.

*Một bước.* Nếu có từ hai đĩa trở lên thì có một dải $h$ nối hai đĩa khác nhau $D_1$ và $D_2$, vì $\Gamma$ liên thông. Hãy vẽ chúng ra: $D_1 \cup h \cup D_2$ lại là một đĩa. Các đầu của mọi dải khác nằm trên biên của đĩa mới này, và các nắp giữ nguyên. Ta đã bớt đi một đĩa và một dải, và đồ thị vẫn liên thông. Sau hữu hạn bước chỉ còn một đĩa.

*Nhìn từ trên xuống.* Bây giờ hãy đọc hình vẽ theo chiều ngược lại. Các nắp là các đĩa, các dải vẫn là các dải, và đĩa là một nắp. Theo cùng các bước đó, số nắp giảm xuống còn một. Mỗi bước bỏ đi một nắp và một dải, và số đĩa không đổi.
:::

::: solution exr:hndl-simply-connected
1. Nếu $\pi_1(\Sigma)$ tầm thường thì $H_1(\Sigma) = 0$. Giả sử $\Sigma$ là một đĩa với $k \geq 1$ dải và một nắp. Khi đó $D_1 = 0$, và $D_2$ có một cột với $k$ phần tử. Khi $k \geq 2$, nhóm $H_1 = \mathbb{Z}^k / D_2\mathbb{Z}$ vô hạn. Khi $k = 1$, dải bị xoắn, vì một nắp đậy kín được mặt. Vậy $H_1 = \mathbb{Z}/2$. Do đó $k = 0$, và $\Sigma$ là $S^2$. Trong danh sách @eq:hndl-surface-list, mọi mặt khác đều có $k \geq 1$.
2. Theo @prop:hndl-one-zero-handle với $V = \emptyset$ và $V' = \partial F$, mặt $F$ có một phân tích với một 0-quai và không có 2-quai nào. Gọi $c$ là số 1-quai. Theo @lem:hndl-core, $F$ có kiểu đồng luân của một đồ thị với một đỉnh và $c$ cạnh, nên $\pi_1(F)$ là nhóm tự do với $c$ phần tử sinh. Nhóm này tầm thường, nên $c = 0$. Do đó $F$ là một 0-quai, tức là một đĩa.
:::

::: solution exr:hndl-boundary-sum
Đặt $X = W \natural W'$. Các tập $\operatorname{int} W$ và $\operatorname{int} W'$ là các tập mở rời nhau của $\operatorname{int} X$. Phép mở rộng bằng không của các lớp có giá compact cho các ánh xạ
$$ e \colon H^{2k}(W, \partial W) \to H^{2k}(X, \partial X) , \qquad e' \colon H^{2k}(W', \partial W') \to H^{2k}(X, \partial X) . $$

*Hai ánh xạ này cho một cơ sở.* Theo tính tự nhiên của tích cap, $D(e(a)) = i_*D(a)$ với phép bao hàm $i \colon W \to X$, và điều tương tự đúng với $e'$. Sai khác một đồng luân, $X$ là $W$ và $W'$ cùng với một cung nối chúng. Vậy $H_{2k}(X) = H_{2k}(W) \oplus H_{2k}(W')$. Vì $D$ là một đẳng cấu trong trường hợp của cả ba đa tạp, ánh xạ $e \oplus e'$ là một đẳng cấu.

*Các tích.* Ta có $e(a) \smile e(b) = e(a \smile b)$, và $e$ giữ nguyên giá trị trên lớp của định hướng. Vậy $Q_X(e(a), e(b)) = Q_W(a, b)$. Các lớp $e(a)$ và $e'(a')$ có giá rời nhau, và tích của chúng bằng $0$. Vậy $Q_X = Q_W \oplus Q_{W'}$. Trên $\mathbb{R}$, hãy chọn một ma trận đường chéo cho mỗi dạng trong hai dạng này rồi đếm các dấu: $\sigma(X) = \sigma(W) + \sigma(W')$.

*Vòng móc.* Đặt $L$ và $L'$ vào hai quả cầu rời nhau của $S^3$, với các khung pháp như cũ. Quai chỉ số $0$ là $D^4 = D^4 \natural D^4$, và các quai của $L$ và của $L'$ được gắn vào các phần khác nhau. Vậy vòng móc này cho $W_L \natural W_{L'}$.
:::

::: solution exr:hndl-free-group
1. Theo @lem:hndl-core, $W$ có kiểu đồng luân của một quả cầu với $g$ cung. Hãy co quả cầu thành một điểm. Ta được một bó gồm $g$ đường tròn, và nhóm cơ bản của bó này là nhóm tự do với $g$ phần tử sinh (@prop:svk-wedge).
2. Nhóm $\pi_1(T^2 \times [0, 1]) = \mathbb{Z}^2$ giao hoán và không cyclic. Một nhóm tự do chỉ giao hoán khi nó có nhiều nhất một phần tử sinh, và khi đó nó là nhóm cyclic. Vậy mặt xuyến dày bị loại. Với một 3-đa tạp đóng $M$, nhóm $H_3(M; \mathbb{Z}/2)$ khác $0$. Nếu $M$ có kiểu đồng luân của một đồ thị thì nhóm này bằng $0$.
:::

::: solution exr:hndl-lens-sum
1. Gọi $W$ là $L(p, q)$ bỏ đi một quả cầu mở, và gọi $W'$ là đa tạp nhận được từ $L(p', q')$ theo cùng cách đó. Lấy các phân tích của chúng với các quai chỉ số $0$, $1$, $2$ trong @exr:hndl-torus-slope. Tổng liên thông là $M = W \cup (S^2 \times [0, 1]) \cup W'$.

   Cắt mặt cầu thành hai đĩa, $S^2 = D_- \cup D_+$. Phần $D_- \times [0, 1]$ là một 1-quai nối $W$ với $W'$. Phần $D_+ \times [0, 1]$ là một quả cầu được gắn dọc theo toàn bộ biên của nó, tức là một 3-quai. Hai 0-quai và 1-quai nối chúng tạo thành một quả cầu (@ex:hndl-ball-pair). Các quai của $W$ và các quai của $W'$ được gắn vào các phần khác nhau của biên quả cầu này.

   Vậy ta có một 0-quai, hai quai chỉ số $1$, hai quai chỉ số $2$ và một 3-quai. Đường tròn dán của mỗi 2-quai chỉ chạy qua 1-quai thuộc cùng phần với nó. Do đó
   $$ D_1 = 0 , \qquad D_2 = \begin{pmatrix} p & 0 \\ 0 & p' \end{pmatrix} , \qquad D_3 = 0 , $$
   trong đó $D_3 = 0$ vì $M$ đóng và có định hướng. Các nhóm đồng điều lần lượt là $\mathbb{Z}$, $\mathbb{Z}/p \oplus \mathbb{Z}/p'$, $0$, $\mathbb{Z}$.

2. Gọi $h_1, h_2$ là các 2-quai và $g_1, g_2$ là các 1-quai. Sau đây là một danh sách như thế, và phần kiểm thử `TestSum` trong `examples/G9/handles` thực hiện lại danh sách này:

   | Phép trượt | Số lần | Ma trận sau phép trượt |
   | --- | --- | --- |
   | $h_2$ qua $h_1$ | $1$ | $\begin{pmatrix} 2 & 2 \\ 0 & 3 \end{pmatrix}$ |
   | $g_1$ qua $g_2$ | $1$ | $\begin{pmatrix} 2 & 2 \\ -2 & 1 \end{pmatrix}$ |
   | $h_1$ qua $h_2$ | $2$ | $\begin{pmatrix} 6 & 2 \\ 0 & 1 \end{pmatrix}$ |
   | $g_2$ qua $g_1$ | $2$ | $\begin{pmatrix} 6 & 0 \\ 0 & 1 \end{pmatrix}$ |

   Vậy $H_1(M) = \mathbb{Z}/6$, và $M$ và $L(6, 1)$ có cùng đồng điều.

3. Không. Theo @thm:svk-attach-cell, $\pi_1(M)$ có hai phần tử sinh $a$, $b$ và các hệ thức $a^2 = b^3 = 1$. Quy tắc $a \mapsto (1\,2)$, $b \mapsto (1\,2\,3)$ xác định một toàn cấu lên nhóm đối xứng $S_3$. Vậy $\pi_1(M)$ không giao hoán, còn $\pi_1(L(6, 1)) = \mathbb{Z}/6$ thì giao hoán.
:::

::: solution exr:hndl-heegaard-genus
1. Lấy phân tích và các phần $H_1$ và $H_2$ trong chứng minh của @prop:hndl-heegaard, với $g$ quai chỉ số $1$ và $g'$ quai chỉ số $2$. Theo @eq:hndl-euler-boundary với $n = 3$,
   $$ \chi(\Sigma) = 2\chi(H_1) = 2(1 - g) , \qquad \chi(\Sigma) = 2\chi(H_2) = 2(1 - g') . $$
   Vậy $g = g'$ và $\chi(M) = 1 - g + g' - 1 = 0$. Phép đếm này không dùng định hướng nào.

2. Khối quai $H_2$, nhìn từ $\Sigma$, gồm các quai chỉ số $2$ và chỉ số $3$. Vậy sai khác một đồng luân, $M$ nhận được từ $H_1$ bằng cách gắn các ô có số chiều $2$ và $3$. Theo @thm:svk-attach-cell và @prop:svk-higher-cells, $\pi_1(M)$ là một thương của $\pi_1(H_1)$, một nhóm tự do với $g$ phần tử sinh (@exr:hndl-free-group). Vậy ảnh của các phần tử sinh này sinh ra $\pi_1(M)$. Với $T^3$, nhóm này là $\mathbb{Z}^3$, và ít hơn ba phần tử thì không thể sinh ra nhóm thương $(\mathbb{Z}/2)^3$ của nó.

3. Trên $T^3 = \mathbb{R}^3/\mathbb{Z}^3$, lấy $f(x, y, z) = \cos 2\pi x + \cos 2\pi y + \cos 2\pi z$. Các điểm tới hạn là các điểm có mọi tọa độ thuộc $\{ 0, \frac12 \}$. Các điểm này không suy biến, và chỉ số là số các tọa độ bằng $0$. Vậy có một điểm chỉ số $0$ với giá trị $-3$, ba điểm chỉ số $1$ với giá trị $-1$, ba điểm chỉ số $2$ với giá trị $1$, và một điểm chỉ số $3$ với giá trị $3$. Theo @thm:hndl-morse, tập $\{ f \leq 0 \}$ là một quả cầu với ba 1-quai, và tập này định hướng được. Vậy đó là $V_3$ theo @ex:hndl-solid. Phép tịnh tiến theo $(\frac12, \frac12, \frac12)$ đổi dấu của $f$ và biến tập này thành $\{ f \geq 0 \}$. Vậy mặt $f = 0$ cho một phép tách có giống $3$.
:::

::: solution exr:hndl-hopf-attaching
1. Quả cầu nhỏ là $\{ |z_0|^2 + |z_1|^2 < \delta |z_2|^2 \}$. Trên $W$, cặp $(z_0, z_1)$ khác $0$. Vậy $([z_0, z_1, z_2], t) \mapsto [z_0, z_1, (1 - t)z_2]$ là một phép co rút biến dạng của $W$ lên đường thẳng $z_2 = 0$. Quai chỉ số $4$ là quả cầu với các tọa độ $(z_0/z_2, z_1/z_2)$, và biên của quả cầu này là một mặt cầu $S^3$ quanh $0$. Phép co rút biến điểm $(z_0, z_1)$ của mặt cầu này thành $[z_0, z_1]$.
2. Ta có $\varphi_1(z, y) = z \cdot (\sqrt{1 - r^2|y|^2}, \, ry)$. Vậy với $y$ cố định, đường cong này là một quỹ đạo của phép nhân với các số $z \in S^1$, và trên đó $h$ có giá trị không đổi $[\sqrt{1 - r^2|y|^2}, \, ry]$. Các thớ $y = 0$ và $y = 1$ có số móc nối $1$ theo @ex:hndl-unknot-framings. Các cặp có thứ tự gồm hai điểm khác nhau của $\mathbb{C}P^1$ tạo thành một không gian liên thông. Nếu một cặp như thế di chuyển dọc theo một đường thì hai thớ di chuyển mà không gặp nhau, và số móc nối không đổi. Vậy mọi cặp thớ đều móc vào nhau một lần.
3. Tạm giả sử $h$ đồng luân với một ánh xạ hằng. Khi đó $h$ mở rộng được thành một ánh xạ $D^4 \to \mathbb{C}P^1$. Cùng với phép co rút $W \to \mathbb{C}P^1$, ánh xạ này cho một phép co rút $r \colon \mathbb{C}P^2 \to \mathbb{C}P^1$. Gọi $x$ là một phần tử sinh của $H^2(\mathbb{C}P^2)$ và $x'$ là hạn chế của $x$ trên $\mathbb{C}P^1$. Ánh xạ hạn chế $H^2(\mathbb{C}P^2) \to H^2(\mathbb{C}P^1)$ là một đẳng cấu, vì $\mathbb{C}P^2$ chỉ có thêm một ô, với số chiều $4$. Vậy $x = r^*x'$ và $x \smile x = r^*(x' \smile x') = 0$, vì $H^4(\mathbb{C}P^1) = 0$. Nhưng $x \smile x$ sinh ra $H^4(\mathbb{C}P^2)$ (@thm:cup-projective). Đây là một mâu thuẫn.
:::

::: solution exr:hndl-surgery-product
1. Quả cầu $D^{p+q+1}$ là $D^{p+1} \times D^q$ với góc đã được làm tròn (@ex:tubn-disc-product). Vậy
   $$ S^{p+q} = (S^p \times D^q) \cup (D^{p+1} \times S^{q-1}) , $$
   và phần thứ nhất là ống chuẩn của $S^p$. Phẫu thuật bỏ phần này đi và dán vào một bản sao thứ hai của $D^{p+1} \times S^{q-1}$ dọc theo $S^p \times S^{q-1}$ bằng ánh xạ đồng nhất. Hai bản sao của $D^{p+1}$, được dán bằng ánh xạ đồng nhất của $S^p$, là $S^{p+1}$. Kết quả là $S^{p+1} \times S^{q-1}$.
2. Quả cầu $D^{p+1} \times D^q$ nhận thêm quai $D^{p+1} \times D^q$ dọc theo $S^p \times D^q$, bằng ánh xạ đồng nhất. Kết quả là $S^{p+1} \times D^q$, và biên của nó là đa tạp trong phần 1.
3. Bây giờ, với $x \in S^p$ và $y \in S^{q-1}$, điểm $(x, y)$ của phần mới được dán vào điểm $(x, A(x)y)$ của phần cũ. Các phép chiếu của hai phần lên $D^{p+1}$ trùng nhau trên $S^p \times S^{q-1}$, nên chúng cho một ánh xạ vào $D^{p+1} \cup D^{p+1} = S^{p+1}$. Mở rộng $A$ lên một vành cổ của $S^p$ bằng cách lấy giá trị $A(x)$ trên mỗi bán kính. Khi đó hai phần là các tầm thường hóa trên hai đĩa, và phép chuyển giữa chúng là $(x, y) \mapsto (x, A(x)y)$. Vậy đây là một phân thớ với thớ $S^{q-1}$. Đây là phân thớ cầu của phân thớ vectơ trên $S^{p+1}$ có hàm dán $A$.
:::

::: solution exr:hndl-unimodular
1. Giả sử $Q$ có $c$ hàng. Bắt đầu với $c$ nút tầm thường trong các quả cầu rời nhau. Ta sẽ thay đổi $\operatorname{lk}(K_i, K_j)$ một lượng $\pm 1$ mà không làm thay đổi các số móc nối khác. Lấy một đường tròn nhỏ $\mu$ quanh $K_i$, với một trong hai định hướng. Đường tròn này là biên của một đĩa nhỏ gặp $K_i$ một lần và không gặp nút nào khác. Nối $K_j$ với $\mu$ bằng một dải mỏng tránh phần còn lại của vòng móc và phù hợp với các định hướng. Trong phần bù của các nút khác, nút mới $K_j'$ đồng điều với $K_j + \mu$. Vậy $\operatorname{lk}(K_i, K_j)$ thay đổi một lượng $\operatorname{lk}(K_i, \mu) = \pm 1$, và $\operatorname{lk}(K_k, K_j)$ giữ nguyên khi $k \neq i$. Sau hữu hạn bước, mọi số móc nối đều đúng như mong muốn. Cuối cùng, hãy cho $K_i$ khung pháp $q_{ii}$. Theo phần 3 của @prop:hndl-isotopy, mọi số nguyên đều có thể là một khung pháp.
2. Theo phần 3 của @prop:hndl-linking-matrix, điều kiện là $\det Q = \pm 1$. Với hai hàng,
   $$ Q = \begin{pmatrix} a & k \\ k & b \end{pmatrix} , \qquad ab = k^2 + 1 \ \text{ hoặc } \ ab = k^2 - 1 . $$
   Vậy hãy chọn một số nguyên $k$ và một ước $a$, dương hoặc âm, của một trong hai số này, rồi lấy $b$ là thương. Khi $k = \pm 1$, số thứ hai bằng $0$. Khi đó một trong hai số $a$, $b$ bằng $0$ và số kia là một số nguyên bất kỳ.
3. Ma trận là $\begin{pmatrix} n_1 & 1 \\ 1 & n_2 \end{pmatrix}$. Ma trận này có một phần tử bằng $1$, nên phần tử đầu tiên của dạng chuẩn là $1$ và đối hạt nhân là nhóm cyclic có cấp $|n_1n_2 - 1|$. Các khung pháp $n_1 = 1$ và $n_2 = m + 1$ cho cấp $m$, với mọi $m \geq 1$.
:::

::: solution exr:hndl-poincare-sphere
*Kế hoạch.* Các nhánh của đồ thị nằm trong các ống quanh ba đường tròn song song với nhau. Phẫu thuật trên nút ở giữa giữ nguyên cấu trúc tích với một đường tròn ở phần nằm ngoài các ống. Phẫu thuật trên một nhánh biến ống thành một xuyến đặc mới.

*Một công cụ.* Cho $F$ là một mặt compact liên thông có định hướng với ít nhất hai đường tròn biên, và cho $B$ là một trong các đường tròn này. Dán một xuyến đặc vào $F \times S^1$ dọc theo $B \times S^1$ sao cho kinh tuyến của xuyến đặc gặp mỗi đường tròn $x \times S^1$ với $x \in B$ đúng một lần. Khi đó kết quả là $\hat{F} \times S^1$ với $\hat{F} = F \cup_B D^2$, qua một vi phôi tương thích với các đường tròn $x \times S^1$. Để chứng minh, hãy chọn tọa độ $\theta$ trên $B$ sao cho, sai khác một phép đẳng luân, kinh tuyến là $s = m\theta$ với một số nguyên $m$. Nối $B$ với một đường tròn biên khác bằng một cung trong $F$. Cho $u \colon F \to S^1$ là một ánh xạ trơn quay đúng một vòng quanh đường tròn khi đi ngang qua một dải mỏng dọc theo cung này, và là hằng ở ngoài dải. Với một chiều quay thích hợp, bậc của $u$ trên $B$ là $1$. Vi phôi $(x, s) \mapsto (x, s - m u(x))$ của $F \times S^1$, viết theo phép cộng, làm cho kinh tuyến đẳng luân với $B \times 0$. Bây giờ xuyến đặc là $D^2 \times S^1$ với cùng nhân tử thứ hai.

*Nút ở giữa.* Gọi $K_0$ là nút của đỉnh ở giữa. Phần còn lại của $S^3$ sau khi bỏ một ống nhỏ của $K_0$ là một xuyến đặc $D^2 \times S^1$. Các đường tròn $x \times S^1$ của xuyến đặc này là các kinh tuyến của $K_0$, và hai đường tròn bất kỳ như thế có số móc nối $0$, giống như các đường cong song song của $\varphi_0$ trong @ex:hndl-unknot-framings. Ba nút kề với $K_0$ trong vòng móc là các đường tròn $x_i \times S^1$ như thế. Các nút khác của nhánh $i$ nằm gần nút đầu tiên của nhánh. Vậy toàn bộ nhánh nằm trong $U_i = E_i \times S^1$, với các đĩa rời nhau $E_1, E_2, E_3 \subset D^2$.

Phẫu thuật trên $K_0$ dán vào một xuyến đặc có kinh tuyến là một đường cong song song của $K_0$ với khung pháp $2$. Kinh tuyến này gặp đường tròn $x \times S^1$ một lần. Theo công cụ trên với $F = D^2 \setminus \bigcup \operatorname{int} E_i$, kết quả là $P \times S^1$, trong đó $P$ là một mặt cầu bỏ đi ba đĩa mở. Vậy $M = (P \times S^1) \cup T_1 \cup T_2 \cup T_3$, trong đó $T_i$ nhận được từ $U_i$ bằng phẫu thuật trên nhánh $i$.

1. *$T_i$ là một xuyến đặc.* Giả sử nhánh gồm các nút $J_1, \dots, J_k$, trong đó $J_1$ là lõi của $U = U_i$. Ở ngoài một ống của $J_1$, xuyến đặc $U$ là $S^1 \times S^1 \times [0, 1]$. Nhân tử thứ nhất là kinh tuyến $m_1$ của $J_1$. Khi $k = 1$, đây chỉ là một vành cổ, và $T_i$ là xuyến đặc của phẫu thuật cùng với một vành cổ.

   Cho $k \geq 2$. Nút $J_2$ là một kinh tuyến của $J_1$, tức là một trong các đường tròn của nhân tử thứ nhất. Gọi $U'$ là một ống của nút này chứa $J_2, \dots, J_k$. Phần còn lại của $S^1 \times S^1 \times [0, 1]$ sau khi bỏ $U'$ là tích của một mặt cầu bỏ đi ba đĩa mở với đường tròn $m_1$. Xuyến đặc của phẫu thuật trên $J_1$ có một kinh tuyến chạy một lần dọc theo $J_1$. Vậy kinh tuyến này gặp $m_1$ một lần. Theo công cụ trên, kết quả là tích của một hình vành khăn với đường tròn, tức là một vành cổ của $\partial U'$. Vậy phẫu thuật trên $J_1, \dots, J_k$ trong $U$ cho cùng kết quả với phẫu thuật trên $J_2, \dots, J_k$ trong $U'$. Bằng quy nạp theo $k$, ta thấy kết quả này là một xuyến đặc.

   *Lớp của $t$.* Gọi $m_j$ là kinh tuyến của $J_j$, và đặt $m_0 = t$, kinh tuyến của $K_0$. Đồng điều của $U$ bỏ đi các nút $J_1, \dots, J_k$ là đồng điều của phần bù của vòng móc $K_0, J_1, \dots, J_k$ trong $S^3$. Nhóm này tự do với cơ sở $m_0, \dots, m_k$, và các hệ số của một đường cong là các số móc nối của nó với các nút này. Phẫu thuật trên $J_j$ làm cho lớp của đường cong song song của $J_j$ với khung pháp $2$ bằng $0$. Vậy $H_1(T_i)$ có các hệ thức
   $$ m_{j-1} + 2m_j + m_{j+1} = 0 , \qquad 1 \leq j \leq k , \quad m_{k+1} = 0 . $$
   Đi từ hệ thức cuối ngược lên, ta được $m_{k-1} = -2m_k$, $m_{k-2} = 3m_k$ và nói chung $m_{k-i} = (-1)^i (i + 1) m_k$. Vậy $m_k$ sinh ra $H_1(T_i) \cong \mathbb{Z}$, và $t = \pm (k + 1) m_k$. Các nhánh với $k = 1, 2, 4$ cho $\pm 2$, $\pm 3$ và $\pm 5$.

2. Cho $\gamma$ là một cung trong $P$ từ đường tròn biên của $T_1$ đến đường tròn biên của $T_2$, và cho $R = \gamma \times [-\delta, \delta]$ là một dải quanh cung này trong $P$. Chia đường tròn thành hai đoạn, $S^1 = J \cup J'$. Đặt
   $$ H_1 = T_1 \cup T_2 \cup (R \times J) . $$
   Phần cuối là một 1-quai $\gamma \times ([-\delta, \delta] \times J)$ nối hai xuyến đặc. Vậy $H_1$ là một khối quai có giống $2$ (@ex:hndl-ball-pair và @ex:hndl-solid).

   Phần còn lại là $H_2 = \bigl( (P \setminus R) \times S^1 \bigr) \cup T_3 \cup (R \times J')$. Nếu ta cắt $P$ dọc theo $\gamma$ thì còn lại một hình vành khăn quanh đường tròn biên thứ ba. Vậy hai phần đầu tạo thành $T_3$ cùng với một vành cổ, tức là một xuyến đặc. Phần $R \times J' = [-\delta, \delta] \times (\gamma \times J')$ được gắn vào xuyến đặc này dọc theo hai đầu $\pm \delta$. Đây là một 1-quai, và $H_2$ cũng là một khối quai có giống $2$. Sau khi các cạnh được làm tròn, $H_1$ và $H_2$ tạo thành một phép tách.

3. Gọi $c_1, c_2, c_3$ là các đường tròn biên của $P$, được nối với một điểm gốc và được định hướng sao cho $c_1c_2c_3 = 1$. Khi đó $\pi_1(P \times S^1)$ được sinh bởi $c_1$, $c_2$, $c_3$ và $t$, trong đó $t$ giao hoán với các phần tử sinh khác. Xuyến đặc $T_i$ thêm vào một hệ thức, là kinh tuyến $c_i^{\alpha_i} t^{\beta_i}$ của nó. Sai khác dấu, số $\alpha_i$ là số giao của kinh tuyến với $t$ trên mặt xuyến. Đây là số lần $t$ chạy dọc theo $T_i$, nên $\alpha_i = \pm 2, \pm 3, \pm 5$. Nếu ta đặt thêm $t = 1$ thì ta được một thương của $\pi_1(M)$:
   $$ \langle c_1, c_2, c_3 \mid c_1c_2c_3 = c_1^2 = c_2^3 = c_3^5 = 1 \rangle . $$
   Trong $A_5$, lấy $c_1 = (1\,2)(3\,4)$ và $c_2 = (2\,3\,5)$, và đọc các tích từ trái sang phải. Khi đó $c_1c_2 = (1\,3\,4\,5\,2)$ có cấp $5$, và $c_3 = (c_1c_2)^{-1}$ thỏa mãn mọi hệ thức. Cấp của nhóm con do các phần tử này sinh ra chia hết cho $2$, $3$ và $5$, nên cấp đó là $30$ hoặc $60$. Một nhóm con cấp $30$ sẽ là nhóm con chuẩn tắc, mà $A_5$ là nhóm đơn. Vậy các phần tử này sinh ra $A_5$.

   Do đó $\pi_1(M)$ không tầm thường, và $M$ không tương đương đồng luân với $S^3$. Theo @ex:hndl-e8, $M$ có đồng điều của $S^3$. Việc $\pi_1(M)$ có đúng $120$ phần tử được chứng minh trong [@gompfstipsicz1999].
:::

::: solution exr:hndl-random-links
1. Hàm `RandomLinks` trong `examples/G9/handles/links.go` tạo ra các ma trận và dùng `Smith`. Nhóm hữu hạn nếu dạng chuẩn có bốn phần tử khác không, và nhóm tầm thường nếu cả bốn phần tử này đều bằng $1$. Với $100$ ma trận, phần kiểm thử so sánh tích của bốn phần tử với giá trị tuyệt đối của `Determinant`, là hàm dùng một phương pháp khác. Hai giá trị luôn bằng nhau.
2. Bảng sau cho thấy một lần chạy với hạt giống $2026$ và $100$ ma trận cho mỗi $s$.

   | $s$ | hữu hạn | tầm thường |
   | --- | --- | --- |
   | $1$ | $69$ | $25$ |
   | $3$ | $97$ | $4$ |
   | $100$ | $100$ | $0$ |

   Khi $s = 1$, có $3^{10} = 59049$ ma trận. Hàm `AllLinks` duyệt qua tất cả các ma trận này. Hàm này tìm thấy $44868$ nhóm hữu hạn và $16700$ nhóm tầm thường, nên các tỉ lệ chính xác là $0.760$ và $0.283$. Các số đếm $69$ và $25$ lệch không quá hai độ lệch chuẩn, và các độ lệch chuẩn này vào khoảng $4.3$ và $4.5$.

   Khi $s$ lớn, định thức là một số nguyên có cỡ $s^4$, và hiếm khi nhận một giá trị cố định như $0$, $1$ hoặc $-1$. Vậy ta dự đoán rằng hầu hết các nhóm đều hữu hạn và hầu như không có nhóm nào tầm thường.
:::

::: solution exr:hndl-lean-matrices
Sự kiện thứ nhất dùng ma trận nghịch đảo, có các phần tử là số nguyên vì định thức là một phần tử khả nghịch. Với sự kiện thứ hai, `step` nói rằng số chiều của mỗi không gian bằng số chiều của ảnh của ánh xạ xuất phát từ không gian đó, cộng với số chiều của đồng điều, cộng với số chiều của ảnh của ánh xạ đứng trước. Trong tổng đan dấu, các số chiều của các ảnh triệt tiêu nhau.

```lean
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Field.Rat
import Mathlib.Tactic.Ring

open Module

example {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ) (h : A.det = 1 ∨ A.det = -1)
    (v : Fin n → ℤ) : ∃ w, A.mulVec w = v := by
  have hu : IsUnit A.det := Int.isUnit_iff.mpr h
  exact ⟨A⁻¹.mulVec v, by
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hu, Matrix.one_mulVec]⟩

/-- The dimension of the homology at `B` for `A → B → C`. -/
noncomputable def homologyDim {A B C : Type} [AddCommGroup A] [Module ℚ A]
    [AddCommGroup B] [Module ℚ B] [AddCommGroup C] [Module ℚ C]
    (f : A →ₗ[ℚ] B) (g : B →ₗ[ℚ] C) : ℕ :=
  finrank ℚ (LinearMap.ker g ⧸ (LinearMap.range f).submoduleOf (LinearMap.ker g))

example (C : ℕ → Type) [∀ k, AddCommGroup (C k)] [∀ k, Module ℚ (C k)]
    [∀ k, FiniteDimensional ℚ (C k)] (d : ∀ k, C (k + 1) →ₗ[ℚ] C k)
    (hd : ∀ k, d k ∘ₗ d (k + 1) = 0) (n : ℕ) (h0 : d 0 = 0) (hn : d (n + 1) = 0) :
    ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (n + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) := by
  have step : ∀ k, (finrank ℚ (C (k + 1)) : ℤ) = finrank ℚ (LinearMap.range (d k)) +
      homologyDim (d (k + 1)) (d k) + finrank ℚ (LinearMap.range (d (k + 1))) := by
    intro k
    have hle : LinearMap.range (d (k + 1)) ≤ LinearMap.ker (d k) :=
      LinearMap.range_le_ker_iff.mpr (hd k)
    have h1 := LinearMap.finrank_range_add_finrank_ker (d k)
    have h2 := Submodule.finrank_quotient_add_finrank
      ((LinearMap.range (d (k + 1))).submoduleOf (LinearMap.ker (d k)))
    have h3 := (Submodule.submoduleOfEquivOfLe hle).finrank_eq
    unfold homologyDim
    omega
  have sums : ∀ m, ∑ k ∈ Finset.range (m + 1), (-1 : ℤ) ^ k * finrank ℚ (C (k + 1)) =
      ∑ k ∈ Finset.range (m + 1), (-1 : ℤ) ^ k * homologyDim (d (k + 1)) (d k) +
      (-1) ^ m * finrank ℚ (LinearMap.range (d (m + 1))) := by
    intro m
    induction m with
    | zero => simp [step 0, h0]
    | succ m ih =>
      rw [Finset.sum_range_succ, ih, Finset.sum_range_succ _ (m + 1), step (m + 1), pow_succ]
      ring
  rw [sums n, hn]
  simp
```
:::
