---
title: "Tóm tắt"
source: content/G13-schemes/12-functor-of-points/summary.md
source_hash: "a55b1169"
translator: agent
reviewed_by: ""
---

- Một lược đồ $X$ là hàm tử $T \mapsto X(T)$, và các ánh xạ tự nhiên giữa các hàm tử như vậy là các cấu xạ. Các điểm với giá trị trong các vành là đủ (@thm:fop-rings), nhưng các điểm trên các trường thì không đủ (@pit:fop-fields).
- Hàm tử của một lược đồ là một bó Zariski (@prop:fop-sheaf). Một bó Zariski có một phủ gồm các hàm tử con mở biểu diễn được thì đến từ một lược đồ (@thm:fop-representable).
- Một $T$-điểm của $\mathbb{P}^n$ là một thương của $\mathcal{O}_T^{n + 1}$ và là một phân thớ đường. Một $T$-điểm của $\operatorname{Gr}(r, n)$ là một bó con của $\mathcal{O}_T^n$ và là hạng tử trực tiếp địa phương hạng $r$. Lược đồ Grassmann trơn và riêng trên $\mathbb{Z}$, có số chiều tương đối $r(n - r)$ (@thm:fop-grassmannian).
- Các vectơ tiếp xúc là các điểm trên $k[\varepsilon]$. Với một lược đồ, chúng tạo thành đối ngẫu của $\mathfrak{m}/\mathfrak{m}^2$ (@prop:fop-tangent), và với lược đồ Grassmann, chúng tạo thành không gian $\operatorname{Hom}_k(W, V/W)$ (@prop:fop-tangent-grassmannian).
- Một lược đồ nhóm có một nhóm $G(T)$ với mỗi $T$ (@def:fop-group-scheme). Trong đặc số $p$, các lược đồ $\mu_p$ và $\alpha_p$ có một điểm và không trơn. Trong đặc số $0$ điều này không xảy ra (@thm:fop-cartier).
- Các họ gồm $n$ điểm trên một đường thẳng là các đa thức monic bậc $n$ (@prop:fop-points-on-line). Các lược đồ con đóng của các lược đồ xạ ảnh có một lược đồ Hilbert (@thm:fop-hilbert). Hàm tử $T \mapsto \operatorname{Pic}(X_T)$ không phải là một bó (@prop:fop-pic).
- Một không gian moduli mịn mang một họ phổ dụng. Các tự đẳng cấu của các đối tượng có thể khiến nó không tồn tại (@ex:fop-no-moduli).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h_X$ | hàm tử $T \mapsto X(T)$ | @sec:fop-yoneda |
| $\operatorname{Gr}(r, n)$ | lược đồ Grassmann trên $\mathbb{Z}$ | @sec:fop-grassmannian |
| $p_I$ | tọa độ Plücker của tập chỉ số $I$ | @sec:fop-grassmannian |
| $\mathbb{P}(\mathcal{E})$ | phân thớ xạ ảnh của các thương khả nghịch của $\mathcal{E}$ | @sec:fop-grassmannian |
| $T_xF$ | không gian tiếp xúc của hàm tử $F$ tại $x \in F(k)$ | @sec:fop-tangent |
| $\mathbb{G}_a$, $\mathbb{G}_m$ | lược đồ nhóm cộng và lược đồ nhóm nhân | @sec:fop-groups |
| $\operatorname{GL}_n$ | lược đồ nhóm của các ma trận khả nghịch | @sec:fop-groups |
| $\mu_n$ | lược đồ các căn bậc $n$ của đơn vị | @sec:fop-groups |
| $\alpha_p$ | hạt nhân của ánh xạ Frobenius của $\mathbb{G}_a$, khi $p = 0$ | @sec:fop-groups |
| $\operatorname{Hilb}^P$ | phần của lược đồ Hilbert ứng với đa thức $P$ | @sec:fop-moduli |
