---
title: "Biểu diễn là môđun"
source: content/A8-representations-of-finite-groups/01-representations-modules/04-rgal-modules.md
source_hash: "78a7323d"
translator: agent
reviewed_by: ""
---

A6 đã chỉ ra rằng một môđun trên đại số nhóm $k[G]$ là một không gian vectơ cùng với một tác động tuyến tính của $G$ (A6, @prop:lmod-group-action). Vì vậy mỗi khái niệm của mục trước có một tên gọi trong ngôn ngữ môđun, và các định lý của A6 áp dụng được cho các biểu diễn.

::: theorem thm:rgal-modules (Biểu diễn và môđun)
Cho $G$ là một nhóm hữu hạn và $k$ là một trường.

1. Một biểu diễn $(V, \rho)$ của $G$ trên $k$ chính là một $k[G]$-môđun trái $V$, với $\bigl(\sum_g a_g g\bigr)v = \sum_g a_g \rho(g)v$.
2. Các ánh xạ đan xen $V \to W$ là các đồng cấu $k[G]$-môđun, và các biểu diễn tương đương là các môđun đẳng cấu.
3. Các biểu diễn con của $V$ là các môđun con, và các biểu diễn bất khả quy là các môđun đơn.
4. Biểu diễn chính quy chính là môđun $k[G]$.
:::

::: proof
Phần 1 là A6, @prop:lmod-group-action. Với phần 2, một đồng cấu môđun $f$ thỏa mãn $f(av) = af(v)$ với $a \in k$, nên nó tuyến tính, và $f(gv) = gf(v)$, nên nó là một ánh xạ đan xen. Ngược lại, một ánh xạ tuyến tính $f$ với $f\rho(g) = \sigma(g)f$ thỏa mãn $f\bigl(\sum a_g \rho(g)v\bigr) = \sum a_g \sigma(g)f(v)$. Một đẳng cấu môđun là một đồng cấu song ánh, tức là một phép tương đương. Với phần 3, một không gian con đóng dưới toàn bộ $k[G]$ đúng khi nó đóng dưới mỗi $\rho(g)$, vì mỗi phần tử của $k[G]$ là một tổ hợp tuyến tính của các $g$. Một môđun đơn là một môđun khác không và không có môđun con nào ngoài $0$ và chính nó, và đó là định nghĩa của một biểu diễn bất khả quy. Phần 4 đúng vì $\rho_{\mathrm{reg}}(g)$ là phép nhân trái với $g$ trong $k[G]$.
:::

::: lean thm:rgal-modules
:::

@fig:rgal-dictionary đặt hai ngôn ngữ cạnh nhau. Tổng trực tiếp cũng tương ứng: $\rho \oplus \sigma$ tác động trên $V \oplus W$ bằng các ma trận chéo khối, và đó là tổng trực tiếp của các môđun.

::: figure fig:rgal-dictionary {fig=a8-rgal-dictionary width=0.95}
Bộ từ điển của @thm:rgal-modules. Cột trái liệt kê các từ dành cho biểu diễn: biểu diễn, ánh xạ đan xen, tương đương, biểu diễn con, biểu diễn bất khả quy, tổng trực tiếp, biểu diễn chính quy. Cột phải liệt kê các từ dành cho $k[G]$-môđun: môđun, đồng cấu, đẳng cấu, môđun con, môđun đơn, tổng trực tiếp, môđun $k[G]$.
:::

## Bổ đề Schur

A6 đã chứng minh bổ đề Schur cho môđun (A6, @thm:ssm-schur). Theo bộ từ điển, bổ đề nói rằng một ánh xạ đan xen giữa hai biểu diễn bất khả quy hoặc bằng $0$ hoặc là một phép tương đương. Trên $\mathbb{C}$ bổ đề nói được nhiều hơn (A6, @prop:ssm-schur-closed): nếu $V$ bất khả quy thì mọi ánh xạ đan xen $f: V \to V$ là một vô hướng $\lambda I$. Đây là chứng minh ngắn. Ánh xạ $f$ có một trị riêng $\lambda$, vì $\mathbb{C}$ đóng đại số. Khi đó $f - \lambda I$ là một ánh xạ đan xen có hạt nhân khác không, và hạt nhân này là một biểu diễn con, nên hạt nhân bằng $V$ và $f = \lambda I$.

::: theorem thm:rgal-abelian-degree-one (Nhóm abel)
Cho $G$ là một nhóm abel hữu hạn. Mọi biểu diễn bất khả quy của $G$ trên $\mathbb{C}$ có bậc $1$.
:::

::: proof
Cho $V$ bất khả quy và $h \in G$. Vì $hg = gh$ với mọi $g$, ánh xạ $\rho(h)$ thỏa mãn $\rho(h)\rho(g) = \rho(g)\rho(h)$, nên nó là một ánh xạ đan xen $V \to V$. Theo bổ đề Schur, $\rho(h)$ là một vô hướng. Vậy mọi không gian con của $V$ là một biểu diễn con, và vì $V$ bất khả quy nên $\dim V = 1$.
:::

::: lean thm:rgal-abelian-degree-one
:::

Cùng lập luận ấy áp dụng cho tâm $Z(G)$ cho ta một sự kiện đúng với mọi nhóm.

::: corollary cor:rgal-center-scalar (Tâm tác động bằng vô hướng)
Cho $V$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$. Mỗi phần tử $z$ của tâm $Z(G)$ tác động trên $V$ như một vô hướng.
:::

::: proof
Vì $z$ giao hoán với mọi $g$, ánh xạ $\rho(z)$ là một ánh xạ đan xen $V \to V$, và bổ đề Schur cho thấy nó là một vô hướng.
:::

::: lean cor:rgal-center-scalar
:::

Trong $Q_8$ phần tử $-1$ nằm ở tâm, và nó tác động như $-I$ trong biểu diễn bậc $2$. Trong $D_4$ phần tử $r^2$ nằm ở tâm, và nó tác động như $-I$ trên hình vuông. Cả hai biểu diễn đều bất khả quy trên $\mathbb{C}$ (@exr:rgal-q8-check và @sec:rgal-small).

Trường đóng vai trò quan trọng. Phép quay một góc $120^\circ$ cho một biểu diễn của $C_3$ trên $\mathbb{R}^2$. Biểu diễn này bất khả quy trên $\mathbb{R}$, vì phép quay không có vectơ riêng thực, và nó có bậc $2$. Phép quay giao hoán với toàn bộ nhóm, nhưng nó không là một vô hướng. Trên $\mathbb{R}$ không có trị riêng nào để bắt đầu chứng minh bổ đề Schur. Trên $\mathbb{C}$ mặt phẳng tách thành hai đường thẳng, trên đó phần tử sinh tác động bằng $\omega$ và bằng $\omega^2$.

::: check chk:rgal-modules
1. Cho $V$ là một $k[G]$-môđun. Chứng minh rằng $v \mapsto (\sum_g g)v$ là một ánh xạ đan xen $V \to V$.
2. $Z(S_3)$ có tác động bằng vô hướng trên mặt phẳng của tam giác không? $Z(S_3)$ là gì?
3. Tìm một cơ sở của $\mathbb{C}^2$ trong đó phép quay một góc $90^\circ$ là chéo.
:::
