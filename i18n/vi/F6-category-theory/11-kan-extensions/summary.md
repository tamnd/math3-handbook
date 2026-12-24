---
title: Tóm tắt
source: content/F6-category-theory/11-kan-extensions/summary.md
source_hash: "fa2934b7"
translator: agent
reviewed_by: ""
---

- Với một nhóm con $H$ của $G$, phép thu hẹp các $G$-tập về các $H$-tập có liên hợp trái $X \mapsto G \times_H X$ và liên hợp phải $X \mapsto \operatorname{Hom}_H(G, X)$ (@thm:kan-induced). Chúng có $[G : H] \, |X|$ và $|X|^{[G : H]}$ phần tử (@prop:kan-counts).
- Một mở rộng Kan trái của $F$ dọc theo $K$ là một hàm tử $\operatorname{Lan}_K F$ cùng với một phép biến đổi phổ dụng $\eta \colon F \Rightarrow (\operatorname{Lan}_K F) K$ (@def:kan-left), và mở rộng Kan phải được định nghĩa đối ngẫu (@def:kan-right). Khi chúng tồn tại với mọi $F$, chúng là liên hợp trái và liên hợp phải của phép thu hẹp $K^\ast$ (@thm:kan-adjoint).
- Các đối giới hạn và các giới hạn là các mở rộng Kan dọc theo hàm tử tới $\mathsf{1}$ (@prop:kan-limits), và các $G$-tập cảm sinh là các mở rộng Kan dọc theo $\mathsf{B}H \to \mathsf{B}G$.
- Công thức theo điểm tính $(\operatorname{Lan}_K F)(d)$ như một đối giới hạn trên phạm trù dấu phẩy $(K \downarrow d)$, và $(\operatorname{Ran}_K F)(d)$ như một giới hạn trên $(d \downarrow K)$ (@thm:kan-pointwise). Vậy các mở rộng Kan vào một phạm trù đối đầy đủ tồn tại dọc theo các hàm tử từ một phạm trù nhỏ tới một phạm trù nhỏ địa phương, và $\eta$ là một đẳng cấu dọc theo một $K$ đầy đủ và trung thành.
- Nếu $F \dashv G$ thì $G \cong \operatorname{Lan}_F 1$ và $F \cong \operatorname{Ran}_G 1$ (@thm:kan-adjoints), và các liên hợp trái bảo toàn các mở rộng Kan trái (@prop:kan-preserve).
- Mỗi tiền bó là đối giới hạn của các tiền bó biểu diễn được $\mathsf{y}(c)$ trên phạm trù các phần tử của nó (@thm:kan-density). Một hàm tử $F$ từ một phạm trù nhỏ tới một phạm trù đối đầy đủ mở rộng dọc theo $\mathsf{y}$ thành một liên hợp trái, và đó là mở rộng duy nhất bảo toàn đối giới hạn (@thm:kan-yoneda-extension).
- Một đối mút $\int^{c} H(c, c)$ là một đối nêm phổ dụng (@def:kan-coend). Các lớp liên hợp của một nhóm và các tích cân bằng $A \times_H X$ là các đối mút, $\operatorname{Nat}(F, G)$ là một mút (@prop:kan-end-nat), và công thức theo điểm là một đối mút (@prop:kan-coend-formula).
- Gói `kan` tính Lan, Ran và các $G$-tập cảm sinh cho các phạm trù hữu hạn và các nhóm hữu hạn (@alg:kan-lan, @alg:kan-ran).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G \times_H X$ | $G$-tập cảm sinh của một $H$-tập $X$, các cặp $(g, x)$ lấy thương theo $(g h, x) \sim (g, h x)$ | @sec:kan-induced |
| $\operatorname{Hom}_H(G, X)$ | $G$-tập đối cảm sinh của một $H$-tập $X$, các ánh xạ $\varphi$ từ $G$ tới $X$ với $\varphi(h g) = h \varphi(g)$ | @sec:kan-induced |
| $\operatorname{Lan}_{K} F$ | mở rộng Kan trái của một hàm tử $F$ dọc theo một hàm tử $K$ | @sec:kan-definition |
| $\operatorname{Ran}_{K} F$ | mở rộng Kan phải của một hàm tử $F$ dọc theo một hàm tử $K$ | @sec:kan-definition |
| $K^\ast$ | phép thu hẹp dọc theo một hàm tử $K$, tức hàm tử $S \mapsto S K$ giữa các phạm trù hàm tử | @sec:kan-definition |
| $(K \downarrow d)$ | phạm trù dấu phẩy của các cặp $(c, a)$ với $a$ là một cấu xạ từ $K(c)$ tới $d$ | @sec:kan-pointwise |
| $(d \downarrow K)$ | phạm trù dấu phẩy của các cặp $(c, a)$ với $a$ là một cấu xạ từ $d$ tới $K(c)$ | @sec:kan-pointwise |
| $\int^{c} H(c, c)$ | đối mút của một hàm tử $H$ trên tích của phạm trù đối của $\mathcal{C}$ với $\mathcal{C}$ | @sec:kan-coends |
| $\int_{c} H(c, c)$ | mút của một hàm tử $H$ trên tích của phạm trù đối của $\mathcal{C}$ với $\mathcal{C}$ | @sec:kan-coends |
