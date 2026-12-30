---
title: "Site cú pháp"
source: content/F10-topos-theory/10-classifying-toposes/05-clto-site.md
source_hash: "87fcd473"
translator: agent
reviewed_by: ""
---

Các phép hợp trong các tiên đề của một lý thuyết trở thành các phủ trong phạm trù cú pháp của nó. Mục này định nghĩa tôpô đó và chứng minh rằng các mô hình của lý thuyết trong một topos là các hàm tử liên tục bảo toàn các giới hạn hữu hạn.

## Tôpô

Với một mũi tên $f$ của $\mathcal{C}_{\mathbb{T}}$ có đích $c$, viết $\operatorname{im} f$ cho ảnh của nó trong $\operatorname{Sub}(c)$ (@prop:clto-syntactic-structure, phần 4). Nhắc lại rằng một sàng $S$ trên $c$ là một tập các mũi tên vào $c$, đóng với phép hợp thành bên phải.

::: proposition prop:clto-syntactic-topology (Tôpô cú pháp) {lean="none: chương này không có liên kết với Lean"}
Với một vật $c = \{\vec{x} . \varphi\}$ của $\mathcal{C}_{\mathbb{T}}$, cho $J_{\mathbb{T}}(c)$ là tập các sàng $S$ trên $c$ với $\bigvee_{f \in S} \operatorname{im} f = c$ trong $\operatorname{Sub}(c)$. Khi đó $J_{\mathbb{T}}$ là một tôpô Grothendieck trên $\mathcal{C}_{\mathbb{T}}$, và nó dưới chính tắc.
:::

Ta gọi $(\mathcal{C}_{\mathbb{T}}, J_{\mathbb{T}})$ là **site cú pháp** của $\mathbb{T}$. Một họ $(f_i)_{i \in I}$ các mũi tên vào $c$ sinh ra một sàng phủ khi và chỉ khi $\bigvee_i \operatorname{im} f_i = c$, vì $\operatorname{im}(f h) \le \operatorname{im} f$. Viết bằng công thức, đó là $\varphi \vdash_{\vec{x}} \bigvee_{i} \exists \vec{y}_i \, \theta_i$ với $f_i = \theta_i$. Phạm trù này nhỏ, nên mỗi sàng là một tập và phép hợp là một phép hợp trên một tập. Với công thức $\varphi \vdash \bigvee_i \psi_i$ trong đó $\psi_i \vdash \varphi$, các phép bao hàm của các $\{\vec{x} . \psi_i\}$ tạo thành một họ phủ. Vậy các phép hợp trong các tiên đề trở thành các phủ.

::: proof
*Kế hoạch.* Mỗi bước là một tính chất của các ảnh và các kéo lùi lấy từ @prop:clto-syntactic-structure.

*Sàng cực đại.* Nó chứa $1_c$, và ảnh của $1_c$ là $c$.

*Tính ổn định.* Cho $S \in J_{\mathbb{T}}(c)$ và $\theta \colon d \to c$. Với $f \in S$, cho $p$ là kéo lùi của $f$ theo $\theta$. Khi đó $\theta p$ phân tích qua $f$, nên $p \in \theta^\ast S$. Theo các phần 3 và 5, $\operatorname{im} p = \theta^\ast \operatorname{im} f$. Phép kéo lùi bảo toàn các phép hợp, nên $\bigvee_{f} \operatorname{im} p = \theta^\ast c = d$. @fig:clto-square vẽ bước này.

*Tính bắc cầu.* Cho $S \in J_{\mathbb{T}}(c)$, và cho $R$ là một sàng trên $c$ sao cho $f^\ast R \in J_{\mathbb{T}}(\operatorname{dom} f)$ với mỗi $f \in S$. Ánh xạ $\exists_f$ là một liên hợp trái, nên nó bảo toàn các phép hợp, và $\exists_f \operatorname{im} h = \operatorname{im}(f h)$. Vậy $\operatorname{im} f = \exists_f \bigvee_{h \in f^\ast R} \operatorname{im} h = \bigvee_{h} \operatorname{im}(f h)$, và mỗi $f h$ thuộc $R$. Do đó $\bigvee_{g \in R} \operatorname{im} g \ge \bigvee_{f \in S} \operatorname{im} f = c$.

