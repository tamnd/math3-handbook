---
title: "Một mô hình không có tiên đề chọn"
source: content/F9-forcing/06-independence-of-ch/08-cnch-symmetric.md
source_hash: "60ca40f8"
translator: agent
reviewed_by: ""
---

Lấy bảng có các hàng $a_0, a_1, a_2, \dots$, một hàng cho mỗi số tự nhiên. Giả sử hàng $0$ bắt đầu bằng $1$ và hàng $1$ bắt đầu bằng $0$, và ta không biết gì khác. Bây giờ đổi số của hai hàng này cho nhau: hàng $0$ trở thành hàng $1$, và hàng $1$ trở thành hàng $0$. Đối với $M$, bảng mới cũng tốt như bảng cũ. *Tập* các hàng không thay đổi chút nào. Nhưng *danh sách* $0 \mapsto a_0,\ 1 \mapsto a_1, \dots$ đã thay đổi. Vậy một người chỉ chấp nhận những thứ mà các phép đổi chỗ như vậy không làm thay đổi sẽ biết tập các hàng, và sẽ không biết một danh sách nào của tập này. Mục này biến ý tưởng đó thành một mô hình $N$ của ZF. Trong $N$, tiên đề chọn sai.

Mục này khó hơn các mục trước. Ở lần đọc đầu, bạn có thể chấp nhận @thm:cnch-symmetric-zf mà không đọc chứng minh, và đọc chứng minh của @thm:cnch-no-choice.

## Các tự đẳng cấu di chuyển các tên

