---
title: "Định lý đối ngẫu"
source: content/G14-cohomology-of-schemes/05-serre-duality/06-sdua-duality.md
source_hash: "dc688258"
translator: agent
reviewed_by: ""
---

## Đối ngẫu ở mọi bậc

Cho $X$ là một lược đồ xạ ảnh khác rỗng có số chiều $n$ trên một trường $k$, với bó đối ngẫu hóa $\omega^\circ_X$ và vết $\operatorname{tr}$. Với một bó mạch lạc $\mathcal{F}$ trên $X$ và $i \geq 0$, tác động @eq:sdua-action cho ta một ánh xạ tuyến tính
$$ \theta^i_{\mathcal{F}} : \operatorname{Ext}^i_X(\mathcal{F}, \omega^\circ_X) \to H^{n-i}(X, \mathcal{F})^\vee , \qquad \theta^i_{\mathcal{F}}(\alpha)(\beta) = \operatorname{tr}(\alpha_\ast(\beta)) . $$ {#eq:sdua-theta}
Theo định nghĩa của bó đối ngẫu hóa, $\theta^0_{\mathcal{F}}$ là song ánh. Khi nào thì mọi $\theta^i_{\mathcal{F}}$ là song ánh?

::: theorem thm:sdua-duality (Đối ngẫu trên các lược đồ xạ ảnh) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $k$ là một trường, và cho $X$ là một lược đồ con đóng khác rỗng của $P = \mathbb{P}^N_k$ có số chiều $n$, với $\mathcal{O}_X(1) = \mathcal{O}_P(1)|_X$. Các điều kiện sau tương đương.

1. Các ánh xạ $\theta^i_{\mathcal{F}}$ là song ánh với mọi $i \geq 0$ và mọi bó mạch lạc $\mathcal{F}$ trên $X$.
2. Với mọi $i < n$ ta có $H^i(X, \mathcal{O}_X(-q)) = 0$ với mọi $q$ đủ lớn.
3. Lược đồ $X$ là Cohen-Macaulay, và mọi thành phần bất khả quy của nó có số chiều $n$.
:::

Nếu các điều kiện này đúng, ta có **đối ngẫu Serre cho lược đồ xạ ảnh**: các đẳng cấu tự nhiên $\operatorname{Ext}^i_X(\mathcal{F}, \omega^\circ_X) \cong H^{n-i}(X, \mathcal{F})^\vee$. Với một bó tự do địa phương $\mathcal{E}$ hạng hữu hạn, các đẳng cấu này có dạng
$$ H^i(X, \mathcal{E}^\vee \otimes \omega^\circ_X) \cong H^{n-i}(X, \mathcal{E})^\vee , $$ {#eq:sdua-serre}
theo phần 3 của @prop:sdua-ext-rules.

::: proof
Kế hoạch gồm bốn dòng.

- Từ 1 suy ra 2: viết $H^i(X, \mathcal{O}_X(-q))$ thành đối ngẫu của một nhóm đối đồng điều của $\omega^\circ_X(q)$, rồi dùng sự triệt tiêu.
- Giữa 2 và 3: trên $P$, cùng nhóm này đối ngẫu với không gian các lát cắt của một bó $\mathcal{E}xt^{N-i}(\mathcal{O}_X, \omega_P)$ được xoắn. Vậy điều kiện 2 nói rằng các bó này triệt tiêu.
- Các thớ của chúng tại các điểm đóng là các môđun trong phép kiểm tra của @thm:sdua-cm-ext.
- Từ 3 suy ra 1: dịch chuyển bậc như trên $\mathbb{P}^n$.

*Từ 1 suy ra 2.* Cho $i < n$. Không gian $H^i(X, \mathcal{O}_X(-q))$ đối ngẫu với $\operatorname{Ext}^{n-i}_X(\mathcal{O}_X(-q), \omega^\circ_X) = H^{n-i}(X, \omega^\circ_X(q))$. Không gian này bằng $0$ với $q$ lớn theo @thm:sfin-serre, vì $n - i > 0$.

*Ý nghĩa của điều kiện 2 trên $P$.* Đặt $r = N - n$. Với $i < n$ và mọi $q$ đủ lớn, @thm:sdua-projective-space và @prop:sdua-ext-twist cho ta
$$ H^i(X, \mathcal{O}_X(-q))^\vee \cong \operatorname{Ext}^{N-i}_P(\mathcal{O}_X(-q), \omega_P) \cong H^0\bigl(P, \mathcal{E}xt^{N-i}(\mathcal{O}_X, \omega_P)(q)\bigr) . $$ {#eq:sdua-dual-ext}
Với $q$ lớn, bó ở bên phải sinh bởi các lát cắt toàn cục của nó. Vậy điều kiện 2 đúng khi và chỉ khi $\mathcal{E}xt^j(\mathcal{O}_X, \omega_P) = 0$ với $r < j \leq N$. Giá của một bó mạch lạc là đóng, và một tập con đóng khác rỗng của $P$ chứa một điểm đóng (@prop:mph-closed-points). Vậy ta có thể kiểm tra tại các điểm đóng $x$ của $X$. Đặt $A = \mathcal{O}_{P, x}$, một vành địa phương chính quy có số chiều $N$, và $B = \mathcal{O}_{X, x}$. Bó $\omega_P$ là khả nghịch, nên theo @cor:sdua-ext-coherent, thớ tại $x$ là $\operatorname{Ext}^j_A(B, A)$. Với $j > N$, thớ này luôn bằng $0$, theo @thm:sdua-cm-ext với $s = 0$. Vậy điều kiện 2 đúng khi và chỉ khi tại mỗi điểm đóng $x$ của $X$
$$ \operatorname{Ext}^j_A(B, A) = 0 \quad \text{với mọi } j > N - n . $$ {#eq:sdua-local-test}

*Từ 2 suy ra 3.* Theo @thm:sdua-cm-ext, điều kiện @eq:sdua-local-test cho ta một dãy chính quy có độ dài $n$ trên $B$. Vì $\dim B \leq n$, vành $B$ là Cohen-Macaulay có số chiều $n$. Vậy $X$ là Cohen-Macaulay theo phần 5 của @prop:sdua-cm-rules. Cho $Z$ là một thành phần của $X$, và $x$ là một điểm đóng của $Z$. Vành $\mathcal{O}_{Z, x}$ là thương của $B$ theo một iđêan nguyên tố tối tiểu, và số chiều của nó là $n$ theo phần 2 của @prop:sdua-cm-rules. Vậy $\dim Z = n$.

*Từ 3 suy ra 1.* Cho $x$ là một điểm đóng của $X$, thuộc một thành phần $Z$. Khi đó $\dim\mathcal{O}_{Z, x} = \dim Z = n$ theo @prop:nlst-catenary. Vậy $\dim B = n$, và @thm:sdua-cm-ext cho ta @eq:sdua-local-test. Do đó điều kiện 2 đúng. Bây giờ ta chỉ ra bằng quy nạp theo $i$ rằng $\theta^i_{\mathcal{F}}$ là song ánh với mọi $\mathcal{F}$. Ta đã biết trường hợp $i = 0$. Giả sử $i \geq 1$. Theo @thm:qcoh-serre, với mỗi $q$ đủ lớn có một toàn cấu $\mathcal{E} = \mathcal{O}_X(-q)^s \to \mathcal{F}$. Gọi $\mathcal{K}$ là hạt nhân của nó. Với $q$ lớn ta có $\operatorname{Ext}^i_X(\mathcal{E}, \omega^\circ_X) = H^i(X, \omega^\circ_X(q))^s = 0$ theo @thm:sfin-serre, và $H^{n-i}(X, \mathcal{E}) = 0$ theo điều kiện 2. Vậy biểu đồ
$$ \begin{array}{ccccccc} \operatorname{Ext}^{i-1}(\mathcal{E}, \omega^\circ_X) & \to & \operatorname{Ext}^{i-1}(\mathcal{K}, \omega^\circ_X) & \to & \operatorname{Ext}^i(\mathcal{F}, \omega^\circ_X) & \to & 0 \\ H^{n-i+1}(\mathcal{E})^\vee & \to & H^{n-i+1}(\mathcal{K})^\vee & \to & H^{n-i}(\mathcal{F})^\vee & \to & 0 \end{array} $$
có các hàng khớp. Hình vuông bên trái của nó giao hoán, còn hình vuông bên phải giao hoán sai khác một dấu theo @lem:sdua-product. Các ánh xạ $\theta^{i-1}_{\mathcal{E}}$ và $\theta^{i-1}_{\mathcal{K}}$ là song ánh theo quy nạp. Vậy $\theta^i_{\mathcal{F}}$ là song ánh. $\square$
:::

Chứng minh cho thấy hình học của $X$ tham gia vào như thế nào. Các bó $\mathcal{E}xt^j(\mathcal{O}_X, \omega_P)$ với $j < r$ triệt tiêu với mọi $X$ có số chiều $n$ (@lem:sdua-low-ext). Các bó với $j > r$ triệt tiêu khi và chỉ khi điều kiện 3 đúng, và khi đó chỉ còn lại một bó (@fig:sdua-embedding).

::: figure fig:sdua-embedding {fig=g14-sdua-embedding width=0.95}
Một lược đồ $X \subseteq \mathbb{P}^N$ có số chiều $n$ và các bó $\mathcal{E}xt^j(\mathcal{O}_X, \omega_P)$. Mỗi chấm đặc là một bó khác $0$. Với một lược đồ Cohen-Macaulay có mọi thành phần cùng số chiều, chỉ có vị trí $j = r$ được tô đặc. Với hai mặt phẳng trong $\mathbb{P}^4$ có thêm một vị trí nữa, tại $j = 3$.
:::

::: example ex:sdua-planes-again (Hai mặt phẳng, lần cuối cùng)
Với hai mặt phẳng $X \subset \mathbb{P}^4_k$ của Mục 5.1, điều kiện 2 không đúng theo @eq:sdua-planes-numbers. Vậy chỉ riêng các số $h^1(\mathcal{O}_X(-q))$ đã cho thấy $X$ không là Cohen-Macaulay. Hai mặt phẳng trong $\mathbb{P}^3$ lập thành một siêu mặt, và ở đó tính đối ngẫu đúng.
:::

## Sự triệt tiêu ở bậc một

Một lược đồ không là Cohen-Macaulay vẫn có một phần của tính đối ngẫu. Nếu các vành địa phương chứa các dãy chính quy có độ dài $2$ thì các nhóm $H^0$ và $H^1$ có tính chất tốt. Các lược đồ chuẩn tắc thuộc trường hợp này.

::: corollary cor:sdua-enriques-severi (Bổ đề Enriques-Severi-Zariski) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $X$ là một lược đồ con đóng của $\mathbb{P}^N_k$ sao cho tại mỗi điểm đóng $x$, iđêan tối đại của $\mathcal{O}_{X, x}$ chứa một dãy chính quy có độ dài $2$. Chẳng hạn, $X$ là chuẩn tắc và mọi thành phần của nó có số chiều ít nhất là $2$. Cho $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn trên $X$. Khi đó $H^0(X, \mathcal{E}(-q)) = H^1(X, \mathcal{E}(-q)) = 0$ với mọi $q$ đủ lớn.
:::

::: proof
Trường hợp được nêu làm ví dụ là phần 4 của @prop:sdua-cm-rules. Đặt $P = \mathbb{P}^N_k$ và cho $i \in \{0, 1\}$. Như trong @eq:sdua-dual-ext, nhóm $H^i(X, \mathcal{E}(-q))$ đối ngẫu với $H^0(P, \mathcal{E}xt^{N-i}(\mathcal{E}, \omega_P)(q))$ với $q$ lớn. Tại một điểm đóng $x \in X$, thớ của bó $\operatorname{Ext}$ này là một lũy thừa hữu hạn của $\operatorname{Ext}^{N-i}_A(B, A)$ với $A = \mathcal{O}_{P, x}$ và $B = \mathcal{O}_{X, x}$. Thớ này bằng $0$ theo @thm:sdua-cm-ext với $s = 2$, vì $N - i > N - 2$. Vậy bó này bằng $0$. $\square$
:::

Đây là **bổ đề Enriques-Severi-Zariski**. Bổ đề này trả lời một câu hỏi hình học: khi cắt một mặt bởi một mặt phẳng, thiết diện có thể gồm hai mảnh rời nhau không (@fig:sdua-connected)?

::: corollary cor:sdua-connected (Các ước dồi dào là liên thông) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $X$ là một lược đồ xạ ảnh chuẩn tắc liên thông có số chiều ít nhất là $2$ trên một trường $k$. Cho $D$ là một ước Cartier hữu hiệu khác rỗng trên $X$ sao cho $\mathcal{O}_X(D)$ là dồi dào. Khi đó $D$ là liên thông.
:::

::: proof
Lược đồ $X$ là Noether và liên thông. Nếu nó có từ hai thành phần trở lên thì hai trong số đó gặp nhau tại một điểm, và vành địa phương tại điểm ấy có hai iđêan nguyên tố tối tiểu. Nhưng các vành địa phương là các miền nguyên. Vậy $X$ là nguyên. Theo @cor:sfin-functions, $K = H^0(X, \mathcal{O}_X)$ là một trường. Theo @thm:lbd-ample, có một lũy thừa $\mathcal{O}_X(aD)$ với $a \geq 1$ là rất dồi dào: nó là $\mathcal{O}_X(1)$ đối với một phép nhúng của $X$ vào một $\mathbb{P}^N_k$ nào đó, và phép nhúng này là đóng vì $X$ riêng trên $k$ (@prop:vlc-image). Ta dùng phép nhúng này trong @cor:sdua-enriques-severi, với $\mathcal{E} = \mathcal{O}_X$. Vậy $H^1(X, \mathcal{O}_X(-qaD)) = 0$ với một $q \geq 1$ nào đó. Đặt $D' = qaD$, một lược đồ con đóng có cùng các điểm với $D$. Dãy $0 \to \mathcal{O}_X(-D') \to \mathcal{O}_X \to \mathcal{O}_{D'} \to 0$ cho thấy $K \to H^0(D', \mathcal{O}_{D'})$ là toàn ánh. Vành $H^0(D', \mathcal{O}_{D'})$ khác $0$, nên nó đẳng cấu với trường $K$. Nếu $D'$ là hợp rời của hai phần khác rỗng vừa mở vừa đóng thì vành này chứa một phần tử lũy đẳng khác $0$ và $1$ (@prop:lrs-idempotents). $\square$
:::

::: figure fig:sdua-connected {fig=g14-sdua-connected width=0.95}
Bên trái: thiết diện của một mặt cắt bởi một mặt phẳng là một ước dồi dào, nên nó liên thông. Bên phải: hai thớ của $\mathbb{P}^1 \times \mathbb{P}^1$ trên nhân tử thứ nhất lập thành một ước có hai mảnh. Ước này không dồi dào.
:::

::: example ex:sdua-two-fibres (Vì sao cần tính dồi dào)
Trên $X = \mathbb{P}^1_k \times \mathbb{P}^1_k$, cho $D$ là tổng của hai thớ trên hai điểm hữu tỉ của nhân tử thứ nhất (@fig:sdua-connected, bên phải). Ước này có hai mảnh. Ở đây $\mathcal{O}_X(-qD)$ là kéo lùi của $\mathcal{O}(-2q)$ từ nhân tử thứ nhất. Theo @thm:cech-kunneth, $h^1(\mathcal{O}_X(-qD)) = h^1(\mathcal{O}(-2q)) = 2q - 1$. Các số này tăng lên và không triệt tiêu. Vậy $\mathcal{O}_X(D)$ không dồi dào.
:::

Với các đường cong, phát biểu không đúng vì một lý do hiển nhiên: một ước dồi dào trên một đường cong có thể có nhiều điểm. Điều kiện thứ nhất trong bổ đề, một dãy chính quy có độ dài $2$, loại trừ các đường cong.

::: check chk:sdua-duality

1. Cho $X$ là hợp rời của một đường thẳng và một điểm trong $\mathbb{P}^3_k$. Phần nào của điều kiện 3 không đúng? Nhóm nào trong điều kiện 2 khác $0$?
2. Cho $X$ là một mặt xạ ảnh trơn trên $k$ và $\mathcal{L}$ là một bó khả nghịch trên $X$. Các nhóm nào đối ngẫu với $H^0(X, \mathcal{L})$, $H^1(X, \mathcal{L})$ và $H^2(X, \mathcal{L})$, tính theo $\omega^\circ_X$?
3. Hai đường thẳng khác nhau trong $\mathbb{P}^2_k$ luôn gặp nhau. Hãy suy ra điều này từ @cor:sdua-connected.
:::
