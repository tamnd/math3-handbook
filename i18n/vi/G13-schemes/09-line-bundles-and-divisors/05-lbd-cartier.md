---
title: "Ước Cartier"
source: content/G13-schemes/09-line-bundles-and-divisors/05-lbd-cartier.md
source_hash: "cf896a8a"
translator: agent
reviewed_by: ""
---

## Phương trình địa phương

Một ước Weil là một tổng các tập con đóng. Một ước Cartier là một tập các phương trình địa phương. Nó có nghĩa trên mỗi lược đồ nguyên, dù chuẩn tắc hay không. Cho $X$ là một lược đồ nguyên với trường hàm $K = K(X)$.

::: definition def:lbd-cartier (Ước Cartier) {lean="none: Mathlib không có các ước Cartier"}
Một **ước Cartier** trên $X$ được cho bởi một phủ mở $X = \bigcup_i U_i$ với các $U_i$ khác rỗng và các phần tử $f_i \in K^\times$ sao cho $f_i/f_j \in \mathcal{O}_X(U_i \cap U_j)^\times$ với mọi $i, j$. Các $f_i$ là các *phương trình địa phương* của nó. Hai họ $(U_i, f_i)$ và $(V_j, g_j)$ cho cùng một ước Cartier nếu $f_i/g_j \in \mathcal{O}_X(U_i \cap V_j)^\times$ với mọi $i, j$.
:::

Vậy một ước Cartier là một lát cắt toàn cục của bó thương $\mathcal{K}^\times/\mathcal{O}_X^\times$, trong đó $\mathcal{K}$ là bó hằng với giá trị $K$. Vì $X$ bất khả quy, $\mathcal{K}(U) = K$ với mỗi tập mở khác rỗng $U$. Ta viết nhóm này theo lối cộng: $D + E$ có các phương trình địa phương $f_ig_i$ trên một phủ chung. Với $f \in K^\times$, ước Cartier *chính* $\operatorname{div} f$ có một phương trình địa phương duy nhất là $f$ trên $X$. Ta viết $D \sim E$ nếu $D - E$ là ước chính.

Trên một lược đồ không nguyên, ta cần một bó thay cho $\mathcal{K}$. Mô tả thông thường của bó này, qua các vành các thương toàn phần của các vành $\mathcal{O}_X(U)$, nói chung không cho một tiền bó. Kleiman giải thích những sai sót phát sinh từ đó [@kleiman1979]. Ta không cần bó này.

::: definition def:lbd-sheaf-of-divisor (Bó của một ước) {lean="none: định nghĩa dùng các ước Cartier, mà Mathlib không có"}
Cho $D$ là một ước Cartier trên $X$ với các phương trình địa phương $f_i$ trên $U_i$. **Bó của một ước Cartier** $D$ là môđun con $\mathcal{O}_X(D)$ của $\mathcal{K}$ sinh bởi $f_i^{-1}$ trên $U_i$.
:::

Nó được xác định tốt, vì $f_i^{-1}$ và $f_j^{-1}$ sai khác nhau một phần tử khả nghịch trên $U_i \cap U_j$. Nó khả nghịch với cơ sở $f_i^{-1}$ trên $U_i$. Một phần tử khác không $g \in K$ là một lát cắt của $\mathcal{O}_X(D)$ trên $U_i$ khi và chỉ khi $gf_i \in \mathcal{O}_X(U_i)$. Vậy các lát cắt là các hàm có cực điểm không vượt quá các cực điểm mà $D$ cho phép.

::: example ex:lbd-hyperplane (Các bội của một siêu phẳng)
Cho $A$ là một miền nguyên và $H = V_+(x_0)$ trong $\mathbb{P}^n_A$, với phương trình địa phương $x_0/x_i$ trên $U_i$. Bó $\mathcal{O}(dH)$ có cơ sở $(x_i/x_0)^d$ trên $U_i$. Vậy $s \mapsto s/x_0^d$ là một đẳng cấu $\mathcal{O}(d) \to \mathcal{O}(dH)$. Với $d \geq 0$ và $n \geq 1$, các lát cắt là các phân thức $F/x_0^d$ với $F$ là một dạng bậc $d$.
:::

::: theorem thm:lbd-cartier-pic (Ước Cartier và phân thớ đường) {lean="none: phát biểu dùng các ước Cartier, mà Mathlib không có"}
Cho $X$ là một lược đồ nguyên.

1. Ánh xạ $D \mapsto \mathcal{O}_X(D)$ là một song ánh từ các ước Cartier đến các môđun con khả nghịch của $\mathcal{K}$. Nó thỏa mãn $\mathcal{O}_X(D) \otimes \mathcal{O}_X(E) \cong \mathcal{O}_X(D + E)$ và $\mathcal{O}_X(D)^\vee \cong \mathcal{O}_X(-D)$.
2. Ta có $\mathcal{O}_X(D) \cong \mathcal{O}_X(E)$ khi và chỉ khi $D \sim E$.
3. Mỗi bó khả nghịch trên $X$ đẳng cấu với một $\mathcal{O}_X(D)$ nào đó.

