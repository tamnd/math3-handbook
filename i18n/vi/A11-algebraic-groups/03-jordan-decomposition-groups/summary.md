---
title: "Tóm tắt"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/summary.md
source_hash: "13f19e99"
translator: agent
reviewed_by: ""
---

- Một toán tử hữu hạn địa phương $\sigma$ trên một không gian có số chiều bất kỳ có một phân tích Jordan duy nhất $\sigma = \sigma_s + \sigma_n$, và với $\sigma$ song ánh còn có $\sigma = \sigma_s\sigma_u$. Các ánh xạ tuyến tính đan xen hai toán tử như vậy thì đan xen các phần của chúng, và các không gian con bất biến giữ các phần (@lem:jdgr-locally-finite). Các phần của một tự đẳng cấu đại số là các tự đẳng cấu đại số, và các phần của một phép suy dẫn là các phép suy dẫn (@lem:jdgr-algebra-auto).
- Mỗi $g \in G$ có duy nhất các phần $g_s$ và $g_u$ trong $G$ với $g = g_sg_u = g_ug_s$. Các phần này đến từ các phần của phép tịnh tiến phải $\rho_g$ trên $k[G]$, mỗi biểu diễn hữu tỉ đưa chúng đến các phần của ảnh của $g$, và mỗi đồng cấu giữ chúng. Trong một nhóm con đóng của $\mathrm{GL}_n$, các phần này là các phần của ma trận (@thm:jdgr-jordan).
- Một phần tử là nửa đơn khi $g = g_s$ và lũy đơn khi $g = g_u$ (@def:jdgr-semisimple-unipotent). Đại số Lie có dạng cộng $X = X_s + X_n$, và các vi phân giữ dạng này (@prop:jdgr-lie).
- Định lý Burnside: trên một trường đóng đại số, một đại số con của $\operatorname{End}(V)$ không có không gian con bất biến nào khác $0$ và $V$ là cả $\operatorname{End}(V)$ (@lem:jdgr-burnside).
- Định lý Kolchin: một nhóm các toán tử lũy đơn giữ cố định một vectơ khác không và một cờ đầy đủ, nên nhóm đó liên hợp với một nhóm con của $U_n$. Một nhóm lũy đơn giữ cố định một vectơ khác không trong mỗi đối môđun (@thm:jdgr-kolchin). Vậy các nhóm lũy đơn là lũy linh (@cor:jdgr-unipotent-nilpotent).
- Các toán tử giao hoán với nhau có một cơ sở chung trong đó mọi toán tử đều tam giác trên và các phần nửa đơn của chúng là ma trận đường chéo (@lem:jdgr-common-basis). Với một nhóm giao hoán, các ánh xạ $g \mapsto g_s$ và $g \mapsto g_u$ là các đồng cấu, $G_s$ và $G_u$ là các nhóm con đóng, và $G \cong G_s \times G_u$ (@prop:jdgr-commutative).
- Trong đặc số $0$, mỗi phần tử lũy đơn $u \neq e$ nằm trên đúng một bản sao $\varphi_u(\mathbb{G}_a)$ của $\mathbb{G}_a$ đi qua $u$, là bao đóng của các lũy thừa của $u$, cho bởi $t \mapsto \exp(t\log u)$. Vậy các nhóm lũy đơn là liên thông (@prop:jdgr-char-zero-unipotent).
- Trong đặc số $p$, một phần tử lũy đơn khi và chỉ khi cấp của nó là một lũy thừa của $p$, các đồng cấu từ $\mathbb{G}_a$ có các giá trị cấp $p$, và các nhóm hữu hạn $U_n(\mathbb{F}_q)$ lũy đơn và không liên thông (@prop:jdgr-char-p-unipotent).
- Tập $G_u$ đóng, nhưng $G_s$ không nhất thiết đóng: trong $\mathrm{GL}_n$ tập này trù mật và không đóng (@prop:jdgr-closed-sets). Trong $\mathrm{SL}_2$ mỗi thớ của vết chứa đúng một lớp đóng, là lớp của một phần tử nửa đơn, và lớp của $g$ đóng khi và chỉ khi $g$ nửa đơn (@prop:jdgr-sl2-classes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_\lambda$ | không gian riêng suy rộng của một toán tử hữu hạn địa phương ứng với trị riêng $\lambda$ | @sec:jdgr-linear |
| $\sigma_s$, $\sigma_n$, $\sigma_u$ | phần nửa đơn, phần lũy linh và phần lũy đơn của một toán tử hữu hạn địa phương $\sigma$ | @sec:jdgr-linear |
| $\rho_g$ | phép tịnh tiến phải $(\rho_gf)(x) = f(xg)$ của $k[G]$ | @sec:jdgr-jordan |
| $\lambda_h$ | phép tịnh tiến trái $(\lambda_hf)(x) = f(h^{-1}x)$ của $k[G]$ | @sec:jdgr-jordan |
| $g_s$, $g_u$ | phần nửa đơn và phần lũy đơn của một phần tử $g$ của một nhóm đại số | @sec:jdgr-jordan |
| $G_s$, $G_u$ | tập các phần tử nửa đơn và tập các phần tử lũy đơn của $G$ | @sec:jdgr-jordan |
| $X_s$, $X_n$ | phần nửa đơn và phần lũy linh của một phần tử $X$ của đại số Lie | @sec:jdgr-jordan |
| $\pi_s$, $\pi_u$ | các đồng cấu $g \mapsto g_s$ và $g \mapsto g_u$ của một nhóm giao hoán | @sec:jdgr-commutative |
| $\exp N$, $\log u$ | hàm mũ của một ma trận lũy linh và hàm lôgarit của một ma trận lũy đơn, trong đặc số $0$ | @sec:jdgr-characteristic |
| $\varphi_u$ | đồng cấu $\mathbb{G}_a \to G$ với $\varphi_u(1) = u$, cho một phần tử lũy đơn $u$ trong đặc số $0$ | @sec:jdgr-characteristic |
| $\mathcal{N}$ | tập các ma trận lũy linh cỡ $n \times n$ | @sec:jdgr-elements |
| $C(g)$ | lớp liên hợp của $g$ | @sec:jdgr-elements |
