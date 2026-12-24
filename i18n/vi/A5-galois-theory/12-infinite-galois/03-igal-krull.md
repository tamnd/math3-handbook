---
title: Nhóm Galois vô hạn và tôpô Krull
source: content/A5-galois-theory/12-infinite-galois/03-igal-krull.md
source_hash: "84fe6468"
translator: agent
reviewed_by: ""
---

Với $\overline{\mathbb{F}}_p$, ta đã đọc ra các tự đẳng cấu từ các trường con hữu hạn. Mục này làm điều tương tự cho mọi mở rộng đại số chuẩn tắc và tách được. Nó cũng trang bị cho nhóm Galois tôpô mà định lý cơ bản cần đến.

## Nhóm Galois như một giới hạn ngược

Một mở rộng đại số $L/K$, hữu hạn hay không, được gọi là Galois khi nó chuẩn tắc (@def:sepn-normal) và tách được. Đây là @def:ftgt-galois-extension bỏ đi điều kiện $L/K$ hữu hạn. Ta viết $\operatorname{Gal}(L/K)$ thay cho $\operatorname{Aut}(L/K)$. Các mở rộng $\overline{\mathbb{F}}_p/\mathbb{F}_p$, $\mathbb{Q}(\zeta_{p^k} : k \geq 1)/\mathbb{Q}$ và $\overline{\mathbb{Q}}/\mathbb{Q}$ (@ex:fext-algebraic-numbers) là Galois, trong đó $\zeta_{p^k} = e^{2\pi i/p^k}$.

::: proposition prop:igal-finite-pieces (Các mảnh Galois hữu hạn)
Cho $L/K$ là Galois, và gọi $\mathcal{E}$ là tập các trường trung gian $E$ với $E/K$ là Galois hữu hạn.

1. Mỗi $\alpha \in L$ nằm trong một $E \in \mathcal{E}$ nào đó.
2. Nếu $E, E' \in \mathcal{E}$ thì trường hợp thành $EE'$ nằm trong $\mathcal{E}$.
3. Mỗi $\sigma \in \operatorname{Gal}(L/K)$ ánh xạ mỗi $E \in \mathcal{E}$ lên chính nó.
:::

::: proof
1. Đa thức tối tiểu $m_\alpha$ tách được và phân rã trên $L$, vì $L/K$ tách được và chuẩn tắc. Gọi $E$ là trường sinh bởi các nghiệm của nó trên $K$. Nó là một trường phân rã của một đa thức tách được, nên $E \in \mathcal{E}$ theo @thm:ftgt-galois-equiv.

2. Đây là phần 2 của @prop:ftgt-compositum.

3. Viết $E$ như một trường phân rã của $f \in K[x]$. Khi đó $\sigma$ hoán vị các nghiệm của $f$ trong $L$, nên $\sigma(E) \subseteq E$. Một ánh xạ $K$-tuyến tính đơn ánh từ không gian hữu hạn chiều $E$ vào chính nó là toàn ánh.
:::

::: lean prop:igal-finite-pieces
:::

Theo phần 3, phép thu hẹp cho một đồng cấu $\operatorname{Gal}(L/K) \to \operatorname{Gal}(E/K)$ với mỗi $E \in \mathcal{E}$. Sắp $\mathcal{E}$ theo quan hệ bao hàm. Theo phần 2, nó là một tập định hướng, và với $E \subseteq E'$, phép thu hẹp cho các ánh xạ $\operatorname{Gal}(E'/K) \to \operatorname{Gal}(E/K)$.

::: theorem thm:igal-galois-limit (Nhóm Galois như một giới hạn ngược)
Cho $L/K$ là Galois. Phép thu hẹp cho một đẳng cấu
$$ \operatorname{Gal}(L/K) \to \varprojlim_{E \in \mathcal{E}} \operatorname{Gal}(E/K) . $$
Vậy $\operatorname{Gal}(L/K)$ là một nhóm profinite.
:::

