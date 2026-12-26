---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/11-metric-approximation/summary.md
source_hash: "1d89f181"
translator: agent
reviewed_by: ""
---

- $W(\psi)$ là tập các $\xi \in [0, 1)$ có vô hạn phân số tối giản ở khoảng cách nhỏ hơn $\frac{\psi(q)}q$ (@def:dmet-approximable). Độ đo của nó là $0$ nếu $\sum\psi(q)\frac{\varphi(q)}q$ hội tụ (@prop:dmet-convergence), và luôn là $0$ hoặc $1$ (@thm:dmet-gallagher).
- Các tập độc lập theo trung bình có giới hạn trên với độ đo dương (@lem:dmet-quasi-independence). Cùng với cận của các phần chồng nhau (@lem:dmet-overlap), điều này cho định lý Duffin-Schaeffer (@thm:dmet-duffin-schaeffer) và định lý Khinchin (@cor:dmet-khinchin).
- Với mọi $\psi$, độ đo là $1$ khi và chỉ khi $\sum\psi(q)\frac{\varphi(q)}q$ phân kỳ (@thm:dmet-koukoulopoulos-maynard, phát biểu mà không chứng minh).
- $W(\tau)$ có số chiều $\frac2\tau$ với $\tau \geq 2$ (@thm:dmet-jarnik-besicovitch).
- Các tập thắng của trò chơi Schmidt có số chiều $1$ (@thm:dmet-winning-dimension), và một số đếm được các tập thắng với cùng một $\alpha$ có điểm chung (@prop:dmet-winning-intersection). Các số xấp xỉ kém tạo thành một tập như vậy (@thm:dmet-bad-winning).
- Với các hệ dạng có $m \geq 2$ biến và một $\psi$ không tăng, tổng $\sum r^{m-1}\psi(r)^n$ quyết định (@thm:dmet-groshev).
- Giả thuyết Littlewood đúng bên ngoài một tập có số chiều $0$ (@thm:dmet-littlewood-exceptions, phát biểu mà không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W(\psi)$ | tập các số $\psi$-xấp xỉ được của $[0, 1)$ | @sec:dmet-opening |
| $\Phi(x)$ | tổng của $\varphi(n)$ với $n \leq x$ | @sec:dmet-opening |
| $\mathrm{Bad}$ | tập các số xấp xỉ kém | @sec:dmet-schmidt-game |
| $\mathrm{Bad}(i, j)$ | tập các cặp xấp xỉ kém với các trọng số $i$ và $j$ | @sec:dmet-littlewood |