Nhắc lại từ Mục 4.8 rằng một tự đẳng cấu của một poset là một song ánh giữ thứ tự và giữ $\mathbb{1}$. Cho $\pi \in M$ là một tự đẳng cấu của $\mathbb{P} \in M$. Nó di chuyển một tên nếu ta áp dụng nó cho mọi điều kiện, ở mọi tầng:
$$ \pi \tau = \{(\pi \sigma, \pi(p)) : (\sigma, p) \in \tau\} . $$ {#eq:cnch-action}
Đây là một định nghĩa bằng đệ quy, và nó cho một ánh xạ từ $M^{\mathbb{P}}$ lên chính nó, với ánh xạ ngược $\tau \mapsto \pi^{-1} \tau$. Vì $\pi(\mathbb{1}) = \mathbb{1}$, ta có $\pi \check{x} = \check{x}$ với mỗi $x \in M$.

::: lemma lem:cnch-symmetry (Bổ đề đối xứng)
Cho $\pi \in M$ là một tự đẳng cấu của $\mathbb{P}$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Tập $\pi[G]$ generic trên $M$, và $(\pi \tau)_{\pi[G]} = \tau_G$ với mỗi tên $\tau \in M^{\mathbb{P}}$. Vậy $M[\pi[G]] = M[G]$.
2. Cho $\varphi(\bar{x})$ là một công thức và cho $\bar{\tau}$ là các tên trong $M^{\mathbb{P}}$. Khi đó $p \Vdash \varphi(\bar{\tau})$ khi và chỉ khi $\pi(p) \Vdash \varphi(\pi \bar{\tau})$.
:::

::: proof
*Phần 1.* Một tự đẳng cấu thuộc $M$ gửi các tập trù mật thuộc $M$ đến các tập trù mật thuộc $M$, nên $\pi[G]$ là generic (Mục 4.8). Bằng quy nạp theo tầng của $\tau$, ta có
$$ (\pi \tau)_{\pi[G]} = \{(\pi \sigma)_{\pi[G]} : (\sigma, p) \in \tau,\ \pi(p) \in \pi[G]\} = \{\sigma_G : (\sigma, p) \in \tau,\ p \in G\} = \tau_G . $$

*Phần 2.* Giả sử $p \Vdash \varphi(\bar{\tau})$, và cho $H$ là một bộ lọc generic với $\pi(p) \in H$. Khi đó $G = \pi^{-1}[H]$ là generic, và $p \in G$. Vậy $\varphi(\bar{\tau}_G)$ đúng trong $M[G]$. Theo phần 1, ta có $M[H] = M[G]$ và $(\pi \bar{\tau})_H = \bar{\tau}_G$. Vậy $\varphi((\pi \bar{\tau})_H)$ đúng trong $M[H]$. Với chiều ngược lại, dùng $\pi^{-1}$.
:::

Phép đổi các mặt của đồng xu trong Mục 4.8 bây giờ là một phát biểu về chân lý: nếu $p$ nói một điều gì đó về các tên $\bar{\tau}$, thì $\pi(p)$ nói cùng điều đó về các tên đã di chuyển.

## Các hàng không được đánh số

Từ đây trở đi $\mathbb{P} = \operatorname{Fn}(\omega \times \omega, 2)$, và $g = \bigcup G$ là bảng. Hàng $n$ bây giờ là tập $a_n = \{k : g(n, k) = 1\}$. Đặt $A = \{a_n : n \in \omega\}$. Các tên là
$$ \dot{a}_n = \{(\check{k}, \{((n, k), 1)\}) : k \in \omega\} , \qquad \dot{A} = \{(\dot{a}_n, \mathbb{1}) : n \in \omega\} . $$
Cho $\mathcal{G}$ là tập mọi hoán vị của $\omega$ chỉ di chuyển hữu hạn số. Tập này thuộc $M$. Mỗi $\pi \in \mathcal{G}$ di chuyển các hàng của một điều kiện: $\pi(p)$ có giá trị $p(n, k)$ tại vị trí $(\pi(n), k)$. Đây là một tự đẳng cấu của $\mathbb{P}$. Hàng $n$ của $p$ là hàng $\pi(n)$ của $\pi(p)$. Vậy
$$ \pi \dot{a}_n = \dot{a}_{\pi(n)} , \qquad \pi \dot{A} = \dot{A} . $$

::: example ex:cnch-list-name (Tập giữ nguyên, danh sách di chuyển)
Cho $\pi$ đổi chỗ $0$ và $1$. Tên $\dot{A}$ có cùng các mục trước và sau khi đổi. Bây giờ hãy xem tên $\dot{\ell} = \{(\operatorname{op}(\check{n}, \dot{a}_n), \mathbb{1}) : n \in \omega\}$. Giá trị của nó là danh sách $n \mapsto a_n$. Tên $\pi \dot{\ell}$ có mục $(\operatorname{op}(\check{0}, \dot{a}_1), \mathbb{1})$, và giá trị của nó là một danh sách bắt đầu bằng $a_1, a_0, a_2, a_3$. Nếu $\pi$ đổi chỗ một cặp số khác, $n$ và $n'$, thì tên này cũng bị di chuyển. Vậy nếu chỉ giữ cố định một tập hữu hạn các hàng, ta không bao giờ giữ được danh sách cố định.
:::

Với một tập hữu hạn $E \subseteq \omega$, cho $\operatorname{fix}(E)$ là nhóm các $\pi \in \mathcal{G}$ sao cho $\pi(n) = n$ với mỗi $n \in E$.

::: definition def:cnch-symmetric (Tên đối xứng di truyền)
Một tập hữu hạn $E \subseteq \omega$ là một *giá* của một tên $\tau \in M^{\mathbb{P}}$ nếu $\pi \tau = \tau$ với mỗi $\pi \in \operatorname{fix}(E)$. Một tên $\tau$ là một **tên đối xứng di truyền** nếu nó có một giá và mỗi $\sigma \in \operatorname{dom}(\tau)$ là một tên đối xứng di truyền. Cho $\mathrm{HS}$ là lớp các tên này trong $M$. **Mô hình con đối xứng** của $M[G]$ là
$$ N = \{\tau_G : \tau \in \mathrm{HS}\} . $$
:::

@fig:cnch-symmetry cho thấy một giá có hai hàng. Một tên có giá này có thể nói riêng về hàng $0$ và về hàng $1$. Về các hàng khác, nó chỉ có thể nói những gì đúng cho mọi hàng đó theo cùng một cách.

::: figure fig:cnch-symmetry {fig=f9-cnch-symmetry width=0.9}
Các hàng gồm các số thực mới. Giá $E = \{0, 1\}$ được tô bóng. Hoán vị $\pi \in \operatorname{fix}(E)$ đổi chỗ hàng $3$ và hàng $5$. Một tên có giá $E$ vẫn như cũ sau khi đổi chỗ.
:::

::: lemma lem:cnch-hs (Các tên trong HS)
1. Nếu $E$ là một giá của $\tau$ và $\pi \in \mathcal{G}$, thì $\pi[E]$ là một giá của $\pi \tau$. Nếu $\tau \in \mathrm{HS}$, thì $\pi \tau \in \mathrm{HS}$.
2. Với $x \in M$ và $n \in \omega$, các tên $\check{x}$, $\dot{a}_n$ và $\dot{A}$ thuộc $\mathrm{HS}$, với các giá lần lượt là $\emptyset$, $\{n\}$ và $\emptyset$.
3. Nếu $\sigma, \tau \in \mathrm{HS}$ có các giá $E$ và $F$, thì $E \cup F$ là một giá của $\operatorname{up}(\sigma, \tau)$ và của $\operatorname{op}(\sigma, \tau)$, và các tên này thuộc $\mathrm{HS}$.

Vậy $M \subseteq N \subseteq M[G]$, và $A \in N$. Tập $N$ bắc cầu.
:::

::: proof
*Phần 1.* Cho $\rho \in \operatorname{fix}(\pi[E])$. Khi đó $\pi^{-1} \rho \pi \in \operatorname{fix}(E)$, nên $\pi^{-1} \rho \pi \tau = \tau$ và $\rho (\pi \tau) = \pi \tau$. Khẳng định thứ hai suy ra bằng quy nạp theo tầng, vì $\operatorname{dom}(\pi \tau) = \{\pi \sigma : \sigma \in \operatorname{dom}(\tau)\}$.

*Phần 2.* Phần này suy ra từ các công thức cho $\pi \check{x}$, $\pi \dot{a}_n$ và $\pi \dot{A}$, lại bằng quy nạp theo tầng.

*Phần 3.* Ta có $\pi \operatorname{up}(\sigma, \tau) = \operatorname{up}(\pi \sigma, \pi \tau)$, và tương tự cho $\operatorname{op}$. Nếu $\pi$ giữ nguyên mỗi phần tử của $E \cup F$, thì nó giữ nguyên mỗi phần tử của $E$ và của $F$.

Một phần tử của $\tau_G$ với $\tau \in \mathrm{HS}$ là $\sigma_G$ với $\sigma \in \operatorname{dom}(\tau) \subseteq \mathrm{HS}$. Vậy $N$ bắc cầu.
:::

## ZF đúng trong mô hình đối xứng

Ta cần định lý forcing cho chân lý trong $N$. Với các tên $\bar{\tau}$ thuộc $\mathrm{HS}$, ta viết $p \Vdash_N \varphi(\bar{\tau})$ nếu với mỗi bộ lọc generic $G$ mà $p \in G$, phát biểu $\varphi(\bar{\tau}_G)$ đúng trong mô hình $N$ của $G$ này.

::: lemma lem:cnch-truth-n (Forcing cho mô hình đối xứng)
Cho $\varphi(\bar{x})$ là một công thức, và cho $\bar{\tau}$ là các tên thuộc $\mathrm{HS}$.

1. Phát biểu $\varphi(\bar{\tau}_G)$ đúng trong $N$ khi và chỉ khi có một $p \in G$ thỏa mãn $p \Vdash_N \varphi(\bar{\tau})$.
2. Quan hệ $\Vdash_N$ cho $\varphi$ định nghĩa được trong $M$.
3. Nếu $\pi \in \mathcal{G}$, thì $p \Vdash_N \varphi(\bar{\tau})$ khi và chỉ khi $\pi(p) \Vdash_N \varphi(\pi \bar{\tau})$.
:::

::: proof
*Phần 1 và 2.* Lớp $\mathrm{HS}$ định nghĩa được trong $M$, bằng đệ quy theo tầng của một tên. Trong @def:fnam-star, chỉ thay đổi điều khoản 5: với $\forall x\, \varphi(x)$, ta đòi hỏi $p \Vdash^* \varphi(\tau)$ với mỗi $\tau \in \mathrm{HS}$. Các điều khoản cho $=$ và $\in$ chỉ dùng các tên lấy từ miền xác định của các tên đã cho, và các tên này thuộc $\mathrm{HS}$. Vậy các điều khoản đó giữ nguyên. Chứng minh của @lem:fnam-star-truth vẫn đúng từng chữ một. Bước cho lượng từ dùng việc các phần tử của mô hình là các giá trị của những tên mà điều khoản 5 chạy trên đó, và điều này đúng với $N$ và $\mathrm{HS}$. Khi đó các chứng minh của @thm:fnam-truth và @thm:fnam-definability cho phần 1 và phần 2.

*Phần 3.* Lặp lại chứng minh của phần 2 trong @lem:cnch-symmetry. Theo phần 1 của @lem:cnch-hs, $\pi$ ánh xạ $\mathrm{HS}$ lên $\mathrm{HS}$. Vậy $\{\tau_G : \tau \in \mathrm{HS}\} = \{(\pi \tau)_{\pi[G]} : \tau \in \mathrm{HS}\}$, và hai bộ lọc $G$ và $\pi[G]$ cho cùng một mô hình $N$.
:::

::: theorem thm:cnch-symmetric-zf (Mô hình đối xứng thỏa mãn ZF)
Tập $N$ là một mô hình bắc cầu đếm được của ZF.
:::

::: proof
Ta đi theo chứng minh của @thm:fnam-zfc và kiểm tra rằng mỗi tên trong chứng minh đó có thể lấy trong $\mathrm{HS}$. Tiên đề ngoại diên và tiên đề chính quy đúng vì $N$ bắc cầu, và tiên đề vô hạn đúng vì $\omega \in M \subseteq N$. Với tiên đề cặp, ta có $\operatorname{up}(\sigma, \tau)$. Với các tiên đề còn lại, cho $\tau, \bar{\rho} \in \mathrm{HS}$, và cho $E$ là một giá chung của tất cả các tên này, tức là hợp của các giá của chúng. Chú ý rằng $\pi \in \operatorname{fix}(E)$ cho $\pi \tau = \tau$, nên $\sigma \in \operatorname{dom}(\tau)$ kéo theo $\pi \sigma \in \operatorname{dom}(\tau)$.

*Hợp.* Đặt $\nu = \{(\rho, \mathbb{1}) : \rho \in \operatorname{dom}(\sigma) \text{ với ít nhất một } \sigma \in \operatorname{dom}(\tau)\}$. Nếu $\pi \in \operatorname{fix}(E)$, thì $\pi \rho \in \operatorname{dom}(\pi \sigma)$ và $\pi \sigma \in \operatorname{dom}(\tau)$. Vậy $E$ là một giá của $\nu$, và $\nu \in \mathrm{HS}$. Như trước, $\bigcup \tau_G \subseteq \nu_G$.

*Tách.* Đặt
$$ \nu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash_N \sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})\} . $$
Cho $\pi \in \operatorname{fix}(E)$ và $(\sigma, p) \in \nu$. Theo phần 3 của @lem:cnch-truth-n, $\pi(p) \Vdash_N \pi \sigma \in \tau \wedge \varphi(\pi \sigma, \bar{\rho})$, vì $\pi$ giữ nguyên $\tau$ và $\bar{\rho}$. Vậy $(\pi \sigma, \pi(p)) \in \nu$. Với $\pi^{-1}$ cũng vậy, và do đó $\pi \nu = \nu$. Do đó $\nu \in \mathrm{HS}$. Phần 1 của bổ đề cho $\nu_G = \{x \in \tau_G : \varphi(x, \bar{\rho}_G) \text{ đúng trong } N\}$, như trong chứng minh cho $M[G]$.

