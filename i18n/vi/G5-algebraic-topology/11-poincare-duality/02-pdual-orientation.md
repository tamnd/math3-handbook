---
title: "Các định hướng"
source: content/G5-algebraic-topology/11-poincare-duality/02-pdual-orientation.md
source_hash: "52974f58"
translator: agent
reviewed_by: ""
---

Một định hướng của một mặt là một chiều quay tại mỗi điểm, không nhảy đột ngột. Mục này phát biểu điều đó bằng đồng điều địa phương, để nó có nghĩa với mọi đa tạp, dù có hay không có cấu trúc trơn.

## Các định hướng địa phương

Trong suốt mục này, $M$ là một đa tạp có số chiều $n \ge 1$ (@def:ury-manifold), và $R$ là một vành giao hoán có $1$. Với $A \subseteq M$, ta viết
$$ H_k(M \mid A; R) = H_k(M, M \setminus A; R) , $$
và viết $H_k(M \mid x; R)$ khi $A = \{ x \}$. Ta bỏ $R$ khi $R = \mathbb{Z}$. Với $A \subseteq B$, phép nhúng các cặp $(M, M \setminus B) \to (M, M \setminus A)$ cho một ánh xạ hạn chế $H_k(M \mid B) \to H_k(M \mid A)$. Ta viết $\alpha_x$ cho ảnh của một lớp $\alpha$ trong $H_n(M \mid x)$.

Theo @prop:exc-manifold-local, $H_n(M \mid x) \cong \mathbb{Z}$ và $H_k(M \mid x) = 0$ với $k \ne n$. Trong $\mathbb{R}^n$, ánh xạ biên là một đẳng cấu $H_n(\mathbb{R}^n \mid x) \to \tilde{H}_{n-1}(\mathbb{R}^n \setminus x)$, nên chọn một phần tử sinh là chọn một phần tử sinh của $H_{n-1}$ của một mặt cầu nhỏ quanh $x$. Với $n = 2$, đó là một chiều quay quanh $x$.

::: definition def:pdual-local-orientation (Định hướng địa phương) {lean="none: định nghĩa dùng đồng điều địa phương, mà Mathlib không có"}
Một **định hướng địa phương** của $M$ tại một điểm $x$ là một phần tử sinh $\mu_x$ của nhóm cyclic vô hạn $H_n(M \mid x)$.
:::

Để so sánh các định hướng địa phương tại những điểm gần nhau, ta dùng các hình cầu. Một hình cầu trong $M$ là một tập mở $B = h^{-1}(D)$, trong đó $h \colon U \to h(U)$ là một bản đồ và $D$ là một hình cầu mở có bao đóng nằm trong $h(U)$. Các hình cầu lập thành một cơ sở của tôpô của $M$.

::: lemma lem:pdual-convex (Các tập lồi) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $K$ là một tập con lồi bị chặn của $\mathbb{R}^n$, và cho $y \in K$. Khi đó ánh xạ hạn chế $H_k(\mathbb{R}^n \mid K; R) \to H_k(\mathbb{R}^n \mid y; R)$ là một đẳng cấu với mọi $k$. Vậy $H_n(\mathbb{R}^n \mid K; R) \cong R$, và các nhóm còn lại bằng $0$. Điều tương tự đúng trong $M$ cho một hình cầu $B$ và một điểm $y \in B$.
:::

::: proof
Cho $S$ là một mặt cầu tâm $y$ chứa $K$ ở bên trong. Hãy đẩy mỗi điểm $z \ne y$ dọc theo tia từ $y$ qua $z$ tới điểm của tia này nằm trên $S$. Nếu $z \notin K$, đoạn đẩy này không chạm $K$, vì $K$ lồi và chứa $y$. Vậy $S$ là một co rút biến dạng của $\mathbb{R}^n \setminus K$ và của $\mathbb{R}^n \setminus y$, và phép nhúng $\mathbb{R}^n \setminus K \to \mathbb{R}^n \setminus y$ cảm sinh các đẳng cấu trên đồng điều. Bổ đề năm (@prop:exc-five-lemma), áp dụng cho các dãy của hai cặp, cho khẳng định thứ nhất, và @prop:exc-manifold-local cho các nhóm. Với một hình cầu, phép cắt bỏ (@thm:exc-excision) thay $M$ bằng miền $U$ của bản đồ của nó, rồi $h$ thay $U$ bằng một tập mở của $\mathbb{R}^n$, và tập đó lại được thay bằng $\mathbb{R}^n$.
:::

Vậy với một hình cầu $B$, mỗi phần tử sinh $\mu_B$ của $H_n(M \mid B)$ cho cùng lúc một định hướng địa phương tại mỗi điểm của $B$ (@fig:pdual-local-orientation).

