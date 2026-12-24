---
title: "Định lý thứ ba của Lie"
source: content/G12-lie-groups/04-lie-correspondence/05-lcor-third.md
source_hash: "217bb767"
translator: agent
reviewed_by: ""
---

Mỗi đại số Lie có đến từ một nhóm Lie không? Với một đại số con của $\mathfrak{gl}(n, \mathbb{R})$, câu trả lời là có, theo @thm:lcor-subgroup. Nói chung, ta chỉ có một không gian vectơ với một móc. Mục này dựng nhóm cho hai lớp lớn các đại số. Với phần còn lại, ta dùng một định lý mà cuốn sách này phát biểu không chứng minh.

## Tích nửa trực tiếp của các nhóm đơn liên

Cho $N$ và $H$ là các nhóm Lie, với các đại số $\mathfrak{n}$ và $\mathfrak{h}$. Nếu $H$ tác động trơn lên $N$ bằng các tự đẳng cấu $\alpha_h$ thì $H$ tác động lên $\mathfrak{n}$ bởi $d(\alpha_h)_e$, và $\mathfrak{h}$ tác động lên $\mathfrak{n}$ bằng các phép suy dẫn $\delta(A)$. Đó là các dữ liệu của @prop:gliea-semidirect-algebra. Bây giờ ta bắt đầu với $\delta$.

::: lemma lem:lcor-semidirect (Tích phân của một tác động bằng các phép suy dẫn) {lean="none: chứng minh cần phép lấy tích phân các đồng cấu đại số Lie, mà thư viện này chưa phát biểu"}
Cho $N$ và $H$ là các nhóm Lie đơn liên, và cho $\delta \colon \mathfrak{h} \to \operatorname{Der}(\mathfrak{n})$ là một đồng cấu giữa các đại số Lie. Có một tích nửa trực tiếp $N \rtimes H$ có đại số Lie là $\mathfrak{n} \oplus \mathfrak{h}$ với móc @eq:gliea-semidirect-bracket. Nó đơn liên.
:::

::: proof
*Bước 1: các tự đẳng cấu của $\mathfrak{n}$.* Không gian $\operatorname{Der}(\mathfrak{n})$ là một đại số con của $\mathfrak{gl}(\mathfrak{n})$. Theo @thm:lcor-integrate, ánh xạ $\delta$ tích phân được thành một đồng cấu $a \colon H \to GL(\mathfrak{n})$, $h \mapsto a_h$, với $a_{\exp A} = e^{\delta(A)}$. Nếu $D$ là một phép suy dẫn thì $e^{tD}$ là một tự đẳng cấu của $\mathfrak{n}$: với $X, Y \in \mathfrak{n}$, các đường cong $e^{tD}[X, Y]$ và $[e^{tD}X, e^{tD}Y]$ đều là nghiệm của $u' = Du$ với $u(0) = [X, Y]$. Nhóm $H$ được sinh bởi $\exp \mathfrak{h}$, nên mỗi $a_h$ là một tự đẳng cấu của $\mathfrak{n}$.

