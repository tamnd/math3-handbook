---
title: Tóm tắt
source: content/P3-probability-theory/11-martingale-convergence/summary.md
source_hash: "cffceade"
translator: agent
reviewed_by: ""
---

- Bình Pólya có tỉ lệ bi đỏ là một martingale, và tỉ lệ này hội tụ trên mỗi lần chạy về một giới hạn ngẫu nhiên có phân phối beta (@prop:mconv-polya).
- Một quỹ đạo không hội tụ thì cắt qua một khoảng có các đầu mút hữu tỉ vô hạn lần. Bất đẳng thức lần vượt lên chặn kỳ vọng của số lần vượt lên của một martingale dưới (@thm:mconv-upcrossing).
- Một martingale dưới bị chặn trong $L^1$ hội tụ hầu chắc chắn về một giới hạn khả tích (@thm:mconv-doob), và mỗi martingale trên không âm cũng vậy (@prop:mconv-supermartingale). Sự hội tụ không nhất thiết xảy ra trong $L^1$ (@prop:mconv-not-l1). Một quá trình phân nhánh với $m \le 1$ và $p_1 < 1$ thì tuyệt chủng, và $Z_n / m^n$ hội tụ (@prop:mconv-branching).
- Với một martingale, tính khả tích đều, sự hội tụ trong $L^1$ và việc được đóng bởi một biến khả tích là tương đương (@thm:mconv-ui). Bị chặn trong $L^p$ với $p > 1$ cho sự hội tụ trong $L^p$ (@prop:mconv-lp). Định lý dừng tùy chọn đúng khi martingale dừng khả tích đều (@prop:mconv-ui-stopping).
- $\mathbb{E}[X \mid \mathcal{F}_n] \to \mathbb{E}[X \mid \mathcal{F}_\infty]$ hầu chắc chắn và trong $L^1$ (@thm:mconv-levy-upward). Các trung bình nhị phân của một hàm khả tích hội tụ về hàm đó (@prop:mconv-dyadic), và $\mathbb{P}(A \mid \mathcal{F}_n) \to 1_A$ (@prop:mconv-levy-01), kết quả này chứa luật 0-1 Kolmogorov.
- Một martingale ngược hội tụ mà không cần điều kiện nào (@thm:mconv-backward), và điều này cho luật mạnh với các biến độc lập cùng phân phối có kỳ vọng hữu hạn, cả trong $L^1$ (@prop:mconv-slln).
- Một tích các thừa số độc lập không âm có kỳ vọng $1$ hoặc khả tích đều hoặc dần về $0$, tùy theo tích các kỳ vọng của các căn bậc hai (@thm:mconv-kakutani). Vậy hai phân phối tích với các thừa số tương đương thì hoặc tương đương hoặc kỳ dị (@prop:mconv-kakutani-measures), và các hàm mật độ là giới hạn của các tỉ số trên các phân hoạch hữu hạn (@prop:mconv-radon-nikodym).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $R_n$ | số bi đỏ trong bình Pólya | @sec:mconv-polya |
| $B_n$ | số bi xanh trong bình Pólya | @sec:mconv-zero-one |
| $M_n$ | tỉ lệ bi đỏ trong bình Pólya | @sec:mconv-polya |
| $\beta_{r,b}$ | mật độ beta với các tham số $r$ và $b$ | @sec:mconv-polya |
| $\Theta$ | độ lệch ngẫu nhiên có phân phối $\beta_{r,b}$ | @sec:mconv-polya |
| $U_n[a, b]$ | số lần vượt lên của $[a, b]$ đến thời điểm $n$ | @sec:mconv-upcrossings |
| $\sigma_j$, $\tau_j$ | các thời điểm lượt giao dịch thứ $j$ bắt đầu và kết thúc | @sec:mconv-upcrossings |
| $H_k$, $(H \cdot X)_n$ | lượng nắm giữ tại thời điểm $k$ và lợi nhuận của các lượt giao dịch | @sec:mconv-upcrossings |
| $X_\infty$ | giới hạn hầu chắc chắn của một martingale | @sec:mconv-doob |
| $\mathcal{F}_\infty$ | σ-đại số $\sigma\big(\bigcup_n \mathcal{F}_n\big)$ | @sec:mconv-levy-upward |
| $\mathcal{G}_n$ | một dãy giảm các σ-đại số | @sec:mconv-backward |
| $\mathcal{G}_\infty$ | giao của các σ-đại số $\mathcal{G}_n$ | @sec:mconv-backward |
| $\mathcal{D}_n$ | σ-đại số của các khoảng nhị phân độ dài $2^{-n}$ | @sec:mconv-levy-upward |
| $Z_n$, $m$ | kích thước của một quá trình phân nhánh và số con trung bình | @sec:mconv-doob |
| $W_n$ | quá trình phân nhánh chuẩn hóa $Z_n / m^n$ | @sec:mconv-doob |
| $L_n$ | tỉ số hợp lý của $n$ tọa độ đầu tiên | @sec:mconv-likelihood |
| $\xi_k$ | các thừa số độc lập $\ge 0$ có kỳ vọng $1$, như $g_k(X_k)$ | @sec:mconv-likelihood |
| $\rho_k$ | kỳ vọng $\mathbb{E}\sqrt{\xi_k}$, hay $\int \sqrt{g_k} \, d\mu_k$ | @sec:mconv-likelihood |
