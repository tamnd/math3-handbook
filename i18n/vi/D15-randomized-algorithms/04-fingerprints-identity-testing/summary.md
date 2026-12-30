---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/summary.md
source_hash: "caeef726"
translator: agent
reviewed_by: ""
---

- Thuật toán Freivalds kiểm tra $AB = C$ cho các ma trận $n \times n$ bằng ba tích của một ma trận với một vectơ, $O(n^2)$ bước. Với $r$ phân phối đều trong $\{0, 1\}^n$, một $C$ sai qua được với xác suất nhiều nhất $\frac{1}{2}$, và $k$ lần chạy để lại nhiều nhất $2^{-k}$ (@thm:fing-freivalds).
- Một xâu $a$ gồm $n$ bit là đa thức $A(z) = \sum_i a_i z^{n-i}$. Hai xâu khác nhau khớp nhau tại một điểm ngẫu nhiên của $\mathbb{F}_p$ với xác suất nhiều nhất $(n - 1)/p$ (@prop:fing-poly-fingerprint).
- Dấu vân tay kiểm tra tính bằng nhau với một số nguyên tố $p \in (n^2, 2n^2]$ gửi $2\lceil \log_2 p \rceil + 1$ bit và chỉ sai trên các xâu không bằng nhau, với xác suất nhỏ hơn $\frac{1}{n}$. Mọi giao thức tất định cần $n + 1$ bit, theo tập đánh lừa gồm các cặp $(x, x)$ (@prop:fing-equality-lower).
- Một mạch số học cỡ $s$ tính một đa thức có bậc nhiều nhất $2^{s-1}$ (@sec:fing-pit). Giá trị của nó tại một điểm của $\{1, \dots, K\}^k$ có giá trị tuyệt đối nhiều nhất $K^{2^{s-1}}$.
- Kiểm tra đồng nhất thức đa thức hỏi một mạch có tính ra đa thức $0$ hay không (@def:fing-pit). Phép kiểm tra tại một điểm ngẫu nhiên của $\{1, \dots, 2^{s+1}\}^k$ theo môđun một số nguyên tố ngẫu nhiên có nhiều nhất $2s + 7$ bit sai với xác suất dưới $0.45$, và chỉ sai trên các mạch khác không (@prop:fing-circuit-test).
- Với $t \ge 1$, $\pi(2^t) \ge (2^t - t - 1)/t$ (@lem:fing-many-primes).
- Ma trận Edmonds của một đồ thị hai phía có $\det E(G) \ne 0$ khi và chỉ khi $G$ có một cặp ghép hoàn hảo, trên mọi trường (@prop:fing-edmonds). Các giá trị ngẫu nhiên từ $\mathbb{F}_p$ bỏ sót một cặp ghép với xác suất nhiều nhất $n/p$.
- Bổ đề cô lập: với các trọng số phân phối đều trong $\{1, \dots, N\}$ trên $m$ phần tử, mọi họ không rỗng có một tập duy nhất có trọng số nhỏ nhất với xác suất ít nhất $1 - m/N$ (@thm:fing-isolation). Với mỗi phần tử, chứng minh chặn xác suất để trọng số của nó rơi đúng vào ngưỡng $\alpha_x = \lambda_0 - \lambda_1$ của nó, tức là trọng số nhỏ nhất của một tập không chứa $x$ trừ đi trọng số nhỏ nhất của phần còn lại của một tập chứa $x$.
- Với $B_{ij} = 2^{w(ij)}$ và một cặp ghép duy nhất $M$ có trọng số nhỏ nhất $W$, $2^W$ là lũy thừa lớn nhất của $2$ là ước của $\det B$, và $u_i v_j \in M$ khi và chỉ khi $|\det B^{(ij)}| 2^{w(ij)}/2^W$ là số lẻ (@thm:fing-mvv-matching).
- Thuật toán RNC tìm cặp ghép, với các trọng số trong $\{1, \dots, 2m\}$, tìm được một cặp ghép hoàn hảo với xác suất ít nhất $\frac{1}{2}$ và không bao giờ cho đầu ra một cặp ghép sai (@alg:fing-mvv, @prop:fing-mvv-success).
- Tính đến ngày 2026-12-29, chưa biết thuật toán tất định nào chạy trong thời gian đa thức cho bài toán kiểm tra đồng nhất thức đa thức. Bài toán cặp ghép hoàn hảo trong đồ thị hai phía và trong đồ thị tổng quát thuộc quasi-NC. Một bản thảo năm 2026 tuyên bố rằng bài toán cặp ghép hoàn hảo trong đồ thị hai phía thuộc NC; với đồ thị tổng quát, điều này còn mở (@sec:fing-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A(z)$ | đa thức $\sum_i a_i z^{n-i}$ của một xâu $a$ gồm $n$ bit | @sec:fing-fingerprints |
| $\mathrm{EQ}(x, y)$ | $1$ nếu $x = y$ và $0$ nếu không | @sec:fing-fingerprints |
| $\pi(N)$ | số các số nguyên tố $p \le N$ | @sec:fing-pit |
| $s$ | cỡ của một mạch, tức là số cổng của nó | @sec:fing-pit |
| $E(G)$ | ma trận Edmonds của một đồ thị hai phía $G$ | @sec:fing-matching-test |
| $w(S)$ | trọng số $\sum_{x \in S} w(x)$ của một tập $S$ | @sec:fing-isolation |
| $\alpha_x$ | ngưỡng $\lambda_0 - \lambda_1$ của một phần tử $x$ trong bổ đề cô lập | @sec:fing-isolation |
| $B$ | ma trận với $B_{ij} = 2^{w(ij)}$ trên các cạnh | @sec:fing-mvv |
| $B^{(ij)}$ | $B$ bỏ đi hàng $i$ và cột $j$ | @sec:fing-mvv |
| $W$ | trọng số của cặp ghép hoàn hảo duy nhất có trọng số nhỏ nhất | @sec:fing-mvv |
