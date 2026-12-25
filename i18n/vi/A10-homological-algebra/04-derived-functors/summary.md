---
title: "Tóm tắt"
source: content/A10-homological-algebra/04-derived-functors/summary.md
source_hash: "d0eb3172"
translator: agent
reviewed_by: ""
---

- Các hàm tử dẫn xuất của một hàm tử khớp trái $F$ là $R^iF(A) = H^i(F(I))$ với một giải thức nội xạ $A \to I$ (@def:drvf-right). Chúng không phụ thuộc vào $I$, $R^0F = F$, và chúng là $0$ trên các vật nội xạ ở các bậc dương (@prop:drvf-independent).
- Một dãy khớp ngắn cho một dãy khớp dài tự nhiên với $\delta\colon R^iF(C) \to R^{i+1}F(A)$ (@thm:drvf-long-exact).
- Một $\delta$-hàm tử xóa được ở các bậc dương là phổ dụng (@thm:drvf-universal). Vậy hai lý thuyết có một dãy khớp dài, trùng nhau ở bậc $0$ và đều xóa được, là một.
- Một giải thức gồm các vật $F$-acyclic tính $R^iF$ (@thm:drvf-acyclic). Các vật acyclic ở giữa một dãy khớp dịch chuyển bậc (@prop:drvf-shifting).
- Với một tháp các môđun, $R^1\lim$ là đối hạt nhân của $\Delta$, và $R^i\lim = 0$ với $i \geq 2$ (@thm:drvf-lim). Nó là $0$ dưới điều kiện Mittag-Leffler (@prop:drvf-mittag-leffler). Với phép nhân với $p$ trên $\mathbb{Z}$, nó là $\mathbb{Z}_p/\mathbb{Z}$.
- Đối đồng điều của một giới hạn các phức với các ánh xạ toàn ánh nằm giữa $R^1\lim H^{i-1}$ và $\lim H^i$ (@thm:drvf-milnor).
- $H^i(X, \mathcal{F})$ là hàm tử dẫn xuất của các lát cắt toàn cục. Một lớp bậc dương là $0$ gần mỗi điểm (@prop:drvf-locally-zero). Các bó nhão là acyclic (@thm:drvf-flasque).
- Hai tập mở, hoặc hai tập đóng, phủ $X$ cho một dãy Mayer-Vietoris (@thm:drvf-mayer-vietoris, @prop:drvf-mayer-vietoris-closed).
- Với một bó hằng, một khoảng không có đối đồng điều ở các bậc dương (@thm:drvf-interval), và đường tròn có $H^1(S^1, A) \cong A$ (@prop:drvf-circle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R^iF$ | hàm tử dẫn xuất phải bậc $i$ của một hàm tử khớp trái $F$ | @sec:drvf-derived |
| $L_iF$ | hàm tử dẫn xuất trái bậc $i$ của một hàm tử khớp phải $F$ | @sec:drvf-derived |
| $R^1\lim M_n$ | hàm tử dẫn xuất thứ nhất của giới hạn của một tháp các môđun | @sec:drvf-lim |
| $\Gamma(X, \mathcal{F})$ | nhóm các lát cắt toàn cục của một bó trên một không gian $X$ | @sec:drvf-sheaf |
| $\mathcal{F}\vert_Y$ | ảnh ngược của một bó trên một không gian $X$ theo phép nhúng của một không gian con $Y$ | @sec:drvf-sheaf |
| $H^i(X, \mathcal{F})$ | đối đồng điều của một không gian với giá trị trong một bó | @sec:drvf-sheaf |
