---
title: "Một phần tử của nhóm thứ nhất là gì"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/06-shfc-torsors.md
source_hash: "55d0f424"
translator: agent
reviewed_by: ""
---

Một lớp trong $H^1(X, \mathcal{F})$ từng là cản trở đối với một bài toán nâng. Bây giờ ta đảo ngược cách nhìn này. Mỗi lớp đều là cản trở của một bài toán nào đó, và bạn có thể thấy chính bài toán ấy như một đối tượng trên $X$. Đó là một bó có nghiệm ở gần mọi điểm, và hai nghiệm bất kỳ sai khác nhau một lát cắt duy nhất của $\mathcal{F}$.

## Torsor

::: definition def:shfc-torsor (Torsor) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ là một bó nhóm trên một không gian $X$, viết theo lối cộng. Một **torsor dưới một bó nhóm** $\mathcal{F}$, hay một $\mathcal{F}$-*torsor*, là một bó tập hợp $\mathcal{T}$ trên $X$ cùng với một tác động $\mathcal{T} \times \mathcal{F} \to \mathcal{T}$, $(t, f) \mapsto t + f$, sao cho:

1. với mỗi tập mở $V$ và mọi $t, t' \in \mathcal{T}(V)$, có đúng một $f \in \mathcal{F}(V)$ với $t' = t + f$, và ta viết $f = t' - t$;
2. không gian $X$ có một phủ mở gồm các tập $U_i$ với $\mathcal{T}(U_i) \neq \varnothing$.

Một cấu xạ giữa các $\mathcal{F}$-torsor là một cấu xạ bó $\varphi$ thỏa mãn $\varphi(t + f) = \varphi(t) + f$. Torsor $\mathcal{T} = \mathcal{F}$ với phép cộng được gọi là *torsor tầm thường*.
:::

Mọi cấu xạ torsor $\varphi : \mathcal{T} \to \mathcal{T}'$ đều là đẳng cấu. Thật vậy, trên một tập mở $V$ có một lát cắt $t$, cấu xạ này là song ánh $t + f \mapsto \varphi(t) + f$, và các tập như vậy phủ $X$. Một lát cắt $t \in \mathcal{T}(X)$ cho ta một đẳng cấu $\mathcal{F} \to \mathcal{T}$, $f \mapsto t + f$. Vậy một torsor là tầm thường khi và chỉ khi nó có một lát cắt toàn cục. Từ đây trở đi, $\mathcal{F}$ là một bó nhóm abel.

