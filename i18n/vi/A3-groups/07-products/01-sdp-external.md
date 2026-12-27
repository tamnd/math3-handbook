---
title: Tích trực tiếp
source: content/A3-groups/07-products/01-sdp-external.md
source_hash: "a3581867"
translator: agent
reviewed_by: ""
---

Cách đơn giản nhất để xây một nhóm mới từ hai nhóm cũ là cho chúng làm việc cạnh nhau. Một vị trí của hai chiếc đồng hồ, một chiếc có 3 giờ và một chiếc có 4 giờ, là một cặp $(a, b)$ với $a \in \mathbb{Z}/3$ và $b \in \mathbb{Z}/4$. Để dịch chuyển cặp, ta dịch chuyển mỗi đồng hồ theo quy tắc riêng của nó. Mục này biến các cặp thành một nhóm, tìm cấp của các phần tử của nó, và quyết định khi nào tích của hai nhóm cyclic là cyclic.

## Các cặp

::: definition def:sdp-direct-product (Tích trực tiếp)
Cho $G$ và $H$ là các nhóm. **Tích trực tiếp** $G \times H$ là tập các cặp $(g, h)$ với $g \in G$ và $h \in H$, với phép nhân
$$ (g_1, h_1)(g_2, h_2) = (g_1 g_2, h_1 h_2) . $$ {#eq:sdp-direct-product}
Tổng quát hơn, tích trực tiếp $G_1 \times \dots \times G_k$ là tập các bộ $k$ phần tử với phép nhân lấy ở từng vị trí.
:::

::: lean def:sdp-direct-product
:::

Các tiên đề đúng ở từng vị trí. Phép nhân có tính kết hợp vì nó có tính kết hợp ở mỗi vị trí. Phần tử đơn vị là $(e, e)$, và nghịch đảo của $(g, h)$ là $(g^{-1}, h^{-1})$. Nếu $G$ và $H$ hữu hạn, thì $|G \times H| = |G| \cdot |H|$. Nhóm $G \times H$ là abel khi và chỉ khi $G$ và $H$ là abel. Khi các nhóm được viết bằng phép cộng, như $\mathbb{Z}/3$ và $\mathbb{Z}/4$, tích của các cặp là một tổng: $(a_1, b_1) + (a_2, b_2) = (a_1 + a_2, b_1 + b_2)$.

Khung bên trái của @fig:sdp-torus-grid vẽ $\mathbb{Z}/3 \times \mathbb{Z}/4$ thành một lưới có 3 cột và 4 hàng. Cộng $(1, 0)$ đi một bước sang phải, và cộng $(0, 1)$ đi một bước lên trên. Một bước ra khỏi mép phải quay lại ở mép trái, và một bước ra khỏi mép trên quay lại ở mép dưới. Vậy lưới được cuộn thành một mặt xuyến, bề mặt của một chiếc nhẫn.

::: figure fig:sdp-torus-grid {fig=a3-sdp-torus-grid width=0.95}
Bên trái: nhóm $\mathbb{Z}/3 \times \mathbb{Z}/4$ dưới dạng một lưới. Một mũi tên liền cộng $(1, 0)$, một mũi tên đứt cộng $(0, 1)$, và các đoạn cụt ở mép cuộn vòng lại. Bên phải: ô $(a, b)$ chứa số $k$ với $k \cdot (1, 1) = (a, b)$. Mỗi $k$ từ 0 đến 11 xuất hiện một lần, nên $(1, 1)$ sinh ra nhóm.
:::

Hai thừa số nằm bên trong tích như các nhóm con
$$ G \times \{e\} = \{(g, e) : g \in G\} \quad\text{and}\quad \{e\} \times H = \{(e, h) : h \in H\} . $$
Các ánh xạ $g \mapsto (g, e)$ và $h \mapsto (e, h)$ là các đồng cấu đơn ánh, nên các nhóm con này là các bản sao của $G$ và $H$. Các phép chiếu $(g, h) \mapsto g$ và $(g, h) \mapsto h$ là các đồng cấu toàn ánh. Hạt nhân của phép chiếu thứ hai là $G \times \{e\}$, nên $G \times \{e\}$ chuẩn tắc, và định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism) cho $(G \times H)/(G \times \{e\}) \cong H$. Tương tự, $\{e\} \times H$ chuẩn tắc với nhóm thương $G$. Mỗi phần tử của $G \times \{e\}$ giao hoán với mỗi phần tử của $\{e\} \times H$, vì $(g, e)(e, h) = (g, h) = (e, h)(g, e)$.