::: figure fig:pdual-local-orientation {fig=g5-pdual-local-orientation width=0.75}
Các định hướng địa phương của một mặt. Một hình cầu $B$ mang một phần tử sinh $\mu_B$ của $H_2(M \mid B)$. Các ảnh của nó tại các điểm $x$ và $y$ của $B$ là các định hướng địa phương $\mu_x$ và $\mu_y$, được vẽ thành những vòng tròn nhỏ có cùng chiều quay.
:::

::: definition def:pdual-orientation (Định hướng) {lean="none: định nghĩa dùng đồng điều địa phương, mà Mathlib không có"}
Một **định hướng đồng điều** của $M$, gọi tắt là một định hướng, là một hàm $x \mapsto \mu_x$ gán một định hướng địa phương $\mu_x$ cho mỗi điểm $x$ và nhất quán địa phương. Điều này nghĩa là mỗi điểm có một hình cầu $B$ và một lớp $\mu_B \in H_n(M \mid B)$ với $(\mu_B)_y = \mu_y$ với mọi $y \in B$. Đa tạp là định hướng được nếu nó có một định hướng, và là đã định hướng khi một định hướng đã được chọn.
:::

Không gian $\mathbb{R}^n$ định hướng được. Cho $D_r$ là hình cầu mở bán kính $r$ quanh $0$. Theo @lem:pdual-convex, các ánh xạ hạn chế $H_n(\mathbb{R}^n \mid D_r) \to H_n(\mathbb{R}^n \mid D_s)$ với $s < r$ là các đẳng cấu. Vậy một phần tử sinh tại $0$ cho các phần tử sinh tương thích của mọi nhóm này, và các ảnh của chúng cho các định hướng địa phương. Một tập con mở của một đa tạp đã định hướng được định hướng bởi cùng các định hướng địa phương đó, theo phép cắt bỏ.

## Hệ số trong một vành

Theo định lý hệ số phổ dụng cho đồng điều (@thm:coh-uct-homology), $H_n(M \mid x; R) \cong \mathbb{Z} \otimes R \cong R$. Một phần tử sinh của $R$ như một $R$-môđun là một phần tử khả nghịch của $R$.

::: definition def:pdual-r-orientation (Định hướng với hệ số) {lean="none: định nghĩa dùng đồng điều địa phương, mà Mathlib không có"}
Một **định hướng với hệ số trong một vành** $R$, hay một $R$-định hướng, là một hàm $x \mapsto \mu_x$ sao cho mỗi $\mu_x$ sinh ra $H_n(M \mid x; R)$ như một $R$-môđun. Nó cũng phải nhất quán địa phương như trong @def:pdual-orientation.
:::

Một định hướng cho một $R$-định hướng, qua ánh xạ $\mathbb{Z} \to R$. Với $R = \mathbb{Z}/2$, điều kiện trên các phần tử sinh là rỗng, vì $1$ là phần tử khả nghịch duy nhất.

::: proposition prop:pdual-z2-orientable (Mọi đa tạp đều định hướng được trên Z/2) {lean="none: phát biểu dùng định hướng, mà thư viện này chưa định nghĩa"}
Mỗi đa tạp có đúng một $\mathbb{Z}/2$-định hướng.
:::

::: proof
Cho $\mu_x$ là phần tử khác không của $H_n(M \mid x; \mathbb{Z}/2) \cong \mathbb{Z}/2$. Với một hình cầu $B$, nhóm $H_n(M \mid B; \mathbb{Z}/2)$ là $\mathbb{Z}/2$, và theo @lem:pdual-convex phần tử khác không của nó được gửi tới $\mu_y$ với mỗi $y \in B$. Vậy $x \mapsto \mu_x$ nhất quán địa phương. Không có lựa chọn nào khác.
:::

## Phủ kép định hướng