*Dưới chính tắc.* Trước hết là hai nhận xét. Nếu $\alpha \vdash \beta$ với hai mũi tên có cùng nguồn và cùng đích, thì $\alpha \dashv\vdash \beta$. Thật vậy, $\beta \vdash \exists \vec{y}' \, \alpha'$ theo tính toàn phần của $\alpha$, và $\beta \wedge \alpha' \vdash \beta \wedge \beta' \vdash \vec{y} = \vec{y}'$, nên $\beta \vdash \alpha$. Tiếp theo, một họ phủ là toàn cấu đồng thời. Cho $\theta f = \theta' f$ với mỗi $f \colon \{\vec{z} . \omega\} \to c$ thuộc $S$. Khi đó $\theta \wedge f \vdash \theta f = \theta' f \vdash \exists \vec{x}' \, (f' \wedge \theta')$, và tính đơn trị của $f$ cho $\theta \wedge f \vdash \theta'$. Vì $\theta \vdash \varphi \vdash \bigvee_f \exists \vec{z} \, f$, luật phân phối và luật Frobenius cho $\theta \vdash \theta'$.

Cho $e = \{\vec{y} . \psi\}$, và cho $(\theta_f \colon \operatorname{dom} f \to e)_{f \in S}$ là một họ tương thích. Đặt
$$ \gamma = \bigvee_{f \in S} \exists \vec{z}_f \, (f \wedge \theta_f) \quad \text{trong ngữ cảnh } \vec{x}, \vec{y} . $$
Khi đó $\gamma \vdash \varphi \wedge \psi$. Nó toàn phần, vì $\varphi \vdash \bigvee_f \exists \vec{z}_f \, f$ và $f \vdash \omega_f \vdash \exists \vec{y} \, \theta_f$. Với tính đơn trị, lấy $f$ và $g$ trong $S$. Tích thớ của chúng là $\{\vec{z}, \vec{w} . \exists \vec{x} \, (f \wedge g)\}$, và điều kiện tương thích nói rằng $\theta_f$ và $\theta_g$ trùng nhau trên đó. Vậy $f \wedge g \wedge \theta_f \wedge \theta_g[\vec{y}'/\vec{y}] \vdash \theta_g \wedge \theta_g[\vec{y}'/\vec{y}] \vdash \vec{y} = \vec{y}'$. Luật phân phối và luật Frobenius đưa $\gamma \wedge \gamma[\vec{y}'/\vec{y}]$ về một phép hợp của các trường hợp này. Cuối cùng, $\theta_f \vdash \exists \vec{x} \, (f \wedge \gamma) = \gamma f$, nên $\gamma f = \theta_f$ theo nhận xét thứ nhất. Nhận xét thứ hai làm cho $\gamma$ duy nhất.
:::

::: figure fig:clto-square {fig=f10-clto-square width=0.85}
Tính ổn định của các phủ. Bên phải là một vật $c$ với một họ phủ $f_1, f_2$ mà các ảnh là hai miền chồng lên nhau lấp đầy $c$. Bên trái là một mũi tên $\theta \colon d \to c$ và các kéo lùi $p_1, p_2$ của các $f_i$, mà các ảnh $\theta^\ast \operatorname{im} f_i$ lấp đầy $d$. Chương trình tính các tạo ảnh trên một mô hình hữu hạn và kiểm tra rằng hợp của chúng là toàn bộ $d$.
:::

## Mô hình là hàm tử liên tục

