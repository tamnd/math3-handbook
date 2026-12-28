---
title: "Các ước đặc biệt và đường cong chính tắc"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/07-rrcv-canonical.md
source_hash: "7aa475b1"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là đóng đại số, và $C$ là một đường cong trơn liên thông có giống $g \geq 2$ trên $k$ với một ước chính tắc $K$.

## Cận của Clifford

Nếu $h^1(D) = 0$ thì $h^0(D) = \deg D + 1 - g$. Một ước hữu hiệu $D$ với $h^1(D) = h^0(K - D) > 0$ là một **ước đặc biệt**. Theo @cor:rrcv-vanishing, bậc của ước này nhiều nhất là $2g - 2$.

::: lemma lem:rrcv-sum (Các lát cắt của một tổng) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $D$ và $E$ là các ước trên $C$ với $h^0(D) > 0$ và $h^0(E) > 0$. Khi đó $h^0(D) + h^0(E) \leq h^0(D + E) + 1$.
:::

::: proof
Đặt $a = h^0(D)$, $b = h^0(E)$ và $c = h^0(D + E)$. Tích của hai lát cắt khác $0$ là một lát cắt khác $0$. Vậy phép nhân cho ta một cấu xạ $\mathbb{P}^{a-1} \times \mathbb{P}^{b-1} \to \mathbb{P}^{c-1}$. Một điểm của $\mathbb{P}^{c-1}$ là một ước hữu hiệu $F \sim D + E$. Các điểm nằm trên điểm đó là các cách viết $F$ thành tổng của một ước hữu hiệu $\sim D$ và một ước hữu hiệu $\sim E$. Chỉ có hữu hạn cách viết như vậy. Vậy ảnh có số chiều $(a - 1) + (b - 1)$ theo @thm:mph-fibre-dimension, và số này nhiều nhất là $c - 1$.
:::

Ta gọi $C$ là một **đường cong siêu eliptic trên một trường** nếu có một ước $G$ bậc $2$ trên $C$ với $h^0(G) = 2$. Lưu ý rằng $h^0(P) = 1$ với mỗi điểm $P$. Thật vậy, nếu $h^0(P) = 2$ thì có một cấu xạ hữu hạn $C \to \mathbb{P}^1$ bậc $1$; cấu xạ này là một đẳng cấu, và $g = 0$. Vậy $h^0(G - P) = 1$ với mọi $P$, và theo @lem:rrcv-test, các lát cắt của $\mathcal{O}_C(G)$ cho ta một cấu xạ $C \to \mathbb{P}^1$ bậc $2$. Đảo lại, các thớ của một cấu xạ như thế là các ước giống như $G$. Một đường cong có giống $2$ là siêu eliptic với $G = K$.

Định lý tiếp theo là **định lý Clifford cho đường cong** trên một trường.

::: theorem thm:rrcv-clifford (Clifford) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $k$ là đóng đại số, $C$ là một đường cong trơn liên thông có giống $g \geq 2$ trên $k$, và $D$ là một ước đặc biệt trên $C$.

1. Ta có $h^0(D) - 1 \leq \frac{1}{2}\deg D$.
2. Nếu đẳng thức xảy ra thì $D = 0$, hoặc $D \sim K$, hoặc $C$ là siêu eliptic và $D \sim rG$ với $r = h^0(D) - 1$.
3. Nếu $C$ là siêu eliptic thì lớp của $G$ là duy nhất, $K \sim (g - 1)G$, và $h^0(rG) = r + 1$ với $0 \leq r \leq g - 1$.
:::

::: proof
Kế hoạch như sau.

- Phần 1 là @lem:rrcv-sum cho $D$ và $K - D$, cùng với định lý Riemann-Roch.
- Trong phần 2, ta làm cho $D$ nhỏ đi mà vẫn giữ đẳng thức, cho đến khi gặp một ước $G$ bậc $2$ với $h^0(G) = 2$.
- Sau đó ta cộng thêm các bản sao của $G$ vào $D$ cho đến bậc $2g - 2$ và so sánh với $K$.
- Phép so sánh này cũng cho ta phần 3.