Cho $\hat{M}$ là tập các cặp $(x, \mu_x)$, trong đó $x \in M$ và $\mu_x$ là một định hướng địa phương tại $x$, và đặt $p(x, \mu_x) = x$. Với một hình cầu $B$ và một phần tử sinh $\mu_B$ của $H_n(M \mid B)$, đặt
$$ U(\mu_B) = \{ (y, (\mu_B)_y) : y \in B \} . $$
Nếu $(y, \mu_y)$ nằm trong $U(\mu_B)$ và trong $U(\mu_{B'})$, hãy lấy một hình cầu $B''$ quanh $y$ nằm trong $B \cap B'$, và cho $\mu_{B''}$ là ảnh của $\mu_B$. Theo @lem:pdual-convex, các lớp $\mu_{B''}$ và ảnh của $\mu_{B'}$ trùng nhau, vì cả hai đều được gửi tới $\mu_y$. Vậy $U(\mu_{B''})$ nằm trong cả hai tập, và các tập $U(\mu_B)$ là một cơ sở của một tôpô trên $\hat{M}$.

::: proposition prop:pdual-orientation-cover (Phủ kép định hướng) {lean="none: phát biểu dùng định hướng, mà thư viện này chưa định nghĩa"}
1. Ánh xạ $p \colon \hat{M} \to M$ là một ánh xạ phủ hai lá.
2. Một định hướng của $M$ cũng chính là một lát cắt của $p$, tức một ánh xạ $s \colon M \to \hat{M}$ với $p \circ s = \mathrm{id}$.
3. Cho $M$ liên thông. Khi đó $M$ định hướng được đúng khi $\hat{M}$ không liên thông, và khi đó $M$ có đúng hai định hướng.
4. Nếu $M$ liên thông và $\pi_1(M)$ không có nhóm con chỉ số $2$, thì $M$ định hướng được. Nói riêng, mỗi đa tạp đơn liên đều định hướng được.
:::

::: proof
1. Trên một hình cầu $B$, tập $p^{-1}(B)$ là hợp của $U(\mu_B)$ và $U(-\mu_B)$. Chúng rời nhau, vì $\mu_y \ne -\mu_y$ trong $\mathbb{Z}$. Ánh xạ $p$ là một song ánh từ mỗi tập đó lên $B$. Nó gửi các tập mở cơ sở nằm trong $U(\mu_B)$ lên các hình cầu nằm trong $B$, nên nó là một phép đồng phôi lên $B$.
2. Một hàm $s(x) = (x, \mu_x)$ liên tục tại $x$ khi $s$ gửi một lân cận của $x$ vào mỗi tập cơ sở $U(\mu_B)$ chứa $s(x)$. Đây chính là tính nhất quán địa phương của @def:pdual-orientation.
3. Một định hướng $\mu$ cho hai tập mở rời nhau $s(M)$ và $(-s)(M)$, phủ $\hat{M}$. Ngược lại, cho $W \subseteq \hat{M}$ vừa mở vừa đóng, khác rỗng và khác toàn bộ $\hat{M}$. Trên một hình cầu $B$, tập $W$ chứa toàn bộ $U(\mu_B)$ hoặc không chứa điểm nào của nó, vì $B$ liên thông. Vậy số điểm của $W$ nằm trên $x$ là hằng địa phương, do đó là hằng trên $M$. Số đó bằng $1$, vì $W$ khác rỗng và khác $\hat{M}$. Khi đó $W$ là ảnh của một lát cắt. Hai định hướng trùng nhau trên một tập mở và ngược nhau trên một tập mở, nên trên một $M$ liên thông chúng bằng nhau hoặc ngược nhau.
4. Giả sử $M$ không định hướng được. Khi đó $\hat{M}$ liên thông theo phần 3, và nó liên thông đường địa phương, vì $p$ là một phép đồng phôi địa phương. Vậy nó liên thông đường, và theo @prop:covr-sheets nhóm con $p_* \pi_1(\hat{M})$ có chỉ số $2$ trong $\pi_1(M)$.
:::

Vậy $S^n$ định hướng được với $n \ge 2$, và $\mathbb{C}P^n$ cũng vậy, vì nó đơn liên (Mục 11.6). Dải Möbius mở là ví dụ tiêu biểu cho trường hợp còn lại. Một vòng tròn nhỏ có mũi tên, khi được di chuyển một vòng quanh đường tròn giữa của dải, quay về với chiều quay ngược lại (@fig:pdual-orientation-cover). Dải là một băng $[0, 1] \times (-1, 1)$ với $(0, t)$ được dán với $(1, -t)$, và ánh xạ $t \mapsto -t$ là một phép phản xạ. Các phép phản xạ có bậc $-1$ theo phần 6 của @thm:cell-degree-properties, và đây chính là sự đảo ngược chiều quay. Vậy hai điểm nằm trên một điểm của đường tròn giữa được nối với nhau bằng một đường trong $\hat{M}$, và $\hat{M}$ liên thông. Mục 11.3 chứng minh rằng $\mathbb{R}P^2$ và chai Klein không định hướng được.

::: figure fig:pdual-orientation-cover {fig=g5-pdual-orientation-cover width=0.85}
Dải Möbius như một băng có hai đầu được dán sau khi xoay nửa vòng. Một định hướng địa phương tại $x$, khi được di chuyển dọc theo đường tròn giữa, quay về $x$ thành định hướng ngược lại. Vậy phủ kép định hướng $\hat{M}$ liên thông. Nó là một hình vành khăn chạy hai vòng quanh dải.
:::

::: check chk:pdual-orientation
1. Hai định hướng địa phương của $\mathbb{R}$ tại một điểm $x$ là gì? Hãy mô tả chúng bằng ánh xạ biên vào $\tilde{H}_0(\mathbb{R} \setminus x)$.
2. Vì sao mỗi đa tạp với $\pi_1(M) \cong \mathbb{Z}/3$ đều có một định hướng?
3. Cho $M$ là hợp rời của hai đường tròn. $M$ có bao nhiêu định hướng, và $\hat{M}$ có bao nhiêu thành phần?
:::