Nhắc lại từ @thm:gmor-continuous rằng $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ là phạm trù các hàm tử phẳng $\mathcal{C} \to \mathcal{E}$ gửi các sàng phủ đến các họ toàn cấu đồng thời. Phạm trù $\mathcal{C}_{\mathbb{T}}$ có các giới hạn hữu hạn, nên theo @thm:gmor-lex-extension các hàm tử phẳng của nó là các hàm tử bảo toàn các giới hạn hữu hạn.

::: lemma lem:clto-homomorphisms (Đồng cấu giữ các công thức hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $h \colon M \to N$ là một đồng cấu giữa các $\Sigma$-cấu trúc trong $\mathcal{E}$, và viết $h_{\vec{x}} = h_{A_1} \times \dots \times h_{A_n}$. Khi đó $[\![ \vec{x} . \varphi ]\!]_M \le h_{\vec{x}}^{-1} [\![ \vec{x} . \varphi ]\!]_N$ với mỗi công thức hình học.
:::

::: proof
Quy nạp theo $\varphi$. Một đồng cấu giao hoán với nghĩa của các hạng thức, nên nó gửi một bộ cân bằng vào bộ cân bằng tương ứng. Với $R(\vec{t})$, đây là định nghĩa của đồng cấu, kéo lùi theo $[\![ \vec{t} ]\!]$. Các trường hợp $\top$, $\wedge$ và $\bigvee$ suy ra vì $h_{\vec{x}}^{-1}$ bảo toàn thứ tự. Với $\exists y \, \varphi$, phép chiếu $\pi$ thỏa mãn $\pi \, h_{\vec{x}, y} = h_{\vec{x}} \, \pi$. Vậy $h_{\vec{x}, y}^{-1}(B) \le \pi^{-1} h_{\vec{x}}^{-1} \exists_\pi B$ với mỗi $B$, và phép liên hợp $\exists_\pi \dashv \pi^{-1}$ cho $\exists_\pi h_{\vec{x}, y}^{-1}(B) \le h_{\vec{x}}^{-1} \exists_\pi B$.
:::

::: theorem thm:clto-models-functors (Mô hình là các hàm tử khớp trái liên tục) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết hình học và $\mathcal{E}$ là một topos Grothendieck. Có một tương đương phạm trù
$$ \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Flat}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{E}) , $$
tự nhiên theo $\mathcal{E}$ đối với các ảnh ngược của các cấu xạ hình học. Nó gửi một mô hình $M$ đến hàm tử $F_M$ với $F_M\{\vec{x} . \varphi\} = [\![ \vec{x} . \varphi ]\!]_M$.
:::

::: proof
*Từ mô hình đến hàm tử.* Cho $\theta \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$. Theo @thm:clto-soundness, ba dãy suy diễn của @def:clto-syntactic-category là hằng đúng trong $M$. Vậy phép chiếu $[\![ \theta ]\!]_M \to [\![ \varphi ]\!]_M$ là một đơn cấu và một toàn cấu, do đó là một đẳng cấu (@prop:etop-balanced). Cho $F_M \theta$ là hợp thành của nghịch đảo đó với phép chiếu xuống $[\![ \psi ]\!]_M$. Tính đúng đắn cũng cho thấy các công thức tương đương có cùng nghĩa, và @prop:intl-substitution xử lý việc đổi tên. Nghĩa của $\exists \vec{y} \, (\theta \wedge \eta)$ là đồ thị của hợp thành, nên $F_M$ là một hàm tử. Theo @prop:intl-substitution, $[\![ \vec{x}, \vec{y} . \varphi \wedge \psi ]\!]_M = [\![ \varphi ]\!]_M \times [\![ \psi ]\!]_M$, và công thức của bộ cân bằng có nghĩa là bộ cân bằng. Vậy $F_M$ bảo toàn các giới hạn hữu hạn. Nếu $\varphi \vdash \bigvee_i \exists \vec{y}_i \, \theta_i$, thì $[\![ \varphi ]\!]_M$ là phép hợp của các ảnh của các $F_M \theta_i$, nên các ánh xạ này là toàn cấu đồng thời.

