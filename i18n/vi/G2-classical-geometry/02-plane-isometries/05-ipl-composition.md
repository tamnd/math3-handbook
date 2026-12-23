---
title: Phép hợp và phép liên hợp
source: content/G2-classical-geometry/02-plane-isometries/05-ipl-composition.md
source_hash: "e5afd1ba"
translator: agent
reviewed_by: ""
---

Sự tự do trong @prop:ipl-two-reflections biến các tích của phép đẳng cự thành một trò chơi với các đường thẳng. Ví dụ đầu tiên là tích của hai phép quay quanh hai điểm khác nhau.

::: proposition prop:ipl-rotation-product (Tích của hai phép quay) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $P \ne Q$, và cho $\alpha$ và $\beta$ là các góc nằm ngặt giữa $0$ và $2\pi$.

1. Nếu $\alpha + \beta$ khác $2\pi$ thì $\rho_{Q, \beta} \rho_{P, \alpha}$ là phép quay một góc $\alpha + \beta$ quanh một điểm $R$. Nếu $\alpha + \beta < 2\pi$ thì $R$ là đỉnh thứ ba của một tam giác $PQR$ có các góc tại $P$ và tại $Q$ là $\alpha/2$ và $\beta/2$.
2. Nếu $\alpha + \beta = 2\pi$ thì $\rho_{Q, \beta} \rho_{P, \alpha}$ là một phép tịnh tiến.
:::

::: proof
Cho $\ell$ là đường thẳng $PQ$. Theo @prop:ipl-two-reflections, ta có thể viết $\rho_{P, \alpha} = \sigma_\ell \sigma_m$, trong đó $m$ đi qua $P$ và góc từ $m$ đến $\ell$ là $\alpha/2$. Tương tự, $\rho_{Q, \beta} = \sigma_n \sigma_\ell$, trong đó $n$ đi qua $Q$ và góc từ $\ell$ đến $n$ là $\beta/2$. Khi đó
$$\rho_{Q, \beta} \rho_{P, \alpha} = \sigma_n \sigma_\ell \sigma_\ell \sigma_m = \sigma_n \sigma_m.$$
Các đường thẳng $m$ và $n$ tạo các góc $\alpha/2$ và $\beta/2$ với $\ell$, như trong @fig:ipl-rotations. Chúng song song khi và chỉ khi $\alpha/2 + \beta/2 = \pi$, và khi đó tích là một phép tịnh tiến. Nếu không thì chúng gặp nhau tại một điểm $R$, và góc từ $m$ đến $n$ là $\alpha/2 + \beta/2$. Vậy tích là phép quay quanh $R$ một góc $\alpha + \beta$.
:::

::: figure fig:ipl-rotations {fig=g2-ipl-rotations width=0.6}
Tích của hai phép quay. Đường thẳng $m$ qua $P$ tạo góc $\alpha/2$ với đường thẳng $PQ$, và đường thẳng $n$ qua $Q$ tạo góc $\beta/2$. Phép quay $\rho_{P, \alpha}$ là $\sigma_\ell \sigma_m$, và $\rho_{Q, \beta}$ là $\sigma_n \sigma_\ell$. Tích của chúng $\sigma_n \sigma_m$ là phép quay quanh $R$ một góc $\alpha + \beta$.
:::

Tiếp theo ta lấy liên hợp. Trong một nhóm, liên hợp của $h$ bởi $g$ là $g h g^{-1}$. Với các phép đẳng cự, đó là ánh xạ $h$ nhìn qua $g$: nó làm tại $g(P)$ điều mà $h$ làm tại $P$.

::: proposition prop:ipl-conjugation (Liên hợp của các phép đẳng cự) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $g(x) = Ax + b$ là một phép đẳng cự.

