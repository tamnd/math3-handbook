---
title: "Tóm tắt"
source: content/N15-several-complex-variables/02-hartogs-extension/summary.md
source_hash: "fe0a7a14"
translator: agent
reviewed_by: ""
---

- Với $n \ge 2$, một hàm trên một hình Hartogs thác triển được lên toàn bộ đa đĩa, nhờ tích phân Cauchy trên các đường tròn theo một biến (@thm:hart-figure). Vậy không có điểm kỳ dị cô lập, không có không điểm cô lập và không có lỗ trong vỏ cầu (@cor:hart-isolated).
- Một hàm chỉnh hình trên một miền Reinhardt có một chuỗi Laurent hội tụ chuẩn tắc trên các tập con compact (@thm:hart-laurent).
- Miền hội tụ của một chuỗi lũy thừa là một miền đầy đủ và lồi lôgarit (@prop:hart-log-convex). Nếu một miền Reinhardt cắt mọi mặt phẳng $z_j = 0$, thì các hàm trên miền này thác triển được lên miền nhỏ nhất thuộc loại đó (@thm:hart-reinhardt).
- Biến đổi Cauchy giải $\frac{\partial u}{\partial \bar z} = f$ trong mặt phẳng (@prop:hart-transform). Nghiệm này có giá compact khi và chỉ khi mọi mômen của $f$ đều bằng 0 (@cor:hart-moments).
- Với $n \ge 2$, phương trình $\bar\partial u = f$ có một nghiệm với giá compact mỗi khi $f$ có giá compact và $\bar\partial f = 0$ (@thm:hart-compact).
- Vậy một lỗ compact $K$ được lấp kín nếu $n \ge 2$ và $\Omega \setminus K$ liên thông (@thm:hart-extension).
- Một hàm bị chặn ở gần một tập không điểm thì thác triển được qua tập đó (@thm:hart-riemann). Một tập không điểm không chia cắt miền (@cor:hart-connected). Qua một tập có đối chiều hai, mỗi hàm đều thác triển được (@prop:hart-codim2).
- Trên một đa đĩa, mỗi dạng trơn $\bar\partial$-đóng kiểu $(p, q)$ với $q \ge 1$ đều khớp (@thm:hart-dolbeault, @cor:hart-polydisc). Trên $\mathbb{C}^2 \setminus \{0\}$, điều này sai (@prop:hart-punctured).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H$ | hình Hartogs, hoặc dạng tổng quát của hình này | @sec:hart-figure |
| $\lvert \Omega \rvert$ | các điểm $(\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ với $z \in \Omega$ | @sec:hart-reinhardt |
| $\lvert \Omega \rvert^*$ | các điểm của $\lvert \Omega \rvert$ không có tọa độ nào bằng 0 | @sec:hart-reinhardt |
| $T_\rho$ | hình xuyến có tâm 0 và các bán kính $\rho_j > 0$ | @sec:hart-reinhardt |
| $c_\nu$ | hệ số Laurent ứng với $\nu \in \mathbb{Z}^n$ | @sec:hart-reinhardt |
| $\log \lvert \Omega \rvert$ | các lôgarit của các điểm của $\lvert \Omega \rvert^*$ | @sec:hart-reinhardt |
| $\hat\Omega$ | miền Reinhardt đầy đủ, lồi lôgarit nhỏ nhất chứa $\Omega$ | @sec:hart-reinhardt |
| $m_j$ | mômen $\int \zeta^j f \, d\lambda$ | @sec:hart-pompeiu |
| $\operatorname{supp} f$ | giá của một hàm hoặc của một dạng | @sec:hart-compact |
