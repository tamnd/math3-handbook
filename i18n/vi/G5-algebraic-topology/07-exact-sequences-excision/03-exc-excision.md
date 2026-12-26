---
title: "Cắt bỏ"
source: content/G5-algebraic-topology/07-exact-sequences-excision/03-exc-excision.md
source_hash: "743a4bd1"
translator: agent
reviewed_by: ""
---

Đồng điều tương đối không nhìn thấy những gì xảy ra ở sâu bên trong không gian con. Một tập nằm sâu bên trong $A$ có thể được cắt bỏ khỏi cả $X$ lẫn $A$ mà $H_n(X, A)$ không thay đổi. Đây là công cụ tính đồng điều từ các mảnh. Chứng minh của nó cắt các đơn hình kỳ dị thành các mảnh nhỏ, và điều này lấp lỗ hổng thứ nhất của Mục 7.1.

## Định lý

::: theorem thm:exc-excision (Cắt bỏ) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $Z \subseteq A \subseteq X$, với bao đóng của $Z$ nằm trong phần trong của $A$. Khi đó phép nhúng $(X \setminus Z, A \setminus Z) \to (X, A)$ cảm sinh các đẳng cấu $H_n(X \setminus Z, A \setminus Z) \to H_n(X, A)$ với mọi $n$. Một cách tương đương, nếu $A, B \subseteq X$ và phần trong của $A$ và của $B$ phủ $X$, thì phép nhúng $(B, A \cap B) \to (X, A)$ cảm sinh các đẳng cấu trên mọi $H_n$.
:::

Đây là **định lý cắt bỏ** (@fig:exc-excision). Hai dạng là một khi lấy $B = X \setminus Z$. Phần trong của $X \setminus Z$ là phần bù của bao đóng của $Z$, nên phần trong của $A$ và của $B$ phủ $X$ khi và chỉ khi bao đóng của $Z$ nằm trong phần trong của $A$. Hơn nữa $A \cap B = A \setminus Z$. Chứng minh nằm ở cuối tiểu mục về các xích nhỏ.

::: figure fig:exc-excision {fig=g5-exc-excision width=0.7}
Cắt bỏ. Không gian $X$ là vùng lớn, không gian con $A$ là vùng được tô bóng, và $Z$ là tập sẫm màu bên trong nó. Bao đóng của $Z$ nằm trong phần trong của $A$, nên có thể cắt bỏ $Z$ khỏi cả $X$ lẫn $A$ mà đồng điều tương đối không thay đổi.
:::

## Phép chia trọng tâm

Một *đơn hình* $[v_0, \dots, v_n]$ trong $\mathbb{R}^N$ là bao lồi của $n + 1$ điểm độc lập afin. *Trọng tâm* của nó là $b = \frac{1}{n + 1} (v_0 + \dots + v_n)$, và các mặt của nó là các đơn hình được căng bởi các tập con khác rỗng của tập đỉnh.

::: definition def:exc-subdivision (Phép chia trọng tâm) {lean="none: Mathlib không có phép chia trọng tâm của các xích kỳ dị"}
**Phép chia trọng tâm** của một đơn hình $\Delta = [v_0, \dots, v_n]$ là tập các đơn hình $[b(F_0), b(F_1), \dots, b(F_k)]$, trong đó $F_0 \subsetneq F_1 \subsetneq \dots \subsetneq F_k$ là một xích các mặt của $\Delta$ và $b(F)$ là trọng tâm của $F$. Phép chia trọng tâm của một phức đơn hình là hợp các phép chia trọng tâm của các đơn hình của nó.
:::