*Bước 2: các tự đẳng cấu của $N$.* Theo @cor:lcor-simply-connected-iso, mỗi $a_h$ tích phân được thành một tự đẳng cấu $\alpha_h$ của $N$. Các tự đẳng cấu $\alpha_{hh'}$ và $\alpha_h \circ \alpha_{h'}$ có cùng vi phân $a_ha_{h'}$, nên chúng bằng nhau.

*Bước 3: ánh xạ $(h, n) \mapsto \alpha_h(n)$ trơn.* Cho $O$ là một lân cận mở của $0$ trong $\mathfrak{n}$ mà $\exp$ biến vi phôi lên một tập mở $W \subseteq N$. Ta có $\alpha_h(\exp X) = \exp(a_hX)$, và đây là một hàm trơn của $(h, X)$. Vậy ánh xạ trơn trên $H \times W$. Cho $n_0 \in N$. Vì $N$ liên thông, $n_0 = w_1 \cdots w_m$ với $w_i \in W$ hoặc $w_i^{-1} \in W$. Với $n = n_0w$ và $w \in W$,
$$ \alpha_h(n) = \alpha_h(w_1) \cdots \alpha_h(w_m) \, \alpha_h(n_0^{-1}n) . $$
Mỗi nhân tử là một hàm trơn của $(h, n)$ trên $H \times n_0W$.

*Bước 4.* Vậy $N \rtimes H$ được định nghĩa (@def:gliea-semidirect). Theo @prop:gliea-semidirect-algebra, đại số Lie của nó có móc của bổ đề, với các phép suy dẫn $\frac{d}{dt}\big|_{t = 0} \, a_{\exp tA} = \delta(A)$. Đa tạp là $N \times H$, nên nó đơn liên.
:::

## Định lý

::: theorem thm:lcor-lie-third (Định lý thứ ba của Lie) {lean="none: chứng minh cần định lý Ado, mà Mathlib không có"}
Cho $\mathfrak{g}$ là một đại số Lie thực hữu hạn chiều. Có một nhóm Lie đơn liên có đại số Lie đẳng cấu với $\mathfrak{g}$, và nó là duy nhất sai khác một đẳng cấu.
:::

Đây là **định lý thứ ba của Lie**. Tính duy nhất là @cor:lcor-simply-connected-iso. Ta chứng minh đầy đủ sự tồn tại trong hai trường hợp: nếu tâm của $\mathfrak{g}$ bằng $0$, và nếu $\mathfrak{g}$ [[solvable-lie-algebra|giải được]]. Trường hợp thứ nhất chứa mọi đại số nửa đơn. Trường hợp tổng quát dùng định lý Ado, mà A9 phát biểu không chứng minh trong @sec:ssla-limits: mỗi đại số Lie hữu hạn chiều trên một trường có đặc số $0$ có một biểu diễn trung thành hữu hạn chiều.

::: proof
*Trường hợp 1: tâm bằng $0$.* Hạt nhân của $\operatorname{ad} \colon \mathfrak{g} \to \mathfrak{gl}(\mathfrak{g})$ là tâm (@prop:lalg-adjoint). Vậy $\mathfrak{g}$ đẳng cấu với đại số con $\operatorname{ad} \mathfrak{g}$ của $\mathfrak{gl}(\mathfrak{g})$, tức là của đại số Lie của $GL(\mathfrak{g})$. Theo @thm:lcor-subgroup, có một nhóm con Lie liên thông $G_1$ của $GL(\mathfrak{g})$ có đại số $\operatorname{ad} \mathfrak{g}$. Nhóm phủ phổ dụng của nó đơn liên và có cùng đại số.

*Trường hợp 2: $\mathfrak{g}$ giải được.* Ta dùng quy nạp theo $\dim \mathfrak{g}$. Với $\mathfrak{g} = 0$, lấy nhóm có một phần tử. Cho $\mathfrak{g} \ne 0$. Vì $\mathfrak{g}$ giải được, $[\mathfrak{g}, \mathfrak{g}] \ne \mathfrak{g}$. Cho $\mathfrak{n}$ là một không gian con có đối chiều $1$ chứa $[\mathfrak{g}, \mathfrak{g}]$, và cho $x \in \mathfrak{g}$ với $x \notin \mathfrak{n}$. Khi đó $[\mathfrak{g}, \mathfrak{n}] \subseteq [\mathfrak{g}, \mathfrak{g}] \subseteq \mathfrak{n}$, nên $\mathfrak{n}$ là một iđêan, và nó giải được (@prop:nsol-solvable-closed). Theo quy nạp, có một nhóm đơn liên $N$ có đại số $\mathfrak{n}$. Cho $\delta \colon \mathbb{R} \to \operatorname{Der}(\mathfrak{n})$ là $\delta(s) = s \operatorname{ad} x$, thu hẹp lên $\mathfrak{n}$. Theo @lem:lcor-semidirect, có một nhóm đơn liên $N \rtimes \mathbb{R}$ có đại số $\mathfrak{n} \oplus \mathbb{R}$ và móc
$$ [(X, s), (Y, t)] = ([X, Y] + s[x, Y] - t[x, X], \, 0) . $$
Đó là móc của $X + sx$ và $Y + tx$ trong $\mathfrak{g}$. Vậy $(X, s) \mapsto X + sx$ là một đẳng cấu từ đại số này đến $\mathfrak{g}$.

*Trường hợp tổng quát, từ định lý Ado.* Một biểu diễn trung thành của $\mathfrak{g}$ trên một không gian thực hữu hạn chiều $V$ làm cho $\mathfrak{g}$ đẳng cấu với một đại số con của $\mathfrak{gl}(V)$. Tiếp tục như trong trường hợp 1 với $GL(V)$ thay cho $GL(\mathfrak{g})$.
:::

Chứng minh của trường hợp 2 cho nhiều hơn thế. Ở mỗi bước, đa tạp là $N \times \mathbb{R}$. Vậy một nhóm Lie đơn liên có đại số giải được với số chiều $d$ vi phôi với $\mathbb{R}^d$.

::: pitfall pit:lcor-ado (Điều mà định lý Ado không nói)
Định lý Ado làm cho mỗi *đại số* hữu hạn chiều thành một đại số các ma trận. Nó không làm cho *nhóm* đơn liên thành một nhóm các ma trận. Nhóm con của $GL(V)$ trong chứng minh có đúng đại số cần tìm, nhưng nhóm phủ phổ dụng của nó có thể không có biểu diễn trung thành nào. Mục 4.7 có một ví dụ.
:::

## Mọi nhóm liên thông có cùng một đại số

::: corollary cor:lcor-equivalence (Các nhóm có một đại số cho trước) {lean="none: phát biểu dùng nhóm phủ phổ dụng, mà Mathlib không có"}
Cho $G$ là một nhóm Lie đơn liên có đại số Lie $\mathfrak{g}$.

1. Nếu $\Gamma$ là một nhóm con rời rạc của tâm của $G$ thì $G/\Gamma$ là một nhóm Lie liên thông có đại số Lie đẳng cấu với $\mathfrak{g}$, và $\pi_1(G/\Gamma) \cong \Gamma$. Mỗi nhóm Lie liên thông có đại số Lie đẳng cấu với $\mathfrak{g}$ thì đẳng cấu với một trong các nhóm này.
2. Hai nhóm như vậy $G/\Gamma$ và $G/\Gamma'$ đẳng cấu với nhau đúng khi có một tự đẳng cấu $f$ của $G$ với $f(\Gamma) = \Gamma'$.
3. $f \mapsto df_e$ là một đẳng cấu từ nhóm $\operatorname{Aut}(G)$ các tự đẳng cấu của $G$ đến $\operatorname{Aut}(\mathfrak{g})$.
:::

::: proof
1\. Một nhóm con rời rạc thì đóng, và $\Gamma$ chuẩn tắc vì nó nằm trong tâm. Theo @cor:gsub-quotient-group, thương $G/\Gamma$ là một nhóm Lie, và phép chiếu $q \colon G \to G/\Gamma$ là một đồng cấu mà vi phân của nó có hạt nhân $0$ và là toàn ánh. Vậy $q$ là phép phủ phổ dụng của $G/\Gamma$, và $\pi_1(G/\Gamma) \cong \ker q = \Gamma$ (@thm:lcor-universal-cover-group). Đảo lại, cho $G'$ là một nhóm Lie liên thông với một đẳng cấu $\varphi \colon \mathfrak{g} \to \mathfrak{g}'$. Nó tích phân được thành một đồng cấu $F \colon G \to G'$. Theo @lem:lcor-covering-hom, $F$ là toàn ánh và hạt nhân $\Gamma$ của nó rời rạc và nằm trong tâm. Ánh xạ cảm sinh $G/\Gamma \to G'$ là một đồng cấu song ánh giữa các nhóm Lie, nên nó là một đẳng cấu (@cor:gliea-bijective).

2\. Cho $q$ và $q'$ là hai phép chiếu. Nếu $f(\Gamma) = \Gamma'$ thì $q' \circ f$ có hạt nhân $\Gamma$ và cảm sinh một đẳng cấu $G/\Gamma \to G/\Gamma'$. Đảo lại, cho $F \colon G/\Gamma \to G/\Gamma'$ là một đẳng cấu. Đẳng cấu $(dq'_e)^{-1} \circ dF \circ dq_e$ của $\mathfrak{g}$ tích phân được thành một tự đẳng cấu $f$ của $G$. Các đồng cấu $q' \circ f$ và $F \circ q$ có cùng vi phân, nên chúng bằng nhau. Các hạt nhân của chúng là $f^{-1}(\Gamma')$ và $\Gamma$.

