---
title: "Phức xích"
source: content/G9-differential-topology/07-handle-decompositions/05-hndl-complex.md
source_hash: "f434e6ef"
translator: agent
reviewed_by: ""
---

Cho $W$ là một $n$-đa tạp compact với $\partial W = V \sqcup V'$, với một phân tích được xếp thứ tự như trong @thm:hndl-rearrangement. Một $(\lambda+1)$-quai chạy qua một $\lambda$-quai bao nhiêu lần? Mặt cầu dán $S_\beta$ của quai thứ nhất và mặt cầu đai $B_\alpha$ của quai thứ hai nằm trong $N_\lambda$, và các số chiều $\lambda$ và $n - \lambda - 1$ của chúng có tổng bằng $\dim N_\lambda$. Vậy ta đếm các giao điểm có kèm dấu.

## Toán tử biên

Hãy định hướng lõi $D^\lambda$ của mỗi quai, theo một cách chọn tùy ý. Từ đó ta có hai định hướng. Mặt cầu dán là biên của lõi, và nhận định hướng biên. Phân thớ pháp của mặt cầu đai $B_\alpha$ trong $N_\lambda$ là $T D^\lambda$ dọc theo $B_\alpha = 0 \times S^{n-\lambda-1}$, và nhận định hướng của lõi. Vậy số giao có định hướng $S_\beta \cdot B_\alpha$ của @def:oint-intersection-number được xác định, và $W$ không cần định hướng được.