::: proof
Các thu hẹp $\sigma|_E$ tương thích, và phép thu hẹp bảo toàn tích. Nếu mọi $\sigma|_E$ là ánh xạ đồng nhất thì $\sigma$ cố định $L$ theo phần 1 của @prop:igal-finite-pieces.

Cho $(\sigma_E)$ là một họ tương thích. Với $\alpha \in L$, chọn $E \ni \alpha$ và đặt $\sigma(\alpha) = \sigma_E(\alpha)$. Nếu cũng có $\alpha \in E'$ thì thu hẹp của $\sigma_{EE'}$ là $\sigma_E$ và cũng là $\sigma_{E'}$, nên hai lựa chọn cho cùng giá trị. Hai phần tử bất kỳ nằm trong một $E$ chung, trên đó $\sigma_E$ là một tự đẳng cấu trường. Vậy $\sigma$ là một đồng cấu cố định $K$, và họ $(\sigma_E^{-1})$ cho nghịch đảo của nó.
:::

::: lean thm:igal-galois-limit
:::

Với $\overline{\mathbb{F}}_p$, các trường trong $\mathcal{E}$ là các $\mathbb{F}_{p^n}$, và định lý này là @thm:igal-galois-fp.

## Mở rộng các tự đẳng cấu

Định lý cơ bản cần nhiều hơn thế: mỗi tự đẳng cấu của một mảnh hữu hạn phải mở rộng được lên $L$. Ta chứng minh điều này khi $L$ đếm được. Trường hợp đó bao gồm mọi mở rộng trong chương này trừ $K^{\mathrm{sep}}$ tổng quát của @sec:igal-absolute. Một mở rộng đại số của một trường đếm được là đếm được, vì có đếm được các đa thức và mỗi đa thức có hữu hạn nghiệm (@prop:card-countable-union).

::: proposition prop:igal-extend (Mở rộng các phép nhúng)
Cho $L/K$ là Galois với $L$ đếm được, và cho $F$ là một trường trung gian. Mỗi đồng cấu $\rho \colon F \to L$ cố định $K$ mở rộng được thành một tự đẳng cấu của $L$.
:::

::: proof
Liệt kê các phần tử của $L$ thành $\alpha_1, \alpha_2, \dots$. Gọi $M_n$ là trường sinh bởi các nghiệm của $m_{\alpha_1}\cdots m_{\alpha_n}$ trên $K$. Khi đó $M_1 \subseteq M_2 \subseteq \cdots$ là Galois hữu hạn trên $K$, và hợp của chúng là $L$.

Ta mở rộng $\rho$ lên $FM_1$, rồi lên $FM_2$, và cứ thế, mỗi bước mở rộng bước trước. Giả sử $\tau$ được xác định trên một trường $A$ với $F \subseteq A$, và $\beta \in L$. Đa thức tối tiểu $g$ của $\beta$ trên $A$ chia hết $m_\beta$. Vậy $g^\tau$ chia hết $m_\beta^\tau = m_\beta$, mà các nghiệm của nó nằm trong $L$. Chọn một nghiệm $\beta'$ của $g^\tau$ trong $L$. Theo @thm:splf-extension, $\tau$ mở rộng được lên $A(\beta)$ với $\beta \mapsto \beta'$. Lần lượt ghép thêm hữu hạn phần tử sinh của $M_n$ đưa $\tau$ từ $FM_{n-1}$ lên $FM_n$.

Hợp của các ánh xạ này là một đồng cấu $\sigma \colon L \to L$ cố định $K$. Nó ánh xạ mỗi $M_n$ vào $M_n$, như trong phần 3 của @prop:igal-finite-pieces, và do đó lên $M_n$. Vậy $\sigma$ là toàn ánh lên $L$.
:::

::: lean prop:igal-extend
:::

Với $L$ không đếm được, cùng chứng minh đó chạy được với bổ đề Zorn (@thm:fld-zorn) thay cho phép quy nạp. Phần 1 của @thm:aclo-uniqueness cho lập luận đó. Với $F = E \in \mathcal{E}$, mệnh đề nói rằng phép thu hẹp $\operatorname{Gal}(L/K) \to \operatorname{Gal}(E/K)$ là toàn ánh.

## Tôpô Krull

Đặt $G = \operatorname{Gal}(L/K)$. Với $E \in \mathcal{E}$, viết $N_E = \operatorname{Gal}(L/E)$, hạt nhân của phép thu hẹp lên $E$. Nó là một nhóm con chuẩn tắc, và $G/N_E \cong \operatorname{Gal}(E/K)$ có cấp $[E : K]$ khi phép thu hẹp là toàn ánh.

::: definition def:igal-krull (Tôpô Krull)
Cho $L/K$ là Galois với nhóm $G$. Một tập con $U \subseteq G$ là mở trong **tôpô Krull** khi với mỗi $\sigma \in U$ có $E \in \mathcal{E}$ với $\sigma N_E \subseteq U$. Một tập con là đóng khi phần bù của nó mở. Bao đóng $\overline{A}$ của $A \subseteq G$ là tập các $\sigma$ sao cho mọi $\sigma N_E$ đều giao với $A$.
:::

::: lean def:igal-krull
:::

Các tập $\sigma N_E$ gồm các phần tử trùng với $\sigma$ trên $E$. Vậy $\sigma$ nằm trong bao đóng của $A$ khi, trên mỗi mảnh hữu hạn $E$, có một phần tử của $A$ trùng với $\sigma$. Với một nhóm con $H$, điều này được viết thành
$$ \overline{H} = \{\sigma \in G : \sigma|_E \in H|_E \text{ với mọi } E \in \mathcal{E}\} , $$
trong đó $H|_E$ là ảnh của $H$ trong $\operatorname{Gal}(E/K)$. Một nhóm con là đóng khi $\overline{H} = H$. Theo phần 2 của @prop:igal-finite-pieces, $N_E \cap N_{E'} = N_{EE'}$, và điều này làm cho các tập mở tạo thành một tôpô.

::: proposition prop:igal-closed-open (Các nhóm con mở và đóng)
Cho $L/K$ là Galois với nhóm $G$, và cho $H$ là một nhóm con.

1. $\overline{H}$ là một nhóm con chứa $H$, và $\overline{\overline{H}} = \overline{H}$. Nếu $H \subseteq H'$ thì $\overline{H} \subseteq \overline{H'}$.
2. Với mọi trường trung gian $F$, hữu hạn trên $K$ hay không, $\operatorname{Gal}(L/F)$ là đóng.
3. $H$ là mở khi và chỉ khi nó chứa một $N_E$ nào đó. Một nhóm con mở là đóng và có chỉ số hữu hạn.
4. Một nhóm con đóng có chỉ số hữu hạn là mở.
:::