Vậy nhóm các ước Cartier, chia cho nhóm các ước chính, đẳng cấu với $\operatorname{Pic}(X)$.
:::

::: proof
1. Cho $\mathcal{L} \subseteq \mathcal{K}$ là khả nghịch. Trên các tập của một phủ, nó có một cơ sở $e_i \in K^\times$. Các $f_i = e_i^{-1}$ là các phương trình địa phương của một ước Cartier, vì hai cơ sở sai khác nhau một phần tử khả nghịch. Đó là $D$ duy nhất có $\mathcal{O}_X(D) = \mathcal{L}$. Phép nhân của $K$ cho một cấu xạ $\mathcal{O}_X(D) \otimes \mathcal{O}_X(E) \to \mathcal{O}_X(D + E)$. Nó gửi cơ sở $f_i^{-1} \otimes g_i^{-1}$ đến cơ sở $(f_ig_i)^{-1}$, nên nó là một đẳng cấu. Với $E = -D$, ta được đối ngẫu.
2. Theo phần 1, chỉ cần xét $E = 0$. Nếu $D = \operatorname{div} f$ thì $\mathcal{O}_X(D) = \mathcal{O}_Xf^{-1} \cong \mathcal{O}_X$. Ngược lại, cho $\mathcal{O}_X \to \mathcal{O}_X(D)$ là một đẳng cấu, và gọi $h \in K^\times$ là ảnh của $1$. Khi đó $\mathcal{O}_X(D) = \mathcal{O}_Xh = \mathcal{O}_X(\operatorname{div} h^{-1})$. Vậy $D = \operatorname{div} h^{-1}$ theo phần 1.
3. Cho $\mathcal{L}$ là một bó khả nghịch và $\eta$ là điểm tổng quát của $X$. Thớ $\mathcal{L}_\eta$ là một không gian vectơ số chiều $1$ trên $\mathcal{O}_{X, \eta} = K$. Chọn một đẳng cấu $\mathcal{L}_\eta \cong K$. Các ánh xạ $\mathcal{L}(U) \to \mathcal{L}_\eta$ với $U$ mở khác rỗng cho một cấu xạ $\mathcal{L} \to \mathcal{K}$. Nó là đơn ánh. Thật vậy, trên một tập mở mà ở đó $\mathcal{L}$ có một cơ sở, nó là hợp thành của hai đơn ánh. Ánh xạ đầu gửi một hàm đến mầm của hàm tại $\eta$ (@prop:schm-function-field), và ánh xạ sau là phép nhân với một phần tử của $K^\times$. Vậy $\mathcal{L}$ đẳng cấu với một môđun con khả nghịch của $\mathcal{K}$, và ta áp dụng được phần 1.
:::

Với $X = \operatorname{Spec} A$, trong đó $A$ là một miền nguyên, các môđun con khả nghịch của $\mathcal{K}$ là các bó của các iđêan phân khả nghịch. Vậy định lý chứa phần đầu của @prop:lbd-dedekind.

## Các ước hữu hiệu

Nếu mọi phương trình địa phương đều là hàm chính quy thì chúng xác định một lược đồ con đóng. Điều này có nghĩa trên mỗi lược đồ.

::: definition def:lbd-effective (Ước Cartier hữu hiệu) {lean="none: định nghĩa dùng các ước Cartier, mà Mathlib không có"}
Một **ước Cartier hữu hiệu** trên một lược đồ $X$ là một lược đồ con đóng $D$ có [[sheaf-of-ideals|bó iđêan]] $\mathcal{I}_D$ khả nghịch. Một cách tương đương, $X$ có một phủ gồm các tập mở afin $\operatorname{Spec} A$ mà trên đó $D$ được cho bởi một phương trình $f = 0$, trong đó $f \in A$ không phải là một ước của không.
:::