Các đơn hình $n$ chiều của phép chia của $\Delta$ là các xích có $F_n = \Delta$ và $F_i$ có số chiều $i$, nên có $(n + 1)!$ đơn hình như vậy, mỗi đơn hình ứng với một thứ tự của các đỉnh. Chúng phủ $\Delta$, và hai đơn hình bất kỳ trong số đó gặp nhau theo một mặt chung. Phép chia của một tam giác có $7$ đỉnh, $12$ cạnh và $6$ tam giác, và phép chia lần thứ hai có $25$, $60$ và $36$ (@fig:exc-subdivision). Trọng tâm của $\Delta$ là đỉnh $b(\Delta)$ của mỗi đơn hình $n$ chiều. Các đỉnh còn lại của một đơn hình như vậy căng một đơn hình $(n - 1)$ chiều của phép chia của một mặt. Vậy phép chia của $\Delta$ là nón từ $b$ trên phép chia của biên của nó.

::: figure fig:exc-subdivision {fig=g5-exc-subdivision width=0.95}
Các phép chia trọng tâm của một tam giác ở các mức $1$, $2$ và $3$. Mức $1$ có $7$ đỉnh, $12$ cạnh và $6$ tam giác, mức $2$ có $25$, $60$ và $36$, và mức $3$ có $121$, $336$ và $216$. Mỗi bộ số cho $V - E + F = 1$. Các tam giác mỏng dần, nhưng mỗi đường kính không vượt quá $\frac{2}{3}$ đường kính ở mức trước.
:::

::: lemma lem:exc-diameter (Đơn hình nhỏ) {lean="none: phát biểu dùng phép chia trọng tâm, mà Mathlib không có"}
Mỗi đơn hình của phép chia trọng tâm của một đơn hình $n$ chiều $\Delta$ có đường kính không vượt quá $\frac{n}{n + 1}$ lần đường kính của $\Delta$.
:::

::: proof
Với một điểm $x$, khoảng cách từ $x$ tới một điểm của một đơn hình là một hàm lồi, nên nó lớn nhất tại một đỉnh. Vậy đường kính của một đơn hình là khoảng cách lớn nhất giữa hai đỉnh của nó. Hai đỉnh của một đơn hình của phép chia là các trọng tâm $b(F)$ và $b(G)$ với $F \subseteq G$, và $b(F)$ nằm trong $G$. Vậy $|b(G) - b(F)| \le |b(G) - v|$ với một đỉnh $v$ nào đó của $G$. Nếu $G$ có $m + 1$ đỉnh $w_0 = v, w_1, \dots, w_m$, thì
$$ |b(G) - v| = \Big| \frac{1}{m + 1} \sum_{i = 1}^{m} (w_i - v) \Big| \le \frac{m}{m + 1} \operatorname{diam} G \le \frac{n}{n + 1} \operatorname{diam} \Delta . $$
:::

Sau $m$ lần chia, các đơn hình có đường kính không vượt quá $(\frac{n}{n + 1})^m \operatorname{diam} \Delta$, đại lượng này dần tới $0$.

## Các xích nhỏ

Cho $\mathcal{U}$ là một họ các không gian con của $X$ có phần trong phủ $X$. Gọi $C_n^{\mathcal{U}}(X)$ là nhóm con của $C_n(X)$ được căng bởi các đơn hình kỳ dị có ảnh nằm trong một tập của $\mathcal{U}$. Biên giữ cho các xích này vẫn nhỏ, nên chúng tạo thành một phức con, với đồng điều $H_n^{\mathcal{U}}(X)$. Phép chia cắt một đơn hình thành các đơn hình nhỏ (@fig:exc-small-simplices).

::: proposition prop:exc-small-chains (Các xích nhỏ là đủ) {lean="none: chứng minh cần phép chia trọng tâm, mà Mathlib không có"}
Phép nhúng $\iota \colon C_\bullet^{\mathcal{U}}(X) \to C_\bullet(X)$ cảm sinh các đẳng cấu $H_n^{\mathcal{U}}(X) \to H_n(X)$. Tồn tại một ánh xạ xích $\rho \colon C_\bullet(X) \to C_\bullet^{\mathcal{U}}(X)$ và các ánh xạ $D \colon C_n(X) \to C_{n+1}(X)$ với $\rho \iota = \mathrm{id}$ và $\partial D + D \partial = \mathrm{id} - \iota \rho$. Cả $\rho$ lẫn $D$ đều gửi các xích của mỗi không gian con của $X$ vào các xích của chính không gian con đó.
:::

