---
title: "Nhóm compact"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/07-tnfg-link-compact.md
source_hash: "412ce669"
translator: agent
reviewed_by: ""
---

## Liên kết: định lý Tannaka cho các nhóm compact {#sec:tnfg-g12-link link=G12}

Mục này là một mục liên kết với G12. Với một nhóm vô hạn, $\operatorname{Aut}^{\otimes}(\omega)$ có thể quá lớn. Điều kiện nào cho lại nhóm ban đầu?

Cho $G$ là một nhóm compact, và cho $\operatorname{Rep}(G)$ là phạm trù các biểu diễn liên tục của $G$ trên các không gian phức hữu hạn chiều. *Biểu diễn liên hợp* $\overline{V}$ có cùng các vectơ và cùng tác động của $G$, còn một số $z$ nhân trong $\overline{V}$ như $\overline{z}$ nhân trong $V$. Một ánh xạ tuyến tính $\theta_V \colon V \to V$ cũng là một ánh xạ tuyến tính $\overline{\theta_V} \colon \overline{V} \to \overline{V}$. Vậy họ của một phần tử của $G$ thỏa mãn thêm một đẳng thức:
$$ \theta_{\overline{V}} = \overline{\theta_V} . $$ {#eq:tnfg-conjugation}

::: example ex:tnfg-circle (Đường tròn)
Cho $G = U(1)$ là nhóm các số phức có giá trị tuyệt đối 1. Các biểu diễn bất khả quy của nhóm này là các đường thẳng $L_n$ mà trên đó $z$ tác động bởi $z^n$, với $n \in \mathbb{Z}$, và $L_m \otimes L_n \cong L_{m + n}$. Một tự đẳng cấu tensor $\theta$ của hàm tử quên là một số $t_n \neq 0$ trên mỗi $L_n$, với $t_{m + n} = t_m t_n$ và $t_0 = 1$. Vậy $t_n = t^n$ với $t = t_1$, và mỗi $t \in \mathbb{C}^\times$ đều xuất hiện. Do đó $\operatorname{Aut}^{\otimes}(\omega) = \mathbb{C}^\times$, và nhóm này lớn hơn $U(1)$. Liên hợp của $L_n$ là $L_{-n}$. Vậy @eq:tnfg-conjugation cho $L_1$ nói rằng $t^{-1} = \overline{t}$, do đó $\lvert t \rvert = 1$ và $t \in U(1)$.
:::

Định lý Tannaka nói điều tương tự cho mỗi nhóm compact $G$: một tự đẳng cấu tensor của hàm tử quên của $\operatorname{Rep}(G)$ thỏa mãn @eq:tnfg-conjugation là tác động của đúng một $g \in G$. Đây là @exr:pewe-tannaka của G12, với một chứng minh trong lời giải, và là Định lý 20 của [@joyalstreet1991b]. Phần tử này là duy nhất, vì các biểu diễn tách các điểm của $G$ theo phần 3 của @thm:pewe-peter-weyl.

::: check chk:tnfg-link-compact
1. Cho $\theta$ là một tự đẳng cấu tensor đối với $U(1)$, và $\theta$ bằng $1$ trên $L_2$. Các giá trị có thể có của $\theta$ trên $L_3$ là gì?
2. Đối với nhóm con $\mathbb{Z}/n$ của $U(1)$, nhóm $\operatorname{Aut}^{\otimes}(\omega)$ là nhóm con nào của $\mathbb{C}^\times$?
:::