## Cấp

Một lũy thừa của một cặp là cặp các lũy thừa: $(g, h)^m = (g^m, h^m)$. Vậy $(g, h)^m = (e, e)$ khi và chỉ khi $g^m = e$ và $h^m = e$.

::: proposition prop:sdp-order-lcm (Cấp của một cặp)
Cho $g \in G$ có cấp $m$ và $h \in H$ có cấp $n$. Khi đó $(g, h)$ có cấp $\operatorname{lcm}(m, n)$ trong $G \times H$.
:::

::: proof
Theo @prop:grp-order-divides, $g^k = e$ khi và chỉ khi $m \mid k$, và $h^k = e$ khi và chỉ khi $n \mid k$. Vậy $(g, h)^k = (e, e)$ khi và chỉ khi $k$ là một bội chung của $m$ và $n$. Số $k \geq 1$ nhỏ nhất như vậy là $\operatorname{lcm}(m, n)$.
:::

::: lean prop:sdp-order-lcm
:::

Trong $\mathbb{Z}/3 \times \mathbb{Z}/4$, phần tử $(1, 1)$ có cấp $\operatorname{lcm}(3, 4) = 12$, bằng cấp của nhóm. Vậy $(1, 1)$ sinh ra nhóm, và $\mathbb{Z}/3 \times \mathbb{Z}/4$ là cyclic. Khung bên phải của @fig:sdp-torus-grid ghi bội $k \cdot (1, 1) = (k \bmod 3, k \bmod 4)$ vào ô của nó. Trong $\mathbb{Z}/2 \times \mathbb{Z}/4$ mọi phần tử có cấp 1, 2 hoặc 4, vì lcm của hai ước của 4 chia hết 4. Vậy nhóm cấp 8 này không cyclic. @fig:sdp-crt-diagonal cho thấy hai trường hợp cạnh nhau.

::: figure fig:sdp-crt-diagonal {fig=a3-sdp-crt-diagonal width=0.9}
Các bội của $(1, 1)$, mỗi lần một bước sang phải và một bước lên trên. Trong $\mathbb{Z}/2 \times \mathbb{Z}/3$ chúng lấp đầy cả sáu ô, nên nhóm là cyclic cấp 6. Trong $\mathbb{Z}/2 \times \mathbb{Z}/4$ chúng quay lại sau $\operatorname{lcm}(2, 4) = 4$ bước, và một nửa số ô vẫn trống.
:::

## Định lý phần dư Trung Hoa

Mẫu hình của hình vẽ là định lý phần dư Trung Hoa của F1 (@thm:chinese-remainder) trong ngôn ngữ nhóm.

::: theorem thm:sdp-crt (Tích của các nhóm cyclic)
Cho $m, n \geq 1$. Nhóm $\mathbb{Z}/m \times \mathbb{Z}/n$ là cyclic khi và chỉ khi $\gcd(m, n) = 1$. Khi đó ánh xạ
$$ \mathbb{Z}/mn \to \mathbb{Z}/m \times \mathbb{Z}/n, \qquad k \mapsto (k \bmod m, \ k \bmod n) $$
là một đẳng cấu.
:::

::: proof
Đặt $d = \gcd(m, n)$ và $l = \operatorname{lcm}(m, n) = mn/d$. Mọi phần tử $(a, b)$ có cấp chia hết $l$, theo @prop:sdp-order-lcm, vì cấp của $a$ chia hết $m$ và cấp của $b$ chia hết $n$. Nếu $d > 1$, thì $l < mn$, nên không phần tử nào có cấp $mn$ và nhóm không cyclic.

Cho $d = 1$. Ánh xạ $f(k) = (k \bmod m, k \bmod n)$ được định nghĩa tốt trên $\mathbb{Z}/mn$, vì $m$ và $n$ chia hết $mn$. Nó là một đồng cấu, vì phép rút gọn bảo toàn tổng. Hạt nhân của nó là tập các $k$ chia hết cho $m$ và cho $n$, do đó chia hết cho $mn$, vì $\gcd(m, n) = 1$. Vậy hạt nhân là $\{0\}$, và $f$ là đơn ánh. Cả hai nhóm đều có $mn$ phần tử, nên $f$ là song ánh. Khi đó $\mathbb{Z}/m \times \mathbb{Z}/n$ là cyclic, sinh bởi $f(1) = (1, 1)$.
:::

