---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/01-sub-gaussian/summary.md
source_hash: "3ce4dcb2"
translator: agent
reviewed_by: ""
---

- Chuẩn dưới Gauss $\lVert X \rVert_{\psi_2}$ là số $s$ nhỏ nhất thỏa mãn $\mathbb{E}\exp(X^2/s^2) \le 2$ (@def:sgv-psi2). Một cận cho chuẩn này tương đương với một đuôi $2e^{-t^2/K^2}$, với các mômen $\lVert X \rVert_{L^p} \le K\sqrt{p}$ và, khi kỳ vọng bằng 0, với $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ (@thm:sgv-equivalence).
- Chuẩn này bằng $\sqrt{8/3}$ với một biến Gauss chuẩn tắc và không quá $M/\sqrt{\log 2}$ nếu $|X| \le M$. Quy tâm làm mất không quá một nhân tử 2 (@prop:sgv-norm).
- Với các số hạng độc lập có kỳ vọng 0, bình phương của các chuẩn cộng với nhau, sai khác một nhân tử $\frac{16}{3}$ (@prop:sgv-sum). Đuôi của tổng không vượt quá $2\exp(-t^2/(4\sum_i K_i^2))$ (@thm:sgv-hoeffding), và mọi chuẩn $L^p$ của tổng so sánh được với $|a|$ (@thm:sgv-khinchin).
- Chuẩn dưới mũ gắn với các đuôi $e^{-t/K}$ (@def:sgv-psi1), và với bình phương và tích của các biến dưới Gauss (@lem:sgv-product). Khi đó cận $e^{K^2\lambda^2}$ chỉ đúng với $|\lambda| \le \frac{1}{K}$ (@prop:sgv-psi1).
- Bất đẳng thức Bernstein có hai chế độ: $e^{-t^2/(4V)}$ cho đến $t = 2V/M$, và $e^{-t/(2M)}$ sau đó (@thm:sgv-bernstein). Với các số hạng bị chặn, bất đẳng thức này dùng phương sai (@thm:sgv-bernstein-bounded).
- Bất đẳng thức Bennett (@thm:sgv-bennett) cho số mũ đúng với phân phối Poisson (@prop:sgv-poisson). Các bậc trong $G(n, p)$ gần như bằng nhau nếu bậc trung bình lớn so với $\log n$ (@prop:sgv-degrees).
- Kỳ vọng của biến lớn nhất trong $N$ biến không vượt quá $\sigma\sqrt{2\log N}$ mà không cần tính độc lập (@prop:sgv-maximum), và không vượt quá $K\,\psi^{-1}(N)$ với một chuẩn Orlicz (@prop:sgv-orlicz-maximum).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert X \rVert_{\psi_2}$ | chuẩn dưới Gauss của $X$ | @sec:sgv-psi2 |
| $C$, $c$ | một hằng số tuyệt đối lớn và một hằng số tuyệt đối nhỏ | @sec:sgv-psi2 |
| $\varepsilon$ | khi có chỉ số, các dấu ngẫu nhiên độc lập | @sec:sgv-examples |
| $g$ | một biến Gauss chuẩn tắc | @sec:sgv-examples |
| $\lVert X \rVert_{\psi_1}$ | chuẩn dưới mũ của $X$ | @sec:sgv-psi1 |
| $G(n, p)$ | đồ thị ngẫu nhiên trên $n$ đỉnh trong đó mỗi cạnh có mặt với xác suất $p$ | @sec:sgv-bennett |
| $\lVert X \rVert_\psi$ | chuẩn Orlicz của $X$ ứng với hàm $\psi$ | @sec:sgv-maxima |
