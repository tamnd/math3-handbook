---
title: "Tính tách cho ta điều gì"
source: content/G13-schemes/06-separated-and-proper/03-vlc-consequences.md
source_hash: "41c61630"
translator: agent
reviewed_by: ""
---

## Giao của các tập mở afin

Trong mặt phẳng có hai gốc, hai tập mở afin cắt nhau theo mặt phẳng bỏ đi gốc tọa độ, và giao này không phải là afin. Trong một lược đồ tách, điều này không thể xảy ra.

::: proposition prop:vlc-affine-intersection (Các tập mở afin cắt nhau theo các tập mở afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S = \operatorname{Spec} R$, và cho $X$ tách trên $S$. Nếu $U$ và $V$ là các tập mở afin của $X$ thì $U \cap V$ là afin. Vành $\mathcal{O}_X(U \cap V)$ được sinh bởi các ảnh của $\mathcal{O}_X(U)$ và $\mathcal{O}_X(V)$.
:::

::: proof
Chọn một phủ của $X$ gồm các tập mở afin, trong đó có $U$ và $V$. Khi đó khẳng định là một chiều của @prop:vlc-cover.
:::

Vậy một lược đồ tựa compact tách $X$ có một phủ hữu hạn gồm các tập mở afin $U_i$ với các giao afin. Khi đó các hàm trên $X$ là hạt nhân trong dãy khớp
$$ 0 \to \Gamma(X, \mathcal{O}_X) \to \prod_i \mathcal{O}_X(U_i) \to \prod_{i < j} \mathcal{O}_X(U_i \cap U_j) , \qquad (a_i) \mapsto (a_i - a_j) $$ {#eq:vlc-sections}
gồm hữu hạn môđun trên các vành mà ta đã biết. Ta dùng điều này trong @sec:vlc-proper. Thêm các hạng tử ở bên phải thì ta đi đến đối đồng điều của các bó (A10).

Cơ sở phải là afin. Mặt phẳng có hai gốc tách trên chính nó qua cấu xạ đồng nhất, và hai mặt phẳng afin của nó cắt nhau theo một lược đồ không afin.

## Đồ thị và sự bằng nhau

Cho $X$ và $Y$ là các lược đồ trên $S$. Đồ thị của một $S$-cấu xạ $u : X \to Y$ là cấu xạ $\Gamma_u = (\mathrm{id}_X, u) : X \to X \times_S Y$. Trong giải tích, đồ thị của một hàm liên tục là một tập đóng. Với các lược đồ, điều này phụ thuộc vào đích (@fig:vlc-graph).

::: figure fig:vlc-graph {fig=g13-vlc-graph width=0.95}
Hai đồ thị trên đường thẳng $X = \mathbb{A}^1$. Trái: đồ thị của $x \mapsto x^2$ trong tích với đường thẳng là đóng. Phải: đồ thị của phép bao hàm $X$ vào đường thẳng có hai gốc. Trên cặp có cả hai tọa độ bằng không, tích có hai điểm, và đồ thị chỉ chứa điểm phía dưới. Vòng tròn rỗng nằm trong bao đóng của đồ thị.
:::

::: proposition prop:vlc-graph (Đồ thị và bộ cân bằng là đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ và $Y$ là các lược đồ trên $S$ với $Y$ tách trên $S$, và cho $u, v : X \to Y$ là các $S$-cấu xạ.

1. Đồ thị $\Gamma_u : X \to X \times_S Y$ là một phép nhúng đóng.
2. Có một lược đồ con đóng $E$ của $X$ với tính chất sau. Một cấu xạ $h : T \to X$ phân tích qua $E$ khi và chỉ khi $u \circ h = v \circ h$.
3. Cấu xạ $u$ là hợp thành
$$ X \xrightarrow{\ \Gamma_u\ } X \times_S Y \xrightarrow{\ q\ } Y $$ {#eq:vlc-graph}
của một phép nhúng đóng và phép đổi cơ sở $q$ của $X \to S$.
:::

::: proof
Theo @exr:fpr-graph, đồ thị $\Gamma_u$ là phép đổi cơ sở của $\Delta_Y$ dọc theo $u \times \mathrm{id}_Y : X \times_S Y \to Y \times_S Y$. Phép đổi cơ sở $E$ của $\Delta_Y$ dọc theo $(u, v) : X \to Y \times_S Y$ có tính chất trong phần 2. Các phép nhúng đóng được bảo toàn khi đổi cơ sở. Phần 3 đúng vì thành phần thứ hai của $\Gamma_u$ là $u$.
:::

Phần 3 là một phương pháp. Cho $\mathbf{P}$ là một tính chất của các cấu xạ mà các phép nhúng đóng có, và được bảo toàn khi lấy hợp thành và khi đổi cơ sở. Nếu $X \to S$ có $\mathbf{P}$ và $Y$ tách trên $S$ thì mỗi $S$-cấu xạ $X \to Y$ có $\mathbf{P}$. Chẳng hạn, mỗi $S$-cấu xạ từ một $S$-lược đồ hữu hạn đến một $S$-lược đồ tách là hữu hạn. Ta dùng điều này cho các cấu xạ riêng trong @sec:vlc-proper.

Phần 1 cũng cho kết quả về các lát cắt. Nếu $f : X \to S$ là tách và $s : S \to X$ thỏa mãn $f \circ s = \mathrm{id}_S$ thì $s$ là đồ thị của một $S$-cấu xạ từ $S$ đến $X$. Vậy $s$ là một phép nhúng đóng.

## Hai cấu xạ trùng nhau trên một tập trù mật

Hai ánh xạ liên tục đến một không gian Hausdorff mà trùng nhau trên một tập trù mật thì bằng nhau. Sau đây là dạng cho các lược đồ.

::: proposition prop:vlc-agree (Bằng nhau trên một tập trù mật) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $T$ là một lược đồ rút gọn trên $S$, cho $Y$ tách trên $S$, và cho $u, v : T \to Y$ là các $S$-cấu xạ.

1. Nếu $u$ và $v$ trùng nhau trên một lược đồ con mở trù mật của $T$ thì $u = v$.
2. Cho $T$ là nguyên với điểm tổng quát $\eta$. Nếu $u$ và $v$ trùng nhau sau khi lấy hợp thành với $\operatorname{Spec}\kappa(\eta) \to T$ thì $u = v$.
:::

::: proof
Cho $E$ là lược đồ con đóng của $T$ lấy từ @prop:vlc-graph. Trong phần 1, phép bao hàm của lược đồ con mở trù mật phân tích qua $E$. Trong phần 2, cấu xạ $\operatorname{Spec}\kappa(\eta) \to T$ phân tích qua $E$. Trong cả hai trường hợp, tập đóng $E$ chứa một tập con trù mật của $T$, nên nó là toàn bộ $T$. Trên một tập mở afin $\operatorname{Spec} A$ của $T$, lược đồ con $E$ là $\operatorname{Spec} A/I$ với một iđêan $I$ nằm trong mọi iđêan nguyên tố của $A$. Vậy các phần tử của $I$ là lũy linh. Vì $A$ rút gọn, ta có $I = 0$. Do đó $E = T$, và $u = v$.
:::

::: example ex:vlc-agree-fails (Cả hai giả thiết đều cần)
1. *Đích.* Cho $Y$ là đường thẳng có hai gốc. Các phép bao hàm $\mathbb{A}^1_k \to Y$ của hai mảnh trùng nhau bên ngoài gốc tọa độ, và chúng khác nhau. Ở đây $\mathbb{A}^1_k$ là rút gọn.
2. *Nguồn.* Cho $T = \operatorname{Spec} k[x, \varepsilon]/(\varepsilon^2, x\varepsilon)$, đường thẳng với một điểm nhúng tại gốc tọa độ. Các hàm $0$ và $\varepsilon$ cho hai cấu xạ khác nhau $T \to \mathbb{A}^1_k$. Trên $D(x)$ ta có $\varepsilon = x^{-1}(x\varepsilon) = 0$, nên chúng trùng nhau trên tập mở trù mật này. Đích là tách.
:::

Mệnh đề trả lời một câu hỏi về các ánh xạ hữu tỉ. Một ánh xạ hữu tỉ từ một lược đồ nguyên $T$ đến $Y$ được cho bởi một cấu xạ trên một tập mở khác rỗng $U$ của $T$. Nếu $Y$ là tách thì hai cấu xạ như vậy mà trùng nhau trên một tập mở nhỏ hơn sẽ trùng nhau ở mọi nơi cả hai cùng xác định. Vậy có một tập mở lớn nhất mà trên đó ánh xạ hữu tỉ là một cấu xạ, như với các đa tạp của G7 (@def:mrat-domain).

::: check chk:vlc-consequences
1. Cho $X$ là tách và $U_1, \dots, U_n$ là các tập mở afin. Giao $U_1 \cap \dots \cap U_n$ có phải là afin không?
2. Cho $u : \mathbb{A}^1_k \to \mathbb{A}^1_k$ là $x \mapsto x^2$. Tìm iđêan của $\Gamma_u$ trong $k[x, y]$, và iđêan của lược đồ con $E$ cho $u$ và $v = \mathrm{id}$.
3. Hai $\mathbb{Z}$-cấu xạ $\operatorname{Spec}\mathbb{Z} \to X$ trùng nhau trên $\operatorname{Spec}\mathbb{Q}$, và $X$ là tách. Vì sao chúng bằng nhau?
4. Chứng minh của @prop:vlc-agree dùng giả thiết $Y$ là tách ở đâu?
:::
