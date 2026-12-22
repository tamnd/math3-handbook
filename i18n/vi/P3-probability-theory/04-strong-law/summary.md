---
title: Tóm tắt
source: content/P3-probability-theory/04-strong-law/summary.md
source_hash: "93d57be1"
translator: agent
reviewed_by: ""
---

- Một chuỗi ngẫu nhiên $\sum_n X_n$ gồm các số hạng độc lập hội tụ với xác suất $0$ hoặc $1$. Luật mạnh quy về một chuỗi như vậy: nếu $\sum_k (X_k - \mu)/k$ hội tụ thì $S_n / n \to \mu$, theo bổ đề Kronecker (@lem:slaw-kronecker). Chuỗi $\sum_k \varepsilon_k / k$ hội tụ, và tổng của nó có phương sai $\pi^2/6$.
- Bất đẳng thức cực đại Kolmogorov chặn xác suất để một quỹ đạo các tổng riêng rời khỏi một dải bởi $\operatorname{Var}(S_n) / \lambda^2$ (@thm:slaw-maximal). Chứng minh dùng thời điểm thoát đầu tiên $\tau$, một thời điểm dừng. Bất đẳng thức Lévy so sánh giá trị lớn nhất với tổng cuối cùng khi các số hạng đối xứng (@prop:slaw-levy-inequality), và với các số hạng bị chặn có $\operatorname{Var}(S_n)$ lớn so với $(\lambda + c)^2$, quỹ đạo rời khỏi dải với xác suất cao (@lem:slaw-lower-maximal).
- Nếu $\sum_n \operatorname{Var}(X_n) < \infty$ với các số hạng độc lập quy tâm thì $\sum_n X_n$ hội tụ hầu chắc chắn (@thm:slaw-variance-series). Chuỗi $\sum_n \varepsilon_n a_n$ hội tụ khi và chỉ khi $\sum_n a_n^2 < \infty$ (@prop:slaw-rademacher).
- Định lý ba chuỗi Kolmogorov quyết định mọi chuỗi các số hạng độc lập: với $Y_n = X_n \mathbf{1}\{\lvert X_n \rvert \le c\}$, chuỗi hội tụ hầu chắc chắn khi và chỉ khi $\sum_n \mathbb{P}(\lvert X_n \rvert > c)$, $\sum_n \mathbb{E}[Y_n]$ và $\sum_n \operatorname{Var}(Y_n)$ hội tụ (@thm:slaw-three-series). Chiều cần của nó dùng phép đối xứng hóa và bất đẳng thức cực đại dưới.
- Luật mạnh Kolmogorov: nếu $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$ thì $(S_n - \mathbb{E}[S_n]) / n \to 0$ hầu chắc chắn (@thm:slaw-kolmogorov). Cùng với phép cắt cụt ở mức $n$, nó chứng minh luật mạnh cho các biến độc lập cùng phân phối có kỳ vọng hữu hạn (@prop:slaw-iid-truncation).
- Không thể bỏ giả thiết kỳ vọng hữu hạn: nếu $\mathbb{E}[\lvert X_1 \rvert] = \infty$ thì $\limsup_n \lvert S_n \rvert / n = \infty$ (@thm:slaw-converse), và các trung bình chạy của các biến Cauchy không bao giờ ổn định. Các biến không âm có kỳ vọng vô hạn có $S_n / n \to \infty$ (@prop:slaw-infinite-mean).
- Ứng dụng: số lần đổi mới có $N_t / t \to 1/\mu$ (@prop:slaw-renewal); hàm phân phối thực nghiệm hội tụ đều (@prop:slaw-glivenko-cantelli); lượng thông tin trên mỗi ký hiệu của một nguồn tiến tới entropy của nguồn, bằng $0.7219$ bit cho một bit lệch với $p = 0.2$.
- Luật lôgarit lặp cho cỡ chính xác của các dao động: $\limsup_n S_n / \sqrt{2 \sigma^2 n \log \log n} = 1$ (@prop:slaw-lil), được phát biểu ở đây và chứng minh trong P4.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_n$ | tổng riêng $X_1 + \cdots + X_n$ | @sec:slaw-random-series |
| $Y_n$ | biến cắt cụt $X_n \mathbf{1}\{\lvert X_n \rvert \le c\}$ | @sec:slaw-three-series |
| $\varepsilon_n$ | các dấu ngẫu nhiên độc lập, mỗi dấu bằng $1$ hoặc $-1$ với xác suất $\frac12$ | @sec:slaw-random-series |
| $N_t$ | số lần đổi mới tính đến thời điểm $t$ | @sec:slaw-uses |
| $F_n(x)$ | hàm phân phối thực nghiệm của $X_1, \ldots, X_n$ | @sec:slaw-uses |