3\. Đây là @cor:lcor-simply-connected-iso với $H = G$, cùng tính duy nhất của @thm:lcor-integrate.
:::

Vậy để liệt kê các nhóm liên thông có đại số $\mathfrak{g}$, ta cần ba thứ: nhóm đơn liên, tâm của nó, và tác động của $\operatorname{Aut}(\mathfrak{g})$ lên các nhóm con rời rạc của tâm.

::: example ex:lcor-so4-groups (Các nhóm có đại số $\mathfrak{so}(4)$)
Ta sẽ thấy trong @thm:lcor-low-rank rằng $SU(2) \times SU(2)$ là nhóm phủ phổ dụng của $SO(4)$, với hạt nhân $\{(1, 1), (-1, -1)\}$. Vậy cho $G = SU(2) \times SU(2)$. Tâm của nó là $\{1, -1\} \times \{1, -1\}$ (@ex:gliea-center-sun). Nhóm này có năm nhóm con. Chúng cho năm thương, được vẽ trong @fig:lcor-groups:

| $\Gamma$ | $G/\Gamma$ |
| --- | --- |
| $\{(1, 1)\}$ | $SU(2) \times SU(2)$ |
| $\{(1, 1), (-1, 1)\}$ | $SO(3) \times SU(2)$ |
| $\{(1, 1), (1, -1)\}$ | $SU(2) \times SO(3)$ |
| $\{(1, 1), (-1, -1)\}$ | $SO(4)$ |
| tâm | $SO(3) \times SO(3)$ |

