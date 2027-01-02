---
title: "Hai phân phối mục tiêu, hai tốc độ"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/01-drmc-opening.md
source_hash: "e06e33cf"
translator: agent
reviewed_by: ""
---

Chạy Metropolis bước ngẫu nhiên (@def:mhgs-random-walk-metropolis) trên $\mathbb{R}$ với mật độ bước đều trên $[-1, 1]$, cho hai phân phối mục tiêu: mật độ chuẩn tắc và mật độ Cauchy
$$ \pi(x) = \frac{1}{\pi (1 + x^2)} . $$
Trong chương này chữ $\pi$ là phân phối mục tiêu, và số $3.14159\ldots$ chỉ xuất hiện trong các mật độ chuẩn và Cauchy và trong đuôi của chúng. Cả hai xích đều có phân phối mục tiêu của mình là một phân phối bất biến (@thm:mhgs-detailed-balance), và theo @sec:mhgs-proposals, cả hai đều hội tụ theo biến phân toàn phần từ mọi điểm xuất phát. Câu hỏi của chương này là nhanh đến mức nào.

Chương trình trong `examples/C13/drift` cho $10^4$ xích độc lập xuất phát tại $x_0 = 3$ và cho tất cả cùng đi từng bước một. Sau $n$ bước, nó xếp $10^4$ điểm vào $20$ ô, mỗi ô có khối lượng $1/20$ dưới $\pi$, và nó tính
$$ \hat d_n = \frac12 \sum_{j=1}^{20} \Bigl| \hat p_j - \frac{1}{20} \Bigr| , $$
trong đó $\hat p_j$ là tỉ lệ các xích nằm trong ô $j$. Nếu $\hat p_j$ là khối lượng chính xác của ô $j$ dưới $P^n(x_0, \cdot)$, thì đây sẽ là [[total-variation-distance|khoảng cách biến phân toàn phần]] giữa hai phân phối theo ô, và số này không vượt quá $d_{TV}(P^n(x_0, \cdot), \pi)$. Các hạt giống là $(2026, 81)$ cho phân phối mục tiêu chuẩn và $(2026, 82)$ cho phân phối mục tiêu Cauchy.

| Số bước $n$ | $0$ | $10$ | $20$ | $30$ | $40$ | $50$ | $100$ | $200$ | $400$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chuẩn | $0.950$ | $0.447$ | $0.145$ | $0.046$ | $0.021$ | $0.015$ | $0.018$ | $0.017$ | $0.018$ |
| Cauchy | $0.950$ | $0.531$ | $0.312$ | $0.207$ | $0.150$ | $0.119$ | $0.065$ | $0.046$ | $0.032$ |

@fig:drmc-opening vẽ bảng này. Ước lượng không thể xuống dưới mức nhiễu của $10^4$ lần rút. Với $10^4$ lần rút chính xác từ $\pi$, cùng thống kê đó có trung bình $0.0173$, tính từ $1000$ mẫu với hạt giống $(2026, 83)$. Các xích với phân phối chuẩn chạm mức sàn này sau khoảng $50$ bước. Từ $n = 10$ đến $n = 30$, ước lượng giảm khoảng $1.75$ lần sau mỗi $5$ bước, một sự giảm hình học. Các xích với phân phối Cauchy vẫn còn ở xa phía trên mức sàn sau $400$ bước, và từ $n = 100$ đến $n = 400$ ước lượng chỉ giảm $2$ lần.

Đuôi của phân phối giải thích sự khác biệt này. Một bước của xích có độ dài không quá $1$, nên sau $n$ bước từ $x_0 = 3$ không xích nào nằm ngoài $[-3 - n, 3 + n]$. Dưới phân phối Cauchy, $\pi(|x| > t) = (2/\pi) \arctan(1/t)$; số này bằng $0.0318$ với $t = 20$ và chỉ giảm như $2/(\pi t)$. Vậy xích cần khoảng $t$ bước để đặt đúng khối lượng ra ngoài $t$, và khoảng cách sau $n$ bước ít nhất cũng cỡ $1/n$ (@exr:drmc-cauchy). Đuôi của phân phối chuẩn mỏng đến mức cận này không nói lên điều gì.

Một tốc độ hình học đòi hỏi nhiều hơn tính tối giản. Xích phải quay về nhanh từ nơi xa, và một khi đã quay về, nó phải quên nơi nó xuất phát. Tính chất thứ nhất là một điều kiện trôi: một hàm $V$ lớn ở xa và giảm theo trung bình dưới tác dụng của xích (@sec:drmc-drift). Tính chất thứ hai là một điều kiện chặn dưới trên một tập mức của $V$, như trong Chương 6. Định lý Harris (@sec:drmc-harris) kết hợp hai điều kiện thành một phép co và cho một tốc độ tường minh. Các Mục 8.4 và 8.5 kiểm tra hai điều kiện cho các xích đếm được và cho các xích Metropolis. Các Mục 8.6 đến 8.8 biến tốc độ này thành một định lý giới hạn trung tâm cho các trung bình $\frac1n \sum_{k<n} f(X_k)$, và Mục 8.9 ước lượng phương sai của nó từ một quỹ đạo.

::: check chk:drmc-opening

1. Vì sao $\hat d_n$ không phải là một ước lượng không chệch của $d_{TV}(P^n(x_0, \cdot), \pi)$? Hãy nêu hai lý do.
2. Với phân phối mục tiêu Cauchy, hãy tính khối lượng $\pi(|x| > 403)$, và so sánh nó với $\hat d_{400}$.
3. Tại $n = 0$, mọi xích đều nằm trong một ô. Hãy kiểm tra rằng $\hat d_0 = 0.95$.
:::
