---
title: "Tóm tắt"
source: content/D4-probabilistic-method/10-discrepancy/summary.md
source_hash: "fa608cc9"
translator: agent
reviewed_by: ""
---

- Độ lệch của một hệ tập là giá trị nhỏ nhất, trên mọi phép tô màu bằng $+1$ và $-1$, của tổng lớn nhất theo giá trị tuyệt đối trên các tập. Một phép tô màu ngẫu nhiên cho $\operatorname{disc}(\mathcal{S}) \le \sqrt{2 n \ln(2m)}$ với $m$ tập trên $n$ điểm.
- Các tập của một ma trận Hadamard cấp $n$ có cột đầu tiên toàn số một có độ lệch ít nhất $\sqrt{n}/2$. Với $n \ge 64$, $n$ tập ngẫu nhiên trên $n$ điểm có độ lệch lớn hơn $\sqrt{n}/8$ với xác suất ít nhất $1 - (3/4)^n$.
- Hai phép tô màu ở xa nhau trong cùng một hộp các tổng cho một phép tô màu một phần có các tổng nhỏ. Với $m \ge n$ tập, có một phép tô màu một phần tô màu ít nhất $n/10$ điểm, với mọi tổng nhỏ hơn $4 \sqrt{n \ln(2m/n)}$.
- Các vòng tô màu một phần cho $\operatorname{disc}(\mathcal{S}) < 120 \sqrt{n} + 78 \sqrt{n \ln(m/n)}$ với $m \ge n$ tập. Spencer chứng minh $6 \sqrt{n}$ cho $n$ tập, và cỡ $\sqrt{n}$ là tốt nhất có thể.
- Nếu mỗi điểm nằm trong không quá $t$ tập, phép tô màu thả nổi của Beck và Fiala cho $\operatorname{disc}(\mathcal{S}) \le 2t - 1$.
- Độ lệch tuyến tính không quá hai lần độ lệch di truyền. Hệ các cấp số cộng trong $[n]$ có độ lệch không quá $\sqrt{6 n \ln(2n)}$, và cỡ thật của nó là $n^{1/4}$.
- Bansal, rồi Lovett và Meka, tìm ra các thuật toán ngẫu nhiên thời gian đa thức đạt $O(\sqrt{n})$ cho $n$ tập trên $n$ điểm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi(S)$ | tổng các màu của các điểm của một tập $S$ dưới một phép tô màu | @sec:dsc-opening |
| $\operatorname{disc}(\mathcal{S})$ | độ lệch của một hệ tập | @sec:dsc-opening |
| $h(\alpha)$ | hàm entropy nhị phân $-\alpha \log_2 \alpha - (1 - \alpha) \log_2 (1 - \alpha)$ | @sec:dsc-partial |
| $\operatorname{herdisc}(\mathcal{S})$ | độ lệch di truyền của một hệ tập | @sec:dsc-hereditary |
| $\operatorname{lindisc}(\mathcal{S})$ | độ lệch tuyến tính của một hệ tập | @sec:dsc-hereditary |