::: proof
Kế hoạch có ba bước: chia các đơn hình tuyến tính, chuyển phép chia sang các đơn hình kỳ dị, và chia mỗi đơn hình cho tới khi các mảnh của nó đủ nhỏ.

1. Cho $Y \subseteq \mathbb{R}^N$ lồi. Một đơn hình kỳ dị $\lambda \colon \Delta^n \to Y$ là *tuyến tính* nếu $\lambda(\sum t_i e_i) = \sum t_i w_i$ với các điểm $w_i$ nào đó, và ta viết $\lambda = [w_0, \dots, w_n]$. Các xích tuyến tính tạo thành một phức con, mà ta tăng cường bởi $\mathbb{Z}$ ở bậc $-1$, được sinh bởi $[\varnothing]$ với $\partial [w_0] = [\varnothing]$. Với $b \in Y$, nón $b [w_0, \dots, w_n] = [b, w_0, \dots, w_n]$, mở rộng tuyến tính với $b [\varnothing] = [b]$, thỏa mãn $\partial (b \alpha) = \alpha - b \, \partial \alpha$. Gọi $b_\lambda$ là ảnh của trọng tâm của $\Delta^n$. Định nghĩa $\operatorname{Sd}$ và $T$ trên các xích tuyến tính bằng quy nạp theo $n$:
$$ \operatorname{Sd} [\varnothing] = [\varnothing], \quad \operatorname{Sd} \lambda = b_\lambda (\operatorname{Sd} \partial \lambda), \qquad T [\varnothing] = 0, \quad T \lambda = b_\lambda (\lambda - T \partial \lambda) . $$
Với ánh xạ đồng nhất của $\Delta^n$, $\operatorname{Sd}$ cho các đơn hình $n$ chiều của phép chia trọng tâm kèm dấu. Theo quy nạp, $\partial \operatorname{Sd} \lambda = \operatorname{Sd} \partial \lambda - b_\lambda (\operatorname{Sd} \partial \partial \lambda) = \operatorname{Sd} \partial \lambda$. Hơn nữa $\partial (\lambda - T \partial \lambda) = \operatorname{Sd} \partial \lambda$ theo quy nạp, nên $\partial T \lambda = \lambda - T \partial \lambda - \operatorname{Sd} \lambda$. Do đó $\partial T + T \partial = \mathrm{id} - \operatorname{Sd}$.
2. Với một đơn hình kỳ dị $\sigma \colon \Delta^n \to X$, đặt $\operatorname{Sd} \sigma = \sigma_\# \operatorname{Sd}(\mathrm{id}_{\Delta^n})$ và $T \sigma = \sigma_\# T(\mathrm{id}_{\Delta^n})$. Một ánh xạ tuyến tính gửi trọng tâm tới trọng tâm, nên các công thức này khớp với bước 1 trên các đơn hình tuyến tính, và chúng giao hoán với $f_\#$ với mỗi ánh xạ $f$. Do đó $\partial \operatorname{Sd} = \operatorname{Sd} \partial$ và $\partial T + T \partial = \mathrm{id} - \operatorname{Sd}$ trên $C_\bullet(X)$. Các đơn hình của $\operatorname{Sd}^m \sigma$ và của $T \sigma$ có ảnh nằm trong ảnh của $\sigma$. Đặt $D_m = \sum_{0 \le i < m} T \operatorname{Sd}^i$. Khi đó $\partial D_m + D_m \partial = \sum_{i < m} (\operatorname{Sd}^i - \operatorname{Sd}^{i+1}) = \mathrm{id} - \operatorname{Sd}^m$.
3. Cho $\sigma \colon \Delta^n \to X$. Các tập $\sigma^{-1}(\operatorname{int} U)$, $U \in \mathcal{U}$, là một phủ mở của $\Delta^n$, và phủ này có một số Lebesgue (@thm:cpt-lebesgue-number). Theo @lem:exc-diameter, có một số nhỏ nhất $m(\sigma)$ sao cho $\sigma$ gửi mỗi đơn hình của phép chia của $\Delta^n$ ở mức $m(\sigma)$ vào một tập của $\mathcal{U}$. Khi đó $\operatorname{Sd}^m \sigma$ nằm trong $C^{\mathcal{U}}_n(X)$ với $m \ge m(\sigma)$. Phép chia của một mặt là một mặt của phép chia, nên $m(\tau) \le m(\sigma)$ với mỗi mặt $\tau$ của $\sigma$. Đặt $D \sigma = D_{m(\sigma)} \sigma$ và $\rho = \mathrm{id} - \partial D - D \partial$. Khi đó $\rho$ là một ánh xạ xích, và
$$ \rho \sigma = \operatorname{Sd}^{m(\sigma)} \sigma + D_{m(\sigma)} \partial \sigma - D \partial \sigma . $$
Với mỗi mặt $\tau$ trong $\partial \sigma$, số hạng $D_{m(\sigma)} \tau - D_{m(\tau)} \tau$ là tổng các $T \operatorname{Sd}^i \tau$ với $m(\tau) \le i < m(\sigma)$. Các số hạng này nhỏ, vì $\operatorname{Sd}^i \tau$ nhỏ và $T$ giữ nguyên ảnh. Vậy $\rho \sigma$ nhỏ. Nếu $\sigma$ nhỏ thì $m(\sigma) = 0$ và $m(\tau) = 0$ với các mặt của nó, nên $\rho \sigma = \sigma$.

