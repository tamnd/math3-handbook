---
title: "Tiêu chuẩn Serre"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/05-cech-criterion.md
source_hash: "66b91425"
translator: agent
reviewed_by: ""
---

## Từ đối đồng điều đến các hàm

Theo @thm:cech-affine, một lược đồ afin không có đối đồng điều bậc cao với giá trị trong các bó tựa mạch lạc. Bây giờ ta chứng minh điều ngược lại. Sự triệt tiêu của $H^1$ cho ta các hàm có giá trị cho trước, và khi có đủ hàm thì lược đồ là afin.

Trước hết, ta xem trên $X = \operatorname{Spec} \mathbb{Z}$ một bó iđêan cho ta một hàm như thế nào. Lấy tập mở $U = D(6)$ và điểm đóng $P = (5) \in U$. Ta muốn có một hàm bằng $0$ ở ngoài $U$ và bằng $1$ tại $P$. Iđêan của $X \setminus U = \{(2), (3)\}$ là $6\mathbb{Z}$, và iđêan của $\{(2), (3), (5)\}$ là $30\mathbb{Z}$. Dãy $0 \to 30\mathbb{Z} \to 6\mathbb{Z} \to \mathbb{F}_5 \to 0$ là khớp. Vậy có một phần tử của $6\mathbb{Z}$ được gửi đến $1 \in \mathbb{F}_5$, chẳng hạn $f = 6$. Trên một lược đồ tổng quát, ánh xạ lấy giá trị tại $P$ là toàn ánh trên các lát cắt toàn cục nếu $H^1$ của bó thứ nhất bằng $0$. Khi đó tập $X_f$ mà trên đó $f$ khả nghịch là tập con của $U$ và chứa $P$ (@fig:cech-criterion).

::: figure fig:cech-criterion {fig=g14-cech-criterion width=0.95}
Điểm đóng $P$ trong tập mở afin $U$. Hàm $f$ bằng $0$ tại mọi điểm của $Y = X \setminus U$ và có giá trị $1$ tại $P$. Vậy $P \in X_f \subseteq U$, và $X_f$ là một tập mở cơ bản của $U$.
:::

::: theorem thm:cech-serre-criterion (Tiêu chuẩn Serre) {lean="none: Mathlib không có tiêu chuẩn đối đồng điều cho lược đồ afin"}
Cho $X$ là một lược đồ tựa compact. Các khẳng định sau tương đương.

1. Lược đồ $X$ là afin.
2. Ta có $H^i(X, \mathcal{F}) = 0$ với mọi $i > 0$ và mọi bó tựa mạch lạc $\mathcal{F}$ trên $X$.
3. Ta có $H^1(X, \mathcal{I}) = 0$ với mọi bó iđêan tựa mạch lạc $\mathcal{I} \subseteq \mathcal{O}_X$.
:::

Đây là **tiêu chuẩn Serre cho lược đồ afin**. Trên một lược đồ Noether, mọi bó iđêan tựa mạch lạc đều mạch lạc, nên trong điều kiện 3 chỉ cần xét các bó iđêan mạch lạc là đủ.

::: proof
Theo @thm:cech-affine, điều kiện 1 kéo theo điều kiện 2, và điều kiện 3 là một trường hợp riêng của điều kiện 2. Bây giờ giả sử có điều kiện 3, và đặt $A = \Gamma(X, \mathcal{O}_X)$. Kế hoạch là tìm hữu hạn phần tử $f_i \in A$ sao cho các tập $X_{f_i}$ là afin và phủ $X$, rồi chỉ ra rằng các $f_i$ sinh ra iđêan $A$, và dùng @thm:schm-affine-criterion.

*Các điểm đóng.* Mỗi tập đóng khác rỗng $Z \subseteq X$ chứa một điểm đóng của $X$. Vì $X$ là tựa compact, giao của một xích giảm các tập con đóng khác rỗng là khác rỗng. Vậy theo bổ đề Zorn, $Z$ chứa một tập đóng khác rỗng cực tiểu $Z_0$. Bao đóng của mỗi điểm của $Z_0$ là $Z_0$. Theo @prop:schm-generic, $Z_0$ chỉ có một điểm như vậy.