::: proof
1. Nếu $\sigma|_E, \tau|_E \in H|_E$ thì $(\sigma\tau^{-1})|_E \in H|_E$. Nếu $\sigma \in \overline{\overline{H}}$ và $E \in \mathcal{E}$ thì có $\tau \in \overline{H}$ trùng với $\sigma$ trên $E$, và có $h \in H$ trùng với $\tau$ trên $E$. Khẳng định cuối suy ra từ công thức.

2. Cho $\sigma \in \overline{\operatorname{Gal}(L/F)}$ và $\alpha \in F$. Lấy $E \in \mathcal{E}$ với $\alpha \in E$, và $\tau \in \operatorname{Gal}(L/F)$ với $\tau|_E = \sigma|_E$. Khi đó $\sigma(\alpha) = \tau(\alpha) = \alpha$.

3. Một nhóm con mở $H$ chứa $1$, nên nó chứa một $N_E$ nào đó. Ngược lại, nếu $N_E \subseteq H$ thì $\sigma N_E \subseteq H$ với mỗi $\sigma \in H$. Chỉ số của $H$ không vượt quá chỉ số của $N_E$, mà chỉ số này không vượt quá $\lvert\operatorname{Gal}(E/K)\rvert$. Nếu $\sigma \in \overline{H}$ thì có $h \in H$ trùng với $\sigma$ trên $E$, nên $\sigma \in hN_E \subseteq H$.