::: definition def:hndl-complex (Phức xích quai) {lean="none: Mathlib không có phân tích quai"}
**Phức xích quai** của phân tích này gồm các nhóm và các ánh xạ
$$ C_\lambda = H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}) , \qquad d \colon H_{\lambda+1}(W_{(\lambda+1)}, W_{(\lambda)}) \xrightarrow{\partial} H_\lambda(W_{(\lambda)}) \to H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}) . $$ {#eq:hndl-complex}
:::

Như trong @def:cell-cellular-complex, ta có $d \circ d = 0$, vì trong phép hợp này có hai ánh xạ liên tiếp của cùng một dãy khớp. Để gọi tên một cơ sở, ta chọn lần lượt các phần tử sinh $\iota_\lambda$ của $H_\lambda(D^\lambda, S^{\lambda-1})$. Lấy $\iota_0$ là điểm. Khi đã chọn $\iota_\lambda$, hãy chọn $\iota_{\lambda+1}$ sao cho tại mỗi điểm của $S^\lambda$, lớp $\partial \iota_{\lambda+1}$ cho lớp địa phương mà $\iota_\lambda$ cho trong một bản đồ dương của mặt cầu có định hướng $S^\lambda = \partial D^{\lambda+1}$. Khi $\lambda = 0$, điều này có nghĩa là $\partial\iota_1 = [1] - [-1]$. Lõi của một quai $h_\alpha$ và định hướng của lõi xác định một lớp $e_\alpha \in C_\lambda$, là ảnh của $\iota_\lambda$. Ta viết $[S_\beta] = \partial e_\beta$ cho lớp của mặt cầu dán.

::: theorem thm:hndl-boundary-operator (Toán tử biên) {lean="none: Mathlib không có phân tích quai"}
1. Nhóm $C_\lambda$ là một nhóm abel tự do với cơ sở gồm các phần tử $e_\alpha$, mỗi $\lambda$-quai cho một phần tử.
2. Với mỗi $(\lambda+1)$-quai $h_\beta$,
$$ d e_\beta = \sum_{\alpha} (S_\beta \cdot B_\alpha) \, e_\alpha , $$ {#eq:hndl-boundary-operator}
trong đó tổng lấy theo các $\lambda$-quai.
3. Ta có $H_k(C) \cong H_k(W, V)$ với mọi $k$. Với mỗi nhóm abel $G$, phức $C \otimes G$ có đồng điều $H_k(W, V; G)$.
:::

::: proof
*Phần 1.* Theo @lem:hndl-core, sai khác một biến dạng, cặp $(W_{(\lambda)}, W_{(\lambda-1)})$ là $W_{(\lambda-1)}$ có thêm một $\lambda$-ô cho mỗi $\lambda$-quai. Chứng minh phần 1 của @lem:cell-skeleta chỉ dùng điều này. Vậy $H_k(W_{(\lambda)}, W_{(\lambda-1)})$ tự do trên các $e_\alpha$ khi $k = \lambda$, và bằng $0$ khi $k \neq \lambda$.

*Phần 2.* Với $\lambda$-quai $h_\alpha$, đặt
$$ c_\alpha \colon W_{(\lambda)} \to D^\lambda / S^{\lambda-1} , \qquad c_\alpha(x, y) = x \ \text{ trên } h_\alpha , $$ {#eq:hndl-collapse}
và cho $c_\alpha$ biến mọi điểm còn lại thành điểm gốc $S^{\lambda-1}/S^{\lambda-1}$. Ánh xạ này liên tục, vì các điểm của $h_\alpha$ cũng nằm trong một phần khác đều có $|x| = 1$. Ánh xạ $c_\alpha$ đưa $W_{(\lambda-1)}$ đến điểm gốc, đưa $e_\alpha$ đến lớp của $\iota_\lambda$, và đưa mọi $e_{\alpha'}$ khác đến $0$. Theo định nghĩa, $d e_\beta$ là ảnh của $[S_\beta]$. Vậy hệ số của $d e_\beta$ tại $e_\alpha$ là hệ số của $(c_\alpha|_{S_\beta})_* [S_\beta]$ tại lớp của $\iota_\lambda$.

Cho $\lambda \geq 1$. Khi đó $S_\beta$ và $D^\lambda/S^{\lambda-1}$ là các mặt cầu có số chiều $\lambda$, và hệ số này là bậc của $c_\alpha|_{S_\beta}$. Ta có thể di chuyển $S_\beta$ bằng một phép đẳng luân nhỏ cho đến khi $S_\beta$ hoành với $B_\alpha$. Phép đẳng luân này không làm thay đổi bậc, và cũng không làm thay đổi số giao. Các điểm của $S_\beta$ ở trên $0 \in D^\lambda$ là các điểm của $S_\beta \cap B_\alpha$. Tại một điểm $p$ như thế, đạo hàm của $x|_{S_\beta}$ là ánh xạ $T_pS_\beta \to T_pN_\lambda \to T_pN_\lambda/T_pB_\alpha = T_0D^\lambda$. Theo tính hoành, ánh xạ này là một đẳng cấu. Điểm $p$ có dấu $+1$ trong $S_\beta \cdot B_\alpha$ khi và chỉ khi đẳng cấu này bảo toàn định hướng. Theo cách chọn các phần tử sinh, khi đó bậc địa phương của $c_\alpha|_{S_\beta}$ tại $p$ là $+1$, còn trong trường hợp kia là $-1$. Theo @lem:cell-local-sum, bậc là tổng của các bậc địa phương, tức là $S_\beta \cdot B_\alpha$.

Cho $\lambda = 0$. Khi đó $B_\alpha$ là toàn bộ mặt cầu biên của quả cầu $h_\alpha$, và $[S_\beta] = [\varphi(1, 0)] - [\varphi(-1, 0)]$. Vậy hệ số là $+1$ nếu 1-quai kết thúc tại quả cầu này, là $-1$ nếu 1-quai bắt đầu tại đó, và là $0$ nếu 1-quai vừa bắt đầu vừa kết thúc tại đó hoặc không bắt đầu và không kết thúc tại đó. Hệ số này bằng $S_\beta \cdot B_\alpha$, vì các điểm $\pm 1$ của $S^0 = \partial D^1$ có các dấu $\pm 1$. Ở đây lõi của $h_\alpha$, tức là một điểm, có dấu $+$. Với dấu $-$, cả $e_\alpha$ và định hướng của không gian pháp của $B_\alpha$ đều đổi, và công thức vẫn đúng.

*Phần 3.* Tập $W_{(-1)} = V \times [0, 1]$ co rút lên $V$. Từ các dãy của các bộ ba $(W_{(\lambda)}, W_{(\lambda-1)}, V)$ và các giá trị trong phần 1, bằng quy nạp ta được $H_k(W_{(\lambda)}, V) = 0$ khi $k > \lambda$, và $H_k(W_{(\lambda)}, V) \cong H_k(W, V)$ khi $k < \lambda$. Chứng minh của @thm:cell-cellular-singular chỉ dùng các tính chất này. Hãy đọc chứng minh đó với $(W_{(\lambda)}, V)$ thay cho $X^\lambda$. Với các hệ số trong $G$, các nhóm là $H_\lambda(W_{(\lambda)}, W_{(\lambda-1)}; G) = C_\lambda \otimes G$, và vẫn dùng được chứng minh đó.
:::

Trong số chiều $3$ và với $\lambda = 1$, ta vẽ được các số $S_\beta \cdot B_\alpha$ như các giao điểm của các đường cong trên một mặt, như trong @fig:hndl-matrix.

::: figure fig:hndl-matrix {fig=g9-hndl-matrix width=0.95}
Mặt $N_1$, là biên của một quả cầu với hai thanh, được cắt dọc theo các đường tròn đai $B_1$ và $B_2$. Kết quả là một mặt cầu có bốn lỗ, hai lỗ cho mỗi đường tròn đai, được vẽ như một mặt phẳng. Các điểm có cùng số được dán với nhau. Đường tròn dán $S$ của một tấm cắt $B_1$ ba lần, với các dấu $+$, $+$, $-$, và cắt $B_2$ một lần với dấu $-$. Vậy tấm này có $d e = e_1 - e_2$.
:::

Vậy ma trận $D_{\lambda+1}$ của $d \colon C_{\lambda+1} \to C_\lambda$ có một hàng cho mỗi $\lambda$-quai và một cột cho mỗi $(\lambda+1)$-quai, và các phần tử của ma trận là các số $S_\beta \cdot B_\alpha$. Khi ta đổi định hướng của một lõi, một hàng và một cột trong hai ma trận kề nhau đổi dấu.

::: example ex:hndl-projective-plane (Mặt phẳng xạ ảnh)
Mặt phẳng xạ ảnh $\mathbb{R}P^2$ gồm một đĩa, một dải bị xoắn nửa vòng và một nắp. Dải bắt đầu và kết thúc tại cùng một đĩa, nên $D_1 = (0)$. Đường tròn dán của nắp là mép của dải Möbius. Mặt cầu đai của dải gồm hai điểm $(0, 1)$ và $(0, -1)$, với hướng pháp $\partial/\partial x$. Mép chạy dọc theo mặt bên $y = 1$ theo hướng của $x$, rồi dọc theo đĩa, và do dải bị xoắn nửa vòng, mép trở về đầu $x = -1$, nơi nó đã bắt đầu. Vậy mép cũng chạy dọc theo $y = -1$ theo hướng của $x$. Cả hai điểm đều có dấu $+1$, và $D_2 = (2)$. Ta được $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ và $H_2 = 0$. Theo modulo $2$, cả hai ma trận đều bằng $0$, khớp với @ex:mrse-rpn.

Với một dải không xoắn, mép trên mặt bên $y = -1$ chạy ngược hướng của $x$. Vậy có hai mép và hai nắp, với $D_2 = \begin{pmatrix} 1 & -1 \end{pmatrix}$, $H_1 = 0$ và $H_2 = \mathbb{Z}$, như với mặt cầu.
:::

::: example ex:hndl-lens-matrices (Không gian thấu kính)
Cho $V_1$ là xuyến đặc, gồm một 0-quai với một 1-quai. Đường tròn đai của $V_1$ là một kinh tuyến $B$ của mặt xuyến $\partial V_1$. Cho $p \geq 1$, và cho $S$ là một đường cong trên mặt xuyến này quấn $p$ lần dọc theo xuyến đặc và $q$ lần theo hướng kinh tuyến, với $q$ nguyên tố cùng nhau với $p$. Khi được vẽ như một đường thẳng trên mặt xuyến, $S$ cắt $B$ đúng $p$ lần, luôn theo cùng một hướng. Gắn một 2-quai dọc theo $S$. Biên của kết quả là mặt xuyến được cắt dọc theo $S$ và được đậy kín bằng hai đĩa, và đó là một mặt cầu. Một 3-quai đậy kín mặt cầu này. Hai quai còn lại, 2-quai và 3-quai, tạo thành một xuyến đặc thứ hai có kinh tuyến là $S$. Vậy theo @ex:tubn-solid-tori, đa tạp đóng thu được là $S^3$ khi $p = 1$ và là không gian thấu kính $L(p, q)$ khi $p \geq 2$. Các ma trận là
$$ D_1 = (0) , \qquad D_2 = (p) , \qquad D_3 = (0) . $$ {#eq:hndl-lens-matrices}
Mặt cầu $S_\beta$ của 3-quai chạy qua cả hai mặt của tấm, theo hai hướng ngược nhau, nên $D_3 = 0$. Do đó đồng điều là $\mathbb{Z}$, $\mathbb{Z}/p$, $0$, $\mathbb{Z}$. Các ma trận không cho biết $q$.
:::

## Đối ngẫu nhìn từ hình vẽ

Hãy lật ngược phân tích (@prop:hndl-dual). Các mặt cầu dán và các mặt cầu đai đổi vai trò cho nhau. Vậy các số $S_\beta \cdot B_\alpha$ cũng là các phần tử của các ma trận đối ngẫu, sai khác các dấu, và với các hàng và các cột đổi chỗ cho nhau. Đây là lý do của đối ngẫu Poincaré, và lý do này cho một chứng minh.

::: theorem thm:hndl-duality (Đối ngẫu cho một cobordism) {lean="none: Mathlib không có đối ngẫu Poincaré cho các đa tạp"}
Cho $W$ là một $n$-đa tạp compact với $\partial W = V \sqcup V'$. Nếu $W$ có định hướng thì
$$ H_k(W, V) \cong H^{n-k}(W, V') , \qquad H^k(W, V) \cong H_{n-k}(W, V') $$ {#eq:hndl-duality}
với mọi $k$. Khi không có định hướng, các đẳng cấu này đúng với các hệ số trong $\mathbb{Z}/2$.
:::

::: proof
Giả sử $W$ có định hướng. Lấy một phân tích đã xếp thứ tự tương đối với $V$, với các ma trận $D_{\lambda+1}$ trong các cơ sở $e_\alpha$. Phân tích đối ngẫu tương đối với $V'$ có các lõi là các đối lõi của các quai. Hãy định hướng mỗi đối lõi sao cho định hướng của lõi, tiếp theo là định hướng của đối lõi, là định hướng của $W$ trên quai. Gọi $C^*$ là phức xích của phân tích đối ngẫu và $e_\alpha^*$ là các phần tử cơ sở của phức này. Nếu $h_\alpha$ có chỉ số $\lambda$ thì $e_\alpha^*$ nằm trong $C^*_{n-\lambda}$.

*Các dấu.* Cho $p$ là một giao điểm của $S_\beta$ và $B_\alpha$ trong $N_\lambda$. Lấy $\mathbf{s}$ là một cơ sở dương của $T_pS_\beta$ và $\mathbf{b}$ là một cơ sở dương của $T_pB_\alpha$, trong đó $B_\alpha$ được định hướng như biên của đối lõi. Lấy $\mathbf{u}$ là một vectơ hướng lên trên, từ $W_{(\lambda)}$ vào các $(\lambda+1)$-quai. Giao điểm này được tính trong $D_{\lambda+1}$ với một dấu $\varepsilon$, và trong ma trận đối ngẫu với một dấu $\varepsilon^*$.

- Hãy nhìn từ phía dưới, vào $h_\alpha$. Dọc theo lõi, $\mathbf{s}$ có định hướng $\varepsilon$. Một cơ sở dương của đối lõi là $(\mathbf{u}, \mathbf{b})$, vì $\mathbf{u}$ hướng ra ngoài $h_\alpha$. Vậy $(\mathbf{s}, \mathbf{u}, \mathbf{b})$ có định hướng $\varepsilon$ trong $W$.
- Hãy nhìn từ phía trên, vào $h_\beta$. Hướng ra ngoài lõi của $h_\beta$ tại $p$ là $-\mathbf{u}$, nên $(-\mathbf{u}, \mathbf{s})$ là một cơ sở dương của lõi. Dọc theo đối lõi của $h_\beta$, cơ sở $\mathbf{b}$ có định hướng $\varepsilon^*$. Vậy $(-\mathbf{u}, \mathbf{s}, \mathbf{b})$ có định hướng $\varepsilon^*$ trong $W$.

Khi đưa $\mathbf{u}$ qua $\lambda$ vectơ của $\mathbf{s}$, ta được nhân tử $(-1)^\lambda$, và dấu của $\mathbf{u}$ cho thêm một nhân tử $-1$. Vậy
$$ \varepsilon^* = (-1)^{\lambda+1} \varepsilon , \qquad D^*_{n-\lambda} = (-1)^{\lambda+1} D_{\lambda+1}^{\mathsf{T}} , $$ {#eq:hndl-dual-matrix}
trong đó $D^*_{n-\lambda}$ là ma trận của $d^* \colon C^*_{n-\lambda} \to C^*_{n-\lambda-1}$.

*Đẳng cấu.* Ở bậc $\lambda$, phức đối xích $\operatorname{Hom}(C, \mathbb{Z})$ có cơ sở đối ngẫu $e_\alpha^\vee$, và ánh xạ $\delta$ của phức này từ bậc $\lambda$ đến bậc $\lambda + 1$ có ma trận $D_{\lambda+1}^{\mathsf{T}}$. Định nghĩa các dấu bởi $\theta_0 = 1$ và $\theta_{\lambda+1} = (-1)^{\lambda+1} \theta_\lambda$, và đặt
$$ T \colon \operatorname{Hom}(C_\lambda, \mathbb{Z}) \to C^*_{n-\lambda} , \qquad T(e_\alpha^\vee) = \theta_\lambda \, e_\alpha^* . $$
Khi đó $d^* T = T \delta$ theo @eq:hndl-dual-matrix. Vậy $T$ là một đẳng cấu của các phức, và
$$ H^\lambda(\operatorname{Hom}(C, \mathbb{Z})) \cong H_{n-\lambda}(C^*) \cong H_{n-\lambda}(W, V') . $$
Nhóm bên trái là $H^\lambda(W, V)$. Thật vậy, theo @thm:coh-uct, cả hai nhóm này đều là $\operatorname{Hom}(H, \mathbb{Z}) \oplus \operatorname{Ext}(H', \mathbb{Z})$ với $H \cong H_\lambda(W, V)$ và $H' \cong H_{\lambda-1}(W, V)$, theo phần 3 của @thm:hndl-boundary-operator. Đây là đẳng cấu thứ hai của @eq:hndl-duality với $k = \lambda$. Đẳng cấu thứ nhất là đẳng cấu thứ hai với $V'$ thay cho $V$ và $n - k$ thay cho $k$.

*Theo modulo $2$.* Chứng minh này cũng dùng được khi không có dấu và không có định hướng. Trong @thm:coh-uct, ta thay $\mathbb{Z}$ bằng trường $\mathbb{Z}/2$: đối đồng điều của $\operatorname{Hom}(C \otimes \mathbb{Z}/2, \mathbb{Z}/2)$ là không gian đối ngẫu của đồng điều của $C \otimes \mathbb{Z}/2$, và $H^\lambda(W, V; \mathbb{Z}/2)$ cũng có tính chất tương ứng.
:::

Có một hệ quả không cần đến đồng điều. Lấy $V = \emptyset$. Theo @eq:hndl-euler, áp dụng cho phân tích có $c_\lambda$ quai chỉ số $\lambda$ và cho phân tích đối ngẫu, ta được
$$ \chi(W) = \sum_\lambda (-1)^\lambda c_\lambda , \qquad \chi(W) = \chi(\partial W) + \sum_\lambda (-1)^{n-\lambda} c_\lambda . $$ {#eq:hndl-euler-boundary}
Vậy $\chi(\partial W) = 2\chi(W)$ khi $n$ lẻ. Khi $n$ chẵn, biên có số chiều lẻ, và $\chi(\partial W) = 0$ theo @prop:pdual-odd-euler. Vậy đặc trưng Euler của một biên luôn là số chẵn, và cả $\mathbb{R}P^2$ lẫn $\mathbb{C}P^2$ đều không phải là biên của một đa tạp compact.

## Dạng của một đa tạp có biên

Cho $W$ là một đa tạp compact có định hướng có số chiều $4k$, $k \geq 1$. Một $W$ đóng có dạng giao của @def:pdual-intersection-form. Ta cũng cần dạng này khi $W$ có biên. Một vành cổ cho các tập compact $K \subset \operatorname{int} W$ sao cho $W$ bỏ đi $K$ là một vành cổ mở của $\partial W$. Theo định lý cắt bỏ và tính bất biến đồng luân, $H_m(\operatorname{int} W, \operatorname{int} W \setminus K) \cong H_m(W, \partial W)$, và đối đồng điều cũng có đẳng cấu tương ứng. Vậy lớp $\mu_K$ của định hướng cho một lớp $[W, \partial W] \in H_{4k}(W, \partial W)$. Mỗi tập compact của $\operatorname{int} W$ nằm trong một tập $K$ như thế, nên $H^m_c(\operatorname{int} W) \cong H^m(W, \partial W)$, và @thm:pdual-duality nói rằng
$$ D \colon H^m(W, \partial W) \to H_{4k-m}(W) , \qquad D(a) = a \frown [W, \partial W] , $$ {#eq:hndl-lefschetz}
là một đẳng cấu với mỗi $m$.

::: definition def:hndl-form-boundary (Dạng giao và ký số khi có biên) {lean="none: Mathlib không có lớp cơ bản của một đa tạp"}
Cho $W$ là một $4k$-đa tạp compact có định hướng, $k \geq 1$. *Dạng giao* của $W$ là
$$ Q_W \colon H^{2k}(W, \partial W) \times H^{2k}(W, \partial W) \to \mathbb{Z} , \qquad Q_W(a, b) = \langle a \smile b, [W, \partial W] \rangle . $$ {#eq:hndl-form}
*Căn* của dạng này là tập mọi $a$ có $Q_W(a, b) = 0$ với mọi $b$. Trên $\mathbb{R}$, dạng này cảm sinh một dạng đối xứng không suy biến trên thương theo căn, và *ký số* là số $\sigma(W) = n_+ - n_-$, trong đó $(n_+, n_-)$ là cặp ký số của dạng không suy biến này (@def:form-signature).
:::

::: proposition prop:hndl-radical (Khi nào dạng giao không suy biến?) {lean="none: Mathlib không có lớp cơ bản của một đa tạp"}
Cho $j^* \colon H^{2k}(W, \partial W) \to H^{2k}(W)$ là ánh xạ của cặp, với $W$ là một $4k$-đa tạp compact có định hướng và $k \geq 1$.

1. Dạng $Q_W$ đối xứng, và $Q_W(a, b) = \langle j^*a, D(b) \rangle$. Căn của $Q_W$ gồm các $a$ mà $j^*a$ là một phần tử xoắn. Hạng của $Q_W$ là hạng của $j^*$.
2. Nếu $W$ đóng, hoặc nếu mỗi thành phần của $\partial W$ có đồng điều của $S^{4k-1}$, thì $Q_W$ là unimodular trên $H^{2k}(W, \partial W)$ modulo phần xoắn: ma trận của $Q_W$ trong một cơ sở có định thức $\pm 1$.
:::

::: proof
*Phần 1.* Cả hai lớp đều có bậc chẵn, nên $a \smile b = b \smile a$ (@thm:cup-commutative). Theo phần 2 của @prop:pdual-cap-cup, áp dụng cho cặp, ta có $\langle b \smile a, [W, \partial W] \rangle = \langle j^*a, b \frown [W, \partial W] \rangle$. Theo @eq:hndl-lefschetz, phần tử $D(b)$ chạy qua toàn bộ $H_{2k}(W)$. Vậy $a$ nằm trong căn khi và chỉ khi $j^*a$ có giá trị $0$ trên toàn bộ $H_{2k}(W)$. Theo @thm:coh-uct, các lớp có tính chất này tạo thành $\operatorname{Ext}(H_{2k-1}(W), \mathbb{Z})$, và đây là nhóm con xoắn của $H^{2k}(W)$. Hạng của dạng là hạng của nhóm trừ đi hạng của căn.

*Phần 2.* Dãy khớp của cặp chứa
$$ H^{2k-1}(\partial W) \to H^{2k}(W, \partial W) \xrightarrow{j^*} H^{2k}(W) \to H^{2k}(\partial W) . $$
Nếu $W$ đóng thì hai nhóm ở hai đầu bằng $0$. Trong trường hợp kia, hai nhóm này bằng $0$ vì $0 < 2k - 1$ và $2k < 4k - 1$. Vậy $j^*$ là một đẳng cấu. Modulo phần xoắn, phép tính giá trị là một đẳng cấu từ $H^{2k}(W)$ đến $\operatorname{Hom}(H_{2k}(W), \mathbb{Z})$, và $D$ là một đẳng cấu từ $H^{2k}(W, \partial W)$ đến $H_{2k}(W)$. Vậy $a \mapsto Q_W(a, \cdot)$ là một đẳng cấu từ nhóm này modulo phần xoắn đến đối ngẫu của nó, và ma trận khả nghịch trên $\mathbb{Z}$.
:::

::: check chk:hndl-complex
1. Hãy tính đồng điều của chai Klein từ một đĩa, hai dải bị xoắn nửa vòng và một nắp.
2. Tại sao trong @eq:hndl-boundary-operator ta không cần một định hướng của $W$?
3. Nếu ta nhìn từ trên xuống thì ma trận nào có các phần tử $S_\beta \cdot B_\alpha$, và dấu của nó là gì khi $n = 3$ và $\lambda = 1$?
4. Một 4-đa tạp compact có định hướng $W$ có một 0-quai và một 2-quai. Hãy tìm $H_2(W)$ và $H_1(W, \partial W)$.
5. Biên của một 5-đa tạp compact có thể là $S^4 \sqcup \mathbb{C}P^2$ không?
:::