Vậy $\rho \iota = \mathrm{id}$, và $\iota \rho$ đồng luân xích với $\mathrm{id}$. Theo @prop:shom-chain-homotopy, $\iota_*$ và $\rho_*$ là các đẳng cấu ngược nhau. Mọi xích dựng từ $\sigma$ đều có các đơn hình nằm trong ảnh của $\sigma$, và điều này cho khẳng định cuối cùng.
:::

::: figure fig:exc-small-simplices {fig=g5-exc-small-simplices width=0.9}
Các xích nhỏ. (a) Một đơn hình kỳ dị $2$ chiều có ảnh gặp cả hai tập $U$ và $V$ của một phủ mở. (b) Sau hai lần chia trọng tâm, mỗi tam giác nhỏ nằm trong $U$ hoặc trong $V$. Xích $\operatorname{Sd}^2 \sigma$ là một tổng có dấu của các tam giác nhỏ này.
:::

::: proof
Chứng minh @thm:exc-excision. Dùng dạng thứ hai, và đặt $\mathcal{U} = \{ A, B \}$. Khi đó $C^{\mathcal{U}}_n(X) = C_n(A) + C_n(B)$. Phép nhúng cảm sinh một đẳng cấu
$$ C_n(B) / C_n(A \cap B) \to (C_n(A) + C_n(B)) / C_n(A) , $$
vì cả hai nhóm đều tự do trên các đơn hình nằm trong $B$ nhưng không nằm trong $A$. Vậy $H_n(B, A \cap B)$ là đồng điều của $C^{\mathcal{U}}_\bullet(X) / C_\bullet(A)$. Còn phải chứng minh phép nhúng $C^{\mathcal{U}}_\bullet(X) / C_\bullet(A)$ vào $C_\bullet(X) / C_\bullet(A)$ cảm sinh các đẳng cấu. Các phép nhúng gửi dãy khớp ngắn $0 \to C_\bullet(A) \to C^{\mathcal{U}}_\bullet(X) \to C^{\mathcal{U}}_\bullet(X) / C_\bullet(A) \to 0$ tới dãy của cặp $(X, A)$. Theo ý 2 của @thm:exc-long-exact, ta được một ánh xạ giữa các dãy khớp dài. Trên $H_n(A)$ nó là ánh xạ đồng nhất, và trên $H^{\mathcal{U}}_n(X)$ nó là một đẳng cấu theo @prop:exc-small-chains. Bổ đề năm (@prop:exc-five-lemma) cho phần còn lại.
:::

## Cặp tốt

