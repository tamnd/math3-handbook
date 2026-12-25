---
title: "Các bó tựa mạch lạc"
source: content/G13-schemes/08-quasi-coherent-sheaves/04-qcoh-quasi-coherent.md
source_hash: "2fd21511"
translator: agent
reviewed_by: ""
---

## Phần tử sinh và hệ thức ở gần mỗi điểm

Mỗi $A$-môđun có các phần tử sinh và các hệ thức. Nói cách khác, nó là đối hạt nhân của một ánh xạ $A^{(J)} \to A^{(I)}$ của các môđun tự do. Ta lấy điều này làm định nghĩa của một bó môđun tốt, ở gần mỗi điểm.

::: definition def:qcoh-quasi-coherent (Bó tựa mạch lạc)
Cho $X$ là một lược đồ. Một **bó tựa mạch lạc** trên $X$ là một $\mathcal{O}_X$-môđun $\mathcal{F}$ có tính chất sau. Mỗi điểm có một lân cận mở $U$ với một dãy khớp
$$ \mathcal{O}_U^{(J)} \longrightarrow \mathcal{O}_U^{(I)} \longrightarrow \mathcal{F}|_U \longrightarrow 0 $$ {#eq:qcoh-presentation}
với các tập $I$ và $J$ nào đó, hữu hạn hay vô hạn.
:::

::: lean def:qcoh-quasi-coherent
:::

Một bó tự do địa phương là tựa mạch lạc, với $J = \varnothing$. Trên $\operatorname{Spec} A$, bó $\widetilde{M}$ là tựa mạch lạc: áp dụng @prop:qcoh-tilde-rules cho các phần tử sinh và các hệ thức của $M$.

Còn có bó nào khác trên một lược đồ afin không? Trước hết ta xét trường hợp mà cách trình bày được cho trên toàn không gian.

::: lemma lem:qcoh-presented (Một cách trình bày toàn cục) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \operatorname{Spec} A$, và cho $\mathcal{O}_X^{(J)} \to \mathcal{O}_X^{(I)} \to \mathcal{F} \to 0$ là khớp. Khi đó $\mathcal{F} \cong \widetilde{M}$ với một $A$-môđun $M$.
:::

::: proof
Bó $\mathcal{O}_X^{(I)}$ liên kết với môđun $A^{(I)}$. Vậy theo @prop:qcoh-tilde-functor, ánh xạ thứ nhất đến từ một ánh xạ tuyến tính $u : A^{(J)} \to A^{(I)}$. Gọi $M$ là đối hạt nhân của $u$. Theo phần 1 của @prop:qcoh-tilde-rules, bó $\widetilde{M}$ là đối hạt nhân của ánh xạ thứ nhất.
:::

Định nghĩa chỉ cho một cách trình bày như vậy ở gần mỗi điểm. Bổ đề tiếp theo chuyển sang toàn không gian.

::: lemma lem:qcoh-affine-extension (Các lát cắt trên một tập mở cơ bản) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \operatorname{Spec} A$, cho $\mathcal{F}$ là một bó tựa mạch lạc trên $X$, và $f \in A$.

1. Cho $s \in \Gamma(X, \mathcal{F})$ với $s|_{D(f)} = 0$. Khi đó $f^n s = 0$ với một $n \ge 0$ nào đó.
2. Cho $t \in \Gamma(D(f), \mathcal{F})$. Khi đó với một $n \ge 0$ nào đó, lát cắt $f^n t$ là thu hẹp của một lát cắt của $\mathcal{F}$ trên $X$.
:::

::: proof
Mỗi điểm có một lân cận $D(g)$ nằm trong một tập $U$ như trong @eq:qcoh-presentation. Vì $X$ là tựa compact, hữu hạn tập trong số đó, $D(g_1), \dots, D(g_r)$, phủ $X$. Theo @lem:qcoh-presented cho vành $A_{g_i}$, có một $A_{g_i}$-môđun $M_i$ sao cho $\mathcal{F}|_{D(g_i)}$ là bó của $M_i$. Vậy $\Gamma(D(g_i), \mathcal{F}) = M_i$ và $\Gamma(D(fg_i), \mathcal{F}) = (M_i)_f$.

1. Thu hẹp $s_i \in M_i$ của $s$ trở thành $0$ trong $(M_i)_f$. Vậy $f^{n_i} s_i = 0$ với một $n_i$ nào đó. Lấy $n$ là số lớn nhất trong $r$ số $n_i$. Khi đó $f^n s$ là $0$ trên mọi $D(g_i)$, nên nó là $0$.
2. Thu hẹp của $t$ lên $D(fg_i)$ là một phân thức trong $(M_i)_f$. Vậy với một $n$ chung, có các $m_i \in M_i$ với $m_i|_{D(fg_i)} = f^n t|_{D(fg_i)}$. Các lát cắt $m_i$ và $m_j$ có thể khác nhau trên $D(g_i g_j)$, nhưng hiệu của chúng là $0$ trên $D(f g_i g_j)$. Phần 1, áp dụng cho lược đồ afin $D(g_ig_j)$, cho ta một số $r_{ij}$ với $f^{r_{ij}}(m_i - m_j) = 0$ trên $D(g_ig_j)$. Gọi $r$ là số $r_{ij}$ lớn nhất. Khi đó các lát cắt $f^r m_i$ dán thành một lát cắt trên $X$. Thu hẹp của nó lên $D(f)$ là $f^{n + r} t$.
:::

::: theorem thm:qcoh-affine (Các bó tựa mạch lạc trên các lược đồ afin)
1. Cho $X = \operatorname{Spec} A$, và cho $\mathcal{F}$ là tựa mạch lạc trên $X$. Với $M = \Gamma(X, \mathcal{F})$, cấu xạ chính tắc $\widetilde{M} \to \mathcal{F}$ là một đẳng cấu.
2. Hàm tử $M \mapsto \widetilde{M}$ là một [[equivalence-of-categories|tương đương]] giữa các $A$-môđun và các bó tựa mạch lạc trên $\operatorname{Spec} A$. Hàm tử $\mathcal{F} \mapsto \Gamma(X, \mathcal{F})$ là nghịch đảo của nó.
3. Một $\mathcal{O}_X$-môđun $\mathcal{F}$ trên một lược đồ $X$ là tựa mạch lạc đúng khi với mỗi tập mở afin $U$ và mỗi $f \in \mathcal{O}_X(U)$, ánh xạ chính tắc $\Gamma(U, \mathcal{F})_f \to \Gamma(U_f, \mathcal{F})$ là song ánh.
:::

::: proof
1. Cấu xạ chính tắc ứng với ánh xạ đồng nhất của $M$ trong @eq:qcoh-tilde-hom. Trên $D(f)$ nó là ánh xạ $M_f \to \Gamma(D(f), \mathcal{F})$, $m/f^n \mapsto f^{-n}m|_{D(f)}$. Theo @lem:qcoh-affine-extension, ánh xạ này là đơn ánh và toàn ánh. Các tập $D(f)$ là một cơ sở, nên cấu xạ là một đẳng cấu.
2. Hàm tử này đầy đủ và trung thành theo @prop:qcoh-tilde-functor. Theo phần 1, mỗi bó tựa mạch lạc đẳng cấu với một bó $\widetilde{M}$ với $M = \Gamma(X, \mathcal{F})$.
3. Nếu $\mathcal{F}$ là tựa mạch lạc thì $\mathcal{F}|_U$ cũng vậy, và phần 1 cho điều kiện này. Ngược lại, điều kiện này nói rằng $\widetilde{M} \to \mathcal{F}|_U$ với $M = \Gamma(U, \mathcal{F})$ là song ánh trên mọi $D(f)$. Vậy $\mathcal{F}|_U \cong \widetilde{M}$ là tựa mạch lạc với mỗi $U$ afin.
:::

::: lean thm:qcoh-affine
:::

Vậy một tính chất mà ta biết cho các môđun là một tính chất của các bó tựa mạch lạc trên các lược đồ afin. Công dụng đầu tiên là ở đó, việc lấy các lát cắt toàn cục bảo toàn tính khớp.

::: corollary cor:qcoh-sections-exact (Các lát cắt trên một tập mở afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là một dãy khớp các bó tựa mạch lạc trên một lược đồ $X$, và $U$ là một tập mở afin. Khi đó
$$ 0 \to \Gamma(U, \mathcal{F}') \to \Gamma(U, \mathcal{F}) \to \Gamma(U, \mathcal{F}'') \to 0 $$ {#eq:qcoh-sections-exact}
là khớp.
:::

::: proof
Trên $U$, dãy này liên kết với dãy các môđun các lát cắt. Theo phần 1 của @prop:qcoh-tilde-rules, hoặc cả hai đều khớp, hoặc cả hai đều không khớp.
:::

Trên một tập mở không afin, ánh xạ cuối cùng không nhất thiết là toàn ánh. Ta thấy điều này trên $\mathbb{P}^1$ trong các câu hỏi của @sec:qcoh-proj.

## Một bó không tựa mạch lạc

::: example ex:qcoh-dvr (Các môđun trên hai điểm)
Cho $A$ là một vành định giá rời rạc với trường các thương $K$ và phần tử đơn trị hóa $\pi$. Khi đó $X = \operatorname{Spec} A$ có các tập mở $\varnothing$, $\{\eta\} = D(\pi)$ và $X$. Vậy một $\mathcal{O}_X$-môđun gồm một $A$-môđun $M = \mathcal{F}(X)$, một không gian vectơ $V = \mathcal{F}(\{\eta\})$ trên $K$, và một ánh xạ $A$-tuyến tính $\rho : M \to V$. Mọi bộ ba như vậy đều là một bó, vì một phủ của $X$ chứa chính $X$. Theo phần 3 của @thm:qcoh-affine, nó là tựa mạch lạc đúng khi $\rho$ cho một đẳng cấu $M_\pi = M \otimes_A K \to V$.

Vậy $(A, K)$ với phép bao hàm là bó cấu trúc, và $(K, K)$ là $\widetilde{K}$. Bộ ba $(A, 0)$ không phải là tựa mạch lạc, và $(0, K)$ cũng không. Đó là hai cách vi phạm kết luận của @lem:qcoh-affine-extension. Trong $(A, 0)$ lát cắt $1$ triệt tiêu trên $D(\pi)$, nhưng không $\pi^n \cdot 1$ nào là $0$. Trong $(0, K)$ không $\pi^n \cdot 1$ nào mở rộng được từ $D(\pi)$ lên $X$.
:::

::: check chk:qcoh-quasi-coherent
1. Với một vành định giá rời rạc $A$, mô tả hạt nhân và đối hạt nhân của cấu xạ $(0, K) \to (A, K)$ của @ex:qcoh-dvr bằng các bộ ba. Những bó nào trong số này là tựa mạch lạc?
2. Cho $X$ là hợp rời của $\operatorname{Spec} A$ và $\operatorname{Spec} B$. Một bó tựa mạch lạc trên $X$ là gì? So sánh với các môđun trên $A \times B$.
3. Bó hằng $\underline{\mathbb{Z}}$ trên $\operatorname{Spec}\mathbb{Z}$ có phải là một $\mathcal{O}$-môđun không? Bó $\underline{\mathbb{Q}}$ có phải là một bó tựa mạch lạc không?
4. Trong chứng minh của @lem:qcoh-affine-extension, việc hữu hạn tập $D(g_i)$ phủ $X$ được dùng ở đâu?
:::
