---
title: "Định lý nhóm con đóng"
source: content/G12-lie-groups/03-closed-subgroups/02-gsub-closed.md
source_hash: "270b13ea"
translator: agent
reviewed_by: ""
---

Một nhóm con của $GL(n, \mathbb{R})$ là tập con đóng thì là một nhóm Lie. G4 chứng minh [[closed-subgroup-theorem|định lý nhóm con đóng]] này (@thm:lgp-closed-subgroup) bằng các tích của các ma trận $e^Xe^Y$. Trong một nhóm Lie tổng quát không có ma trận. Ánh xạ mũ thay chỗ chúng, và một bổ đề về các dãy làm phần việc chính.

Cho $G$ là một nhóm Lie với đại số Lie $\mathfrak{g}$, và cho $H$ là một nhóm con đóng. Ta cố định một chuẩn trên $\mathfrak{g}$. Nếu $H$ là một nhóm Lie thì đại số Lie của nó phải là
$$ \mathfrak{h} = \{ X \in \mathfrak{g} : \exp(tX) \in H \text{ với mọi } t \in \mathbb{R} \} . $$ {#eq:gsub-algebra}

## Giới hạn của các hướng

::: lemma lem:gsub-limit (Giới hạn của các hướng) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $H$ là một nhóm con đóng của $G$. Cho $X_k \in \mathfrak{g}$ với $X_k \ne 0$, $X_k \to 0$ và $\exp X_k \in H$ với mọi $k$. Nếu $X_k/|X_k| \to X$ thì $X \in \mathfrak{h}$.
:::

::: proof
Cố định $t \in \mathbb{R}$, và cho $m_k$ là số nguyên lớn nhất với $m_k|X_k| \le t$. Khi đó $\big| m_k|X_k| - t \big| \le |X_k| \to 0$. Vậy
$$ m_kX_k = \big( m_k|X_k| \big) \, \frac{X_k}{|X_k|} \longrightarrow tX . $$
Bây giờ $\exp(m_kX_k) = (\exp X_k)^{m_k} \in H$. Ánh xạ mũ liên tục và $H$ đóng, nên $\exp(tX) \in H$.
:::

Bổ đề nói rằng một dãy của $H$ tiến đến $e$ cho cả một nhóm con một tham số của $H$, nếu các hướng của nó hội tụ (@fig:gsub-limit). Các bước nhỏ theo gần đúng hướng $X$ cộng lại thành một quãng đường dài theo hướng $X$. Các phần tử $X_k$ không nhất thiết nằm trong $\mathfrak{h}$.

::: figure fig:gsub-limit {fig=g12-gsub-limit width=1.0}
Bổ đề giới hạn. (a) Các lôgarit $X_k$ của các phần tử của $H$, với các bội $m_kX_k$ của chúng ở gần đường tròn bán kính $t$. Các hướng tiến đến $X$, và các bội cuối cùng tiến đến $tX$. (b) Đường thẳng trù mật $L$ có hệ số góc $\sqrt 2$ trên mặt xuyến, với các lần trở lại trục thẳng đứng của nó. Chúng tiến đến $(0, 0)$ theo hướng $(0, 1)$. Nhưng $(0, t)$ chỉ nằm trong $L$ với đếm được giá trị $t$. Bổ đề không đúng ở đây, vì $L$ không đóng.
:::

## Định lý

::: theorem thm:gsub-closed-subgroup (Các nhóm con đóng là nhóm Lie) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $H$ là một nhóm con đóng của một nhóm Lie $G$. Khi đó $H$ là một [[embedded-submanifold|đa tạp con nhúng]] của $G$ và là một nhóm Lie với cấu trúc trơn này. Đại số Lie của nó là đại số con $\mathfrak{h}$ của @eq:gsub-algebra.
:::

::: proof
*Bước 1: $\mathfrak{h}$ là một đại số con, và $\operatorname{Ad}(h)\mathfrak{h} = \mathfrak{h}$ với $h \in H$.* Theo định nghĩa, $\mathfrak{h}$ chứa các bội của các phần tử của nó. Cho $X, Y \in \mathfrak{h}$ với $X + Y \ne 0$. Với $k$ lớn, công thức Baker-Campbell-Hausdorff (@thm:gexp-dynkin, với @eq:gexp-remainder) cho
$$ \exp(X/k) \exp(Y/k) = \exp Z_k , \qquad Z_k = \frac{1}{k}(X + Y) + O(k^{-2}) . $$ {#eq:gsub-sum}
Vậy $Z_k \to 0$, và $Z_k \ne 0$ với $k$ lớn. Hướng $Z_k/|Z_k|$ tiến đến $(X + Y)/|X + Y|$, và $\exp Z_k \in H$. Theo @lem:gsub-limit, $X + Y \in \mathfrak{h}$. Với $h \in H$ và $Y \in \mathfrak{h}$, ta có $\exp(t\operatorname{Ad}(h)Y) = h\exp(tY)h^{-1} \in H$ theo @thm:gliea-ad, nên $\operatorname{Ad}(h)Y \in \mathfrak{h}$. Vậy với $X, Y \in \mathfrak{h}$, đường cong $\operatorname{Ad}(\exp tX)Y$ nằm trong không gian vectơ $\mathfrak{h}$, và đạo hàm $[X, Y]$ của nó tại $t = 0$ cũng vậy.

*Bước 2: ở gần $e$, chỉ $\exp \mathfrak{h}$ nằm trong $H$.* Chọn một không gian vectơ $\mathfrak{m}$ với $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{h}$. Ta khẳng định rằng một $\varepsilon > 0$ nào đó có tính chất: nếu $Y \in \mathfrak{m}$, $|Y| < \varepsilon$ và $\exp Y \in H$ thì $Y = 0$. Nếu không, có các $Y_k \in \mathfrak{m}$ với $Y_k \ne 0$, $Y_k \to 0$ và $\exp Y_k \in H$. Mặt cầu đơn vị của $\mathfrak{m}$ compact, nên ta có thể chuyển qua một dãy con với $Y_k/|Y_k| \to Y \in \mathfrak{m}$ và $|Y| = 1$. Theo @lem:gsub-limit, $Y \in \mathfrak{h}$. Nhưng $\mathfrak{m} \cap \mathfrak{h} = \{0\}$, mâu thuẫn.

*Bước 3: một [[slice-chart|bản đồ lát cắt]] tại $e$.* Cho
$$ \Phi \colon \mathfrak{m} \times \mathfrak{h} \to G , \qquad \Phi(Y, X) = \exp Y \, \exp X . $$ {#eq:gsub-phi}
Vi phân của nó tại $(0, 0)$ là $(Y, X) \mapsto Y + X$, và nó khả nghịch. Theo định lý hàm ngược, có các quả cầu $U_{\mathfrak{m}}$ và $U_{\mathfrak{h}}$ quanh $0$ sao cho $\Phi$ là một vi phôi từ $U_{\mathfrak{m}} \times U_{\mathfrak{h}}$ lên một tập mở $W$. Ta lấy bán kính của $U_{\mathfrak{m}}$ nhỏ hơn $\varepsilon$. Cho $\exp Y \exp X \in W \cap H$. Khi đó $\exp Y \in H$, và $Y = 0$ theo Bước 2. Vậy
$$ H \cap W = \Phi(\{0\} \times U_{\mathfrak{h}}) = \exp U_{\mathfrak{h}} . $$ {#eq:gsub-slice}

*Bước 4: toàn bộ $H$.* Theo @eq:gsub-slice, $\Phi^{-1}$ là một bản đồ lát cắt của $H$ tại $e$. Với $h \in H$, ánh xạ $L_h$ là một vi phôi của $G$ với $L_h(H) = H$, nên nó đưa bản đồ lát cắt đến một bản đồ lát cắt tại $h$. Theo @thm:sie-slice-chart, $H$ là một đa tạp con nhúng với $T_eH = \mathfrak{h}$. Tích $H \times H \to G$ và nghịch đảo $H \to G$ trơn và có giá trị trong $H$. Vậy chúng trơn với tư cách các ánh xạ vào $H$, theo @thm:sie-immersed-smooth, và $H$ là một nhóm Lie. Phép bao hàm $H \to G$ là một đồng cấu giữa các nhóm Lie. Vậy theo @thm:lgp-homomorphism, móc và ánh xạ mũ của $\mathfrak{h}$ là móc và ánh xạ mũ của $\mathfrak{g}$.
:::

Các trường hợp $\mathfrak{h} = 0$ và $\mathfrak{h} = \mathfrak{g}$ được phép. Trong trường hợp thứ nhất, $H \cap W = \{e\}$ và $H$ rời rạc. Trong trường hợp thứ hai, $H$ mở. @fig:gsub-chart cho thấy tập $W$, được tọa độ $Y$ cắt thành các mảnh của các lớp kề $gH$.

::: figure fig:gsub-chart {fig=g12-gsub-chart width=1.0}
Một lân cận $W$ của $e$, với $G = T^2$ và $H = L_{2/3}$. (a) $W$ trên mặt xuyến. Đường tròn $H$ trở lại lân cận của $e$, và nhánh kế tiếp của nó cách $1/\sqrt{13} \approx 0.277$. (b) $W$ trong các tọa độ $(Y, X)$. Chỉ đường thẳng $Y = 0$ nằm trong $H$. Mỗi đường thẳng khác $Y = c$ là một mảnh của lớp kề $(\exp Y)H$.
:::

## Các nhóm con xác định bởi một điều kiện

Một nhóm con được xác định bởi các phương trình giữa các hàm liên tục thì đóng. Vậy nó là một nhóm Lie, và chỉ còn phải tìm đại số Lie của nó.

::: corollary cor:gsub-centralizer (Tâm hóa tử, chuẩn hóa tử và nhóm con ổn định) {lean="none: chứng minh cần định lý nhóm con đóng, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie.

1. Với một tập con $S$ của $G$, [[centralizer|tâm hóa tử]] $Z_G(S) = \{ g : gs = sg \text{ với mọi } s \in S \}$ là một nhóm con đóng. Đại số Lie của nó là $\{ X : \operatorname{Ad}(s)X = X \text{ với mọi } s \in S \}$.
2. Với một nhóm con đóng $H$, [[normalizer|chuẩn hóa tử]] $N_G(H) = \{ g : gHg^{-1} = H \}$ là một nhóm con đóng. Nếu $H$ liên thông, đại số Lie của nó là $\{ X : [X, \mathfrak{h}] \subseteq \mathfrak{h} \}$.
3. Cho $G$ tác động trơn lên một đa tạp $M$, và cho $x \in M$. [[stabilizer|Nhóm con ổn định]] $G_x$ là một nhóm con đóng. Đại số Lie của nó là $\{ X : V_X(x) = 0 \}$, ở đó $V_X$ là trường vectơ của @eq:lgp-generator.
:::

::: proof
1\. Tập này đóng vì là giao của các tập đóng $\{ g : gsg^{-1} = s \}$. Phần tử $\exp(tX)$ giao hoán với $s$ đúng khi $\exp(t\operatorname{Ad}(s)X) = s\exp(tX)s^{-1} = \exp(tX)$. Nếu điều này đúng với mọi $t$ thì đạo hàm tại $0$ cho $\operatorname{Ad}(s)X = X$. Đảo lại, nếu $\operatorname{Ad}(s)X = X$ thì cùng công thức đó cho thấy rằng $\exp(tX)$ giao hoán với $s$.

2\. $N_G(H)$ là tập các $g$ với $ghg^{-1} \in H$ và $g^{-1}hg \in H$ với mọi $h \in H$. Với mỗi $h$, đó là các điều kiện đóng. Nếu $\exp(tX) \in N_G(H)$ với mọi $t$ thì $\operatorname{Ad}(\exp tX)\mathfrak{h} = \mathfrak{h}$, và đạo hàm tại $0$ cho $[X, \mathfrak{h}] \subseteq \mathfrak{h}$. Đảo lại, cho $[X, \mathfrak{h}] \subseteq \mathfrak{h}$. Khi đó $\operatorname{Ad}(\exp tX) = e^{t\operatorname{ad} X}$ ánh xạ $\mathfrak{h}$ vào $\mathfrak{h}$, với mỗi $t$. Vậy phép liên hợp bởi $\exp(\pm tX)$ đưa $\exp \mathfrak{h}$ vào $H$. Nếu $H$ liên thông thì $\exp \mathfrak{h}$ sinh ra nó (@lem:lgp-generated), và $\exp(tX) \in N_G(H)$.

3\. $G_x$ là nghịch ảnh của tập đóng $\{x\}$ qua $g \mapsto gx$. Nếu $\exp(tX)x = x$ với mọi $t$ thì $V_X(x) = 0$. Đảo lại, $t \mapsto \exp(tX)x$ là đường cong tích phân của $V_X$ qua $x$. Nếu $V_X(x) = 0$ thì đường cong hằng cũng là một đường cong tích phân, và hai đường cong bằng nhau.
:::

::: example ex:gsub-normalizer (Phần 2 cần tính liên thông)
Cho $G = SL(2, \mathbb{R})$ và cho $H$ là nhóm các ma trận $\begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$ với $n \in \mathbb{Z}$. Nó đóng và rời rạc, nên $\mathfrak{h} = 0$, và $[X, \mathfrak{h}] \subseteq \mathfrak{h}$ đúng với mọi $X$. Một phần tử chuẩn hóa $H$ giữ đường thẳng $\mathbb{R}e_1$ mà $H$ cố định, nên nó là tam giác trên. Với đường chéo $(a, 1/a)$, nó đưa $n$ đến $a^2n$, nên $a = \pm 1$. Chuẩn hóa tử có số chiều $1$, không phải $3$.
:::

::: check chk:gsub-closed
1. Chứng minh của @lem:gsub-limit dùng giả thiết $H$ đóng ở đâu?
2. Tìm đại số Lie của tâm hóa tử của $\operatorname{diag}(1, 1, 2)$ trong $GL(3, \mathbb{R})$, và số chiều của nó.
3. Cho $H$ là một nhóm con đóng của $G$ với $\mathfrak{h} = 0$. Chứng minh rằng một tập con compact của $G$ chỉ chứa hữu hạn phần tử của $H$.
:::