::: definition def:exc-good-pair (Cặp tốt)
Một cặp $(X, A)$ là một **cặp tốt** nếu $A$ là một không gian con đóng khác rỗng của $X$ và là một co rút biến dạng của một tập đóng $V$ có phần trong chứa $A$.
:::

::: lean def:exc-good-pair
:::

Chẳng hạn, $(D^n, S^{n-1})$ là một cặp tốt, với $V = \{ x : \frac{1}{2} \le |x| \le 1 \}$. Một điểm $x$ có một lân cận đóng đồng phôi với một đĩa đóng cho một cặp tốt $(X, \{ x \})$.

::: proposition prop:exc-good-pair-quotient (Cặp tốt và không gian thương) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Với một cặp tốt $(X, A)$, ánh xạ thương $q \colon (X, A) \to (X / A, A / A)$ cảm sinh các đẳng cấu $H_n(X, A) \to H_n(X / A, A / A) \cong \tilde{H}_n(X / A)$ với mọi $n$.
:::

::: proof
Viết $\bar{Y}$ cho ảnh $q(Y)$ của một tập $Y$, nên $\bar{A}$ là một điểm. Các ánh xạ cảm sinh bởi các phép nhúng và bởi $q$ tạo thành một biểu đồ giao hoán:
$$ \begin{array}{ccccc} H_n(X, A) & \to & H_n(X, V) & \leftarrow & H_n(X \setminus A, V \setminus A) \\ \downarrow & & \downarrow & & \downarrow \\ H_n(\bar{X}, \bar{A}) & \to & H_n(\bar{X}, \bar{V}) & \leftarrow & H_n(\bar{X} \setminus \bar{A}, \bar{V} \setminus \bar{A}) \end{array} $$
Phép nhúng $A \to V$ là một tương đương đồng luân, nên $H_n(V, A) = 0$ theo trường hợp 2 của Mục 7.2. Khi đó dãy của bộ ba $(X, V, A)$ cho thấy ánh xạ trên bên trái là một đẳng cấu. Tập $V$ đóng và bão hòa, nên $q$ thu hẹp thành một ánh xạ thương $V \to \bar{V}$. Phép co rút biến dạng của $V$ giữ cố định $A$, nên nó chuyển xuống $\bar{V}$ theo @cor:htpy-quotient-homotopy, và ánh xạ dưới bên trái cũng là một đẳng cấu. Hai ánh xạ bên phải là đẳng cấu theo định lý cắt bỏ, cắt bỏ $A$ và $\bar{A}$. Cuối cùng, $q$ là một phép đồng phôi từ tập mở bão hòa $X \setminus A$ lên $\bar{X} \setminus \bar{A}$, nên ánh xạ dọc bên phải là một đẳng cấu. Do đó ánh xạ dọc bên trái cũng vậy. Sau cùng $H_n(\bar{X}, \bar{A}) \cong \tilde{H}_n(\bar{X})$ theo trường hợp 1 của Mục 7.2.
:::

## Đồng điều đơn hình và đồng điều kỳ dị

Mục 6.7 đã phát biểu rằng đồng điều đơn hình và đồng điều kỳ dị trùng nhau, trong @thm:shom-simplicial-singular. Bước đầu tiên của chứng minh là cặp gồm một đơn hình và biên của nó. Gọi $\mathrm{id}_k$ là ánh xạ đồng nhất của $\Delta^k$, một đơn hình kỳ dị $k$ chiều. Nó là một chu trình tương đối của $(\Delta^k, \partial \Delta^k)$.

::: lemma lem:exc-simplex-pair (Một đơn hình và biên của nó) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Nhóm $H_n(\Delta^k, \partial \Delta^k)$ là nhóm cyclic vô hạn, sinh bởi $[\mathrm{id}_k]$, khi $n = k$, và bằng $0$ khi $n \ne k$.
:::

