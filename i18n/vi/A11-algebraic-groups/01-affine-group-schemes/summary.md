---
title: "Tóm tắt"
source: content/A11-algebraic-groups/01-affine-group-schemes/summary.md
source_hash: "c3bbe194"
translator: agent
reviewed_by: ""
---

- Các nhóm cổ điển, $\mu_n$, $\alpha_p$ và các nhóm hằng có các đại số Hopf của @prop:agsc-examples.
- Các hạt nhân là các lược đồ nhóm con đóng (@prop:agsc-kernel). Các hạt nhân Frobenius có một điểm duy nhất trên mọi trường, và $\dim \mathcal{O}(\mathrm{GL}_{n,(r)}) = p^{rn^2}$ (@prop:agsc-frobenius-kernel).
- Các biểu diễn nhúng vào các tổng trực tiếp của các bản sao của biểu diễn chính quy (@prop:agsc-regular), và các lược đồ nhóm con đóng là các nhóm con ổn định (@prop:agsc-stabilizer).
- $\operatorname{Lie}(G) = \ker(G(k[\varepsilon]) \to G(k))$ là không gian các phép suy dẫn vào $k_e$, là $(I/I^2)^*$, và là không gian các phép suy dẫn bất biến trái; $\operatorname{Lie}(\mathrm{GL}_n) = \mathfrak{gl}_n$ (@thm:agsc-lie-algebra).
- $\dim \operatorname{Lie}(G) \geq \dim \mathcal{O}(G)$, và dấu bằng xảy ra khi và chỉ khi $G$ trơn (@prop:agsc-smooth); trong đặc số $0$ mọi $G$ đều trơn (@thm:agsc-cartier).
- Trên $k = \overline{k}$, các lược đồ nhóm trơn là các nhóm đại số afin (@thm:agsc-points), và $G_{\mathrm{red}}(k) = G(k)$ (@prop:agsc-reduced).
- $\operatorname{Lie}(G_{(r)}) = \operatorname{Lie}(G)$ (@prop:agsc-frobenius-lie). Các nhóm $\mu_p$, $\alpha_p$, $\mathbb{Z}/p$ đôi một không đẳng cấu (@prop:agsc-order-p); đối ngẫu Cartier hoán đổi $\mu_n$ và $\mathbb{Z}/n$ và giữ cố định $\alpha_p$ (@prop:agsc-cartier-duality).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}(G)$ | đại số Hopf của $G$ | @sec:agsc-examples |
| $\mathbb{G}_a$, $\mathbb{G}_m$ | nhóm cộng tính và nhóm nhân tính | @sec:agsc-examples |
| $\mu_n$ | nhóm các căn bậc $n$ của đơn vị | @sec:agsc-examples |
| $\alpha_p$ | nhóm $R \mapsto \{ r : r^p = 0 \}$ | @sec:agsc-examples |
| $I$, $I_G$ | iđêan bổ sung của $\mathcal{O}(G)$ | @sec:agsc-subgroups |
| $F_G$ | cấu xạ Frobenius của $G = G_0 \otimes k$ | @sec:agsc-subgroups |
| $G_{(r)}$ | hạt nhân Frobenius thứ $r$ | @sec:agsc-subgroups |
| $\rho_g$ | phép tịnh tiến phải bởi $g$ | @sec:agsc-representations |
| $k[\varepsilon]$ | vành $k[x]/(x^2)$ các số đối ngẫu, với lớp $\varepsilon$ của $x$, nên $\varepsilon^2 = 0$ | @sec:agsc-lie-algebra |
| $k_e$ | môđun $k$ với $f \cdot c = f(e)c$ | @sec:agsc-lie-algebra |
| $\operatorname{Lie}(G)$ | đại số Lie của $G$ | @sec:agsc-lie-algebra |
| $X_D$ | phép suy dẫn bất biến trái $(\mathrm{id} \otimes D) \circ \Delta$ | @sec:agsc-lie-algebra |
| $G_{\mathrm{red}}$ | lược đồ nhóm con rút gọn | @sec:agsc-varieties |
| $G^D$ | đối ngẫu Cartier | @sec:agsc-finite |