*Các lát cắt nâng tạo thành một torsor.* Cho $0 \to \mathcal{F} \to \mathcal{G} \xrightarrow{p} \mathcal{H} \to 0$ là một dãy khớp và $s \in \mathcal{H}(X)$. Bó các lát cắt nâng của $s$ là
$$ \mathcal{T}_s(V) = \{ g \in \mathcal{G}(V) : p(g) = s|_V \} . $$ {#eq:shfc-lifts}
Các lát cắt nâng tồn tại ở gần mọi điểm, và hai lát cắt nâng trên $V$ sai khác nhau một lát cắt duy nhất của $\mathcal{F}$. Vậy $\mathcal{T}_s$ là một $\mathcal{F}$-torsor, và torsor này là tầm thường khi và chỉ khi $s$ nâng được lên $\mathcal{G}(X)$.

*Torsor và đối chu trình.* Cho $\mathcal{T}$ là một torsor với các lát cắt $t_i \in \mathcal{T}(U_i)$, trong đó $\mathcal{U} = (U_i)$ là một phủ mở. Các hiệu
$$ c_{ij} = t_j - t_i \in \mathcal{F}(U_i \cap U_j) , \qquad c_{ij} + c_{jk} = c_{ik} , $$ {#eq:shfc-torsor-cocycle}
tạo thành một đối chu trình của [[cech-complex-cover|phức Čech]] của $\mathcal{U}$ (A10, Chương 10). Chúng được vẽ trong @fig:shfc-torsor. Các lát cắt khác $t_i + b_i$ cho ta đối chu trình $c_{ij} + b_j - b_i$. Vậy lớp của $(c_{ij})$ trong $\check{H}^1(\mathcal{U}, \mathcal{F})$ chỉ phụ thuộc vào $\mathcal{T}$.

::: figure fig:shfc-torsor {fig=g14-shfc-torsor width=0.95}
Trái: ba tập mở phủ một vòng tròn, và một nghiệm $t_i$ trên mỗi tập. Trên mỗi phần giao, hai nghiệm sai khác nhau một lát cắt $c_{ij}$ của $\mathcal{F}$. Phải: torsor của hai đường cong có hai điểm chung, với nhóm $\mathbb{Z}/2$. Trên mỗi đường cong có hai bản sao. Chúng được dán theo cùng thứ tự tại $P$ và dán chéo tại $Q$. Chỉ các chấm là điểm chung: các chỗ cắt nhau khác là do cách vẽ.
:::

::: theorem thm:shfc-torsors (Torsor và nhóm đối đồng điều thứ nhất) {lean="none: phát biểu dùng torsor dưới một bó nhóm, mà thư viện này chưa phát biểu"}
Cho $\mathcal{F}$ là một bó nhóm abel trên một không gian $X$.

1. Có đúng một song ánh $\mathcal{T} \mapsto c(\mathcal{T})$ từ các lớp đẳng cấu của $\mathcal{F}$-torsor đến $H^1(X, \mathcal{F})$ có tính chất sau: với mỗi dãy khớp ngắn $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$ và mỗi $s \in \mathcal{H}(X)$, ta có $c(\mathcal{T}_s) = \delta(s)$. Torsor tầm thường có lớp $0$.
2. Cho $\mathcal{U} = (U_i)$ là một phủ mở. Ánh xạ biến $\mathcal{T}$ thành lớp của đối chu trình @eq:shfc-torsor-cocycle là một song ánh từ các lớp đẳng cấu của những torsor thỏa mãn $\mathcal{T}(U_i) \neq \varnothing$ với mọi $i$ đến $\check{H}^1(\mathcal{U}, \mathcal{F})$. Nếu $\mathcal{T}$, $\mathcal{T}'$ và $\mathcal{T}''$ có các đối chu trình $c$, $c'$ và $c + c'$ thì $c(\mathcal{T}'') = c(\mathcal{T}) + c(\mathcal{T}')$.
:::

::: proof

1. Gọi $\mathcal{I} = \mathcal{C}^0(\mathcal{F})$ là bó nhão của @prop:shfc-godement, và xét $p : \mathcal{I} \to \mathcal{Q} = \mathcal{I}/\mathcal{F}$. Vì $H^1(X, \mathcal{I}) = 0$, cấu xạ nối $\delta_{\mathcal{I}}$ cho ta một đẳng cấu từ $\mathcal{Q}(X)/p(\mathcal{I}(X))$ đến $H^1(X, \mathcal{F})$.

   *Mỗi torsor là một $\mathcal{T}_q$.* Cho $\mathcal{T}$ là một torsor. Mỗi thớ $\mathcal{T}_x$ đều khác rỗng theo điều kiện 2, và ta chọn một phần tử $\tau_x$ trong đó. Với $t \in \mathcal{T}(V)$, đặt $\varphi(t) = (t_x - \tau_x)_{x \in V} \in \mathcal{I}(V)$. Khi đó $\varphi(t + f) = \varphi(t) + f$. Vậy $p(\varphi(t))$ không phụ thuộc vào lát cắt $t$. Các phần tử này trên các tập $U_i$ trùng nhau trên các phần giao, và chúng dán lại thành một lát cắt $q \in \mathcal{Q}(X)$. Bây giờ $\varphi$ là một cấu xạ torsor $\mathcal{T} \to \mathcal{T}_q$, nên là một đẳng cấu.

   *Khi nào $\mathcal{T}_q \cong \mathcal{T}_{q'}$.* Nếu $q' = q + p(a)$ với $a \in \mathcal{I}(X)$ thì $g \mapsto g + a$ là một đẳng cấu. Ngược lại, cho $\psi : \mathcal{T}_q \to \mathcal{T}_{q'}$ là một đẳng cấu. Lát cắt $\psi(g) - g$ của $\mathcal{I}$ không phụ thuộc vào $g$, nên các lát cắt này dán lại thành một $a \in \mathcal{I}(X)$ với $p(a) = q' - q$.

   Vậy $c(\mathcal{T}_q) = \delta_{\mathcal{I}}(q)$ xác định một song ánh, và đó là song ánh duy nhất có tính chất trên đối với dãy của $\mathcal{I}$.

   *Các dãy khác.* Cho $\mathcal{T} = \mathcal{T}_s$ ứng với một dãy có $\mathcal{G}$ và $\mathcal{H}$, và cho $\varphi : \mathcal{T}_s \to \mathcal{I}$ và $q$ như trên. Nhúng $\mathcal{F}$ vào $\mathcal{I} \oplus \mathcal{G}$ bằng $f \mapsto (f, f)$, với thương $\mathcal{E}$. Các lát cắt địa phương $(\varphi(g), g)$ với $g \in \mathcal{T}_s(V)$ có cùng một ảnh trong $\mathcal{E}$, nên chúng cho ta một lát cắt $e \in \mathcal{E}(X)$. Hai phép chiếu của $\mathcal{I} \oplus \mathcal{G}$ là ánh xạ đồng nhất trên $\mathcal{F}$, và chúng biến $e$ thành $q$ và thành $s$. Các cấu xạ nối có tính tự nhiên, nên $\delta(s) = \delta(e) = \delta_{\mathcal{I}}(q) = c(\mathcal{T}_s)$.
2. Cho $\mathcal{T}$ và $\mathcal{T}'$ có các lát cắt $t_i$ và $t'_i$ trên các tập $U_i$. Nếu các lớp của chúng bằng nhau, ta có thể đổi các $t'_i$ sao cho hai đối chu trình bằng nhau. Khi đó các đẳng cấu $t_i + f \mapsto t'_i + f$ trên các tập $U_i$ trùng nhau trên các phần giao, và $\mathcal{T} \cong \mathcal{T}'$. Bây giờ cho $(c_{ij})$ là một đối chu trình. Đặt
$$ \mathcal{T}(V) = \Bigl\{ (f_i) \in \prod_i \mathcal{F}(U_i \cap V) : f_i - f_j = c_{ij} \ \text{ trên } U_i \cap U_j \cap V \Bigr\} , $$ {#eq:shfc-glued-torsor}
   trong đó $f \in \mathcal{F}(V)$ tác động bằng cách cộng vào mọi $f_i$. Đây là một bó thỏa mãn điều kiện 1. Trên $U_k$, bó này có lát cắt $t_k = (c_{ik})_i$, vì $c_{ik} - c_{jk} = c_{ij}$. Hiệu $t_k - t_l$ bằng $c_{ik} - c_{il} = c_{lk}$ ở mọi vị trí $i$, nên đối chu trình của $\mathcal{T}$ là $(c_{ij})$.

   Đối với tổng, viết $\mathcal{T} \cong \mathcal{T}_q$ và $\mathcal{T}' \cong \mathcal{T}_{q'}$. Các lát cắt ấy là các lát cắt nâng $g_i$ và $g'_i$ của $q$ và $q'$. Khi đó các $g_i + g'_i$ là các lát cắt nâng của $q + q'$, và $\mathcal{T}_{q + q'}$ có đối chu trình $c + c'$. Vậy $c(\mathcal{T}'') = \delta_{\mathcal{I}}(q + q')$, và đó là tổng của hai lớp.
:::

Không có dấu trừ nào trong $c(\mathcal{T}_s) = \delta(s)$, trong đó $\delta$ là cấu xạ nối của A10 (@thm:drvf-long-exact). Quy ước đi kèm là $c_{ij} = t_j - t_i$. Trong Mục 1.1, các lát cắt nâng là $f_0 = 1$ và $f_1 = 0$, và ta đã lấy $f_1 - f_0$.

::: example ex:shfc-two-curves (Hai đường cong có hai điểm chung)
Cho $X = C_1 \cup C_2$ với các đường cong đóng bất khả quy $C_1$ và $C_2$ gặp nhau tại đúng hai điểm đóng $P$ và $Q$. Một ví dụ là một đường thẳng và một đường conic trong mặt phẳng. Đặt $A = \mathbb{Z}/2$. Trên các không gian bất khả quy, bó hằng $A$ là nhão. Vậy dãy của @prop:drvf-mayer-vietoris-closed là
$$ 0 \to H^0(X, A) \to A \oplus A \xrightarrow{\ (a, b) \mapsto (a - b,\ a - b)\ } A \oplus A \to H^1(X, A) \to 0 . $$ {#eq:shfc-two-curves}
Do đó $H^1(X, \mathbb{Z}/2) = \mathbb{Z}/2$, và có đúng một torsor không tầm thường. Lấy phủ gồm $U_1 = X \setminus \{Q\}$ và $U_2 = X \setminus \{P\}$. Phần giao $X \setminus \{P, Q\}$ là hợp rời của một phần mở của $C_1$ và một phần mở của $C_2$. Cho $c_{12}$ bằng $0$ trên phần thứ nhất và bằng $1$ trên phần thứ hai. Các tập $U_1$ và $U_2$ đều liên thông, nên một đối bờ $b_2 - b_1$ là hằng trên phần giao, và $c_{12}$ không phải là một đối bờ. Torsor này là bó các lát cắt của một vòng gồm bốn đường cong trên $X$, được vẽ trong @fig:shfc-torsor. Nếu đi dọc theo $C_1$ từ $P$ đến $Q$ rồi quay về dọc theo $C_2$, ta chuyển từ bản sao này sang bản sao kia.
:::

::: example ex:shfc-no-torsor (Quá ít nghiệm địa phương)
Cho $X$ là một đường cong nguyên chuẩn tắc trên một trường có đặc số khác $2$, với trường hàm $K$. Cho $f$ là một phần tử khả nghịch trên $X$ mà không là bình phương trong $K$, chẳng hạn $f = t$ trên $\operatorname{Spec} k[t, t^{-1}]$. Gọi $\mathcal{S}(V)$ là tập các $s \in \mathcal{O}_X(V)$ với $s^2 = f$. Nhóm $\{1, -1\}$ tác động lên $\mathcal{S}$, và điều kiện 1 của torsor được thỏa mãn. Nhưng với $V \neq \varnothing$, ta có $\mathcal{O}_X(V) \subseteq K$, nên $\mathcal{S}(V) = \varnothing$. Điều kiện 2 không được thỏa mãn, và $\mathcal{S}$ không phải là torsor. Điều này phù hợp với $H^1(X, \mathbb{Z}/2) = 0$ trên không gian bất khả quy $X$. Các tập mở của tôpô Zariski quá lớn đối với các căn bậc hai.
:::

## Mở rộng

Đối với các $\mathcal{O}_X$-môđun, có một cách nhìn thứ hai về cùng nhóm này.

::: proposition prop:shfc-ext-one (Các mở rộng của bó cấu trúc) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $(X, \mathcal{O}_X)$ là một không gian vành và $\mathcal{F}$ là một $\mathcal{O}_X$-môđun.

1. Có các đẳng cấu tự nhiên $\operatorname{Ext}^i_{\mathcal{O}_X}(\mathcal{O}_X, \mathcal{F}) \cong H^i(X, \mathcal{F})$ với mọi $i \geq 0$.
2. Ánh xạ biến một mở rộng $\xi : 0 \to \mathcal{F} \to \mathcal{E} \to \mathcal{O}_X \to 0$ thành $\delta_\xi(1) \in H^1(X, \mathcal{F})$ là một song ánh từ các lớp tương đương của mở rộng đến $H^1(X, \mathcal{F})$. Các mở rộng chẻ ra đi đến $0$.
:::

::: proof

1. Cả hai vế đều là các hàm tử dẫn xuất phải của $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{O}_X, -) = \Gamma(X, -)$ trên $\mathsf{Mod}(\mathcal{O}_X)$ (@def:exto-ext, @thm:shfc-compare).
2. Nhúng $\mathcal{F}$ vào một bó môđun nội xạ $\mathcal{I}$ với thương $p : \mathcal{I} \to \mathcal{Q}$. Mỗi lớp trong $H^1(X, \mathcal{F})$ là $\delta_{\mathcal{I}}(q)$ với một $q \in \mathcal{Q}(X)$ nào đó. Với một $q$ như vậy, đặt
$$ \mathcal{E}_q = \{ (y, a) \in \mathcal{I} \oplus \mathcal{O}_X : p(y) = aq \} . $$ {#eq:shfc-pullback}
   Cùng với $f \mapsto (f, 0)$ và $(y, a) \mapsto a$, đây là một mở rộng của $\mathcal{O}_X$ bởi $\mathcal{F}$, và có một cấu xạ từ mở rộng này đến dãy của $\mathcal{I}$. Vậy lớp của nó là $\delta_{\mathcal{I}}(q)$, và ánh xạ là toàn ánh. Ngược lại, cho $\xi$ là một mở rộng. Vì $\mathcal{I}$ là nội xạ, $\mathcal{F} \to \mathcal{I}$ thác triển được thành $u : \mathcal{E} \to \mathcal{I}$. Cấu xạ này cảm sinh $\mathcal{O}_X \to \mathcal{Q}$, $1 \mapsto q$, và $\delta_\xi(1) = \delta_{\mathcal{I}}(q)$. Ánh xạ $e \mapsto (u(e), \bar{e})$, trong đó $\bar{e}$ là ảnh của $e$ trong $\mathcal{O}_X$, là một tương đương giữa $\mathcal{E}$ và $\mathcal{E}_q$. Cho $\xi'$ có cùng lớp, với $u'$ và $q'$. Khi đó $q' = q + p(b)$ với một $b \in \mathcal{I}(X)$ nào đó. Thay $u$ bằng $u + \bar{e}\,b$. Bây giờ $q$ trở thành $q'$, và cả hai mở rộng đều tương đương với $\mathcal{E}_{q'}$. Lớp bằng $0$ khi và chỉ khi mở rộng tương đương với $\mathcal{E}_0 = \mathcal{F} \oplus \mathcal{O}_X$.
:::

Các lát cắt của $\mathcal{E}$ có ảnh $1$ trong $\mathcal{O}_X$ tạo thành torsor có cùng lớp. Vậy một torsor dưới một môđun là “phần nằm trên $1$” của một mở rộng.

## Phân thớ đường

Gọi $\mathcal{O}_X^\times$ là bó các phần tử khả nghịch của $\mathcal{O}_X$, với phép nhân. Một bó khả nghịch $\mathcal{L}$ cho ta $\mathcal{O}_X^\times$-torsor $\mathcal{B}_{\mathcal{L}}$ mà các lát cắt trên $V$ là các cơ sở của $\mathcal{L}|_V$. Một cơ sở nhân với một phần tử khả nghịch là một cơ sở, hai cơ sở sai khác nhau một phần tử khả nghịch duy nhất, và các cơ sở tồn tại một cách địa phương.

::: corollary cor:shfc-picard (Phân thớ đường xem như các lớp) {lean="none: phát biểu dùng torsor dưới một bó nhóm, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ. Ánh xạ $\mathcal{L} \mapsto c(\mathcal{B}_{\mathcal{L}})$ là một đẳng cấu nhóm $\operatorname{Pic} X \cong H^1(X, \mathcal{O}_X^\times)$.
:::

::: proof
Các cơ sở $e_i$ của $\mathcal{L}$ trên một phủ $(U_i)$ cho ta đối chu trình $c_{ij} = e_j/e_i$. Đây là các hàm chuyển $g_{ij}$ của @eq:lbd-cocycle, với $e_j = g_{ij}e_i$. Theo @prop:lbd-transition, mọi đối chu trình gồm các phần tử khả nghịch đều đến từ một bó khả nghịch, hai bó khả nghịch là đẳng cấu khi và chỉ khi các đối chu trình của chúng sai khác nhau một đối bờ, và tích tensor cho ta tích của các đối chu trình. Hai torsor, hoặc hai bó khả nghịch, đều tầm thường trên một phủ chung. Vậy khẳng định được suy ra từ @thm:shfc-torsors.
:::

Hệ quả này cho phép ta dùng một dãy khớp dài để so sánh các [[picard-group-of-scheme|nhóm Picard]] của một lược đồ và của một phép làm dày.

::: proposition prop:shfc-thickening-picard (Phân thớ đường trên một phép làm dày) {lean="none: phát biểu dùng đối đồng điều của bó các phần tử khả nghịch, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ, $\mathcal{I}$ là một bó iđêan tựa mạch lạc với $\mathcal{I}^2 = 0$, và $X_0$ là lược đồ con đóng của $\mathcal{I}$. Có một dãy khớp
$$ \Gamma(X, \mathcal{O}_X)^\times \to \Gamma(X_0, \mathcal{O}_{X_0})^\times \xrightarrow{\ \delta\ } H^1(X, \mathcal{I}) \to \operatorname{Pic} X \to \operatorname{Pic} X_0 \xrightarrow{\ \delta\ } H^2(X, \mathcal{I}) , $$ {#eq:shfc-thickening-picard}
trong đó $\operatorname{Pic} X \to \operatorname{Pic} X_0$ là $\mathcal{L} \mapsto \mathcal{L}|_{X_0}$. Vậy hạt nhân của $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$ là thương của nhóm các phần tử khả nghịch trên $X_0$ cho nhóm các phần tử nâng được lên $X$.
:::

::: proof
Các không gian của $X$ và $X_0$ bằng nhau. Ta chỉ ra rằng dãy các bó nhóm abel
$$ 0 \to \mathcal{I} \xrightarrow{\ a \mapsto 1 + a\ } \mathcal{O}_X^\times \to \mathcal{O}_{X_0}^\times \to 1 $$ {#eq:shfc-units}
là khớp. Với $a, b \in \mathcal{I}(V)$, ta có $ab = 0$. Vậy $(1 + a)(1 + b) = 1 + a + b$, và $1 + a$ là khả nghịch với nghịch đảo $1 - a$. Ánh xạ thứ nhất là một đồng cấu đơn ánh, và ảnh của nó là hạt nhân của ánh xạ thứ hai. Cho $V = \operatorname{Spec} A$ là afin với $\mathcal{I} = \widetilde{I}$, và cho $\bar{u}$ là một phần tử khả nghịch của $A/I$ với nghịch đảo $\bar{v}$. Các phần tử nâng $u, v \in A$ thỏa mãn $uv = 1 + a$ với $a \in I$. Phần tử này khả nghịch, nên $u$ khả nghịch, và ánh xạ thứ hai là toàn cấu.

Bây giờ lấy dãy khớp dài và dùng @cor:shfc-picard cho $X$ và $X_0$. Các cơ sở của $\mathcal{L}$ thu hẹp thành các cơ sở của $\mathcal{L}|_{X_0}$, nên ánh xạ giữa các nhóm $H^1$ là phép thu hẹp phân thớ đường.
:::

Chẳng hạn, cho $X$ là $\mathbb{P}^1_k$ với bó vành $\mathcal{O} \oplus \mathcal{O}(-2)\varepsilon$ của Mục 1.3, nên $\mathcal{I} = \mathcal{O}(-2)\varepsilon$. Các phần tử khả nghịch trên $X_0 = \mathbb{P}^1_k$ là các hằng số $k^\times$, và chúng nâng được. Nhóm $H^2(X, \mathcal{I})$ bằng $0$ theo @thm:shfc-vanishing. Cùng với @cor:lbd-pic-pn, ta được
$$ 0 \to H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) \to \operatorname{Pic} X \to \mathbb{Z} \to 0 . $$ {#eq:shfc-picard-ribbon}
Nhóm ở bên trái khác $0$. Vậy $X$ có những phân thớ đường không tầm thường nhưng trở thành tầm thường trên $\mathbb{P}^1_k$.

::: check chk:shfc-torsors

1. Cho $\mathcal{T}$ có đối chu trình $(c_{ij})$. Torsor nào có đối chu trình $(-c_{ij})$?
2. Cho $X$ là bất khả quy và $A$ là một nhóm abel. Từ định nghĩa, chỉ ra rằng mỗi torsor dưới bó hằng $\underline{A}$ đều tầm thường.
3. Trong @eq:shfc-thickening-picard, cho $X$ là afin. Vì sao ánh xạ giữa các nhóm phần tử khả nghịch là toàn ánh? Điều đó cho ta biết gì về ánh xạ $H^1(X, \mathcal{I}) \to \operatorname{Pic} X$?
4. Tìm mở rộng của $\mathcal{O}$ bởi $\mathcal{O}(-2)$ trên $\mathbb{P}^1_k$ mà lớp là $\delta(1)$ đối với dãy @eq:shfc-two-points và lát cắt $(1, 0)$ của $\mathcal{O}_Z$. Mô tả các lát cắt của nó trên một tập mở $V$ như các cặp hàm.
:::