::: proof
Quy nạp theo $k$. Với $k = 0$, cặp là một điểm và tập rỗng, nên đây là @thm:shom-point. Với $k = 1$, cặp là $(I, \partial I)$, trường hợp 3 của danh sách sau @prop:exc-pair-sequence. Cho $k \ge 2$. Gọi $F$ là mặt của $\Delta^k$ đối diện với $e_0$, và gọi $\Lambda$ là hợp của các mặt còn lại. Các tập $\Delta^k$ và $\Lambda$ có hình sao đối với $e_0$, nên chúng co rút được và $H_n(\Delta^k, \Lambda) = 0$. Khi đó dãy của bộ ba $(\Delta^k, \partial \Delta^k, \Lambda)$ cho một đẳng cấu $\partial \colon H_n(\Delta^k, \partial \Delta^k) \to H_{n-1}(\partial \Delta^k, \Lambda)$.

Phép nhúng $(F, \partial F) \to (\partial \Delta^k, \Lambda)$ là một ánh xạ giữa các cặp tốt, với phép chiếu xuyên tâm từ trọng tâm của $F$ làm phép co rút biến dạng. Nó cảm sinh một phép đồng phôi $F / \partial F \to \partial \Delta^k / \Lambda$, một song ánh liên tục từ một không gian compact lên một không gian Hausdorff. Vậy nó cảm sinh các đẳng cấu trên đồng điều, theo @prop:exc-good-pair-quotient. Cuối cùng, $(F, \partial F)$ là $(\Delta^{k-1}, \partial \Delta^{k-1})$ qua một ánh xạ tuyến tính, và điều này cho các nhóm.

Về phần tử sinh, $\partial \, \mathrm{id}_k$ là tổng có dấu các mặt của $\Delta^k$, và mọi mặt trừ $F$ đều nằm trong $\Lambda$. Vậy $\partial [\mathrm{id}_k]$ là lớp của $F$, chính là ảnh của $[\mathrm{id}_{k-1}]$.
:::

Giờ ta chứng minh @thm:shom-simplicial-singular. Cho $X$ là một phức Delta, và gọi $X^k$ là hợp các đơn hình có số chiều không vượt quá $k$ trong $|X|$. Nó là khung $k$ chiều của phức CW $|X|$, và là không gian của phức Delta gồm các đơn hình có số chiều không vượt quá $k$.

::: proof (Chứng minh @thm:shom-simplicial-singular)
Thứ nhất, $(X^k, X^{k-1})$ là một cặp tốt với $k \ge 1$. Hãy bỏ khỏi $X^k$ một quả cầu mở nhỏ quanh trọng tâm của mỗi đơn hình $k$ chiều. Phép chiếu xuyên tâm từ các trọng tâm co rút biến dạng phần còn lại lên $X^{k-1}$. Nó liên tục theo @cor:htpy-quotient-homotopy, vì nó giữ cố định biên của mỗi đơn hình. Các ánh xạ đặc trưng cho một ánh xạ cặp $\Phi$ từ hợp rời của các cặp $(\Delta^k_x, \partial \Delta^k_x)$, mỗi cặp ứng với một $x \in X_k$, tới $(X^k, X^{k-1})$.

Cả hai không gian thương đều là hợp rời của các $\Delta^k_x$ với mọi biên bị co về một điểm. Vậy $\Phi_*$ là một đẳng cấu theo @prop:exc-good-pair-quotient. Các xích kỳ dị của một hợp rời là tổng trực tiếp các xích kỳ dị của các mảnh, vì $\Delta^n$ liên thông. Theo @lem:exc-simplex-pair, $H_n(X^k, X^{k-1})$ là nhóm tự do trên các lớp $[\sigma_x]$ với $x \in X_k$ khi $n = k$, và bằng $0$ khi $n \ne k$. Phức xích đơn hình của cặp là tự do trên $X_k$ ở bậc $k$ và bằng $0$ ở các bậc khác. Vậy $\theta_*$ gửi một cơ sở tới một cơ sở, và nó là một đẳng cấu trên các cặp này.

