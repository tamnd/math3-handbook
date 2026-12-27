---
title: "Các số chiều 3 và 4"
source: content/G9-differential-topology/07-handle-decompositions/08-hndl-low.md
source_hash: "02070adc"
translator: agent
reviewed_by: ""
---

Trong số chiều $3$, một phân tích quai là một hình vẽ gồm các đường cong trên một mặt. Trong số chiều $4$, nó là một hình vẽ của một vòng móc trong không gian có kèm các số nguyên. Mục này đọc đồng điều và dạng giao từ các hình vẽ như thế.

## Hai khối quai

Khối quai $V_g$ là một quả cầu với $g$ quai chỉ số $1$ (@ex:hndl-solid). Biên của khối quai này là mặt có giống $g$.

::: definition def:hndl-heegaard (Phép tách Heegaard) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $M$ là một 3-đa tạp đóng liên thông có định hướng. Một **phép tách Heegaard** của $M$ có giống $g$ là một mặt đóng $\Sigma \subset M$ chia $M$ thành hai khối quai có giống $g$ với biên chung $\Sigma$.
:::

::: proposition prop:hndl-heegaard (Phép tách Heegaard tồn tại) {lean="none: Mathlib không có hàm Morse"}
Mỗi 3-đa tạp đóng liên thông có định hướng có một phép tách Heegaard.
:::

::: proof
Lấy một phân tích với một 0-quai và một 3-quai, xếp theo thứ tự của chỉ số (@prop:hndl-one-zero-handle). Đặt $H_1 = W_{(1)}$, tức là 0-quai với tất cả $g$ quai chỉ số $1$. Khối này định hướng được, vì $M$ định hướng được. Vậy $H_1 \cong V_g$ theo @ex:hndl-solid. Gọi $H_2$ là phần còn lại, gồm các 2-quai và 3-quai. Trong phân tích đối ngẫu (@prop:hndl-dual), đây là một 0-quai với $g'$ quai chỉ số $1$. Vậy $H_2 \cong V_{g'}$. Cả hai khối có cùng biên $\Sigma$, và $\chi(\Sigma) = 2 - 2g = 2 - 2g'$. Do đó $g = g'$.
:::

Hai tập đường cong trên $\Sigma$ mô tả phép tách này: các đường tròn đai của các 1-quai, là biên của các đĩa trong $H_1$, và các đường tròn dán của các 2-quai, là biên của các đĩa trong $H_2$. Khi $g = 1$, đây là hai đường cong trên một mặt xuyến, như trong @fig:hndl-heegaard.

::: figure fig:hndl-heegaard {fig=g9-hndl-heegaard width=0.85}
Một phép tách có giống $1$. Hình vuông là mặt xuyến $\Sigma$, với các cạnh đối diện được đồng nhất với nhau. Đường thẳng đứng là đường tròn đai $B$ của 1-quai. Đường cong kia là đường tròn dán $S$ của 2-quai ứng với không gian thấu kính $L(5, 2)$. Hai đường cong này gặp nhau tại năm điểm.
:::

::: example ex:hndl-genus-one (Giống $1$)
Theo @ex:tubn-solid-tori, hai xuyến đặc cho $S^3$, $S^2 \times S^1$ hoặc một không gian thấu kính $L(p, q)$ với $p \geq 2$. Sai khác dấu, $D_2 = (1)$ với $S^3$, $D_2 = (0)$ với $S^2 \times S^1$, và $D_2 = (p)$ với $L(p, q)$. Đây là số điểm của $S \cap B$ trong @fig:hndl-heegaard, trong đó mọi dấu đều bằng nhau. Một cặp chuẩn có các chỉ số $1$ và $2$ làm tăng giống của mỗi phép tách thêm $1$ (@prop:hndl-standard-pair).
:::

## Phẫu thuật

Một quai làm thay đổi biên. Mô tả thay đổi này mà không cần đến đa tạp ở phía dưới là điều có ích.

