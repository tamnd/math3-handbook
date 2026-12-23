---
title: "Tóm tắt"
source: content/G12-lie-groups/08-maximal-tori/summary.md
source_hash: "cf37e41c"
translator: agent
reviewed_by: ""
---

- Mỗi phép quay liên hợp trong $SO(m)$ với một ma trận $R(\theta_1, \dots, \theta_n)$ (@prop:mtor-angles).
- Các lũy thừa của $t$ trù mật trong xuyến khi và chỉ khi $1, x_1, \dots, x_r$ độc lập trên $\mathbb{Q}$ (@thm:mtor-kronecker).
- Các xuyến cực đại ứng với các đại số con abel cực đại (@prop:mtor-maximal). $W = N(T)/T$ hữu hạn (@prop:mtor-weyl-finite).
- Cho $G$ compact và liên thông. Ánh xạ $q(gT, t) = gtg^{-1}$ có bậc $|W|$. Vậy mỗi phần tử nằm trong một xuyến cực đại, mọi xuyến cực đại liên hợp với nhau (@thm:mtor-conjugacy), và $\exp$ là toàn ánh.
- Tâm hóa tử của một xuyến luôn liên thông (@thm:mtor-centralizer). Hai phần tử của $T$ liên hợp trong nhóm thì liên hợp với nhau bởi một phần tử của $W$ (@prop:mtor-conjugate-in-t), và $T/W$ là không gian các lớp.
- Mỗi nghiệm $\alpha$ cho một đồng cấu $\varphi_\alpha \colon SU(2) \to G$, một đối nghiệm $\alpha^\vee$ và một phép phản xạ $s_\alpha \in W$ (@thm:mtor-su2-root).
- $W$ được sinh bởi các phép phản xạ, và $|W|$ là số các buồng (@thm:mtor-weyl-roots). @prop:mtor-classical có bảng của các nhóm cổ điển.
- Các phần tử kỳ dị tạo thành một tập có đối chiều ít nhất $3$ (@prop:mtor-singular-codimension).
- Không gian null của $\operatorname{ad} X$ với một $X$ ngẫu nhiên là một đại số con abel cực đại (@prop:mtor-random).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R(\theta_1, \dots, \theta_n)$ | phép quay với các góc $\theta_j$ trong các mặt phẳng tọa độ | @sec:mtor-opening |
| $T$, $\mathfrak{t}$ | một xuyến cực đại và đại số Lie của nó | @sec:mtor-tori |
| $X_*(T)$, $X^*(T)$ | dàn các đối đặc trưng và dàn các trọng nguyên | @sec:mtor-tori |
| $e^\lambda$ | đồng cấu $T \to U(1)$ của trọng $\lambda$ | @sec:mtor-tori |
| $N(T)$, $W$ | chuẩn hóa tử của $T$, và nhóm Weyl $N(T)/T$ | @sec:mtor-weyl-group |
| $q$ | ánh xạ $(gT, t) \mapsto gtg^{-1}$ | @sec:mtor-conjugacy |
| $Z_G(S)$ | tâm hóa tử của $S$ trong $G$ | @sec:mtor-centralizers |
| $\Phi$, $\mathfrak{g}_\alpha$ | các nghiệm, và không gian nghiệm của $\alpha$ | @sec:mtor-roots |
| $\alpha^\vee$, $s_\alpha$ | đối nghiệm và phép phản xạ của $\alpha$ | @sec:mtor-roots |
| $\varphi_\alpha$, $n_\alpha$ | đồng cấu $SU(2) \to G$ của $\alpha$, và ảnh của $J$ | @sec:mtor-roots |
| $U_\alpha$, $K_\alpha$ | hạt nhân của $e^\alpha$ trong $T$, và tâm hóa tử của thành phần đơn vị của nó | @sec:mtor-classical |