Thứ hai, $\theta_*$ là một đẳng cấu trên mỗi $X^k$, bằng quy nạp theo $k$. Trên $X^0$, một tập rời rạc các điểm, cả hai đồng điều đều tự do trên các điểm ở bậc $0$ và bằng $0$ ở các bậc khác (@thm:shom-h0, @thm:shom-point). Ánh xạ $\theta$ giao hoán với các phép nhúng và các ánh xạ thương. Theo ý 2 của @thm:exc-long-exact, nó gửi dãy của cặp $(X^k, X^{k-1})$ cho đồng điều đơn hình tới dãy tương ứng cho đồng điều kỳ dị. Trong
$$ H_{n+1}(X^k, X^{k-1}) \to H_n(X^{k-1}) \to H_n(X^k) \to H_n(X^k, X^{k-1}) \to H_{n-1}(X^{k-1}) , $$
bốn ánh xạ ở ngoài là đẳng cấu, nên ánh xạ ở giữa là một đẳng cấu theo @prop:exc-five-lemma.

Thứ ba, cho $X$ có số chiều bất kỳ. Với $k > n + 1$, các dãy của các cặp $(X^k, X^{k-1})$ cho thấy $H_n(X^{n+1}) \to H_n(X^k)$ là một đẳng cấu, với cả hai lý thuyết. Một xích kỳ dị là một tổng hữu hạn các đơn hình có ảnh compact, nên nó nằm trong một khung $X^k$ nào đó theo @thm:cw-compact-finite. Vậy mỗi lớp của $H_n(|X|)$ đến từ một $H_n(X^k)$ nào đó, và một chu trình của $X^{n+1}$ là biên trong $|X|$ thì là biên trong một $X^k$ nào đó. Do đó $H_n(X^{n+1}) \to H_n(|X|)$ là một đẳng cấu. Điều tương tự đúng với các xích đơn hình, và $\theta_*$ giao hoán với các ánh xạ này.
:::

Một phức con $A$ của một phức Delta $X$ là một họ các tập con $A_n \subseteq X_n$ mà các ánh xạ mặt gửi vào nhau. Không gian $|A|$ của nó là một không gian con đóng của $|X|$, một hợp các ô đóng. Các xích đơn hình của $A$ tạo thành một phức con của các xích đơn hình của $X$, và phức thương cho đồng điều đơn hình $H^\Delta_n(X, A)$ của cặp.

::: proposition prop:exc-simplicial-singular (Phép so sánh cho các cặp) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $A$ là một phức con của một phức Delta $X$. Khi đó $\theta$ cảm sinh các đẳng cấu $H^\Delta_n(X, A) \to H_n(|X|, |A|)$ với mọi $n$. Các đẳng cấu này giao hoán với các ánh xạ của các dãy của cặp.
:::

::: proof
Ánh xạ $\theta$ gửi các xích đơn hình của $A$ tới các xích kỳ dị của $|A|$. Vậy nó gửi dãy khớp ngắn các xích đơn hình của cặp tới dãy kỳ dị, và ý 2 của @thm:exc-long-exact cho ánh xạ giữa các dãy khớp dài. Trong mỗi khối năm số hạng, các ánh xạ trên đồng điều của $A$ và của $X$ là đẳng cấu theo @thm:shom-simplicial-singular. Vậy ánh xạ trên số hạng giữa $H_n(X, A)$ là một đẳng cấu theo @prop:exc-five-lemma.
:::

Vậy các số Betti của một phức Delta hữu hạn, được tính từ các ma trận biên của nó trong Chương 6, là hạng của các nhóm đồng điều kỳ dị của nó. Chúng chỉ phụ thuộc vào không gian, không phụ thuộc vào phức Delta.

::: check chk:exc-excision
1. Cho $X = S^1$, $A$ là nửa đường tròn trên đóng và $Z$ là cực bắc. @thm:exc-excision có áp dụng được không? $(X \setminus Z, A \setminus Z)$ là gì?
2. Phép chia trọng tâm của một tứ diện có bao nhiêu đơn hình $3$ chiều?
3. $(\mathbb{R}, \mathbb{Q})$ có phải là một cặp tốt không?
:::