::: definition def:hndl-surgery (Phẫu thuật trên một mặt cầu) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $M$ là một $m$-đa tạp không có biên, $0 \leq \lambda \leq m + 1$, và cho $\varphi \colon S^{\lambda-1} \times D^{m-\lambda+1} \to M$ là một phép nhúng. Đa tạp
$$ M_\varphi = \bigl( M \setminus \varphi(S^{\lambda-1} \times \operatorname{int} D^{m-\lambda+1}) \bigr) \cup_{\varphi} \bigl( D^\lambda \times S^{m-\lambda} \bigr) , $$ {#eq:hndl-surgery}
được dán dọc theo $S^{\lambda-1} \times S^{m-\lambda}$, nhận được từ $M$ bằng **phẫu thuật trên một mặt cầu** có số chiều $\lambda - 1$. **Vết của phẫu thuật** là $(m+1)$-đa tạp $M \times [0, 1] \cup_\varphi (D^\lambda \times D^{m+1-\lambda})$ với quai nằm trên $M \times 1$.
:::

Vậy một ống bị bỏ đi, và một ống có cùng biên được đưa vào. Khi $\lambda = 0$, một mặt cầu mới $S^m$ xuất hiện bên cạnh $M$, và khi $\lambda = m + 1$, một mặt cầu $S^m$ biến mất. Khi $m = 2$ và $\lambda = 1$, hai đĩa của một mặt được thay bằng một cái ống.

::: proposition prop:hndl-trace (Vết của phẫu thuật) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $M$ và $M'$ là các $m$-đa tạp đóng.

1. Vết của một phẫu thuật từ $M$ đến $M_\varphi$ có biên $M \sqcup M_\varphi$. Nó có một hàm Morse có đúng một điểm tới hạn, với chỉ số $\lambda$, và hàm này là hằng trên $M$ và trên $M_\varphi$.
2. Phẫu thuật trên mặt cầu đai $0 \times S^{m-\lambda} \subset M_\varphi$ với ống $D^\lambda \times S^{m-\lambda}$ của nó cho lại $M$. Vết của phẫu thuật này là vết của phẫu thuật ban đầu, được lật ngược.
3. Có một đa tạp compact $W$ với $\partial W \cong M \sqcup M'$ khi và chỉ khi, sai khác một vi phôi, $M'$ nhận được từ $M$ bằng hữu hạn phẫu thuật.
4. Cho $M$ có định hướng. Khi $\lambda \neq 1$, vết có một định hướng là định hướng tích trên $M \times [0, 1]$. Khi $\lambda = 1$, điều này đúng khi và chỉ khi $\varphi$ bảo toàn định hướng trên một trong hai đĩa $\pm 1 \times D^m$ và đảo ngược định hướng trên đĩa kia.
:::

::: proof
*Phần 1.* Biên trên là $M_\varphi$ theo phần 1 của @lem:hndl-side, với các vành cổ tại mép như trong @prop:tubn-gluing. Hàm cần tìm là hàm của @prop:hndl-function cho một quai.

*Phần 2.* Theo @prop:hndl-dual, vết cũng là một vành cổ của $M_\varphi$ với một quai chỉ số $m + 1 - \lambda$. Mặt cầu dán của quai này là mặt cầu đai, và ánh xạ dán của nó là phép bao hàm của $D^\lambda \times S^{m-\lambda}$. Phần 1, áp dụng cho quai này, nói rằng đầu kia, tức là $M$, nhận được từ $M_\varphi$ bằng phẫu thuật này.

*Phần 3.* Nếu có các phẫu thuật thì hãy đặt các vết của chúng chồng lên nhau (@prop:tubn-gluing). Nếu cho trước $W$, hãy lấy một phân tích quai tương đối với $M$ (@cor:hndl-existence). Theo phần 1, mỗi quai làm thay đổi biên trên bằng một phẫu thuật. Ta bắt đầu với $M$ và kết thúc với $M'$.

*Phần 4.* Theo phần 5 của @lem:hndl-side, $\varphi$ phải đảo ngược định hướng của mặt bên của viên gạch. Khi $\lambda = 0$, không có mặt bên. Khi $\lambda \geq 2$, mặt bên liên thông, và một trong hai định hướng của viên gạch là định hướng cần tìm. Khi $\lambda = 1$, các định hướng biên của hai đĩa $\pm 1 \times D^m$ ngược nhau, dù ta chọn định hướng nào của viên gạch.
:::

::: example ex:hndl-surgery-sphere (Một phẫu thuật trên mặt cầu 3 chiều)
Lấy nút tầm thường trong $S^3$ với khung pháp $0$ và $\lambda = 2$. Phần còn lại $S^3 \setminus \varphi_0(S^1 \times \operatorname{int} D^2)$ là xuyến đặc quanh đường tròn $z_1 = 0$. Theo @eq:hndl-unknot-framing, các kinh tuyến của xuyến đặc này là các nút song song $\varphi_0(S^1 \times w)$ với $|w| = 1$. Phần mới $D^2 \times S^1$ có các kinh tuyến $S^1 \times w$, và $\varphi_0$ dán chúng vào các đường cong này. Theo @ex:tubn-solid-tori, kết quả là $S^2 \times S^1$.
:::

## Các vòng móc có khung pháp

Cho $L = K_1 \sqcup \dots \sqcup K_c$ là một vòng móc trong $S^3$, tức là một hợp rời của các nút, mỗi nút có một định hướng. Lấy một khung pháp cho mỗi $K_i$. Theo @eq:hndl-framing-number, khung pháp là một số nguyên $n_i = \operatorname{lk}(K_i, K_i')$. Gắn $c$ quai chỉ số $2$ vào $D^4$ dọc theo $L$ với các khung pháp này, và gọi kết quả là $W_L$. Đa tạp này định hướng được, và ta chọn định hướng mở rộng định hướng của $D^4 \subset \mathbb{C}^2$. Nó có một phân tích với một 0-quai và $c$ quai chỉ số $2$. Vậy $H_2(W_L) = \mathbb{Z}^c$ với cơ sở $e_i$ gồm các lõi có định hướng, và $H_1(W_L) = H_3(W_L) = 0$. Biên $\partial W_L$ là một 3-đa tạp đóng liên thông, và nó nhận được từ $S^3$ bằng $c$ phẫu thuật.

*Ma trận móc nối* của vòng móc có khung pháp này là ma trận đối xứng
$$ Q_L = (q_{ij}) , \qquad q_{ij} = \operatorname{lk}(K_i, K_j) \ \text{ khi } i \neq j , \qquad q_{ii} = n_i . $$ {#eq:hndl-linking-matrix}
@fig:hndl-link cho thấy một ví dụ. Hai công cụ nối ma trận này với dạng giao.

::: lemma lem:hndl-seifert (Một nút là biên của một mặt) {lean="none: Mathlib không có giá trị chính quy của ánh xạ giữa các đa tạp"}
Mỗi nút có định hướng $K \subset S^3$ là biên có định hướng của một mặt compact có định hướng $F \subset S^3$. Trên một ống nhỏ của $K$, mặt này là một hình vành khăn dọc theo một nút song song có số khung pháp $0$.
:::

::: proof
Nút này không đi qua một điểm nào đó của mặt cầu, nên ta làm việc trong $\mathbb{R}^3$. Tích phân của @eq:oint-gauss, chỉ lấy theo đường cong thứ hai $K$, cho một $1$-dạng $\omega$ trên $\mathbb{R}^3 \setminus K$ sao cho $\int_\gamma \omega = \operatorname{lk}(\gamma, K)$ với mọi đường cong đóng $\gamma$. Số móc nối là một bất biến đồng luân, nên $\omega$ là dạng đóng. Mọi chu kỳ của $\omega$ đều là số nguyên.

*Ở gần nút.* Lấy một ống $S^1 \times D^2$ của $K$ với các tọa độ $(z, y)$ và với một khung có số khung pháp $0$. Các chu kỳ của $\omega$ trên các đường cong $S^1 \times w_0$ và $z_0 \times S^1$ là $0$ và $\pm 1$. Hai đường cong này sinh ra nhóm đồng điều thứ nhất của $S^1 \times (D^2 \setminus 0)$. Vậy trên tập này $\omega = \pm \frac{1}{2\pi} d(\arg y) + dh$ với một hàm trơn $h$. Lấy một hàm trơn $\rho$ bằng $1$ ở gần $K$ và có giá nằm trong ống, rồi thay $\omega$ bằng $\omega - d(\rho h)$. Các chu kỳ giữ nguyên.

*Một ánh xạ vào đường tròn.* Cố định một điểm $x_0$. Vì các chu kỳ là số nguyên, $g(x) = \int_{x_0}^x \omega$ là một ánh xạ trơn được xác định tốt $\mathbb{R}^3 \setminus K \to \mathbb{R}/\mathbb{Z}$ với $dg = \omega$. Khi $|x|$ lớn, dạng này bị chặn bởi một bội của $|x|^{-2}$. Vậy $g$ có một giới hạn $g_\infty$ tại vô cực. Theo @thm:pou-sard, có một giá trị chính quy $c \neq g_\infty$. Đặt $F = g^{-1}(c) \cup K$. Tập này bị chặn và đóng. Ở ngoài $K$, nó là một mặt có định hướng không có biên, và ở gần $K$, nó là tập mà trên đó $\arg y$ có một giá trị cố định, cùng với $K$. Vậy $F$ là một mặt compact có định hướng với biên $\pm K$. Nếu dấu là $-1$, hãy đổi định hướng của $F$.
:::

::: lemma lem:hndl-form-count (Dạng giao đếm các giao điểm) {lean="none: Mathlib không có số giao của các đa tạp con"}
Cho $W$ là một $4k$-đa tạp compact có định hướng, $k \geq 1$, và cho $S, T \subset \operatorname{int} W$ là các đa tạp con đóng có định hướng có số chiều $2k$. Cho $a, b \in H^{2k}(W, \partial W)$ với $D(a) = [S]$ và $D(b) = [T]$ trong $H_{2k}(W)$. Khi đó $Q_W(a, b) = S \cdot T$.
:::

::: proof
Gọi $X$ là đa tạp nhân đôi của $W$ (@def:tubn-double), đóng và được định hướng sao cho $i \colon \operatorname{int} W \to X$ bảo toàn định hướng. Nếu $\partial W = \emptyset$, đặt $X = W$. Phép mở rộng bằng không là một ánh xạ $e \colon H^{2k}(W, \partial W) \cong H^{2k}_c(\operatorname{int} W) \to H^{2k}(X)$. Hạn chế của ánh xạ này trên $\operatorname{int} W$ là $j^*$, và theo tính tự nhiên của tích cap, $D_X(e(b)) = i_* D(b) = [T]$.

Ta làm việc trên $\mathbb{R}$ và dùng @thm:drc-de-rham. Gọi $\eta_T$ là dạng đối ngẫu của $T$ trong $X$. Theo @prop:oint-dual-form, $\langle \omega, [T] \rangle = \int_X \eta_T \wedge \omega = \langle \omega, D_X[\eta_T] \rangle$ với mọi $2k$-dạng đóng $\omega$. Vậy $D_X[\eta_T] = [T]$, và theo @thm:pdual-closed, $[\eta_T] = e(b)$ trong $H^{2k}(X; \mathbb{R})$. Theo phần 1 của @prop:hndl-radical và tính đối xứng của dạng giao,
$$ Q_W(a, b) = \langle j^*b, D(a) \rangle = \langle e(b), i_*[S] \rangle = \int_S \eta_T = S \cdot T , $$
trong đó bước cuối là @thm:oint-intersection-form.
:::

::: proposition prop:hndl-linking-matrix (Ma trận móc nối) {lean="none: Mathlib không có dạng giao của một đa tạp"}
Cho $L \subset S^3$ là một vòng móc có khung pháp với ma trận móc nối $Q_L$.

1. Trong cơ sở $D^{-1}(e_1), \dots, D^{-1}(e_c)$ của $H^2(W_L, \partial W_L)$, dạng giao của $W_L$ có ma trận $Q_L$.
2. Ta có $H_1(\partial W_L) \cong \mathbb{Z}^c / Q_L \mathbb{Z}^c$. Vậy nhóm này hữu hạn khi và chỉ khi $\det Q_L \neq 0$, và khi đó nó có $|\det Q_L|$ phần tử.
3. Biên $\partial W_L$ có đồng điều của $S^3$ khi và chỉ khi $\det Q_L = \pm 1$.
:::

::: proof
*Phần 1.* Gọi $\overline{F}_i$ là một mặt compact có định hướng trong $S^3$ với biên $K_i$ (@lem:hndl-seifert). Ta dựng một mặt đóng $\Sigma_i \subset W_L$ từ ba phần. Phần thứ nhất là lõi của quai $h_i$. Phần thứ hai là hình vành khăn gồm các điểm $rx$ trong $D^4$ với $x \in K_i$ và $r_i \leq r \leq 1$. Phần thứ ba là mặt $r_i \overline{F}_i$ trong mặt cầu bán kính $r_i < 1$. Ta làm tròn mặt thu được dọc theo mép $r_iK_i$. Hãy định hướng $\Sigma_i$ sao cho trên lõi, nó có định hướng của lõi. Khi đó $\Sigma_i$ có lớp $e_i$ trong $H_2(W_L) \cong H_2(W_L, D^4)$. Tại biên của lõi, vectơ hướng ra ngoài lõi hướng vào trong $D^4$. Vậy trên hình vành khăn, $(-\partial_r, \dot{K}_i)$ dương. Tại đầu kia của hình vành khăn, vectơ hướng ra ngoài là $-\partial_r$, nên ở đó, từ phía $\overline{F}_i$, mặt $\Sigma_i$ phải cảm sinh trên $r_iK_i$ định hướng ngược với định hướng biên của $\overline{F}_i$. Do đó trên phần thứ ba, $\Sigma_i$ có định hướng ngược với định hướng của $\overline{F}_i$.

Cho $i \neq j$ và chọn $r_i < r_j$. Hai lõi rời nhau, hai nút rời nhau, và mặt $r_i \overline{F}_i$ nằm sâu hơn toàn bộ $\Sigma_j$. Vậy $\Sigma_i$ và $\Sigma_j$ chỉ gặp nhau trong mặt cầu bán kính $r_j$, nơi hình vành khăn trên $K_i$ đi qua $r_j \overline{F}_j$. Ta có thể giả sử rằng $K_i$ hoành với $\overline{F}_j$. Tại một giao điểm, dấu là dấu của cơ sở
$$ \bigl( (-\partial_r, \dot{K}_i), \, -T\overline{F}_j \bigr) \ \sim \ \bigl( \partial_r, \dot{K}_i, T\overline{F}_j \bigr) , $$
trong đó hai dấu triệt tiêu nhau. Vì $S^3$ là biên của quả cầu, đây là dấu của $(\dot{K}_i, T\overline{F}_j)$ trong $S^3$. Dấu này bằng dấu của $(T\overline{F}_j, \dot{K}_i)$, vì $\overline{F}_j$ có số chiều chẵn. Theo @prop:oint-linking-bound, tổng là $\operatorname{lk}(K_j, K_i)$. Vậy $\Sigma_i \cdot \Sigma_j = q_{ij}$.

Khi $i = j$, gọi $\Sigma_i'$ là mặt mà ta được theo cùng cách đó từ đĩa song song $D^2 \times w_0$ trong $h_i$, nút song song $K_i'$ và một mặt có biên là $K_i'$. Mặt này cũng có lớp $e_i$, vì trong quai, đĩa song song đồng luân với lõi. Cùng phép đếm đó cho $\Sigma_i \cdot \Sigma_i' = \operatorname{lk}(K_i', K_i) = n_i$. Bây giờ dùng @lem:hndl-form-count.

*Phần 2.* Đặt $W = W_L$. Dãy của cặp chứa
$$ H^2(W, \partial W) \xrightarrow{j^*} H^2(W) \to H^2(\partial W) \to H^3(W, \partial W) \cong H_1(W) = 0 . $$ {#eq:hndl-boundary-sequence}
Theo @thm:coh-uct, $H^2(W) = \operatorname{Hom}(H_2(W), \mathbb{Z}) = \mathbb{Z}^c$ với cơ sở đối ngẫu của các $e_i$. Vì $\langle j^*D^{-1}(e_j), e_i \rangle = Q_W(D^{-1}(e_j), D^{-1}(e_i)) = q_{ij}$, ma trận của $j^*$ là $Q_L$. Vậy $H^2(\partial W) \cong \mathbb{Z}^c / Q_L\mathbb{Z}^c$, và $H^2(\partial W) \cong H_1(\partial W)$ theo @thm:pdual-closed. Số phần tử suy ra từ dạng chuẩn Smith (@thm:fab-smith).

*Phần 3.* Nếu $\det Q_L = \pm 1$ thì $H_1(\partial W) = 0$. Theo đối ngẫu, $H_2(\partial W) \cong H^1(\partial W) = \operatorname{Hom}(H_1(\partial W), \mathbb{Z}) = 0$. Chiều ngược lại là phần 2.
:::

::: figure fig:hndl-link {fig=g9-hndl-link width=0.95}
Một vòng móc có khung pháp với ba thành phần và ma trận móc nối của nó. Hai nút kề nhau trong dây xích móc vào nhau một lần, còn nút đầu và nút cuối không móc vào nhau.
:::

Nếu $h_i$ trượt qua $h_j$ với dấu $m$ thì phần tử cơ sở $e_i$ của $H_2(W_L)$ được thay bằng $e_i + m e_j$. Vậy
$$ Q_L' = P^{\mathsf{T}} Q_L P , \qquad n_i' = n_i + n_j + 2m \operatorname{lk}(K_i, K_j) . $$ {#eq:hndl-slide-form}

## Ví dụ

::: example ex:hndl-framed-unknot (Nút tầm thường với khung pháp $n$)
Gọi $W_n$ là $D^4$ với một 2-quai dọc theo $\varphi_n$ của @eq:hndl-unknot-framing. Dạng giao của $W_n$ là $(n)$, và $H_1(\partial W_n) = \mathbb{Z}/n$. Ta nói được nhiều hơn: $\partial W_n$ là

- tích $S^2 \times S^1$ khi $n = 0$, và mặt cầu $S^3$ khi $n = \pm 1$;
- không gian thấu kính $L(|n|, 1)$ khi $|n| \geq 2$, với một trong hai định hướng của nó.

*Chứng minh.* Biên mới gồm $V_1 = D^2 \times S^1$ của quai, với các tọa độ $(x, y)$, và xuyến đặc $V_2 = S^3 \setminus \varphi_n(S^1 \times \operatorname{int} D^2)$. Trong $V_2$, tọa độ của đĩa là $z_1$, sai khác một nhân tử, và tọa độ của đường tròn là $z_2/|z_2|$. Điểm $(x, y)$ với $|x| = |y| = 1$ được dán vào $\varphi_n(x, y)$, với $z_1$ theo hướng $x$ và $z_2$ theo hướng $yx^n$. Theo các góc, phép dán này là
$$ (\alpha, \beta) \mapsto (\alpha, \ \beta + n\alpha) , \qquad A = \begin{pmatrix} 1 & 0 \\ n & 1 \end{pmatrix} . $$ {#eq:hndl-unknot-gluing}
Bây giờ @ex:tubn-solid-tori cho danh sách trên, với $c = n$ và $a = 1$. Theo @eq:tubn-lens-matrix, $L(m, r)$ có $a \equiv \pm r$ modulo $m$, nên $r = 1$.

*Khung pháp $1$.* Theo @ex:mrse-cpn, $\mathbb{C}P^2$ bỏ đi một quả cầu mở là một quả cầu quanh $p_0$ với một 2-quai. Lõi của quai nằm trong đường thẳng phức $z_2 = 0$ qua $p_0$ và $p_1$. Đường thẳng này gặp một mặt cầu nhỏ quanh $p_0$ theo một đường tròn có dạng $\{(z, 0)\}$, nên mặt cầu dán là nút tầm thường. Mặt đóng $\Sigma_1$ đồng điều với đường thẳng này, và theo @ex:oint-projective-plane, số tự giao của đường thẳng là $1$ trong định hướng phức. Vậy khung pháp là $1$: $W_1$ là $\mathbb{C}P^2$ bỏ đi một quả cầu, và $W_{-1}$ là cùng đa tạp đó với định hướng kia.
:::

::: example ex:hndl-hopf-link (Vòng móc Hopf với các khung pháp $0$, $0$)
Cắt mỗi nhân tử của $S^2 \times S^2$ thành hai đĩa, $S^2 = D_- \cup D_+$. Ta được bốn phần. Phần $D_- \times D_-$ là một quả cầu (@ex:tubn-disc-product). Phần $D_+ \times D_-$ là một 2-quai với mặt cầu dán $\partial D_- \times 0$, và $D_- \times D_+$ là một 2-quai với mặt cầu dán $0 \times \partial D_-$. Phần cuối $D_+ \times D_+$ là một 4-quai. Một vòng móc có khung pháp cần các ống rời nhau. Vậy ta làm cho các ống của hai 2-quai mỏng đi một chút và đưa phần thừa vào 4-quai. Do đó $S^2 \times S^2$ bỏ đi một quả cầu mở là $W_L$ với một vòng móc $L$ gồm hai nút tầm thường, là các đường tròn $\{(z_1, 0)\}$ và $\{(0, z_2)\}$ trong biên của $D_- \times D_-$. Đây là vòng móc Hopf, như trong @ex:hndl-unknot-framings.

Ta đọc ma trận từ các mặt trong $W_L$. Mặt cầu $S^2 \times 0$ là lõi của quai thứ nhất cùng với đĩa $D_- \times 0$ của quả cầu, nên nó có lớp $e_1$. Với $w \in \operatorname{int} D_-$, $w \neq 0$, mặt cầu $S^2 \times w$ có cùng lớp đó và rời với $S^2 \times 0$. Vậy theo @lem:hndl-form-count và @prop:hndl-linking-matrix, $n_1 = 0$, và vì cùng lý do đó, $n_2 = 0$. Các mặt cầu $S^2 \times 0$ và $0 \times S^2$ gặp nhau tại một điểm, một cách hoành. Vậy $q_{12} = \pm 1$, và ta định hướng đường tròn thứ hai sao cho số này là $1$:
$$ Q = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$ {#eq:hndl-hopf-matrix}
Biên là $S^3$, khớp với $\det Q = -1$ và với phần 3. Ký số là $0$.
:::

::: example ex:hndl-e8 (Tám nút và ma trận $E_8$)
Đồ thị $E_8$ là một cây có tám đỉnh: một đỉnh với ba nhánh có độ dài $1$, $2$ và $4$. Với mỗi đỉnh, lấy một nút tầm thường có khung pháp $2$. Bắt đầu với đỉnh ở giữa và đi ra ngoài dọc theo các nhánh. Nút của mỗi đỉnh mới là một đường tròn nhỏ quanh nút của đỉnh đứng trước nó, và hai nút này tạo thành một vòng móc Hopf nhỏ ứng với cạnh nối hai đỉnh. Vậy hai nút móc vào nhau một lần nếu các đỉnh của chúng được nối bằng một cạnh, và nếu không thì hai nút không móc vào nhau. Vì đồ thị là một cây, ta có thể lần lượt định hướng các nút sao cho số móc nối ứng với mỗi cạnh là $1$. Khi đó $Q$ có phần tử $2$ trên đường chéo, phần tử $1$ cho mỗi cạnh và $0$ ở mọi chỗ khác.

*Định thức.* Hãy khử một nhánh từ đầu mút của nó. Các phần tử trụ dọc theo một nhánh là $2$, $2 - \frac12 = \frac32$, $2 - \frac23 = \frac43$, $\frac54$. Vậy một nhánh có độ dài $k$ cho tích $k + 1$ và làm phần tử trên đường chéo của đỉnh ở giữa giảm đi $\frac{k}{k+1}$. Phần tử trụ cuối cùng là
$$ 2 - \tfrac12 - \tfrac23 - \tfrac45 = \tfrac{1}{30} , \qquad \det Q = 2 \cdot 3 \cdot 5 \cdot \tfrac{1}{30} = 1 . $$ {#eq:hndl-e8-determinant}
Mọi phần tử trụ đều dương. Vậy $Q$ xác định dương, và 4-đa tạp $W$ có ký số $8$. Theo @prop:hndl-linking-matrix, 3-đa tạp $\partial W$ có đồng điều của $S^3$. Nó không phải là $S^3$: đây là đa tạp mà Poincaré tìm ra năm 1904, và nhóm cơ bản của nó có $120$ phần tử [@gompfstipsicz1999]. @exr:hndl-poincare-sphere khảo sát đa tạp này. Chương trình của @sec:hndl-computing tính lại định thức và đối hạt nhân.
:::

## Hai định lý về các vòng móc

Những 3-đa tạp đóng nào là biên của một $W_L$ như thế? Và khi nào hai vòng móc có khung pháp cho cùng một 3-đa tạp?

::: theorem thm:hndl-lickorish-wallace (Lickorish và Wallace) {lean="none: Mathlib không có phẫu thuật trên các đa tạp"}
Mỗi 3-đa tạp đóng liên thông có định hướng vi phôi với $\partial W_L$, trong đó $L$ là một vòng móc có khung pháp nào đó trong $S^3$.
:::

Chúng tôi không chứng minh định lý này [@lickorish1962; @wallace1960]. Chứng minh của Lickorish bắt đầu từ một phép tách Heegaard và viết ánh xạ dán của mặt như một tích của các phép xoắn dọc theo các đường cong. Mỗi phép xoắn là một phẫu thuật trên một đường cong với khung pháp $\pm 1$. Các phép xoắn này sinh ra nhóm các ánh xạ dán: đó là một định lý về các mặt mà cuốn này không trình bày.

::: theorem thm:hndl-kirby (Kirby) {lean="none: Mathlib không có phẫu thuật trên các đa tạp"}
Cho $L$ và $L'$ là các vòng móc có khung pháp trong $S^3$. Có một vi phôi bảo toàn định hướng từ $\partial W_L$ đến $\partial W_{L'}$ khi và chỉ khi vòng móc này nhận được từ vòng móc kia bằng các phép đẳng luân và hữu hạn phép biến đổi thuộc hai loại. Loại thứ nhất thêm vào hoặc bỏ đi một nút tầm thường có khung pháp $\pm 1$ mà một mặt cầu tách khỏi phần còn lại. Loại thứ hai trượt một 2-quai qua một 2-quai khác.
:::

Ta đã thấy một chiều. Một phép trượt không làm thay đổi $W_L$, sai khác một vi phôi. Phép biến đổi loại thứ nhất thêm vào một bản sao của $W_{\pm 1}$ trong @ex:hndl-framed-unknot bằng một tổng liên thông theo biên, và $\partial W_{\pm 1} = S^3$. Chúng tôi không chứng minh chiều kia [@kirby1978]. Chiều này cần các họ hàm mà trong đó các điểm tới hạn sinh ra và mất đi, và ta không có công cụ cho việc này.

::: check chk:hndl-low
1. Phép tách của $S^3$ sinh ra từ hàm có hai điểm tới hạn có giống bằng bao nhiêu? Và sau khi thêm một cặp chuẩn có các chỉ số $1$, $2$ thì sao?
2. Hãy làm một phẫu thuật trên hai điểm của $S^2$. Các kết quả có thể là gì?
3. Hãy tính $H_1(\partial W_L)$ với vòng móc Hopf có các khung pháp $2$ và $3$.
4. Biên của $W_L$ là $S^2 \times S^1$. Hãy tìm $\det Q_L$.
5. Trượt một thành phần của vòng móc Hopf có các khung pháp $0$, $0$ qua thành phần kia. Ma trận mới là gì?
:::
