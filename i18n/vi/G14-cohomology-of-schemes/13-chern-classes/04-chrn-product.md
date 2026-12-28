---
title: "Tích giao"
source: content/G14-cohomology-of-schemes/13-chern-classes/04-chrn-product.md
source_hash: "1475d679"
translator: agent
reviewed_by: ""
---

## Đường chéo

Các điểm của $V \cap W$ là các điểm của $V \times W$ trên đường chéo (@fig:chrn-diagonal). Vậy một ánh xạ Gysin cho ta mọi tích.

::: figure fig:chrn-diagonal {fig=g14-chrn-diagonal width=0.8}
Hai tập điểm $V$ và $W$ trên một đường thẳng $X$. Các điểm chung của chúng là các điểm mà tại đó $V \times W$ gặp đường chéo của $X \times X$.
:::

::: lemma lem:chrn-diagonal (Đường chéo của một lược đồ trơn) {lean="none: được để lại cho một lượt sau"}
Cho $X$ trơn trên $K$ với số chiều tương đối $n$, và cho đường chéo $\delta : X \to X \times X$.

1. Cấu xạ $\delta$ là một phép nhúng chính quy có đối chiều $n$, và bó pháp của nó là bó tiếp xúc $\mathcal{T}_X$.
2. Cho $f : Y \to X$ là một cấu xạ. Nghịch ảnh của đường chéo qua $f \times 1 : Y \times X \to X \times X$ là đồ thị của $f$, một bản sao của $Y$. Nón pháp tuyến của nó là không gian toàn phần của $f^\ast\mathcal{T}_X$.
:::

::: proof
Gọi $\mathcal{I}$ là bó iđêan của đường chéo.

1. Theo @def:smo-sheaf, $\mathcal{I}/\mathcal{I}^2 = \Omega_{X/K}$, và bó này tự do địa phương hạng $n$ (@prop:smo-locally-free). Vậy theo bổ đề Nakayama, $n$ phần tử sinh ra $\mathcal{I}_z$ với mỗi $z = \delta(x)$. Lược đồ $X \times X$ trơn với số chiều tương đối $2n$ (@prop:smo-permanence). Vậy $\mathcal{O}_{X \times X,z}$ chính quy (@thm:smo-regular), do đó là Cohen-Macaulay. Số chiều của nó trừ đi $n$ là số chiều của $\mathcal{O}_{X,x}$, theo @prop:mph-dimension. Vậy $n$ phần tử đó là một dãy chính quy theo phần 3 của @prop:sdua-cm-rules.

2. Các điểm của $Y \times X$ nằm trên đường chéo là các cặp $(y, f(y))$. Ta xem $X \times X$ là một lược đồ trên $X$ qua phép chiếu thứ nhất. Theo phần 1 và @lem:chrn-regular, các bó $\mathcal{I}^m/\mathcal{I}^{m+1}$ tự do địa phương trên $X$. Vậy các bó $\mathcal{O}/\mathcal{I}^m$ phẳng trên $X$, và các dãy $0 \to \mathcal{I}^m/\mathcal{I}^{m+1} \to \mathcal{O}/\mathcal{I}^{m+1} \to \mathcal{O}/\mathcal{I}^m \to 0$ vẫn khớp sau phép đổi cơ sở $f$. Với bó iđêan $\mathcal{I}'$ của đồ thị, điều này cho ta $\mathcal{I}'^m/\mathcal{I}'^{m+1} = f^\ast(\mathcal{I}^m/\mathcal{I}^{m+1}) = \operatorname{Sym}^m(f^\ast\Omega_{X/K})$.
:::

Với $\alpha \in A_k(X)$ và $\beta \in A_l(Y)$, có một lớp $\alpha \times \beta \in A_{k+l}(X \times Y)$ với $[V] \times [W] = [V \times W]$ cho các lược đồ con đóng $V$ và $W$ có số chiều thuần. Với một $W$ cố định, ánh xạ $[V] \mapsto [V \times W]$ là phép kéo lùi phẳng dọc theo $X \times W \to X$, tiếp theo là phép đẩy tới vào $X \times Y$. Vậy nó tương thích với $\sim$, và điều này cũng đúng với một $V$ cố định.