*Tập lũy thừa.* Cho $S \in M$ là tập mọi $\mu \in \mathrm{HS}$ với $\mu \subseteq \operatorname{dom}(\tau) \times \mathbb{P}$, và đặt $\nu = S \times \{\mathbb{1}\}$. Với $\pi \in \operatorname{fix}(E)$ và $\mu \in S$, ta có $\pi \mu \in S$. Vậy $E$ là một giá của $\nu$, và $\nu \in \mathrm{HS}$. Cho $x \in N$ với $x \subseteq \tau_G$, và cho $x = \rho_G$ với $\rho \in \mathrm{HS}$. Tên
$$ \mu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash_N \sigma \in \rho\} $$
nhận hợp của $E$ và một giá của $\rho$ làm một giá, theo lập luận cho tiên đề tách. Vậy $\mu \in S$, và $\mu_G = x$ như trước. Do đó $x \in \nu_G$.

*Thay thế.* Giả sử với mỗi $x \in \tau_G$ có đúng một $y \in N$ sao cho $\varphi(x, y, \bar{\rho}_G)$ đúng trong $N$. Trong $M$ có một tập $S_0 \subseteq \mathrm{HS}$ với tính chất sau: nếu $\sigma \in \operatorname{dom}(\tau)$, $p \in \mathbb{P}$ và $p \Vdash_N \varphi(\sigma, \mu, \bar{\rho})$ với một $\mu \in \mathrm{HS}$ nào đó, thì điều này đúng với một $\mu \in S_0$ nào đó. Như trước, tính chất này suy ra từ tiên đề thay thế trong $M$. Đặt $S = \{\pi \mu : \pi \in \mathcal{G},\ \mu \in S_0\}$ và $\nu = S \times \{\mathbb{1}\}$. Khi đó $\emptyset$ là một giá của $\nu$, và $\nu \in \mathrm{HS}$. Như trong chứng minh cho $M[G]$, mỗi tập $y$ như vậy thuộc $\nu_G$.
:::

