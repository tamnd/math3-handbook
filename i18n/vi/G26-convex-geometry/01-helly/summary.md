---
title: "Tóm tắt"
source: content/G26-convex-geometry/01-helly/summary.md
source_hash: "edf4dd73"
translator: agent
reviewed_by: ""
---

- Bao lồi $\operatorname{conv} A$ là tập các tổ hợp lồi của các điểm của $A$. Một tập lồi khác rỗng có phần trong tương đối khác rỗng (@prop:cvxh-combinations, @prop:cvxh-relative-interior).
- Một điểm của $\operatorname{conv} A$ cần nhiều nhất $\dim \operatorname{aff} A + 1$ điểm của $A$, và bao lồi của một tập compact là tập compact (@thm:cvxh-caratheodory, @cor:cvxh-hull-compact).
- Mọi bộ $n + 2$ điểm đều có một phân hoạch Radon. Nếu $n + 1$ tập bất kỳ trong hữu hạn tập lồi có điểm chung, thì tất cả các tập có điểm chung (@thm:cvxh-radon, @thm:cvxh-helly).
- Định lý Helly cho điểm trung tâm, hình cầu của Jung, đường thẳng chung của các đoạn thẳng và định lý Kirchberger (@sec:cvxh-uses).
- Các tập lồi rời nhau có thể tách được, và tách ngặt được nếu một tập là compact và tập kia là tập đóng (@thm:cvxh-separation, @thm:cvxh-support).
- Một tập lồi compact là bao lồi của các điểm cực biên của nó (@thm:cvxh-minkowski).
- Định lý Carathéodory tô màu cho định lý Tverberg với $(r - 1)(n + 1) + 1$ điểm (@thm:cvxh-colourful, @thm:cvxh-tverberg).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{conv} A$ | bao lồi của $A$ | @sec:cvxh-hulls |
| $\operatorname{aff} A$ | bao afin của $A$ | @sec:cvxh-hulls |
| $\dim A$ | số chiều của bao afin của $A$ | @sec:cvxh-hulls |
| $\operatorname{relint} A$ | phần trong tương đối của $A$ | @sec:cvxh-hulls |
| $\operatorname{int} A$, $\overline{A}$ | phần trong và bao đóng của $A$ | @sec:cvxh-hulls |
| $\operatorname{pos} A$ | các tổ hợp không âm của các điểm của $A$ | @sec:cvxh-caratheodory |
| $\operatorname{diam} A$ | đường kính của $A$ | @sec:cvxh-uses |
| $\langle x, y \rangle$, $\lvert x \rvert$ | tích vô hướng và chuẩn | phần mở đầu |
| $\operatorname{ext} K$ | các điểm cực biên của $K$ | @sec:cvxh-extreme |
| $y \otimes w$ | ma trận có các phần tử $y_k w_l$ | @sec:cvxh-tverberg |