*Các hàm.* Cho $P$ là một điểm đóng của $X$, cho $U$ là một lân cận mở afin của $P$, và đặt $Y = X \setminus U$. Gọi $\mathcal{I}_Y$ và $\mathcal{I}_P$ là các bó iđêan của các lược đồ con đóng rút gọn $Y$ và $P$. Bó $\mathcal{I}' = \mathcal{I}_Y \cap \mathcal{I}_P$ là tựa mạch lạc (@prop:qcoh-operations). Hợp thành $\mathcal{I}_Y \to \mathcal{O}_X \to \mathcal{O}_X/\mathcal{I}_P$ có hạt nhân $\mathcal{I}'$. Bó cuối cùng là bó chọc trời $\kappa(P)$ tại $P$, trong đó $\kappa(P)$ là trường thặng dư chứ không phải là một ánh xạ so sánh. Hợp thành này là toàn ánh, vì thớ của bó $\mathcal{I}_Y$ tại $P \notin Y$ là $\mathcal{O}_{X,P}$. Vậy
$$ 0 \to \mathcal{I}' \to \mathcal{I}_Y \to \kappa(P) \to 0 $$ {#eq:cech-point-sequence}
là khớp. Vì $H^1(X, \mathcal{I}') = 0$, có một $f \in \Gamma(X, \mathcal{I}_Y) \subseteq A$ có giá trị $1$ tại $P$. Tại mỗi điểm $x \in Y$, mầm của $f$ thuộc iđêan tối đại. Vậy $P \in X_f \subseteq U$, và $X_f = D(f|_U)$ là afin.

*Hữu hạn hàm.* Hợp của mọi tập $X_f$ này chứa mọi điểm đóng của $X$. Phần bù của hợp đó là đóng và không chứa điểm đóng nào, nên nó rỗng. Vì $X$ là tựa compact, $X = X_{f_1} \cup \dots \cup X_{f_n}$ với hữu hạn tập trong số đó.

*Iđêan của các hàm.* Cấu xạ $\varphi : \mathcal{O}_X^n \to \mathcal{O}_X$, $(a_1, \dots, a_n) \mapsto \sum a_if_i$, là toàn ánh, vì tại mỗi điểm có một $f_i$ là phần tử khả nghịch. Gọi $\mathcal{K}$ là hạt nhân của nó, và đặt $\mathcal{K}_s = \mathcal{K} \cap \mathcal{O}_X^s$, trong đó $\mathcal{O}_X^s \subseteq \mathcal{O}_X^n$ ứng với $s$ tọa độ đầu tiên. Các bó này là tựa mạch lạc. Tọa độ thứ $s$ cho ta một đơn ánh $\mathcal{K}_s/\mathcal{K}_{s-1} \to \mathcal{O}_X$. Vậy $\mathcal{K}_s/\mathcal{K}_{s-1}$ đẳng cấu với một bó iđêan tựa mạch lạc, và $H^1$ của nó bằng $0$. Từ các dãy $0 \to \mathcal{K}_{s-1} \to \mathcal{K}_s \to \mathcal{K}_s/\mathcal{K}_{s-1} \to 0$, ta được $H^1(X, \mathcal{K}_s) = 0$ bằng quy nạp theo $s$. Với $s = n$, điều này có nghĩa là $A^n \to A$, $(a_i) \mapsto \sum a_if_i$, là toàn ánh. Vậy các $f_i$ sinh ra $A$, và $X$ là afin theo @thm:schm-affine-criterion.
:::

## Tiêu chuẩn dùng đến những gì

::: example ex:cech-criterion-punctured (Chứng minh không còn đúng ở chỗ nào với mặt phẳng bỏ đi gốc tọa độ)
Cho $X = \mathbb{A}^2_k \setminus \{0\}$, $f_1 = x$ và $f_2 = y$. Các tập $X_x$ và $X_y$ là afin và phủ $X$. Vậy ta có những gì mà ba bước đầu của chứng minh cho ta, mặc dù $X$ không phải là afin. Hạt nhân của $\varphi : \mathcal{O}_X^2 \to \mathcal{O}_X$, $(a_1, a_2) \mapsto a_1x + a_2y$, gồm các bội của $(y, -x)$, nên nó đẳng cấu với $\mathcal{O}_X$. Hàm $1$ không có dạng $a_1x + a_2y$ với $a_1, a_2 \in \Gamma(X, \mathcal{O}_X) = k[x, y]$. Một cách địa phương, ta có $1 = \frac{1}{x} \cdot x$ trên $X_x$ và $1 = \frac{1}{y} \cdot y$ trên $X_y$. Hiệu của hai nghiệm này là
$$ (0, \tfrac{1}{y}) - (\tfrac{1}{x}, 0) = -\tfrac{1}{xy}(y, -x) . $$ {#eq:cech-koszul}
Vậy cản trở là lớp của $-\frac{1}{xy}$ trong $H^1(X, \mathcal{O}_X)$. Sai khác một dấu, đó là phần tử mà ta đã gặp ở trang đầu tiên của chương này.
:::

::: pitfall pit:cech-one-ideal
Sự triệt tiêu của $H^1(X, \mathcal{O}_X)$ là chưa đủ. Ta có $H^1(\mathbb{P}^1_k, \mathcal{O}) = 0$, và $\mathbb{P}^1_k$ không phải là afin. Bó iđêan của hai điểm bậc $1$ đẳng cấu với $\mathcal{O}(-2)$, và $H^1$ của nó có số chiều $1$. Thật vậy, không có hàm nào trên $\mathbb{P}^1_k$ có giá trị $0$ tại một điểm và có giá trị $1$ tại điểm kia.
:::

Ứng dụng đầu tiên của tiêu chuẩn là: các hàm lũy linh không ảnh hưởng đến việc một lược đồ có là afin hay không.

::: corollary cor:cech-reduced (Các hàm lũy linh và lược đồ afin) {lean="none: chứng minh dùng tiêu chuẩn đối đồng điều cho lược đồ afin, mà Mathlib không có"}
Cho $X$ là một lược đồ, $\mathcal{J}$ là một bó iđêan tựa mạch lạc sao cho $\mathcal{J}^r = 0$ với một $r \geq 1$ nào đó, và $X_0$ là lược đồ con đóng của $\mathcal{J}$. Khi đó $X$ là afin khi và chỉ khi $X_0$ là afin. Nói riêng, một lược đồ Noether $X$ là afin khi và chỉ khi $X_{\mathrm{red}}$ là afin.
:::

::: proof
Một lược đồ con đóng của một lược đồ afin là afin. Ngược lại, giả sử $X_0$ là afin. Các lược đồ $X$ và $X_0$ có cùng không gian tôpô, nên $X$ là tựa compact. Theo @thm:cech-affine, $H^1(X_0, \mathcal{G}) = 0$ với mọi bó tựa mạch lạc $\mathcal{G}$ trên $X_0$. Theo @prop:shfc-thickening với $i = 1$, ta được $H^1(X, \mathcal{F}) = 0$ với mọi bó tựa mạch lạc $\mathcal{F}$ trên $X$. Vậy $X$ là afin theo @thm:cech-serre-criterion. Căn lũy linh của một vành Noether là lũy linh, và một lược đồ Noether là hợp hữu hạn của các phổ của những vành như vậy. Vậy $\mathcal{J}^r = 0$ với một $r$ nào đó, trong đó $\mathcal{J}$ là bó các hàm lũy linh của nó.
:::

::: check chk:cech-criterion

1. Trong $\operatorname{Spec} \mathbb{Z}$, cho $U = D(15)$ và $P = (7)$. Tìm $f \in 15\mathbb{Z}$ có giá trị $1$ tại $P$, và mô tả $X_f$. Tập này có bằng $U$ không?
2. Chứng minh dùng tính tựa compact của $X$ ở chỗ nào? Tìm cả hai chỗ.
3. Cho $X$ là đường thẳng có hai gốc trên $k$. Tìm một bó iđêan tựa mạch lạc $\mathcal{I}$ sao cho $H^1(X, \mathcal{I}) \neq 0$.
:::