::: definition def:chrn-product (Tích giao) {lean="none: được để lại cho một lượt sau"}
Cho $X$ trơn trên $K$ với số chiều tương đối $n$. **Tích giao của chu trình** là
$$ A_k(X) \times A_l(X) \to A_{k+l-n}(X) , \qquad \alpha \cdot \beta = \delta^\ast(\alpha \times \beta) . $$ {#eq:chrn-product}
:::

Với các lược đồ con đóng $V, W$ có số chiều thuần, có một lớp tinh hơn. Nghịch ảnh của đường chéo trong $V \times W$ là $V \cap W$. Vậy $\delta^![V \times W]$ nằm trong $A_{k+l-n}(V \cap W)$, và ảnh của nó trong $X$ qua phép đẩy tới là $[V] \cdot [W]$ theo phần 1 của @thm:chrn-gysin. Nếu $V \cap W$ rỗng thì tích bằng $0$.

::: theorem thm:chrn-product (Các quy tắc cho tích) {lean="none: được để lại cho một lượt sau"}
Cho $X$ trơn trên $K$ với số chiều tương đối $n$.

1. Tích là song tuyến tính và giao hoán, và $[X]$ là đơn vị của nó.
2. Với một phân thớ $\mathcal{E}$ trên $X$, ta có $(c_i(\mathcal{E}) \cap \alpha) \cdot \beta = c_i(\mathcal{E}) \cap (\alpha \cdot \beta)$. Nói riêng, $[D] \cdot \beta = c_1(\mathcal{O}_X(D)) \cap \beta$ với một ước Cartier hữu hiệu $D$.
:::

::: proof

1. Tích là song tuyến tính theo định nghĩa của nó. Gọi $\tau$ là phép đổi chỗ hai nhân tử của $X \times X$. Khi đó $\tau^\ast(\alpha \times \beta) = \beta \times \alpha$, và $\tau$ là đồng nhất trên đường chéo. Vậy các phần 1 và 2 của @thm:chrn-gysin cho ta $\delta^\ast\tau^\ast = \delta^\ast$. Với một đa tạp con $V$, nón của $V$ trong $V \times X$ là $N'$ theo phần 2 của @lem:chrn-diagonal. Vậy $\delta^![V \times X] = [V]$ theo @eq:chrn-gysin, và $[V] \cdot [X] = [V]$.

2. Lớp $(c_i(\mathcal{E}) \cap \alpha) \times \beta$ là $c_i(\operatorname{pr}_1^\ast\mathcal{E}) \cap (\alpha \times \beta)$, vì $c_i$ tương thích với phép kéo lùi phẳng và phép đẩy tới riêng. Vậy khẳng định thứ nhất là phần 4 của @thm:chrn-gysin. Với $D$, ta có $[D] = c_1(\mathcal{O}_X(D)) \cap [X]$, và $[X]$ là đơn vị.
:::

Trên một mặt xạ ảnh trơn, quy tắc thứ hai cho thấy rằng $\deg([C] \cdot [D])$ là số $C \cdot D$ của @def:rrsf-intersection, theo @prop:chgr-agreement.

::: theorem thm:chrn-associative (Tính kết hợp) {lean="none: được để lại cho một lượt sau"}
Cho $X$ trơn trên $K$ với số chiều tương đối $n$. Khi đó $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$ với mọi lớp trên $X$. Vậy $A_\ast(X)$ là một vành giao hoán.
:::

Chứng minh có hai bước. Cả hai vế đến từ $\alpha \times \beta \times \gamma$ qua hai ánh xạ Gysin, ứng với đường chéo của hai nhân tử đầu và đường chéo của hai nhân tử cuối. Bước còn lại là hai ánh xạ Gysin giao hoán với nhau. Chứng minh đầy đủ nằm trong lời giải của @exr:chrn-associative.

## Định lý Bézout ở mọi số chiều

::: corollary cor:chrn-bezout (Định lý Bézout) {lean="none: được để lại cho một lượt sau"}
Cho $V$ và $W$ là các lược đồ con đóng của $\mathbb{P}^n$ lần lượt có số chiều thuần $k$ và $l$, với $k + l \geq n$. Khi đó $[V] \cdot [W] = \deg V \cdot \deg W \cdot [L_{k+l-n}]$, trong đó $L_m$ là một không gian con tuyến tính có số chiều $m$. Nếu $k + l = n$ và $V \cap W$ hữu hạn, gọi $m_P$ là hệ số của $[P]$ trong $\delta^![V \times W] \in A_0(V \cap W)$. Khi đó
$$ \sum_{P \in V \cap W}m_P\,[\kappa(P) : K] = \deg V \cdot \deg W . $$ {#eq:chrn-bezout}
:::

::: proof
Ta áp dụng @thm:chgr-projective-space cho các thành phần của $V$. Vì bậc có tính cộng nên $[V] = \deg V \cdot [L_k]$. Một không gian con tuyến tính $L_k$ được cắt ra từ $L_{k+1}$ bằng một dạng tuyến tính, nên $[L_k] = h^{n-k} \cap [\mathbb{P}^n]$ với $h = c_1(\mathcal{O}(1))$. Theo phần 2 của @thm:chrn-product, $[L_k] \cdot [L_l] = h^{(n-k)+(n-l)} \cap [\mathbb{P}^n] = [L_{k+l-n}]$. Với $k + l = n$, ta lấy bậc.
:::

## Bội tại một điểm

Cho $V$ và $W$ là các lược đồ con đóng lần lượt có số chiều thuần $k$ và $l$ trong một $X$ trơn, với $k + l = n$. Cho $P$ là một điểm cô lập của $V \cap W$, và $m_P$ là hệ số của $[P]$ trong $\delta^![V \times W]$.

::: proposition prop:chrn-multiplicity (Các cận cho bội) {lean="none: được để lại cho một lượt sau"}
Ta có $1 \leq m_P \leq \ell(\mathcal{O}_{V \cap W,P})$. Nếu vành địa phương của $V \times W$ tại $\delta(P)$ là Cohen-Macaulay thì $m_P = \ell(\mathcal{O}_{V \cap W,P})$.
:::

::: proof
Theo phần 1 của @thm:chrn-gysin, ta có thể thay $X$ bằng một lân cận của $P$. Vậy ta giả sử $V \cap W = \operatorname{Spec}A$ với một vành địa phương $A$ có độ dài hữu hạn và $\mathcal{T}_X$ tự do. Khi đó $N' = \mathbb{A}^n_A$ chỉ có một thành phần, với điểm tổng quát $\eta$ và cấu trúc rút gọn $\pi'^{-1}(P)$. Nón $C$ của $V \cap W$ trong $V \times W$ là một lược đồ con đóng của $N'$. Nó không rỗng, nên nó có số chiều thuần $n$ theo @thm:chrn-deformation. Do đó $\eta \in C$ và $[C] = \ell(\mathcal{O}_{C,\eta})\,\pi'^\ast[P]$. Vậy $m_P = \ell(\mathcal{O}_{C,\eta}) \geq 1$. Vành $\mathcal{O}_{C,\eta}$ là một thương của $\mathcal{O}_{N',\eta}$. Độ dài của vành sau là $\ell(A)$, vì $[N'] = \pi'^\ast[\operatorname{Spec}A]$.

Theo @lem:chrn-diagonal, $n$ phần tử sinh ra iđêan của $V \cap W$ trong vành địa phương của $V \times W$ tại $\delta(P)$. Vành này có số chiều $n$. Nếu nó là Cohen-Macaulay thì các phần tử đó là một dãy chính quy. Khi đó $C = N'$ theo @lem:chrn-regular, và $m_P = \ell(A)$.
:::

Điều này xảy ra nếu $V$ và $W$ trơn tại $P$, vì khi đó $V \times W$ chính quy ở đó. Nói chung, độ dài có thể quá lớn.

::: example ex:chrn-planes (Hai mặt phẳng và một mặt phẳng thứ ba)
Trong $X = \mathbb{A}^4$ với các tọa độ $x, y, z, w$, gọi $V$ là hợp của các mặt phẳng $V_1 : x = y = 0$ và $V_2 : z = w = 0$. Đây là lược đồ trong @fig:sdua-planes với iđêan $(xz, xw, yz, yw)$. Gọi $W$ là mặt phẳng $x = z$, $y = w$ (@fig:chrn-planes). Khi đó $V \cap W$ có vành $K[x, y]/(x^2, xy, y^2)$ có độ dài $3$.

Tích có tính cộng, và $W$ gặp mỗi mặt phẳng $V_j$ theo gốc tọa độ rút gọn. Vậy $m_P = 1 + 1 = 2$. Nếu ta dịch chuyển $W$ thành $x = z + a$, $y = w + b$ với $(a, b) \neq (0, 0)$ thì nó gặp $V$ tại hai điểm $(0, 0, -a, -b)$ và $(a, b, 0, 0)$.
:::

::: figure fig:chrn-planes {fig=g14-chrn-planes width=0.95}
Hai mặt phẳng trong $\mathbb{A}^4$, được vẽ thành các đường thẳng, và một mặt phẳng thứ ba $W$. Bên trái: $W$ đi qua điểm chung, và độ dài là $3$. Bên phải: sau một phép dịch chuyển nhỏ, có hai điểm với độ dài $1$.
:::

Serre đã tìm ra một phép hiệu chỉnh bằng Tor.

::: theorem thm:chrn-serre (Công thức Serre) {lean="none: được phát biểu ở đây, không được chứng minh"}
Cho $V$, $W$ và $P$ như trên. Khi đó
$$ m_P = \sum_{i \geq 0}(-1)^i\,\ell\bigl(\operatorname{Tor}_i^{\mathcal{O}_{X,P}}(\mathcal{O}_{V,P}, \mathcal{O}_{W,P})\bigr) . $$ {#eq:chrn-serre}
:::

Ta không chứng minh định lý này. Số hạng ứng với $i = 0$ là độ dài của $\mathcal{O}_{V \cap W,P}$. Ở đây chỉ còn thiếu một bước của chứng minh. Gọi $B$ là vành địa phương của $V \times W$ tại $\delta(P)$ và $g_1, \dots, g_n$ là các phần tử sinh của iđêan $I$ của đường chéo. Theo chứng minh trên, $m_P$ là độ dài của $\bigoplus I^m/I^{m+1}$ tại $\eta$. Vậy $\ell(I^m/I^{m+1})$ là một đa thức theo $m$ khi $m$ lớn, với số hạng dẫn đầu $m_P\,m^{n-1}/(n-1)!$ nếu $n \geq 1$. Bước còn thiếu như sau: con số $m_P$ của một đa thức như vậy là tổng đan dấu các độ dài của đồng điều của phức Koszul của $g_1, \dots, g_n$ trên $B$. Đây là Định lý 43.15.5 của [@stacksproject2026, Tag 0AZZ], được lấy từ [@serre1965]. Phức Koszul trên $X \times X$ là một giải thức của đường chéo, nên đồng điều này là $\operatorname{Tor}_i$ của đường chéo và $V \times W$ trên $X \times X$. Một tích tensor trên $K$ của các giải thức tự do của $\mathcal{O}_V$ và $\mathcal{O}_W$ cho thấy rằng nó cũng là $\operatorname{Tor}_i$ của định lý.

Trong @ex:chrn-planes, các độ dài là $3, 1, 0$, và $3 - 1 = 2$ (@exr:chrn-tor). Vế phải có nghĩa với các môđun hữu hạn sinh $M, N \neq 0$ trên mọi vành địa phương chính quy $R$ sao cho $M \otimes N$ có độ dài hữu hạn. Một bản thảo ngày 23 tháng 9 năm 2026 khẳng định rằng vế phải là dương nếu $\dim M + \dim N = \dim R$, và bản thảo này chưa qua phản biện [@openai2026serrepos].

::: check chk:chrn-product

1. Hai mặt có bậc $2$ và $3$ trong $\mathbb{P}^4$ gặp nhau tại hữu hạn điểm. Tổng của các bội, với các bậc của các trường thặng dư làm trọng số, là bao nhiêu?
2. Cho $X$ là một đường cong xạ ảnh trơn và $P, Q$ là các điểm hữu tỉ. Tích $[P] \cdot [Q]$ là gì, và tích $[X] \cdot [P]$ là gì?
3. Cho $V$ là ba mặt phẳng đi qua gốc tọa độ của $\mathbb{A}^4$ sao cho hai mặt bất kỳ trong số đó chỉ gặp nhau tại điểm này. Cho $W$ là một mặt phẳng gặp mỗi mặt phẳng đó chỉ tại gốc tọa độ, theo một điểm rút gọn. Số $m_P$ là bao nhiêu?
:::
