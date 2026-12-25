---
title: "Tóm tắt"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/summary.md
source_hash: "49125b18"
translator: agent
reviewed_by: ""
---

- Một ràng buộc holonom là một phương trình $\mathbf{g}(\mathbf{x}) = \mathbf{c}$ tại một giá trị chính quy. Các vị trí lập thành một đa tạp $Q$, và các tọa độ suy rộng là các bản đồ của nó (@def:lagm-configuration-space, @def:lagm-generalized-coordinates).
- Một ràng buộc lý tưởng không sinh công trên các dịch chuyển ảo. Điều này đúng khi và chỉ khi $m\mathbf{x}'' - \mathbf{F}$ vuông góc với $Q$ (@thm:lagm-dalembert). Các nhân tử cho lực đó (@prop:lagm-constraint-force).
- Với $L = T - U$ nguyên lý trở thành các phương trình Lagrange @eq:lagm-lagrange, một phương trình cho mỗi tọa độ (@prop:lagm-lagrange-equations).
- Một Lagrangian là một hàm trên $TQ$. Các phương trình có cùng dạng trong mọi bản đồ (@thm:lagm-coordinate-free). Nếu $W$ khả nghịch, chúng là một trường vectơ trên $TQ$ (@prop:lagm-second-order-field).
- Hàm năng lượng là hằng số khi $L$ không phụ thuộc vào $t$ (@thm:lagm-energy). Nó là $T + U$ với một hệ tự nhiên.
- Một hệ quy chiếu quay thêm lực Coriolis và lực ly tâm (@prop:lagm-rotating-frame). Hạt cườm trên một vòng rời điểm thấp nhất khi $\Omega^2 > g/R$ (@prop:lagm-hoop).
- Một số hạng $e\,\mathbf{A} \cdot \mathbf{v}$ cho lực từ (@prop:lagm-lorentz). Một số hạng $df/dt$ không cho lực nào (@prop:lagm-gauge).
- Năng lượng và phần dư kiểm tra một chuyển động được tính (@alg:lagm-double-pendulum, @alg:lagm-residual). Chúng không loại bỏ sự phụ thuộc nhạy cảm của con lắc kép.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q$, $q = (q^i)$ | không gian cấu hình và các tọa độ của nó | @sec:lagm-opening |
| $\mathbf{X}$ | vị trí như một hàm của các tọa độ | @sec:lagm-opening |
| $\mathbf{F}$, $\mathbf{R}$ | lực đã biết và lực ràng buộc | @sec:lagm-dalembert |
| $T$, $U(q)$, $L$ | động năng, thế năng và Lagrangian | @sec:lagm-equations |
| $W$, $Z$ | ma trận các đạo hàm cấp hai theo $v$, và trường trên $TQ$ | @sec:lagm-tq |
| $E$ | hàm năng lượng | @sec:lagm-energy |
| $\Omega$, $\boldsymbol{\Omega}$ | tốc độ quay, và vectơ của nó | @sec:lagm-rotating |
| $\mathbf{A}$, $\phi$, $e$ | thế vectơ, thế điện và điện tích | @sec:lagm-magnetic |