Tự đẳng cấu $(p, q) \mapsto (q, p)$ của $G$ đưa nhóm con thứ hai đến nhóm con thứ ba, nên hai thương này đẳng cấu với nhau. Không tự đẳng cấu nào đưa nhóm con thứ tư đến nhóm con thứ hai hay thứ ba. Để thấy điều này, lưu ý rằng $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$ có đúng hai iđêan đơn, là hai hạng tử của tổng (@thm:kill-simple-ideals). Vậy một tự đẳng cấu của $G$ giữ nguyên hoặc hoán đổi các nhóm con $SU(2) \times \{1\}$ và $\{1\} \times SU(2)$. Khi đó nó giữ nguyên tập $\{(-1, 1), (1, -1)\}$ gồm các phần tử của tâm nằm trong một trong hai nhóm con ấy và khác phần tử đơn vị. Do đó nó giữ $(-1, -1)$ cố định.

Vậy sai khác một đẳng cấu, có đúng bốn nhóm Lie liên thông có đại số $\mathfrak{so}(4)$. Các nhóm $SO(4)$ và $SO(3) \times SU(2)$ đều có nhóm cơ bản với hai phần tử, nhưng chúng không đẳng cấu với nhau.
:::

::: figure fig:lcor-groups {fig=g12-lcor-groups width=1.0}
Các nhóm có đại số $\mathfrak{so}(4)$. Mỗi đường là một phép phủ hai lá, từ nhóm ở trên đến nhóm ở dưới. Bên cạnh mỗi nhóm là nhóm con $\Gamma$ của tâm của $SU(2) \times SU(2)$, ở đó $\pm$ thay cho phần tử $\pm 1$. Hai nhóm mà đường nét đứt nối với nhau thì đẳng cấu.
:::

::: example ex:lcor-axb (Các nhóm có đại số của $x \mapsto ax + b$)
Cho $\mathfrak{g}$ có cơ sở $x, y$ với $[x, y] = y$. Theo @prop:lalg-dim-two, đây là đại số Lie thực duy nhất có số chiều $2$ không giao hoán, sai khác một đẳng cấu. Cách dựng của trường hợp 2 cho nhóm $\mathbb{R} \rtimes \mathbb{R}$ với
$$ (b, s)(b', s') = (b + e^sb', \, s + s') . $$
Đó là nhóm các ánh xạ $x \mapsto e^sx + b$ của đường thẳng thực. Nó đơn liên. Một phần tử $(b, s)$ của tâm thỏa mãn $b + e^sb' = b' + e^{s'}b$ với mọi $b'$ và $s'$. Với $b' = 0$, điều này cho $b = 0$, và khi đó $e^s = 1$. Vậy tâm tầm thường, và theo @cor:lcor-equivalence đây là nhóm Lie liên thông duy nhất có đại số $\mathfrak{g}$.
:::

::: check chk:lcor-third
1. Những nhóm Lie liên thông nào có đại số Lie $\mathbb{R}$?
2. Chứng minh của trường hợp 2 dùng ở đâu việc $\mathfrak{g}$ giải được?
3. Cho $G$ là một nhóm Lie liên thông có tâm $\{e\}$, và cho $\mathfrak{g}$ là đại số của nó. $G$ có phải là một nhóm các ma trận không?
:::
