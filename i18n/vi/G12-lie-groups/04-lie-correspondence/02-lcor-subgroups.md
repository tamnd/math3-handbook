---
title: "Đại số con và nhóm con liên thông"
source: content/G12-lie-groups/04-lie-correspondence/02-lcor-subgroups.md
source_hash: "51bfcd63"
translator: agent
reviewed_by: ""
---

Một nhóm con Lie của $G$ (@def:gsub-lie-subgroup) là một nhóm con $H$ với tôpô và cấu trúc trơn riêng của nó, sao cho $H$ là một nhóm Lie và phép bao hàm $H \to G$ là một [[immersion|phép dìm]]. Đại số Lie của nó là một đại số con của $\mathfrak{g}$. Đường thẳng trù mật trên mặt xuyến cho thấy vì sao $H$ phải có tôpô riêng. Trong mục này, ta đi từ đại số đến nhóm.

Cho $\mathfrak{h}$ là một đại số con của $\mathfrak{g}$ có số chiều $k \ge 1$. Tại mỗi $x \in G$, cho
$$ \mathcal{D}^{\mathfrak{h}}_x = \{ (v^L)_x : v \in \mathfrak{h} \} \subseteq T_xG , $$ {#eq:lcor-distribution}
ở đó $v^L$ là trường bất biến trái có giá trị $v$ tại $e$. Đây là một [[distribution-on-manifold|phân bố]] trơn có hạng $k$, vì các trường $v^L$ ứng với một cơ sở của $\mathfrak{h}$ tạo thành một khung. Nó là [[involutive-distribution|đối hợp]]: ta có $[v^L, w^L] = [v, w]^L$ theo @thm:lgp-lie-algebra, và mỗi trường trong $\mathcal{D}^{\mathfrak{h}}$ là một tổ hợp của một khung với các hàm trơn làm hệ số. Một nhóm con $H$ có đại số $\mathfrak{h}$ là một đa tạp tích phân của $\mathcal{D}^{\mathfrak{h}}$ (@def:frb-integral-manifold). Thật vậy, phép tịnh tiến trái theo $x \in H$ biến $H$ thành chính nó và đưa $T_eH = \mathfrak{h}$ đến $T_xH$.

## Các ánh xạ vào một đa tạp tích phân

Một đa tạp tích phân có thể trở lại gần một điểm hết lần này đến lần khác, như đường thẳng trù mật (@fig:lcor-leaf). Vậy một ánh xạ trơn vào $G$ và có giá trị trong $H$ có thể nhảy, đối với tôpô của $H$. Bổ đề tiếp theo nói rằng điều đó không xảy ra.

::: figure fig:lcor-leaf {fig=g12-lcor-leaf width=1.0}
(a) Một bản đồ mà trong đó các đa tạp tích phân nằm ngang. Tập $S \cap U$ gồm đếm được mảnh ở các độ cao khác nhau. Một đường cong liên tục có giá trị trong $S$ ở lại trong một mảnh, vì độ cao của nó chỉ nhận đếm được giá trị. (b) Hình số tám là một đường thẳng được dìm, nhưng không phải là một đa tạp tích phân của một phân bố: hai nhánh tại chỗ cắt nhau có các tiếp tuyến khác nhau. Đường nét đứt trơn trong mặt phẳng. Trong đường thẳng, nó chạy ra ngoài ở đầu bên phải, ở tại $0$ trong một khoảnh khắc, rồi trở lại từ đầu bên trái.
:::

::: lemma lem:lcor-leaf (Các ánh xạ vào một đa tạp tích phân) {lean="none: Mathlib không có đa tạp tích phân của một phân bố"}
Cho $M$ là một đa tạp, $\mathcal{D}$ là một phân bố đối hợp trên $M$, và $S$ là một đa tạp tích phân của $\mathcal{D}$. Cho $f \colon P \to M$ là một ánh xạ trơn từ một đa tạp $P$ với $f(P) \subseteq S$. Khi đó $f$ trơn khi xem như một ánh xạ từ $P$ đến $S$.
:::

::: proof
Cho $n = \dim M$ và cho $k$ là hạng của $\mathcal{D}$. Cho $p \in P$. Theo @thm:frb-frobenius, có một bản đồ $(U, (x^1, \dots, x^n))$ tại $f(p)$ mà trong đó $\mathcal{D}$ được sinh bởi $\partial/\partial x^1, \dots, \partial/\partial x^k$. Một lát là tập các điểm của $U$ mà tại đó $x^{k+1}, \dots, x^n$ có các giá trị cho trước. @fig:lcor-leaf cho thấy hai bước.

*Bước 1: $S \cap U$ nằm trong đếm được lát.* Trên $S \cap U$, vốn mở trong $S$, các vi phân của $x^{k+1}, \dots, x^n$ triệt tiêu, vì $T_qS = \mathcal{D}_q$. Vậy các hàm này là hằng trên mỗi thành phần của $S \cap U$. Các thành phần mở trong $S$ và rời nhau. Đa tạp $S$ có một cơ sở đếm được, nên có nhiều nhất đếm được thành phần. Do đó $(x^{k+1}, \dots, x^n)$ nhận nhiều nhất đếm được giá trị trên $S \cap U$.

*Bước 2: $f$ ở lại trong một lát.* Cho $W$ là một lân cận liên thông của $p$ với $f(W) \subseteq U$. Với $j > k$, hàm $x^j \circ f$ liên tục trên $W$ và nhận nhiều nhất đếm được giá trị. Ảnh của nó là một khoảng, nên đó là một điểm. Do đó $f(W)$ nằm trong một lát $\Sigma$.

*Bước 3: $S$ và $\Sigma$ khớp nhau.* Tập $S \cap \Sigma$ là một hợp của các thành phần của $S \cap U$, nên nó mở trong $S$. Phép bao hàm $S \cap \Sigma \to \Sigma$ trơn, là đơn ánh, và vi phân của nó tại mỗi $q$ là ánh xạ đồng nhất của $\mathcal{D}_q$. Vậy nó là một vi phôi từ $S \cap \Sigma$, với cấu trúc của $S$, lên một tập con mở của $\Sigma$. Ánh xạ $f \colon W \to \Sigma$ trơn, vì các tọa độ $x^1 \circ f, \dots, x^k \circ f$ của nó trơn. Vậy $f \colon W \to S$ trơn.
:::

Nói chung, bổ đề này sai với các đa tạp con dìm. @fig:lcor-leaf (b) cho một ví dụ.

## Nhóm con của một đại số con

::: theorem thm:lcor-subgroup (Các đại số con và các nhóm con Lie liên thông) {lean="none: chứng minh cần định lý Frobenius về đa tạp tích phân, mà Mathlib không có"}
Cho $G$ là một nhóm Lie với đại số Lie $\mathfrak{g}$, cho $\mathfrak{h} \subseteq \mathfrak{g}$ là một đại số con, và cho $H$ là nhóm con của $G$ sinh bởi $\exp \mathfrak{h}$.

1. $H$ có một tôpô và một cấu trúc trơn mà với chúng nó là một nhóm con Lie liên thông của $G$ có đại số Lie $\mathfrak{h}$.
2. Mỗi nhóm con Lie liên thông của $G$ có đại số Lie $\mathfrak{h}$ là $H$, với cùng tôpô và cùng cấu trúc trơn.
3. $\mathfrak{h} = \{ X \in \mathfrak{g} : \exp tX \in H \text{ với mọi } t \in \mathbb{R} \}$.

Vậy $\mathfrak{h} \mapsto H$ là một song ánh từ các đại số con của $\mathfrak{g}$ đến các nhóm con Lie liên thông của $G$.
:::

Kế hoạch là dùng $\exp$ trên một hình cầu nhỏ của $\mathfrak{h}$ làm một bản đồ, và di chuyển bản đồ này bằng các phép tịnh tiến trái. Tích $X * Y$ của Chương 2 cho các ánh xạ chuyển. Nó là một chuỗi gồm các móc, nên nó không ra khỏi $\mathfrak{h}$.

::: proof
*Bước 1: các hình cầu nhỏ.* Chọn một chuẩn trên $\mathfrak{g}$, và cho $B_r$ là hình cầu mở có tâm $0$ và bán kính $r$. Theo @thm:gexp-bch-integral và định lý hàm ngược, có một $r > 0$ sao cho $\exp$ là một vi phôi từ $B_r$ lên một tập con mở của $G$, và $X * Y$ được định nghĩa, trơn và thỏa mãn $\exp(X * Y) = \exp X \exp Y$ trên $B_r \times B_r$. Với $X, Y \in \mathfrak{h}$, phần tử $X * Y$ là tổng của chuỗi hội tụ @eq:gexp-dynkin gồm các móc của $X$ và $Y$. Mỗi số hạng nằm trong $\mathfrak{h}$, và không gian con $\mathfrak{h}$ đóng, nên $X * Y \in \mathfrak{h}$. Cho $V_s = \mathfrak{h} \cap B_s$ với $0 < s \le r$.

*Bước 2: các bản đồ.* Với $a \in H$ và $0 < s \le r$, ánh xạ $X \mapsto a \exp X$ là đơn ánh từ $V_s$ lên một tập con $a \exp V_s$ của $H$. Ta lấy các nghịch đảo của mọi ánh xạ này làm các bản đồ và kiểm tra các điều kiện của @thm:smf-chart-lemma. Cho $a \exp X_0 = b \exp Y_0$ với $X_0 \in V_s$ và $Y_0 \in V_{s'}$. Khi đó $b^{-1}a = \exp Y_0 \exp(-X_0)$, và với $X \in \mathfrak{h}$ ở gần $X_0$
$$ a \exp X = b \exp Y_0 \exp(-X_0) \exp X = b \exp\big( Y_0 * ((-X_0) * X) \big) . $$ {#eq:lcor-transition}
Ở đây $(-X_0) * X$ ở gần $0$, vì nó bằng $0$ tại $X = X_0$. Vậy $Y = Y_0 * ((-X_0) * X)$ được định nghĩa, nằm trong $\mathfrak{h}$, phụ thuộc trơn vào $X$, và bằng $Y_0$ tại $X_0$. Vậy ở gần $X_0$, các điểm $a \exp X$ nằm trong $b \exp V_{s'}$, và ánh xạ chuyển là $X \mapsto Y$. Điều này cho các điều kiện 1, 2 và 3 của bổ đề.

Với điều kiện 5, cho $x \ne y$ trong $H$. Vì $G$ là Hausdorff và $\exp$ liên tục, có một $s$ sao cho $x \exp V_s$ và $y \exp V_s$ rời nhau.

*Bước 3: đếm được bản đồ là đủ.* Cho $Q$ là một tập con đếm được trù mật của $V_r$ và cho $E$ là nhóm con mà $\exp Q$ sinh ra. Nó đếm được. Ta chứng minh rằng với mỗi $h \in H$ và mỗi $\varepsilon > 0$ có $d \in E$ và $X \in V_\varepsilon$ với $h = d \exp X$. Khi đó các tập $d \exp V_r$ với $d \in E$ phủ $H$, và đó là điều kiện 4. Phần tử $h$ là một tích của $m$ phần tử $\exp Z_i$ với $Z_i \in V_r$, vì $\exp Z = (\exp(Z/j))^j$ với mỗi số nguyên $j \ge 1$. Ta dùng quy nạp theo $m$. Với $m = 0$, lấy $d = e$ và $X = 0$. Cho $h = h' \exp Z$, ở đó $h' = d' \exp X'$ với $d' \in E$ và $X'$ nhỏ tùy ý. Với $q \in Q$ ta có
$$ h = d' \exp q \cdot \exp(-q) \exp X' \exp Z = d' \exp q \, \exp\big( (-q) * (X' * Z) \big) . $$
Khi $X' \to 0$ và $q \to Z$, đối số cuối tiến đến $(-Z) * Z = 0$. Vậy nó nằm trong $V_\varepsilon$ với một cách chọn thích hợp $X'$ và $q$, và $d' \exp q \in E$.

Vậy $H$ là một đa tạp có số chiều $\dim \mathfrak{h}$.

*Bước 4: $H$ là một nhóm con Lie liên thông.* Trong các bản đồ, phép bao hàm $H \to G$ là $X \mapsto a \exp X$ trên $V_s$. Nó là một phép dìm, với vi phân $\mathfrak{h} \subseteq \mathfrak{g}$ tại $e$. Với $Z \in \mathfrak{h}$ ta có $\operatorname{Ad}(\exp Z) = e^{\operatorname{ad} Z}$ theo @thm:gliea-ad, và ánh xạ này biến $\mathfrak{h}$ vào chính nó. Vậy $\operatorname{Ad}(b)\mathfrak{h} = \mathfrak{h}$ với mỗi $b \in H$. Với $X, Y \in \mathfrak{h}$ nhỏ, điều này cho
$$ a \exp X \cdot b \exp Y = ab \exp\big( (\operatorname{Ad}(b^{-1})X) * Y \big) , \qquad (a \exp X)^{-1} = a^{-1} \exp(-\operatorname{Ad}(a)X) . $$
Vậy phép nhân và phép nghịch đảo trơn trên $H$, ở gần mỗi cặp $(a, b)$ và ở gần mỗi $a$. Với $Z \in \mathfrak{h}$, đường cong $t \mapsto \exp tZ$ liên tục trong $H$: ở gần $t_0$ nó là $\exp(t_0Z)\exp((t - t_0)Z)$, tức là một đường thẳng trong một bản đồ. Do đó $t \mapsto \exp tZ_1 \cdots \exp tZ_m$ là một đường trong $H$ từ $e$ đến $\exp Z_1 \cdots \exp Z_m$, và $H$ liên thông.

*Bước 5: phần 2.* Cho $H'$ là một nhóm con Lie liên thông có đại số $\mathfrak{h}$. Phép bao hàm $H' \to G$ là một đồng cấu với vi phân $\mathfrak{h} \subseteq \mathfrak{g}$, nên ánh xạ mũ của $H'$ là thu hẹp của $\exp$ lên $\mathfrak{h}$ (@thm:lgp-homomorphism). Ảnh của nó sinh ra $H'$, vì $H'$ liên thông (@lem:lgp-generated). Vậy $H' = H$ với tư cách các nhóm. Ở gần $0$, ánh xạ $\exp$ là một bản đồ tại $e$ cho cả hai cấu trúc. Vậy ánh xạ đồng nhất $H \to H'$ và nghịch đảo của nó trơn ở gần $e$. Vì chúng là các đồng cấu, chúng trơn ở mọi nơi.

*Bước 6: phần 3.* Nếu $X \in \mathfrak{h}$ thì $\exp tX \in H$ với mọi $t$. Đảo lại, cho $\exp tX \in H$ với mọi $t$. Nếu $\mathfrak{h} = 0$ thì $H = \{e\}$ và $X = 0$. Nếu $\mathfrak{h} \ne 0$ thì $H$ là một đa tạp tích phân của $\mathcal{D}^{\mathfrak{h}}$. Theo @lem:lcor-leaf, đường cong $t \mapsto \exp tX$ trơn khi xem như một ánh xạ vào $H$. Vậy vận tốc của nó tại $0$, tức là $X$, nằm trong $T_eH = \mathfrak{h}$.

Theo phần 1, ánh xạ $\mathfrak{h} \mapsto H$ được định nghĩa, theo phần 2 nó là toàn ánh, và theo phần 3 nó là đơn ánh.
:::

Chứng minh không cần các lá của $\mathcal{D}^{\mathfrak{h}}$, nhưng nó tìm ra chúng. Các lớp kề $xH$ là các đa tạp tích phân liên thông, và chúng lấp đầy $G$. Cho $S$ là một đa tạp tích phân liên thông khác và cho $q \in S \cap xH$. Theo bước 3 của chứng minh của @lem:lcor-leaf, ở gần $q$ cả $S$ và $xH$ đều là các tập con mở của cùng một lát. Vậy $S \cap xH$ mở trong $S$ với mỗi $x$. Các tập này rời nhau và $S$ liên thông, nên $S$ nằm trong một lớp kề. Do đó $H$ là lá qua $e$.

::: example ex:lcor-subgroups (Ba nhóm con)
1\. Trong xuyến $\mathbb{R}^2/\mathbb{Z}^2$, các đại số con có số chiều $1$ là các đường thẳng trong $\mathbb{R}^2$. Đường thẳng $\mathbb{R}(1, a)$ cho nhóm con $\{(t, at)\}$. Với $a$ hữu tỉ, nó là một đường tròn. Với $a$ vô tỉ, nó trù mật và, với tôpô riêng của nó, đẳng cấu với $\mathbb{R}$.

2\. Trong $SO(3)$, các phần tử của $\mathfrak{so}(3)$ là các vectơ trong $\mathbb{R}^3$ với tích có hướng (@prop:lgp-so3-cross). Một mặt phẳng không phải là một đại số con: tích có hướng của hai vectơ sinh ra nó vuông góc với nó. Vậy $SO(3)$ không có nhóm con Lie nào có số chiều $2$. Các nhóm con Lie liên thông của nó là $\{I\}$, các phép xoay quanh một trục, và $SO(3)$.

3\. Trong $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$, các cặp $(X, X)$ tạo thành một đại số con. Nhóm của nó là $\{(q, q)\}$ trong $SU(2) \times SU(2)$.
:::

::: pitfall pit:lcor-closed (Nhóm con không nhất thiết đóng)
Định lý cho một nhóm con với mỗi đại số con, nhưng nhóm con đó có thể trù mật. Không phép thử nào trên $\mathfrak{h}$ với tư cách một đại số Lie có thể xác định $H$ có đóng hay không, vì mọi đường thẳng trong $\mathbb{R}^2$ đều đẳng cấu với nhau. Nếu $H$ không đóng thì các tập mở của $H$ không phải là các tập $H \cap O$ với $O$ mở trong $G$.
:::

::: check chk:lcor-subgroups
1. Nhóm con Lie liên thông nào của $GL(n, \mathbb{R})$ ứng với đại số con $\mathfrak{sl}(n, \mathbb{R})$?
2. Cho $\mathfrak{h}_1 \subseteq \mathfrak{h}_2$ là các đại số con của $\mathfrak{g}$. Hãy so sánh các nhóm $H_1$ và $H_2$.
3. Chứng minh của @thm:lcor-subgroup dùng ở đâu việc $\mathfrak{h}$ đóng đối với móc?
:::
