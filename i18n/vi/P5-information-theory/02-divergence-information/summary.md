---
title: "Tóm tắt"
source: content/P5-information-theory/02-divergence-information/summary.md
source_hash: "74de6ffc"
translator: agent
reviewed_by: ""
---

- Độ phân kỳ $D(p \,\Vert\, q)$ là cái giá của niềm tin $q$ khi $p$ là phân phối đúng (@def:mutu-divergence). Độ phân kỳ không bao giờ âm, và chỉ bằng $0$ khi $p = q$ (@thm:mutu-nonnegative).
- Bất đẳng thức tổng lôgarit (@lem:mutu-log-sum) cho tính lồi (@thm:mutu-jointly-convex) và bất đẳng thức xử lý dữ liệu (@thm:mutu-divergence-processing).
- Thông tin $I(X; Y)$ là độ phân kỳ của phân phối đồng thời so với tích của các phân phối biên, và $I(X; Y) = H(X) - H(X \mid Y)$ (@prop:mutu-forms). Thông tin có một quy tắc dây chuyền (@thm:mutu-chain-rule), và một điều kiện có thể làm tăng hoặc làm giảm thông tin (@pit:mutu-condition).
- Nếu $X \to Y \to Z$, thì $I(X; Z) \le I(X; Y)$ (@thm:mutu-data-processing).
- Sau nhiễu đối xứng nhị phân, thông tin còn lại không vượt quá phần $(1 - 2p)^2$ của thông tin ban đầu, với một bit (@thm:mutu-contraction) và với các bit độc lập (@thm:mutu-contraction-many).
- Bất đẳng thức Pinsker là $D(p \,\Vert\, q) \ge \frac2{\ln 2} d_{TV}(p, q)^2$ (@thm:mutu-pinsker).
- Với $n$ mẫu và một sai số cố định dưới $p$, sai số nhỏ nhất dưới $q$ có số mũ $D(p \,\Vert\, q)$ (@thm:mutu-stein).
- Phân phối có entropy lớn nhất với các trung bình cho trước có dạng $2^{\sum \lambda_j f_j}/Z$ (@thm:mutu-max-entropy). Phân phối gần nhất trong một tập lồi đóng tồn tại, là duy nhất, và thỏa mãn @eq:mutu-pythagoras.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D(p \,\Vert\, q)$ | độ phân kỳ của $p$ so với $q$, nhận giá trị trong $[0, \infty]$ | @sec:mutu-divergence |
| $d(a \,\Vert\, b)$ | độ phân kỳ của hai đồng xu có các xác suất $a$ và $b$ | @sec:mutu-divergence |
| $I(X; Y)$, $I(X; Y \mid Z)$ | thông tin tương hỗ, và trung bình của nó dưới điều kiện $Z$ | @sec:mutu-information |
| $I(p, W)$ | thông tin giữa đầu vào và đầu ra của kênh $W$ | @sec:mutu-convexity |
| $X \to Y \to Z$ | một bộ ba Markov | @sec:mutu-data-processing |
| $\eta$ | số $(1 - 2p)^2$ ứng với nhiễu $p$ | @sec:mutu-contraction |
| $\beta_n(\varepsilon)$ | sai số nhỏ nhất dưới $q$ nếu sai số dưới $p$ không vượt quá $\varepsilon$ | @sec:mutu-testing |
| $\ell(x^n)$ | lôgarit của $p^n(x^n)/q^n(x^n)$ | @sec:mutu-testing |
| $p^*$ | phân phối có entropy lớn nhất, hoặc phân phối gần $q$ nhất | @sec:mutu-max-entropy |