Hai dạng này khớp với nhau, vì $A \to fA$, $a \mapsto af$, là đơn ánh khi và chỉ khi $f$ không phải là một ước của không. Trên một lược đồ nguyên, các ước Cartier hữu hiệu là các ước Cartier có $f_i \in \mathcal{O}_X(U_i)$. Khi đó
$$ \mathcal{I}_D = \mathcal{O}_X(-D) , $$ {#eq:lbd-ideal-sheaf}
vì cả hai có cơ sở $f_i$ trên $U_i$. Ta dùng phương trình này làm định nghĩa của $\mathcal{O}_X(-D)$ với $D$ hữu hiệu trên một lược đồ tùy ý, và đặt $\mathcal{O}_X(D) = \mathcal{I}_D^\vee$. Phép bao hàm $\mathcal{I}_D \to \mathcal{O}_X$ là một lát cắt của $\mathcal{I}_D^\vee$. Ta gọi nó là *lát cắt chính tắc* $1_D$ của $\mathcal{O}_X(D)$. Trên một lược đồ nguyên, đó là hàm $1 \in K$.

::: example ex:lbd-effective (Những phương trình nào được phép)
1. Trong $\operatorname{Spec}\mathbb{Z}[x]$, phương trình $6 = 0$ cho một ước Cartier hữu hiệu, là hợp của các thớ trên $2$ và $3$. Phương trình $x^2 = 0$ cho một ước không rút gọn.
2. Cho $X = \operatorname{Spec} k[x, \varepsilon]/(\varepsilon^2)$. Phương trình $x = 0$ cho một ước Cartier hữu hiệu, là lược đồ $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$. Phương trình $\varepsilon = 0$ thì không, vì $\varepsilon \cdot \varepsilon = 0$. Lược đồ con đóng của nó là đường thẳng $\operatorname{Spec} k[x]$, có cùng các điểm với $X$.
3. Gốc tọa độ của $\mathbb{A}^2_k$ không phải là một ước Cartier hữu hiệu. Iđêan $(x, y)$ của nó cần hai phần tử sinh tại gốc tọa độ.
:::

Cho $\mathcal{L}$ là một bó khả nghịch trên $X$ và $s \in \Gamma(X, \mathcal{L})$. *Lược đồ không điểm* $Z(s)$ là lược đồ con đóng có bó iđêan sinh bởi $s/e$ trên mỗi tập mở mà ở đó $\mathcal{L}$ có một cơ sở $e$. Một cơ sở khác làm $s/e$ thay đổi một phần tử khả nghịch. Lát cắt $s$ là *chính quy* nếu mỗi $s/e$ như vậy không phải là một ước của không trong các vành địa phương. Trên một lược đồ nguyên, mỗi lát cắt $s \neq 0$ đều chính quy.

::: proposition prop:lbd-zeros (Các ước là các không điểm của các lát cắt) {lean="none: phát biểu dùng các ước Cartier, mà Mathlib không có"}
Cho $X$ là một lược đồ.

1. Nếu $s$ là một lát cắt chính quy của $\mathcal{L}$ thì $Z(s)$ là một ước Cartier hữu hiệu, và có một đẳng cấu $\mathcal{O}_X(Z(s)) \cong \mathcal{L}$ gửi lát cắt chính tắc đến $s$.
2. Với mỗi ước Cartier hữu hiệu $D$, lát cắt chính tắc $1_D$ là chính quy, và $Z(1_D) = D$.
:::

::: proof
1. Cấu xạ $\mathcal{L}^\vee \to \mathcal{O}_X$, $\lambda \mapsto \lambda(s)$, gửi cơ sở đối ngẫu $e^\vee$ đến $s/e$. Vậy ảnh của nó là bó iđêan của $Z(s)$, và nó là đơn ánh vì $s$ chính quy. Vậy $\mathcal{I}_{Z(s)} \cong \mathcal{L}^\vee$. Đẳng cấu đối ngẫu là $\mathcal{L} \cong \mathcal{O}_X(Z(s))$. Qua đẳng cấu này, $s$, xem như ánh xạ $\lambda \mapsto \lambda(s)$ trên $\mathcal{L}^\vee$, ứng với phép bao hàm của $\mathcal{I}_{Z(s)}$.
2. Cho $f$ là một phương trình địa phương của $D$. Khi đó $f$ là một cơ sở của $\mathcal{I}_D$, và $1_D = f \cdot f^\vee$. Vậy $1_D/f^\vee = f$.
:::

Với iđêan $P$ của @sec:lbd-opening, lát cắt $2$ của $\widetilde{P}$ có lược đồ không điểm $\operatorname{Spec} A/P$, là một điểm rút gọn. Vậy $\widetilde{P} \cong \mathcal{O}_X(P)$ với $P$ được xem như một ước. Xem như một bó iđêan, $\widetilde{P} = \mathcal{O}_X(-P)$. Cả hai đều đúng, vì $2P \sim 0$.

::: check chk:lbd-cartier
1. Tìm các phương trình địa phương trên $\mathbb{P}^1_k$ của ước Cartier của điểm $(1 : 1)$. Bó của nó là $\mathcal{O}(d)$ nào?
2. Cho $D$ là ước của điểm $0$ trên $\mathbb{A}^1_k$. Tìm $\Gamma(\mathbb{A}^1_k, \mathcal{O}(nD))$ với $n \in \mathbb{Z}$.
3. Phần tử nào trong các phần tử $x$, $y$, $x + y$ xác định một ước Cartier hữu hiệu trên $\operatorname{Spec} k[x, y]/(xy)$?
4. Bó $\mathcal{O}(1)$ trên $\mathbb{P}^2_k$ có lát cắt $x_0$, và $\mathcal{O}(3)$ có lát cắt $x_0x_1^2$. Tìm các lược đồ không điểm, và cho biết $Z(x_0x_1^2)$ không rút gọn tại những điểm nào.
:::