1. $g \tau_{\mathbf{v}} g^{-1} = \tau_{A\mathbf{v}}$.
2. $g \sigma_\ell g^{-1} = \sigma_{g(\ell)}$.
3. $g \rho_{P, \theta} g^{-1} = \rho_{g(P), \theta}$ nếu $g$ thuận, và bằng $\rho_{g(P), -\theta}$ nếu $g$ nghịch.
4. Liên hợp của một phép đối xứng trượt có trục $\ell$ và vectơ $\mathbf{v}$ là một phép đối xứng trượt có trục $g(\ell)$ và vectơ $A\mathbf{v}$.
:::

::: proof
(1) Nghịch đảo là $g^{-1}(x) = A^{-1}(x - b)$, nên $g \tau_{\mathbf{v}} g^{-1}(x) = A(A^{-1}(x - b) + \mathbf{v}) + b = x + A\mathbf{v}$.

(2) Ánh xạ $h = g \sigma_\ell g^{-1}$ là nghịch, theo các định thức. Nó giữ nguyên mỗi điểm $g(X)$ với $X$ nằm trên $\ell$. Các điểm này tạo thành đường thẳng $g(\ell)$, theo @lem:ipl-lines-to-lines và vì $g$ là một song ánh. Một phép đẳng cự nghịch có một đường thẳng các điểm bất động là một phép phản xạ, theo @thm:ipl-chasles, nên $h = \sigma_{g(\ell)}$.

(3) Ánh xạ $h = g \rho_{P, \theta} g^{-1}$ là thuận và giữ nguyên $g(P)$, nên nó là một phép quay quanh $g(P)$. Phần tuyến tính của nó là $A R_\theta A^{-1}$. Nó bằng $R_\theta$ nếu $A$ là một ma trận quay, vì các ma trận quay giao hoán với nhau. Nó bằng $R_{-\theta}$ nếu $A$ là một ma trận phản xạ, vì $S_\varphi R_\theta S_\varphi = R_{-\theta}$ theo công thức $S_\beta S_\alpha = R_{2(\beta - \alpha)}$.

(4) Viết phép đối xứng trượt dưới dạng $\tau_{\mathbf{v}} \sigma_\ell$, và dùng $g \tau_{\mathbf{v}} \sigma_\ell g^{-1} = (g \tau_{\mathbf{v}} g^{-1})(g \sigma_\ell g^{-1})$ cùng với (1) và (2). Vectơ $A\mathbf{v}$ song song với $g(\ell)$.
:::

Mệnh đề này cho ta [[conjugacy-class|các lớp liên hợp]] của $E(2)$. Mỗi đường thẳng là $g(\ell)$ với một phép đẳng cự $g$ nào đó, nên mọi phép phản xạ đều liên hợp với nhau. Hai phép tịnh tiến liên hợp khi và chỉ khi các vectơ của chúng có cùng độ dài. Hai phép quay một góc $\theta$ và $\theta'$, với $\theta$ không phải là bội của $2\pi$, liên hợp khi và chỉ khi $\theta' = \pm\theta$ sai khác một bội của $2\pi$. Hai phép đối xứng trượt liên hợp khi và chỉ khi các vectơ của chúng có cùng độ dài. Trong mỗi trường hợp, đại lượng mà lớp giữ nguyên là một khoảng cách hoặc một góc. Đây là dấu vết đầu tiên của một nguyên lý của Chương 12: các bất biến của một hình học là các đại lượng mà nhóm của nó giữ nguyên.

Bây giờ ta tìm các nhóm con hữu hạn của $E(2)$. Một hình bị chặn, như một bông hoa hay mặt bằng của một tòa nhà, có một nhóm đối xứng không chứa phép tịnh tiến nào, và thường thì nhóm đó hữu hạn. Mỗi điểm là trọng tâm của hữu hạn điểm, và các phép đẳng cự giữ nguyên trọng tâm, vì chúng là afin: với các trọng số $\lambda_i$ có tổng bằng $1$,
$$g\Big(\sum_i \lambda_i x_i\Big) = A \sum_i \lambda_i x_i + b = \sum_i \lambda_i (A x_i + b) = \sum_i \lambda_i\, g(x_i).$$