*Từ hàm tử đến mô hình.* Cho $F$ bảo toàn các giới hạn hữu hạn và liên tục. Đặt $M_F A = F\{x \colon A . \top\}$. Một ký hiệu $f$ cho mũi tên $y = f(\vec{x})$ từ $\{\vec{x} . \top\}$ đến $\{y . \top\}$, và $F$ của mũi tên đó là $M_F f$, vì $F\{\vec{x} . \top\} \cong \prod_i M_F A_i$. Một quan hệ $R$ cho đơn cấu là $F$ của phép bao hàm của $\{\vec{x} . R(\vec{x})\}$. Ta khẳng định rằng $[\![ \vec{x} . \varphi ]\!]_{M_F} = F\{\vec{x} . \varphi\}$ như các vật con của $F\{\vec{x} . \top\}$. Các phương trình, $R(\vec{t})$ và $\wedge$ là các bộ cân bằng và các tích thớ, mà $F$ bảo toàn. Nếu ảnh của một mũi tên là toàn bộ đích của nó, thì riêng mũi tên đó đã tạo thành một họ phủ, nên $F$ gửi nó đến một toàn cấu. Do đó $F$ bảo toàn các đơn cấu và các ảnh, và điều này cho $\exists$. Các phép bao hàm của các $\{\vec{x} . \varphi_i\}$ phủ $\{\vec{x} . \bigvee_i \varphi_i\}$, nên các ảnh của chúng qua $F$ là toàn cấu đồng thời, và $F\{\vec{x} . \bigvee_i \varphi_i\}$ là phép hợp. Một tiên đề $\varphi \vdash \psi$ cho một phép bao hàm, nên $M_F$ là một mô hình.

*Các hợp thành.* $M_{F_M} A = MA$ và $M_{F_M} f = M f$. Theo khẳng định trên, $F_{M_F}\{\vec{x} . \varphi\} = F\{\vec{x} . \varphi\}$. Với một mũi tên $\theta$, vật $\{\vec{x}, \vec{y} . \theta\}$ là đồ thị của $\theta$ trong $\mathcal{C}_{\mathbb{T}}$, và $F$ gửi nó đến đồ thị của $F\theta$. Vậy $F_{M_F} \cong F$.

*Các phép biến đổi.* Một đồng cấu $h \colon M \to N$ ánh xạ $[\![ \varphi ]\!]_M$ vào $[\![ \varphi ]\!]_N$ theo @lem:clto-homomorphisms. Các ánh xạ này tạo thành một phép biến đổi $F_M \Rightarrow F_N$, vì chúng giao hoán với các đồ thị. Ngược lại, một phép biến đổi $\alpha \colon F \Rightarrow G$ cho $h_A = \alpha_{\{x . \top\}}$. Tính tự nhiên đối với các phép chiếu làm cho $\alpha_{\{\vec{x} . \top\}}$ là tích của các $h_{A_i}$. Tính tự nhiên đối với các mũi tên của các ký hiệu và đối với các phép bao hàm làm cho $h$ là một đồng cấu, và xác định $\alpha$ trên mỗi $\{\vec{x} . \varphi\}$. Vậy hàm tử này đầy đủ và trung thành.

*Tính tự nhiên.* Với một cấu xạ hình học $g$, @prop:clto-inverse-image cho $F_{g^\ast M} \cong g^\ast F_M$.
:::

::: check chk:clto-site
1. Với lý thuyết thứ tự tuyến tính, họ nào phủ $\{x, y . \top\}$ nhờ tiên đề về tính toàn phần?
2. Trong lý thuyết rỗng của một loại, sàng rỗng có phủ $\{() . \top\}$ không? Nó có phủ $\{x . \bot\}$ không?
:::
