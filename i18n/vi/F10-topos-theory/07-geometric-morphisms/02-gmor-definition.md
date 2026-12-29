---
title: "Cấu xạ hình học"
source: content/F10-topos-theory/07-geometric-morphisms/02-gmor-definition.md
source_hash: "b1bf247b"
translator: agent
reviewed_by: ""
---

Từ Chương 5 trở đi, một topos là một topos sơ cấp (@def:etop-topos). Mục này định nghĩa các ánh xạ giữa các topos và các phép biến đổi giữa chúng, và liệt kê các ví dụ đầu tiên.

## Định nghĩa

::: definition def:gmor-geometric-morphism (Cấu xạ hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ và $\mathcal{F}$ là các topos. Một **cấu xạ hình học** $f \colon \mathcal{F} \to \mathcal{E}$ là một cặp hàm tử
$$ f^\ast \colon \mathcal{E} \to \mathcal{F} , \qquad f_\ast \colon \mathcal{F} \to \mathcal{E} , $$
cùng với một phép liên hợp $f^\ast \dashv f_\ast$, sao cho $f^\ast$ bảo toàn các giới hạn hữu hạn. Hàm tử $f^\ast$ là **hàm tử ảnh ngược** của $f$, và $f_\ast$ là ảnh trực tiếp của nó. Với hai cấu xạ hình học $f, g \colon \mathcal{F} \to \mathcal{E}$, một *phép biến đổi* $\alpha \colon f \Rightarrow g$ là một phép biến đổi tự nhiên $\alpha \colon f^\ast \Rightarrow g^\ast$. Các cấu xạ hình học $\mathcal{F} \to \mathcal{E}$ và các phép biến đổi giữa chúng tạo thành một phạm trù $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$, với phép hợp thành của các phép biến đổi tự nhiên.
:::

Cấu xạ $f$ chỉ từ $\mathcal{F}$ đến $\mathcal{E}$, giống như ảnh trực tiếp của nó. Một phép biến đổi đi giữa các ảnh ngược, theo cùng chiều với tên của nó: $\alpha \colon f \Rightarrow g$ là $f^\ast \Rightarrow g^\ast$.

Với $f \colon \mathcal{F} \to \mathcal{E}$ và $g \colon \mathcal{E} \to \mathcal{D}$, hợp thành $g f \colon \mathcal{F} \to \mathcal{D}$ có $(g f)^\ast = f^\ast g^\ast$ và $(g f)_\ast = g_\ast f_\ast$. Phép liên hợp đến từ @prop:adj-compose, và $f^\ast g^\ast$ bảo toàn các giới hạn hữu hạn vì cả hai nhân tử đều bảo toàn chúng. Cấu xạ đồng nhất của $\mathcal{E}$ là cặp các hàm tử đồng nhất.

Theo @thm:adj-unique, ảnh ngược xác định ảnh trực tiếp sai khác một đẳng cấu duy nhất. Vậy một đẳng cấu $f^\ast \cong g^\ast$ là một đẳng cấu $f \cong g$ trong $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$, và ta thường cho một cấu xạ hình học chỉ bằng ảnh ngược của nó.

Ta nói rằng cấu xạ hình học với một tính chất nào đó là *duy nhất, sai khác một đẳng cấu duy nhất*, khi phạm trù các cấu xạ như vậy tương đương với phạm trù cuối $1$. Điều này gồm hai ý. Có ít nhất một cấu xạ như vậy, và giữa hai cấu xạ bất kỳ trong số đó có đúng một phép biến đổi. Khi đó hợp thành $f \Rightarrow g \Rightarrow f$ là phép biến đổi duy nhất $f \Rightarrow f$, tức là phép đồng nhất, nên mỗi phép biến đổi là một đẳng cấu.

## Các ví dụ

::: example ex:gmor-examples (Năm cấu xạ hình học)
1. *Các ánh xạ liên tục.* Một ánh xạ liên tục $h \colon X \to Y$ cho $h \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ với $h^\ast = h^{-1}$ và ảnh trực tiếp $h_\ast$ (@thm:shv-image-adjunction). Ảnh ngược bảo toàn các giới hạn hữu hạn. Với một tập mở $U$ của $X$, các tập mở $V \supseteq h(U)$ tạo thành một tập khác rỗng đóng với phép giao hữu hạn. Vậy đối giới hạn trong @def:shv-images là lọc, và nó giao hoán với các giới hạn hữu hạn (@thm:lim-filtered-commute). Các giới hạn hữu hạn của các bó được tính tại từng giai đoạn, và phép bó hóa bảo toàn chúng (@thm:shfs-sheafification).
2. *Phép bó hóa.* Cho $(\mathcal{C}, J)$ là một site nhỏ. Phép bao hàm $i \colon \mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$ có liên hợp trái $\mathbf{a}$, và $\mathbf{a}$ bảo toàn các giới hạn hữu hạn (@thm:shfs-sheafification). Vậy $(\mathbf{a}, i)$ là một cấu xạ hình học $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$.
3. *Đổi giai đoạn.* Một hàm tử $u \colon \mathcal{C} \to \mathcal{D}$ giữa các phạm trù nhỏ cho $\mathsf{PSh}(\mathcal{C}) \to \mathsf{PSh}(\mathcal{D})$ với ảnh ngược $u^\ast$ và ảnh trực tiếp $u_\ast$ (@thm:pshf-change-of-base). Hàm tử $u^\ast$ bảo toàn mọi giới hạn, vì nó là một liên hợp phải của $u_!$.
4. *Nhóm.* Với một đồng cấu $\varphi \colon H \to G$, phần 3 cho một cấu xạ hình học từ các $H$-tập phải đến các $G$-tập phải. Ảnh ngược của nó hạn chế một $G$-tập theo $\varphi$.
5. *Topos lát cắt.* Cho $X$ là một vật của một topos $\mathcal{E}$. Hàm tử kéo lùi $X^\ast \colon \mathcal{E} \to \mathcal{E}/X$, $Y \mapsto (X \times Y \to X)$, có các liên hợp $\Sigma_X \dashv X^\ast \dashv \Pi_X$ (@thm:etop-pullback-functor). Là một liên hợp phải, $X^\ast$ bảo toàn các giới hạn. Phạm trù lát cắt $\mathcal{E}/X$ là một topos (@thm:etop-slice). Vậy $(X^\ast, \Pi_X)$ là một cấu xạ hình học $\mathcal{E}/X \to \mathcal{E}$.
:::

## Ánh xạ vào topos các tập

::: proposition prop:gmor-to-sets (Chỉ có một cấu xạ hình học vào các tập) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos Grothendieck. Khi đó $\mathsf{Geom}(\mathcal{E}, \mathsf{Set})$ tương đương với phạm trù cuối. Cấu xạ hình học đó là $\gamma$, với $\gamma^\ast S = \coprod_{s \in S} 1$ và $\gamma_\ast X = \mathcal{E}(1, X)$.
:::

::: proof
Viết $\Delta = \gamma^\ast$ và $\Gamma = \gamma_\ast$. Topos $\mathcal{E}$ có các đối tích nhỏ rời và ổn định (@prop:gira-sums), nên $\Delta S$ tồn tại. Một hàm $a \colon S \to T$ cho ánh xạ $\Delta a$ với $\Delta a \circ \iota_s = \iota_{a(s)}$.

*Phép liên hợp.* Các ánh xạ $\coprod_{s} 1 \to X$ tương ứng với các họ ánh xạ $1 \to X$ có chỉ số trong $S$, tức là với các hàm $S \to \Gamma X$. Song ánh này tự nhiên theo $S$ và theo $X$. Vậy $\Delta \dashv \Gamma$.

*Các giới hạn hữu hạn.* $\Delta 1 = 1$. Với các hàm $a \colon S \to U$ và $b \colon T \to U$, @lem:gira-sum-pullback cho biết tích thớ của $\Delta a$ và $\Delta b$ là tổng của các tích thớ của $\iota_{a(s)}$ và $\iota_{b(t)}$ trên mọi cặp $(s, t)$. Khi $a(s) = b(t)$, tích thớ này là $1$, vì $\iota_{a(s)}$ là một đơn cấu. Khi $a(s) \neq b(t)$, nó là $0$ do tính rời. Các hạng tử $0$ không làm thay đổi một tổng. Vậy tích thớ là $\coprod 1$ trên các cặp có $a(s) = b(t)$, và đó là $\Delta(S \times_U T)$. Một hàm tử bảo toàn $1$ và các tích thớ thì bảo toàn các giới hạn hữu hạn.

*Mỗi cấu xạ là $\gamma$.* Cho $f \colon \mathcal{E} \to \mathsf{Set}$ là một cấu xạ hình học. Là một liên hợp trái, $f^\ast$ bảo toàn các tổng, và nó bảo toàn $1$. Các ánh xạ $f^\ast(\iota_s) \colon 1 \cong f^\ast 1 \to f^\ast S$ cho một đẳng cấu $\theta_S \colon \Delta S \to f^\ast S$. Đẳng cấu này tự nhiên theo $S$, vì $f^\ast(a) \circ f^\ast(\iota_s) = f^\ast(\iota_{a(s)})$, trong đó $\iota_s \colon 1 \to S$ là phần tử $s$. Vậy $f \cong \gamma$.

*Các phép biến đổi.* Theo bước trước, chỉ cần chỉ ra rằng phép đồng nhất là phép biến đổi tự nhiên duy nhất $\alpha \colon \Delta \Rightarrow \Delta$. Thành phần $\alpha_1$ là một ánh xạ $1 \to 1$, nên nó là ánh xạ đồng nhất. Với $s \in S$, tính tự nhiên tại hàm $s \colon 1 \to S$ cho $\alpha_S \circ \iota_s = \iota_s \circ \alpha_1 = \iota_s$. Theo tính chất phổ dụng của tổng, $\alpha_S$ là ánh xạ đồng nhất.
:::

Chứng minh dùng các tổng nhỏ của $\mathcal{E}$. Topos $\mathcal{P}$ các tập hữu hạn có một phép hoán vị (@ex:etop-permutations) không có cấu xạ hình học nào vào $\mathsf{Set}$. Một ảnh ngược sẽ gửi $\mathbb{N} = \coprod_{n} 1$ đến một tổng của một họ đếm được các bản sao của $1$ trong $\mathcal{P}$. Như trong ví dụ đó, một tổng như vậy sẽ có vô hạn ánh xạ vào $2$, nhưng nó là một tập hữu hạn.

## Những gì một ảnh ngược bảo toàn

Theo định nghĩa, một ảnh ngược bảo toàn các giới hạn hữu hạn. Nó là một liên hợp trái, nên nó bảo toàn mọi đối giới hạn tồn tại (@thm:adj-preserves-limits). Do đó nó bảo toàn các đơn cấu, các toàn cấu, các ảnh, vật đầu và các tổng hữu hạn. Nó không nhất thiết bảo toàn vật lũy thừa hay bộ phân loại vật con. Sau đây là một thớ không bảo toàn một vật lũy thừa.

::: example ex:gmor-stalk-exponential (Một thớ làm mất một vật lũy thừa)
Cho $X = \mathbb{R}$, và cho $x = 0$ với hàm tử thớ $F \mapsto F_0$, tức là ảnh ngược của điểm $0$ (Mục 7.1). Cho $F$ là bó dưới cuối với $F(U) = 1$ khi $U \subseteq \mathbb{R} \setminus \{0\}$ và $F(U) = \varnothing$ trong các trường hợp khác. Cho $G = 0$ là bó đầu, với $G(\varnothing) = 1$ và $G(U) = \varnothing$ với $U \neq \varnothing$.

Theo @prop:shfs-exponential, $G^F(U) = \operatorname{Hom}(\mathsf{y}(U) \times F, G)$. Ở đây $\mathsf{y}(U) \times F = \mathsf{y}(U \setminus \{0\})$, và $\operatorname{Hom}(\mathsf{y}(W), G) = G(W)$ theo bổ đề Yoneda. Vậy $G^F(U)$ có một phần tử khi $U \setminus \{0\} = \varnothing$ và không có phần tử nào trong các trường hợp khác. Không có tập mở khác rỗng nào nằm trong $\{0\}$, nên $G^F = 0$ và $(G^F)_0 = \varnothing$.

Mặt khác, không có tập mở nào chứa $0$ nằm trong $\mathbb{R} \setminus \{0\}$, nên $F_0 = \varnothing$. Cũng vậy, $G_0 = \varnothing$. Vật lũy thừa của các tập là $G_0^{F_0} = \varnothing^{\varnothing}$, và nó có một phần tử, hàm rỗng. Vậy $(G^F)_0 \neq G_0^{F_0}$.
:::

::: check chk:gmor-definition
Cho $1$ là phạm trù cuối, và cho $u \colon 1 \to \mathcal{C}$ chọn một vật $c$ của một phạm trù nhỏ $\mathcal{C}$. Theo phần 3 của @ex:gmor-examples, $u$ cho một cấu xạ hình học $\mathsf{Set} \to \mathsf{PSh}(\mathcal{C})$. Ảnh ngược của nó là gì? Chỉ ra rằng một mũi tên $g \colon d \to c$ cho một phép biến đổi giữa các cấu xạ của $c$ và của $d$, và cho biết nó đi theo chiều nào.
:::
