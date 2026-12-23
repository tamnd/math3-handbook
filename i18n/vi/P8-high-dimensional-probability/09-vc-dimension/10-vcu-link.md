---
title: "Hàm phân phối thực nghiệm trong P2"
source: content/P8-high-dimensional-probability/09-vc-dimension/10-vcu-link.md
source_hash: "08ecd8cb"
translator: agent
reviewed_by: ""
---

## Các nửa đường thẳng, với hằng số tốt nhất {#sec:vcu-p2-link link=P2}

P2 Chương 1 nghiên cứu [[empirical-distribution-function|hàm phân phối thực nghiệm]] $F_n$ của một mẫu từ một phân phối trên đường thẳng. Theo ngôn ngữ của chương này, $F_n(x) - F(x)$ là sai số của [[empirical-measure|độ đo thực nghiệm]] trên nửa đường thẳng $(-\infty, x]$. Vậy @thm:desc-glivenko-cantelli là luật đều cho một lớp có [[vc-dimension|số chiều VC]] bằng $1$, và P2 dùng $n$ cho cỡ $N$ của mẫu.

Với lớp này, P2 phát biểu một kết quả mạnh hơn, không kèm chứng minh: sai số lớn nhất lớn hơn $t$ với xác suất không vượt quá $2e^{-2Nt^2}$ (@thm:desc-dkw). Tích phân của đuôi này trên $t > 0$ cho
$$ \mathbb{E} \sup_{x} \lvert F_N(x) - F(x) \rvert \le \int_0^\infty 2 e^{-2Nt^2} \, dt = \sqrt{\frac{\pi}{2N}} . $$ {#eq:vcu-dkw-mean}
Với $N = 100$, số này là $0.125$, còn @thm:vcu-uniform với $\Pi(N) = N + 1$ cho $0.652$. Nhân tử $\sqrt{\log N}$ là cái giá của một phương pháp chỉ biết số các tập.