4. Gọi $\sigma_1 H, \dots, \sigma_r H$ là các lớp kề khác $H$, và cho $\tau \in H$. Khi đó $\sigma_i^{-1}\tau \notin H = \overline{H}$. Vậy có một $\sigma_i^{-1}\tau N_{E_i}$ không giao với $H$, tức là $\tau N_{E_i}$ không giao với $\sigma_i H$. Với $E = E_1\cdots E_r$, tập $\tau N_E$ không giao với mọi $\sigma_i H$, nên $\tau N_E \subseteq H$.
:::

::: lean prop:igal-closed-open
:::

## Các nhóm con mở của các số nguyên profinite

Lấy $L = \overline{\mathbb{F}}_p$, với $G \cong \widehat{\mathbb{Z}}$. Hạt nhân $N_{\mathbb{F}_{p^n}}$ là tập các họ có $a_n = 0$. Đó là $n\widehat{\mathbb{Z}}$, tập các bội của $n$ (@exr:igal-finite-index). Vậy các nhóm con mở là các nhóm con chứa một $n\widehat{\mathbb{Z}}$ nào đó, và các tập mở cơ bản là các lớp kề $a + n\widehat{\mathbb{Z}}$.

Các lớp kề lồng vào nhau khi $n$ tăng theo quan hệ chia hết. Với phần 2-adic, chúng lồng vào nhau như trong @fig:igal-cosets. Mỗi lớp kề của $2^k\mathbb{Z}_2$ tách thành hai lớp kề của $2^{k+1}\mathbb{Z}_2$, và một phần tử là điểm duy nhất trong một xích các lớp kề co dần như vậy.

::: figure fig:igal-cosets {fig=a5-igal-cosets width=0.95}
Các lớp kề của $2^k\mathbb{Z}_2$ trong $\mathbb{Z}_2$ với $k = 0, \dots, 4$, được vẽ thành các thanh lồng nhau. Mỗi thanh được ghi lớp dư của nó modulo $2^k$ và tách thành hai thanh, ứng với hai phần tử nâng. Các thanh được tô đậm $0, 1, 3, 3, 11$ co lại về phần tử $1/3$.
:::

Nhóm con $\langle\operatorname{Fr}\rangle = \{\operatorname{Fr}^k : k \in \mathbb{Z}\}$ không đóng. Với mọi họ $(a_n)$ và mọi tầng $n$, lũy thừa $\operatorname{Fr}^{a_n}$ trùng với họ đó trên $\mathbb{F}_{p^n}$. Vậy $\overline{\langle\operatorname{Fr}\rangle} = G$, nhưng $\langle\operatorname{Fr}\rangle \neq G$ theo @ex:igal-not-power. Một nhóm con có bao đóng là $G$ được gọi là trù mật. Vậy $\operatorname{Fr}$ là một phần tử sinh tôpô của $G$: bao đóng của nhóm sinh bởi nó là $G$.

::: check chk:igal-krull
1. Cho $L = \overline{\mathbb{F}}_p$. Những phần tử nào của $G$ nằm trong tập mở $\operatorname{Fr}\,N_{\mathbb{F}_{p^6}}$? Cho các họ của chúng tại các tầng 2, 3 và 6.
2. Nhóm con $\{0\}$ của $\widehat{\mathbb{Z}}$ có mở không? Nó có đóng không?
3. Vì sao phép thu hẹp $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \to \operatorname{Gal}(\mathbb{F}_{p^n}/\mathbb{F}_p)$ có hạt nhân với chỉ số đúng bằng $n$?
:::
