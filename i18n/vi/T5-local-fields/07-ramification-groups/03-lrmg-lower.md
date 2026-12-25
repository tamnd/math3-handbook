---
title: "Các nhóm phân nhánh"
source: content/T5-local-fields/07-ramification-groups/03-lrmg-lower.md
source_hash: "9352dd89"
translator: agent
reviewed_by: ""
---

Trong phần còn lại của chương này, $L/K$ là một mở rộng Galois hữu hạn của các trường đầy đủ với một định giá rời rạc, $G$ là nhóm Galois của nó, và mở rộng thặng dư $\ell/k$ là tách được. Ta viết $e = e(L/K)$ và $f = f(L/K)$. Các định giá $v_K$ và $v_L$ được chuẩn hóa, nên mỗi định giá có nhóm giá trị $\mathbb{Z}$, và $\Pi$ là một phần tử đơn trị hóa của $L$. Mỗi $\sigma \in G$ thỏa mãn $v_L(\sigma(y)) = v_L(y)$, theo @cor:lext-conjugates.

::: definition def:lrmg-group (Các nhóm phân nhánh)
Với $\sigma \in G$, đặt
$$ i_G(\sigma) = \min_{y \in \mathcal{O}_L} v_L(\sigma(y) - y) , $$ {#eq:lrmg-i}
trong đó $i_G(1) = \infty$. Với một số thực $u \geq -1$, **nhóm phân nhánh** có số thứ tự $u$ là
$$ G_u = \{\sigma \in G : i_G(\sigma) \geq u + 1\} . $$ {#eq:lrmg-group}
:::

::: lean def:lrmg-group
:::

Nếu $i \geq -1$ là một số nguyên thì $G_i$ gồm các $\sigma$ sao cho $\sigma(y) \equiv y \pmod{\Pi^{i + 1}}$ với mọi $y \in \mathcal{O}_L$. Đó là các tự đẳng cấu tác động như ánh xạ đồng nhất trên $\mathcal{O}_L/\Pi^{i + 1}\mathcal{O}_L$. Các số $i_G(\sigma)$ là số nguyên, nên $G_u = G_i$ khi $i - 1 < u \leq i$. Các số thực $u$ không cho nhóm mới nào, nhưng chúng có ích từ @sec:lrmg-herbrand trở đi.

::: proposition prop:lrmg-lower (Các tính chất đầu tiên) {lean="none: thư viện này chỉ có dãy lồng nhau của các nhóm rẽ nhánh"}
1. Nếu $\mathcal{O}_L = \mathcal{O}_K[x]$ thì $i_G(\sigma) = v_L(\sigma(x) - x)$ với mỗi $\sigma \in G$.
2. Với $\sigma, \tau \in G$, ta có $i_G(\sigma\tau) \geq \min(i_G(\sigma), i_G(\tau))$ và $i_G(\tau\sigma\tau^{-1}) = i_G(\sigma)$.
3. Các $G_i$ là các nhóm con chuẩn tắc của $G$ với $G = G_{-1} \supseteq G_0 \supseteq G_1 \supseteq \cdots$, và $G_i = 1$ với mọi $i$ đủ lớn.
4. Nhóm $G_0$ là hạt nhân của tác động của $G$ trên $\ell$. Mở rộng $\ell/k$ là Galois với $G/G_0 \cong \operatorname{Gal}(\ell/k)$, và $G_0 = \operatorname{Gal}(L/L_0)$, trong đó $L_0$ là mở rộng không phân nhánh lớn nhất của $K$ trong $L$. Do đó $\lvert G_0 \rvert = e$.
5. Cho $H$ là một nhóm con của $G$ với trường cố định $M$. Khi đó $H = \operatorname{Gal}(L/M)$ có các nhóm phân nhánh $H_i = H \cap G_i$.
6. Cho $\sigma \in G_0$ và $i \geq 0$. Khi đó $\sigma \in G_i$ khi và chỉ khi $\frac{\sigma(\Pi)}\Pi \in U_L^{(i)}$.
:::

::: proof
*Phần 1* chính là @lem:lrmg-one-element.

*Phần 2.* Ta có $\sigma\tau(y) - y = (\sigma(\tau(y)) - \tau(y)) + (\tau(y) - y)$, và $\tau(y) \in \mathcal{O}_L$. Từ đó ta được khẳng định thứ nhất. Đối với khẳng định thứ hai, ta viết $y = \tau(z)$. Khi đó $\tau\sigma\tau^{-1}(y) - y = \tau(\sigma(z) - z)$, và $\tau$ giữ nguyên định giá. Khi $y$ chạy qua $\mathcal{O}_L$ thì $z$ cũng vậy.

*Phần 3.* Theo phần 2, mỗi $G_i$ đóng đối với phép nhân và phép liên hợp. Nó hữu hạn, nên là một nhóm con chuẩn tắc. Chỉ có hữu hạn $\sigma \neq 1$, và mỗi $\sigma$ đó có $i_G(\sigma)$ hữu hạn.

*Phần 4.* Điều kiện $\sigma \in G_0$ có nghĩa là $\sigma(y) \equiv y \pmod \Pi$ với mọi $y$. Do đó $G_0$ là hạt nhân của tác động trên $\ell$. Bây giờ, gọi $L_0$ là trường trong @cor:lunr-inertia-field. Đây là mở rộng không phân nhánh lớn nhất của $K$ trong $L$, nên mỗi $\sigma \in G$ biến nó thành chính nó. Do đó $L_0/K$ là Galois. Trường thặng dư của $L_0$ là $\ell$. Theo @cor:lunr-galois, $\ell/k$ là Galois, và $\operatorname{Gal}(L_0/K) \to \operatorname{Gal}(\ell/k)$ là một đẳng cấu. Vậy $\sigma$ là ánh xạ đồng nhất trên $\ell$ khi và chỉ khi nó là ánh xạ đồng nhất trên $L_0$. Cấp của $\operatorname{Gal}(L/L_0)$ là $[L : L_0] = e$.

*Phần 5.* Số $i_H(\sigma)$ được định nghĩa với cùng trường $L$ và cùng vành $\mathcal{O}_L$. Do đó $i_H(\sigma) = i_G(\sigma)$ với $\sigma \in H$. Mở rộng thặng dư của $L/M$ là tách được, vì $\ell$ tách được trên $k$.

*Phần 6.* Theo phần 5, ta có thể thay $K$ bằng $L_0$. Khi đó $\mathcal{O}_L = \mathcal{O}_{L_0}[\Pi]$ theo @thm:lunr-eisenstein, và phần 1 cho
$$ i_G(\sigma) = v_L(\sigma(\Pi) - \Pi) = 1 + v_L\Bigl( \frac{\sigma(\Pi)}\Pi - 1 \Bigr) . $$ {#eq:lrmg-i-uniformizer}
Vậy $i_G(\sigma) \geq i + 1$ có nghĩa là $\frac{\sigma(\Pi)}\Pi - 1$ có định giá ít nhất là $i$.
:::

Nhóm $G_0$ là *nhóm quán tính* của $L/K$. Với các trường số, T2 đã định nghĩa [[inertia-group-prime|nhóm quán tính]] của một iđêan nguyên tố $\mathfrak{P}$, và theo @thm:lext-decomposition, hai nhóm này bằng nhau đối với bổ sung đầy đủ tại $\mathfrak{P}$, vì bổ sung đầy đủ có cùng các trường thặng dư. Nhóm tiếp theo cũng có tên riêng.

::: definition def:lrmg-wild (Nhóm quán tính hoang dã và các điểm nhảy)
Nhóm $G_1$ là **nhóm quán tính hoang dã** của $L/K$. Một số thực $t \geq -1$ là một **điểm nhảy phân nhánh** của $L/K$ theo cách đánh số dưới nếu $G_t \neq G_{t + \varepsilon}$ với mọi $\varepsilon > 0$.
:::

::: lean def:lrmg-wild
:::

Vậy các điểm nhảy theo cách đánh số dưới là các số nguyên $i_G(\sigma) - 1$ với $\sigma \neq 1$. Một điểm nhảy là vị trí cuối cùng mà ở đó một nhóm của dãy còn giữ đủ các phần tử của nó. Trong tiếng Anh, ngoài từ *break* người ta còn dùng từ *jump*.

@fig:lrmg-chain ở đầu chương là sơ đồ của dãy nhóm. Mục tiếp theo chứng minh những gì hình đó nói về các nhóm thương. Trước hết ta xét các ví dụ.

::: example ex:lrmg-zeta-eight (Các căn bậc tám của đơn vị)
Xét $L = \mathbb{Q}_2(\zeta_8)$. Trong phần mở đầu ta đã tìm được $i_G(\sigma_3) = i_G(\sigma_7) = 2$ và $i_G(\sigma_5) = 4$. Do đó
$$ G = G_0 = G_1 , \qquad G_2 = G_3 = \{1, \sigma_5\} , \qquad G_4 = 1 . $$
Các điểm nhảy là $1$ và $3$. Trường cố định của $\sigma_5$ là $\mathbb{Q}_2(\zeta^2) = \mathbb{Q}_2(i)$. Theo phần 5, mở rộng $L/\mathbb{Q}_2(i)$ có điểm nhảy duy nhất là $3$.
:::

::: example ex:lrmg-zeta-nine (Các căn bậc chín của đơn vị)
Xét $L = \mathbb{Q}_3(\zeta)$ với $\zeta$ có cấp $9$ và $\Pi = \zeta - 1$. Nhóm Galois là $(\mathbb{Z}/9)^\times$, có $6$ phần tử. Ta có $\sigma_a(\Pi) - \Pi = \zeta(\zeta^{a - 1} - 1)$. Với $a = 4$ và $a = 7$, số $\zeta^{a - 1}$ có cấp $3$. Theo @thm:lunr-cyclotomic, khi đó $\zeta^{a - 1} - 1$ là một phần tử đơn trị hóa của $\mathbb{Q}_3(\zeta_3)$, và $e(L/\mathbb{Q}_3(\zeta_3)) = 3$. Do đó $i_G(\sigma_4) = i_G(\sigma_7) = 3$. Với $a = 2, 5, 8$, số mũ $a - 1$ nguyên tố cùng nhau với $3$, nên $i_G(\sigma_a) = 1$. Cấp của $G_0, G_1, G_2, G_3$ lần lượt là $6, 3, 3, 1$, và các điểm nhảy là $0$ và $2$.
:::

::: example ex:lrmg-quadratic-two (Các mở rộng bậc hai của $\mathbb{Q}_2$)
Mỗi mở rộng trong bảy mở rộng $\mathbb{Q}_2(\sqrt d)$ có một điểm nhảy. Tự đẳng cấu không tầm thường biến $\sqrt d$ thành $-\sqrt d$.

- Với $d = 5$, mở rộng là không phân nhánh. Do đó $G_0 = 1$, và điểm nhảy là $-1$.
- Với $d = 3$ và $d = 7$, số $\Pi = \sqrt d - 1$ có chuẩn $1 - d$, tức là $-2$ hoặc $-6$. Do đó $\Pi$ là một phần tử đơn trị hóa. Khi đó $\sigma(\Pi) - \Pi = -2\sqrt d$ có định giá $v_L(2) = 2$, và điểm nhảy là $1$.
- Với $d = 2, 6, 10, 14$, số $\Pi = \sqrt d$ là một phần tử đơn trị hóa. Khi đó $\sigma(\Pi) - \Pi = -2\sqrt d$ có định giá $3$, và điểm nhảy là $2$.

Vậy điểm nhảy cho nhiều thông tin hơn $e$ và $f$. Ta so sánh nó với số $d(L)$ trong @fig:lunr-opening. Số đó bằng $0$, $2$ và $3$, lớn hơn điểm nhảy một đơn vị. Chương 8 giải thích điều này.
:::

::: example ex:lrmg-s3 (Hai trường có nhóm $S_3$)
Lấy $\alpha = \sqrt[3]3$, $\zeta$ là một căn của đơn vị có cấp $3$, và $M = \mathbb{Q}_3(\alpha, \zeta)$. Với định giá $v$ mà $v(3) = 1$, ta có $v(\alpha) = \frac13$ và $v(\zeta - 1) = \frac12$. Do đó $\Pi = \frac{\zeta - 1}\alpha$ có định giá $\frac16$. Bậc của $M$ là $6$. Vậy $M$ phân nhánh hoàn toàn, $\Pi$ là một phần tử đơn trị hóa, và $v_M = 6v$. Nhóm Galois là $S_3$. Xét $\sigma$ với $\sigma(\alpha) = \zeta\alpha$ và $\sigma(\zeta) = \zeta$. Khi đó
$$ \frac{\sigma(\Pi)}\Pi - 1 = \zeta^{-1} - 1 , \qquad v_M(\zeta^{-1} - 1) = 3 . $$
Vậy $\sigma \in G_3$ và $\sigma \notin G_4$. Với $\tau$ mà $\tau(\alpha) = \alpha$ và $\tau(\zeta) = \zeta^{-1}$, ta có $\frac{\tau(\Pi)}\Pi = \frac{\zeta^{-1} - 1}{\zeta - 1} = -\zeta^{-1}$, thuộc lớp $-1$. Do đó $\tau \notin G_1$, và nhóm con chuẩn tắc $G_1$ không phải là $S_3$. Vậy
$$ G_0 = S_3 , \qquad G_1 = G_2 = G_3 = A_3 , \qquad G_4 = 1 . $$

Bây giờ ta thay $3$ bằng $2$: lấy $\alpha = \sqrt[3]2$. Theo @ex:lunr-splitting, $\beta = \alpha - 2$ có định giá $\frac13$, và $\Pi = \frac{\zeta - 1}\beta$ là một phần tử đơn trị hóa. Với cùng $\sigma$ đó, ta được
$$ \frac{\sigma(\Pi)}\Pi - 1 = \frac\beta{\sigma(\beta)} - 1 = \frac{\alpha(1 - \zeta)}{\sigma(\beta)} . $$
Định giá của nó là $v_M = 6(\frac12 - \frac13) = 1$, vì bây giờ $\alpha$ là phần tử khả nghịch. Với $\tau$, ta lại có $\frac{\tau(\Pi)}\Pi = -\zeta^{-1}$, nên $\tau \notin G_1$. Do đó $G_1 = A_3$ và $G_2 = 1$. Hai trường có cùng bậc, cùng $e$ và $f$, và cùng nhóm Galois. Các điểm nhảy là $0, 3$ đối với trường thứ nhất và $0, 1$ đối với trường thứ hai.
:::

@fig:lrmg-orders so sánh các dãy nhóm của ba ví dụ.

::: figure fig:lrmg-orders {fig=t5-lrmg-orders width=0.95}
Cấp của $G_u$ như một hàm của $u$ đối với ba trường: $\mathbb{Q}_2(\zeta_8)$, $\mathbb{Q}_3(\zeta_9)$ và trường phân rã của $x^3 - 3$ trên $\mathbb{Q}_3$. Mỗi hàm không đổi giữa các điểm nhảy, và tại một điểm nhảy nó vẫn nhận giá trị lớn hơn.
:::

::: check chk:lrmg-lower
1. Tìm dãy $G_i$ của $\mathbb{Q}_2(\sqrt5, \sqrt3)$. Hãy dùng việc $\sqrt3 - 1$ là một phần tử đơn trị hóa của trường này.
2. Cho $L/K$ là mở rộng phân nhánh hoàn toàn bậc $2$ với một phần tử đơn trị hóa $\Pi$ và $\Pi + \sigma(\Pi) = a$. Chứng tỏ rằng điểm nhảy là $v_L(a - 2\Pi) - 1$.
3. Vì sao phần 6 của @prop:lrmg-lower cần điều kiện $\sigma \in G_0$? Nêu một $\sigma \notin G_0$ với $\sigma(\Pi) = \Pi$.
:::