::: theorem thm:ipl-leonardo (Các nhóm hữu hạn các phép đẳng cự) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ là một nhóm con hữu hạn của $E(2)$ có $n$ phần tử. Khi đó mọi phần tử của $G$ giữ nguyên một điểm $c$, và một trong hai điều sau xảy ra:

1. $G$ là nhóm cyclic gồm các phép quay quanh $c$ một góc là bội của $2\pi/n$;
2. $n = 2k$, và $G$ là một [[dihedral-group|nhóm nhị diện]] $D_k$: nó có $k$ phép quay quanh $c$ một góc là bội của $2\pi/k$ và các phép phản xạ qua $k$ đường thẳng đi qua $c$.
:::

::: proof
Lấy một điểm $x_0$, và cho $c$ là trọng tâm của các ảnh của nó: $c = \frac{1}{n} \sum_{h \in G} h(x_0)$. Với $g$ thuộc $G$, quy tắc trọng tâm cho $g(c) = \frac{1}{n} \sum_{h} gh(x_0) = c$, vì $h \mapsto gh$ là một song ánh của $G$. Dời $c$ đến $O$ bằng một phép tịnh tiến; việc này liên hợp $G$, và theo @prop:ipl-conjugation, phép quay vẫn là phép quay và phép phản xạ vẫn là phép phản xạ. Vậy ta có thể giả sử $G$ giữ nguyên $O$. Khi đó $G$ là một nhóm con của $O(2)$.

Các phép quay của $G$ tạo thành một nhóm con $H$ có $m$ phần tử. Nếu $m = 1$, cho $\theta = 2\pi$. Nếu không, cho $\theta$ là góc nhỏ nhất trong $(0, 2\pi)$ của một phép quay $R_\theta$ thuộc $H$. Với mỗi $R_\psi$ thuộc $H$, viết $\psi = q\theta + r$ với $0 \le r < \theta$. Khi đó $R_r = R_\psi R_\theta^{-q}$ thuộc $H$, nên $r = 0$ theo cách chọn $\theta$. Vậy $H$ là nhóm cyclic sinh bởi $R_\theta$, và $\theta = 2\pi/m$.

Nếu $G = H$, đây là trường hợp 1. Nếu không, $G$ có một phép phản xạ $s$. Với mỗi phần tử nghịch $g$ thuộc $G$, tích $s^{-1} g$ thuộc $H$. Vậy $G = H \cup sH$, $n = 2m$, và các phần tử của $sH$ là các ma trận nghịch giữ nguyên $O$: các phép phản xạ qua $m$ đường thẳng đi qua $O$. Phép quay $R_\theta$ và phép phản xạ $s$ thỏa mãn $s R_\theta s = R_\theta^{-1}$ theo @prop:ipl-conjugation, nên $G$ là nhóm nhị diện $D_m$ của @def:grp-dihedral.
:::

Định lý mang tên Leonardo da Vinci (1452 đến 1519). Trong các bài giảng về đối xứng năm 1952, Hermann Weyl kể rằng Leonardo đã liệt kê các đối xứng mà một công trình có tâm có thể có, và đã tìm ra các nhóm cyclic và các nhóm nhị diện [@weyl1952]. @fig:ipl-leonardo cho thấy một hoa văn của mỗi loại.

::: figure fig:ipl-leonardo {fig=g2-ipl-leonardo width=0.7}
(a) Một hoa văn có nhóm là nhóm cyclic cấp $5$, gồm các phép quay một góc là bội của $72^\circ$, không có gương nào. (b) Một hoa văn có nhóm là nhóm nhị diện cấp $10$, với năm gương đi qua tâm.
:::

::: check chk:ipl-composition
1. $\rho_{P, \pi} \rho_{Q, \pi}$ là gì với hai điểm $P \ne Q$?
2. Cho $g = \sigma_\ell$, ở đó ta gọi trục $x$ là $\ell$. Tìm $g \rho_{(0, 1), \pi/2} g^{-1}$.
3. Một nhóm hữu hạn các phép đẳng cự có thể chứa một phép tịnh tiến $\tau_{\mathbf{v}}$ với $\mathbf{v} \ne 0$ không?
:::