*Phần 1.* Bổ đề cho ta $h^0(D) + h^0(K - D) \leq h^0(K) + 1 = g + 1$. Theo @eq:rrcv-divisor-form, $h^0(D) - h^0(K - D) = \deg D + 1 - g$. Cộng lại, ta được $2h^0(D) \leq \deg D + 2$.

*Một ước nhỏ hơn.* Đặt $r = h^0(D) - 1$ và cho $\deg D = 2r$. Khi đó $h^0(K - D) = g - r$ và $\deg(K - D) = 2(g - 1 - r)$. Giả sử $D \neq 0$ và $D \not\sim K$. Vậy $1 \leq r$, và $r \leq g - 2$, vì một ước bậc $0$ có một lát cắt khác không là $\sim 0$. Bằng quy nạp theo $r$, ta chỉ ra rằng có một ước $G$ bậc $2$ với $h^0(G) = 2$. Với $r = 1$, lấy $G = D$. Cho $r \geq 2$. Chọn một ước hữu hiệu $E \sim K - D$, một điểm $P$ thuộc $E$ và một điểm $Q$ không thuộc $E$. Vì $h^0(D - P - Q) \geq r - 1 > 0$, ta có thể thay $D$ bằng một ước hữu hiệu $\sim D$ chứa $P$ và $Q$. Gọi $D'$ là ước lớn nhất với $D' \leq D$ và $D' \leq E$. Ước này chứa $P$ và không chứa $Q$, nên $0 < \deg D' < \deg D$. Trong bó hằng $K(C)$, hai bó con $\mathcal{O}_C(D)$ và $\mathcal{O}_C(E)$ có giao là $\mathcal{O}_C(D')$ và có tổng là $\mathcal{O}_C(D + E - D')$. Điều đó cho ta dãy khớp
$$ 0 \to \mathcal{O}_C(D') \to \mathcal{O}_C(D) \oplus \mathcal{O}_C(E) \to \mathcal{O}_C(D + E - D') \to 0 . $$ {#eq:rrcv-clifford-sequence}
Vì $D + E \sim K$, ta được $g + 1 = h^0(D) + h^0(E) \leq h^0(D') + h^0(K - D')$. Bổ đề cho ta bất đẳng thức ngược lại. Vậy đẳng thức xảy ra, và như trong phần 1 suy ra $h^0(D') - 1 = \frac{1}{2}\deg D'$. Ngoài ra $D'$ là đặc biệt, vì $D' \leq D$. Bậc của $D'$ nhỏ hơn $2r < 2g - 2$, nên $D' \not\sim K$. Theo giả thiết quy nạp, $G$ tồn tại.

*So sánh với $K$.* Cho $G$ là một ước bậc $2$ bất kỳ với $h^0(G) = 2$, và cho $F$ là một ước hữu hiệu với $\deg F = 2r$ và $h^0(F) = r + 1$, trong đó $0 \leq r \leq g - 1$. Theo @lem:rrcv-sum, mỗi bản sao của $G$ mà ta cộng thêm làm $h^0$ tăng ít nhất $1$. Vậy $F' = F + (g - 1 - r)G$ có bậc $2g - 2$ và $h^0(F') \geq g$. Khi đó $h^0(K - F') = h^0(F') - (2g - 2) - 1 + g \geq 1$ và $\deg(K - F') = 0$, nên $F' \sim K$. Với $F = 0$, điều này nói rằng $(g - 1)G \sim K$. Trừ đi, ta được $F \sim rG$.

*Phần 2 và phần 3.* Với $F = D$, đây là phần 2. Cho $F$ là một ước khác có bậc $2$ với $h^0(F) = 2$. Ta có thể thay $F$ bằng một ước hữu hiệu $\sim F$, và với $r = 1$ ta được $F \sim G$. Theo @lem:rrcv-sum, $h^0(rG) \geq r + 1$. Với $r \leq g - 1$, ước $(g - 1 - r)G \sim K - rG$ có một lát cắt khác không, nên $rG$ là đặc biệt, và phần 1 cho ta đẳng thức.
:::

@fig:rrcv-clifford cho thấy các cặp có thể có. Ở ngoài tam giác, bậc xác định $h^0$.

::: figure fig:rrcv-clifford {fig=g14-rrcv-clifford width=0.95}
Bậc và $h^0 - 1$ của các ước hữu hiệu trên một đường cong có giống $6$. Các ước không đặc biệt nằm trên đường thẳng ở bên phải. Các ước đặc biệt nằm giữa đường thẳng này và đường thẳng của Clifford. Chỉ có $0$, $K$ và các tổng của chùm siêu eliptic đạt tới đường phía trên.
:::

## Ánh xạ chính tắc

::: theorem thm:rrcv-canonical (Ánh xạ chính tắc) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $k$ là đóng đại số và $C$ là một đường cong trơn liên thông có giống $g \geq 2$ trên $k$.

1. Bó $\Omega_C$ sinh bởi các lát cắt của nó. Vậy bó này cho ta một cấu xạ $\varphi_K : C \to \mathbb{P}^{g-1}_k$.
2. Cấu xạ $\varphi_K$ là một phép nhúng đóng khi và chỉ khi $C$ không là siêu eliptic. Khi đó ảnh có bậc $2g - 2$.
3. Nếu $C$ là siêu eliptic thì $\varphi_K$ là cấu xạ $C \to \mathbb{P}^1$ bậc $2$, tiếp theo là phép nhúng của $\mathbb{P}^1$ bởi các lát cắt của $\mathcal{O}(g - 1)$.
:::

::: proof
Với một ước hữu hiệu $D$, định lý Riemann-Roch cho ta
$$ h^0(K - D) = g - \deg D + (h^0(D) - 1) . $$ {#eq:rrcv-canonical-span}

1. Với $D = P$ ta có $h^0(D) = 1$, nên $h^0(K - P) = g - 1$. Hãy dùng @lem:rrcv-test.
2. Với $D = P + Q$ ta được $h^0(K - P - Q) = g - 2$ khi và chỉ khi $h^0(P + Q) = 1$. Đẳng thức này đúng với mọi $P$ và $Q$ khi và chỉ khi $C$ không là siêu eliptic. Một lần nữa, @lem:rrcv-test cho ta khẳng định.
3. Gọi $\psi : C \to \mathbb{P}^1$ là cấu xạ của $G$. Theo @thm:rrcv-clifford, $\Omega_C \cong \psi^\ast\mathcal{O}(g - 1)$. Phép kéo lùi $H^0(\mathbb{P}^1, \mathcal{O}(g - 1)) \to H^0(C, \Omega_C)$ là đơn ánh, và cả hai không gian đều có số chiều $g$.
:::

Nếu $C$ không là siêu eliptic thì ảnh của $\varphi_K$ là **đường cong chính tắc trong không gian xạ ảnh**. Mọi đẳng cấu giữa hai đường cong như thế đều đến từ một ánh xạ tuyến tính, vì $\Omega_C$ không cần một lựa chọn nào. Với một ước hữu hiệu $D$, số $h^0(K - D)$ là số chiều của không gian các dạng tuyến tính triệt tiêu trên $D$. Vậy @eq:rrcv-canonical-span nói rằng một ước $D$ bậc $d$ trên đường cong chính tắc sinh ra một không gian con xạ ảnh có số chiều $d - h^0(D)$.

## Giống thấp

::: proposition prop:rrcv-low-genus (Các đường cong chính tắc có giống 3, 4 và 5) {lean="none: Mathlib không có các hệ tuyến tính đầy đủ trên một đường cong"}
Cho $k$ là đóng đại số, và cho $C \subset \mathbb{P}^{g-1}_k$ là một đường cong chính tắc có giống $g$.

1. Với $g = 3$, đường cong $C$ là một đường bậc bốn phẳng trơn. Đảo lại, mỗi đường bậc bốn phẳng trơn là một đường cong chính tắc có giống $3$.
2. Với $g = 4$, có đúng một mặt bậc hai chứa $C$. Mặt này là bất khả quy, và $C$ là giao của nó với một mặt bậc ba. Đảo lại, mỗi giao đầy đủ trơn kiểu $(2, 3)$ trong $\mathbb{P}^3_k$ là một đường cong chính tắc có giống $4$.
3. Với $g = 5$, đường cong $C$ nằm trên ba mặt bậc hai độc lập tuyến tính. Nếu ba mặt bậc hai như thế cắt nhau theo một lược đồ có số chiều $1$ thì $C$ là lược đồ này. Đảo lại, mỗi giao đầy đủ trơn của ba mặt bậc hai trong $\mathbb{P}^4_k$ là một đường cong chính tắc có giống $5$, và đường cong này không có ước $D$ nào bậc $3$ với $h^0(D) = 2$.
:::

::: proof
Với $m \geq 2$ ta có $h^0(C, \mathcal{O}_C(m)) = h^0(mK) = (2m - 1)(g - 1)$, theo @cor:rrcv-vanishing. Không có dạng tuyến tính khác $0$ nào triệt tiêu trên $C$.

*Các khẳng định đảo.* Cho $Z$ là một giao đầy đủ trơn kiểu $(4)$ trong $\mathbb{P}^2$, kiểu $(2, 3)$ trong $\mathbb{P}^3$ hoặc kiểu $(2, 2, 2)$ trong $\mathbb{P}^4$. Theo @eq:sdua-complete-intersection, $\Omega_Z \cong \mathcal{O}_Z(1)$. Theo @thm:cpsp-intersection, $h^0(\mathcal{O}_Z) = 1$, và các lát cắt của $\mathcal{O}_Z(1)$ là các dạng tuyến tính, không có hệ thức nào. Vậy $Z$ là liên thông, $g = h^0(\Omega_Z)$ là $3$, $4$ hoặc $5$, và phép nhúng là ánh xạ chính tắc. Theo @thm:rrcv-canonical, $Z$ không là siêu eliptic.

1. Bậc của $C$ trong $\mathbb{P}^2$ là $2g - 2 = 4$.
2. Có $10$ đơn thức bậc hai của bốn biến, và $h^0(\mathcal{O}_C(2)) = 9$. Vậy có một dạng bậc hai $F \neq 0$ triệt tiêu trên $C$. Dạng này là bất khả quy, vì không có dạng tuyến tính khác $0$ nào triệt tiêu trên $C$. Giả sử có một dạng bậc hai thứ hai $F'$ triệt tiêu trên $C$ và không là bội của $F$. Khi đó $Z = V_+(F, F')$ là một giao đầy đủ có số chiều $1$ chứa $C$, và $\mathcal{O}_Z(1)$ có bậc $4$. Theo phần 2 của @thm:rrcv-degree, bậc này ít nhất bằng bậc $6$ của $C$, và điều đó sai. Vậy $F$ là duy nhất.

   Có $20$ đơn thức bậc ba, và $h^0(\mathcal{O}_C(3)) = 15$. Vậy không gian các dạng bậc ba triệt tiêu trên $C$ có số chiều ít nhất là $5$, còn không gian các bội của $F$ có số chiều $4$. Cho $G$ là một dạng bậc ba triệt tiêu trên $C$ và không là bội của $F$. Khi đó $Z = V_+(F, G)$ là một giao đầy đủ chứa $C$. Theo @thm:cpsp-intersection và theo định lý Riemann-Roch
$$ \chi(\mathcal{O}_Z(m)) = 6m - 3 = \chi(\mathcal{O}_C(m)) . $$ {#eq:rrcv-genus-four}
   Vậy hạt nhân của $\mathcal{O}_Z \to \mathcal{O}_C$ có đặc trưng Euler bằng $0$ sau mỗi phép xoắn. Với $m$ lớn, phép xoắn của hạt nhân này sinh bởi các lát cắt (@thm:qcoh-serre) và nhóm $H^1$ của nó bằng $0$ (@thm:sfin-serre). Vậy hạt nhân bằng $0$, và $C = Z$.
3. Có $15$ đơn thức bậc hai của năm biến, và $h^0(\mathcal{O}_C(2)) = 12$. Vậy có ít nhất ba mặt bậc hai độc lập chứa $C$. Nếu ba mặt trong số đó cắt nhau theo một lược đồ $Z$ có số chiều $1$ thì $Z$ là một giao đầy đủ, và $\chi(\mathcal{O}_Z(m)) = 8m - 4 = \chi(\mathcal{O}_C(m))$. Vậy $C = Z$ như trong phần 2.

   Bây giờ cho $C$ là giao của ba mặt bậc hai, và cho $D$ là một ước hữu hiệu bậc $3$ với $h^0(D) = 2$. Theo @eq:rrcv-canonical-span, có ba dạng tuyến tính độc lập triệt tiêu trên $D$. Vậy $D$ nằm trên một đường thẳng $\ell$. Mỗi mặt bậc hai trong ba mặt này cắt $\ell$ theo một lược đồ chứa $D$, mà $D$ có độ dài $3$. Một dạng bậc hai trên $\ell$ có tính chất này thì bằng $0$. Vậy cả ba mặt bậc hai đều chứa $\ell$, và $\ell \subseteq C$. Điều này sai, vì $C$ là bất khả quy và có bậc $8$.
:::

*Các chùm trên một đường cong có giống $4$.* Nếu mặt bậc hai là trơn thì nó là $\mathbb{P}^1 \times \mathbb{P}^1$ (@fig:rrcv-genus-four). Hai phép chiếu cho ta hai cấu xạ $C \to \mathbb{P}^1$ bậc $3$. Nếu mặt bậc hai là một nón thì chỉ có một cấu xạ như thế (@exr:rrcv-cone).

::: figure fig:rrcv-genus-four {fig=g14-rrcv-genus-four width=0.9}
Một đường cong chính tắc có giống $4$ trên một mặt bậc hai trơn. Mỗi đường thẳng của hai họ cắt đường cong này tại ba điểm. Vậy đường cong có hai chùm bậc $3$.
:::

## Các phương trình với mọi giống

Nói chung, một đường cong chính tắc cần bao nhiêu phương trình? Phát biểu tiếp theo không được chứng minh ở đây, và không có chứng minh nào trong cuốn sách này dựa vào nó. Phần thứ hai của phát biểu này là **định lý Petri**.

::: theorem thm:rrcv-petri (Noether và Petri) {lean="none: phát biểu này không được chứng minh trong sách, và Mathlib không có các đường cong chính tắc"}
Cho $C \subset \mathbb{P}^{g-1}_{\mathbb{C}}$ là một đường cong chính tắc có giống $g \geq 3$ trên $\mathbb{C}$, và gọi $I_C \subset S = \mathbb{C}[x_1, \dots, x_g]$ là iđêan thuần nhất của nó.

1. Các ánh xạ $S_n \to H^0(C, \Omega_C^{\otimes n})$ là toàn ánh với mọi $n \geq 0$. Vậy $\dim(S/I_C)_n = (2n - 1)(g - 1)$ với $n \geq 2$.
2. Iđêan $I_C$ sinh bởi các dạng bậc hai, trừ khi có một cấu xạ $C \to \mathbb{P}^1$ bậc $3$ hoặc $C$ đẳng cấu với một đường cong phẳng trơn bậc $5$.
:::

Có một chứng minh trong [@berkeschschreyer2015, Định lý 2.1 và 2.2 và Hệ quả 2.3]. Trên một trường đóng đại số có đặc số bất kỳ, Park dẫn bài báo [@saintdonat1973] cho cùng kết quả này [@park2022, tr. 1].

Với $g = 5$, phần 1 nói rằng có đúng ba mặt bậc hai độc lập chứa $C$. Một ước bậc $3$ biến thiên trong một chùm thì sinh ra một đường thẳng, và như trong chứng minh trên, mỗi mặt bậc hai chứa $C$ đều chứa đường thẳng này. Vậy theo @prop:rrcv-low-genus và phần 2, ba mặt bậc hai cắt nhau theo một đường cong khi và chỉ khi $C$ không có chùm bậc $3$ nào.

::: check chk:rrcv-canonical

1. Cho $D$ là một ước hữu hiệu bậc $4$ trên một đường cong trơn có giống $5$. Số $h^0(D)$ có thể nhận những giá trị nào, và giá trị nào cho thấy đường cong là siêu eliptic?
2. Trong các đường cong sau, đường cong nào là đường cong chính tắc: một đường bậc năm phẳng trơn, một đường cong trơn kiểu $(3, 3)$ trên $\mathbb{P}^1 \times \mathbb{P}^1$, một đường cong trơn kiểu $(2, 4)$ trên cùng mặt đó?
3. Cho $C$ là đường cong $y^2 = x^6 + 1$ có giống $2$, trong đặc số $0$. Ánh xạ $\varphi_K$ là gì?
:::