::: lean thm:sdp-crt
:::

Tính toàn ánh của $f$ là phần tồn tại của định lý phần dư Trung Hoa: với mỗi $a$ và $b$ có một $k$ với $k \equiv a \pmod m$ và $k \equiv b \pmod n$. Chứng minh ở trên có được điều này bằng cách đếm, từ tính đơn ánh. Bằng quy nạp, nếu $n_1, \dots, n_k$ đôi một nguyên tố cùng nhau, thì
$$ \mathbb{Z}/n_1 n_2 \cdots n_k \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2 \times \dots \times \mathbb{Z}/n_k . $$
Ví dụ, $\mathbb{Z}/60 \cong \mathbb{Z}/4 \times \mathbb{Z}/3 \times \mathbb{Z}/5$, từ $60 = 2^2 \cdot 3 \cdot 5$. Chương 8 chứng minh rằng mọi nhóm abel hữu hạn là một tích trực tiếp của các nhóm cyclic. Định lý này cho thấy có thể lấy các thừa số có cấp là lũy thừa của số nguyên tố.

## Phần tử khả nghịch

Cùng ánh xạ đó cũng bảo toàn tích, và điều này tách nhóm các phần tử khả nghịch $U(mn)$ của @def:grp-units-mod-n.

::: corollary cor:sdp-units-crt (Phần tử khả nghịch của một tích)
Cho $m, n \geq 2$ với $\gcd(m, n) = 1$. Khi đó $U(mn) \cong U(m) \times U(n)$, qua $k \mapsto (k \bmod m, k \bmod n)$. Nói riêng, $\varphi(mn) = \varphi(m) \varphi(n)$.
:::

::: proof
Ánh xạ $f$ của @thm:sdp-crt là một song ánh từ $\mathbb{Z}/mn$ tới $\mathbb{Z}/m \times \mathbb{Z}/n$, và $f(kl) = f(k) f(l)$, với tích lấy ở từng vị trí. Một số nguyên $k$ nguyên tố cùng nhau với $mn$ khi và chỉ khi nó nguyên tố cùng nhau với $m$ và với $n$. Vậy $f$ ánh xạ $U(mn)$ lên $U(m) \times U(n)$, và nó là một đẳng cấu nhóm. Đếm số phần tử cho công thức của hàm phi Euler (@def:euler-phi).
:::

::: lean cor:sdp-units-crt
:::

::: example ex:sdp-units (Các nhóm phần tử khả nghịch)
1. $U(15) \cong U(3) \times U(5)$. Ở đây $U(3) = \{1, 2\} \cong \mathbb{Z}/2$, và $U(5)$ là cyclic cấp 4, sinh bởi 2. Vậy $U(15) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$. Nó có cấp 8 và không cyclic. Thật vậy, mọi phần tử của $U(15)$ thỏa mãn $x^4 = 1$: ví dụ $2^4 = 16 = 1$ và $7^4 = 2401 = 1$ modulo 15.
2. $U(21) \cong U(3) \times U(7) \cong \mathbb{Z}/2 \times \mathbb{Z}/6$. Vì $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, nhóm này cũng là $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$.
3. $U(8) = \{1, 3, 5, 7\}$ là $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$, như Chương 1 đã tìm ra. Hệ quả không áp dụng được, vì $8$ là một lũy thừa của số nguyên tố.
:::

::: check chk:sdp-external
1. Tìm cấp của $(2, 3)$ trong $\mathbb{Z}/4 \times \mathbb{Z}/6$, và của $((1\ 2\ 3), (1\ 2))$ trong $S_3 \times S_3$.
2. $\mathbb{Z}/6 \times \mathbb{Z}/35$ có cyclic không? $\mathbb{Z}/6 \times \mathbb{Z}/15$ thì sao?
3. Tìm $k$ trong $\mathbb{Z}/12$ với $k \mapsto (2, 3)$ qua ánh xạ của @thm:sdp-crt với $m = 3$ và $n = 4$.
:::
