---
title: Tóm tắt
source: content/P3-probability-theory/02-expectation-integral/summary.md
source_hash: "bb01eb1e"
translator: agent
reviewed_by: ""
---

- Kỳ vọng là tích phân theo xác suất, $\mathbb{E}[X] = \int_\Omega X \, d\mathbb{P}$, nên các định lý của N6 áp dụng được cho nó. Một kỳ vọng có thể được tính trên không gian mẫu hoặc theo phân phối, $\mathbb{E}[g(X)] = \int g \, d\mu_X$ (@thm:pexp-change-variables). Chứng minh đi theo quy trình chuẩn: hàm chỉ thị, hàm đơn giản, giới hạn đơn điệu, rồi phần dương và phần âm.
- Bất đẳng thức Markov chặn một đuôi bằng một kỳ vọng, và với một hàm $\varphi$ nó cho bất đẳng thức Chebyshev và cận Chernoff. Các bất đẳng thức Jensen và Hölder đúng với mọi xác suất. Bất đẳng thức Lyapunov nói rằng $(\mathbb{E}|X|^p)^{1/p}$ không giảm theo $p$ (@prop:pexp-lyapunov).
- Công thức đuôi $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt$ đúng với mọi $X \ge 0$, nhờ định lý Tonelli.
- Định lý hội tụ đơn điệu, bổ đề Fatou và định lý hội tụ bị trội cho phép đổi chỗ giới hạn và kỳ vọng. Định lý hội tụ đơn điệu cho đẳng thức Wald với các số hạng không âm, mà không cần điều kiện mômen nào cho $N$ (@prop:pexp-random-sum).
- Khối lượng thoát đi trong giới hạn là $\lim_K \limsup_n \mathbb{E}[(X_n - K)^+]$ (@prop:pexp-escape). Với các gai $n \, \mathbf{1}\{U < 1/n\}$, nó bằng $1$.
- Một họ là khả tích đều khi $\sup_i \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}] \to 0$ khi $K \to \infty$. Một cách tương đương, họ đó bị chặn trong $L^1$ và liên tục tuyệt đối đều (@prop:pexp-ui-forms). Một chặn trong $L^p$ với một $p > 1$ nào đó, hoặc một biến khả tích chặn tất cả các biến, là đủ (@prop:pexp-bounded-lp-ui). Tiêu chuẩn de la Vallée Poussin cho điều kiện chính xác, với một hàm $G$ có $G(x)/x \to \infty$ (@thm:pexp-vallee-poussin).
- Mô phỏng các kỳ vọng đuôi có thể kiểm tra tính khả tích đều, nhưng nó không nhìn thấy được một đuôi nặng.
- Định lý Vitali: nếu $X_n \to X$ theo xác suất thì $X_n \to X$ trong $L^1$ khi và chỉ khi $(X_n)$ khả tích đều (@thm:pexp-vitali). Bổ đề Scheffé: với các biến không âm, hoặc với các hàm mật độ, hội tụ hầu khắp nơi cùng với hội tụ của các kỳ vọng cho hội tụ trong $L^1$, và với các hàm mật độ thì cho hội tụ theo biến phân toàn phần (@prop:pexp-scheffe).
- Bốn kiểu hội tụ tạo thành một sơ đồ (@thm:pexp-modes): hội tụ hầu chắc chắn và hội tụ trong $L^p$ đều kéo theo hội tụ theo xác suất, và hội tụ theo xác suất kéo theo hội tụ theo phân phối. Các gai, dãy máy chữ và phép lật cho thấy không có mũi tên nào khác đúng. Hội tụ theo xác suất cho hội tụ hầu chắc chắn dọc theo một dãy con (@prop:pexp-subsequence), và nó đến từ khoảng cách $\mathbb{E}[\min(|X - Y|, 1)]$ (@prop:pexp-metric-probability).
- Một hàm mật độ $Z \ge 0$ với $\mathbb{E}[Z] = 1$ xác định một xác suất mới $\mathbb{Q}(A) = \mathbb{E}[Z \mathbf{1}_A]$, với $\mathbb{E}_\mathbb{Q}[Y] = \mathbb{E}[YZ]$ (@prop:pexp-change-law). Phép nghiêng mũ $Z = e^{\theta X}/M(\theta)$ dời kỳ vọng của $X$ tới $M'(\theta)/M(\theta)$; Chương 8 dùng nó cho các biến cố hiếm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{E}[X]$ | kỳ vọng, tức là tích phân $\int_\Omega X \, d\mathbb{P}$ | @sec:pexp-two-ways |
| $\mathbf{1}_A$ | hàm chỉ thị của biến cố $A$ | @sec:pexp-two-ways |
| $L^p$ | các biến ngẫu nhiên $X$ với $\mathbb{E}\lvert X \rvert^p < \infty$ | @sec:pexp-modes |
| $x^+$ | phần dương $\max(x, 0)$ | @sec:pexp-two-ways |
| $\mathbb{Q}$ | một xác suất có mật độ $Z$ đối với $\mathbb{P}$ | @sec:pexp-change-measure |
| $d\mathbb{Q}/d\mathbb{P}$ | mật độ của $\mathbb{Q}$ đối với $\mathbb{P}$ | @sec:pexp-change-measure |
| $\mathbb{E}_\mathbb{Q}$ | kỳ vọng dưới $\mathbb{Q}$ | @sec:pexp-change-measure |
| $M(\theta)$ | hàm sinh mômen $\mathbb{E}[e^{\theta X}]$ | @sec:pexp-change-measure |