Với tiên đề chọn, lập luận này hỏng ở đâu? Trong chứng minh cho $M[G]$, ta đã liệt kê $\operatorname{dom}(\tau)$ trong $M$ và viết một tên cho một danh sách các giá trị. Trong tên đó, mỗi $\sigma \in \operatorname{dom}(\tau)$ có số riêng của nó. Một hoán vị di chuyển $\sigma$ và không di chuyển số của $\sigma$. Vậy tên này thường không có giá.

## Không có danh sách nào của các số thực mới

Lập luận trên chỉ ra rằng một tên không dùng được. Nó chưa chỉ ra rằng $N$ không có danh sách nào. Để có kết quả này, ta cần bổ đề đối xứng.

::: theorem thm:cnch-no-choice (Cohen: tiên đề chọn sai trong mô hình đối xứng)
Trong $N$, tập $A$ là vô hạn, và không có đơn ánh nào từ $\omega$ vào $A$. Vậy tiên đề chọn sai trong $N$. Tập mọi số thực của $N$ không thể được sắp thứ tự tốt trong $N$.
:::

::: proof
Các tập $a_n$ đôi một khác nhau theo @lem:cnch-rows. Vậy $A$ vô hạn.

Giả sử $f \in N$ là một đơn ánh từ $\omega$ vào $A$. Cho $f = \dot{f}_G$ với $\dot{f} \in \mathrm{HS}$, và cho $E$ là một giá của $\dot{f}$. Vì $E$ hữu hạn và $f$ có vô hạn giá trị, có $m \in \omega$ và $n \notin E$ với $f(m) = a_n$. Theo phần 1 của @lem:cnch-truth-n, có một điều kiện $q \in G$ với
$$ q \Vdash_N \text{“} \dot{f} \text{ là một hàm và } \dot{f}(\check{m}) = \dot{a}_n \text{”} . $$
Điều kiện $q$ hữu hạn. Vậy có một $n' \notin E$ với $n' \ne n$ sao cho hàng $n'$ trống trong $q$. Cho $\pi \in \mathcal{G}$ đổi chỗ $n$ và $n'$. Khi đó $\pi \in \operatorname{fix}(E)$, nên $\pi \dot{f} = \dot{f}$. Phần 3 của bổ đề cho
$$ \pi(q) \Vdash_N \text{“} \dot{f} \text{ là một hàm và } \dot{f}(\check{m}) = \dot{a}_{n'} \text{”} . $$

*Các điều kiện $q$ và $\pi(q)$ tương thích.* Ở mọi hàng trừ $n$ và $n'$, chúng bằng nhau. Hàng $n$ trống trong $\pi(q)$, vì hàng $n'$ trống trong $q$. Hàng $n'$ trống trong $q$. Vậy $r = q \cup \pi(q)$ là một hàm, và nó mở rộng cả hai.

Cho $H$ là một bộ lọc generic với $r \in H$. Trong mô hình đối xứng của $H$, giá trị của $\dot{f}$ tại $m$ vừa bằng hàng $n$ vừa bằng hàng $n'$ trong bảng của $H$. Nhưng hai hàng này khác nhau. Mâu thuẫn này chỉ ra rằng $f$ không tồn tại.

Nếu tiên đề chọn đúng trong $N$, thì có một thứ tự tốt của $A$ trong $N$, và với mỗi tập vô hạn được sắp thứ tự tốt có một đơn ánh từ $\omega$ vào tập đó. Một thứ tự tốt của tập mọi số thực của $N$ sẽ cho một thứ tự tốt của $A$, vì $A \subseteq \mathcal{P}(\omega)$.
:::

Một tập $X$ là một **tập hữu hạn Dedekind** nếu không có đơn ánh nào từ $\omega$ vào $X$. Mỗi tập hữu hạn là hữu hạn Dedekind. Trong ZFC, chiều ngược lại đúng. Trong ZF, chiều ngược lại có thể sai, và $A$ là một ví dụ. Giả sử mỗi họ *đếm được* các tập khác rỗng có một hàm chọn trong $N$. Khi đó với mỗi $n$ ta có thể chọn một đơn ánh từ $n$ vào $A$, và viết các danh sách hữu hạn này nối tiếp nhau. Sau khi bỏ đi các phần tử lặp lại, ta sẽ được một đơn ánh từ $\omega$ vào $A$. Vậy ngay cả tiên đề chọn đếm được cũng sai trong $N$.

::: corollary cor:cnch-ac (Tiên đề chọn độc lập với ZF)
Nếu ZF phi mâu thuẫn, thì ZF không chứng minh được tiên đề chọn và cũng không chứng minh được phủ định của nó.
:::

::: proof
Theo @thm:gchl-consistency, ZFC phi mâu thuẫn. Vậy ZF không chứng minh được phủ định của tiên đề chọn. Giả sử ZF chứng minh được tiên đề chọn. Chứng minh đó dùng một danh sách hữu hạn $\Delta$ các tiên đề của ZF. Chứng minh của @thm:cnch-symmetric-zf cho các tiên đề trong $\Delta$, và chứng minh của @thm:cnch-no-choice, dùng hữu hạn tiên đề của ZFC trong $M$. Theo @thm:absm-ctm, có một mô hình bắc cầu đếm được $M$ của các tiên đề này. Trong mô hình đối xứng $N$ của $M$, mọi tiên đề của $\Delta$ đúng và tiên đề chọn sai. Đây là điều vô lý. Vậy ZFC chứng minh được một mâu thuẫn, trái với câu đầu tiên.
:::

::: pitfall
Trong $M[G]$, tập $A$ đếm được: danh sách $n \mapsto a_n$ thuộc $M[G]$. Trong $N$, tập $A$ không đếm được, vì $N$ không có danh sách như vậy. Nhưng $A$ không “lớn” trong $N$. Không có tập đếm được vô hạn nào là tập con của $A$. Trong một mô hình không có tiên đề chọn, không phải lực lượng của hai tập nào cũng so sánh được với nhau.
:::

::: check chk:cnch-symmetric
1. Cho $\pi$ đổi chỗ $0$ và $1$, và đặt $q = \{((0, 0), 1), ((1, 0), 0), ((2, 5), 1)\}$. Tìm $\pi(q)$. Hai điều kiện $q$ và $\pi(q)$ có tương thích không? Vì sao điều này không gây khó khăn cho chứng minh của @thm:cnch-no-choice?
2. Đưa ra các giá nhỏ nhất của các tên $\operatorname{up}(\dot{a}_2, \dot{a}_7)$ và $\{(\dot{a}_n, \mathbb{1}) : n \ge 3\}$.
3. Tập $\{a_n : n \text{ chẵn}\}$ có bằng $\tau_G$ với tên $\tau = \{(\dot{a}_n, \mathbb{1}) : n \text{ chẵn}\}$ không? Tên này có một giá không?
4. Giả sử ta chỉ cho phép giá $E = \emptyset$ trong @def:cnch-symmetric. Tên $\dot{A}$ có còn là đối xứng di truyền không?
:::
