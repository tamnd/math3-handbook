---
title: "Cái giá của việc giảm sai số một nửa"
source: content/P7-mathematical-statistics/08-minimax-bounds/01-mnlb-opening.md
source_hash: "b67aaf12"
translator: agent
reviewed_by: ""
---

Lấy $n$ giá trị độc lập từ phân phối $N(0, 1)$. Sai số của trung bình mẫu là $E (\bar X - 0)^2 = \frac1n$. Vậy muốn giảm sai số một nửa, ta cần gấp đôi số dữ liệu.

Bây giờ giả sử ta không biết rằng phân phối này là phân phối chuẩn, và ta muốn tìm mật độ $f$ của nó. [[kernel-density-estimate|Ước lượng hạch]] $\hat f_h$ của P2 (@def:desc-kde) đặt một cái bướu nhỏ có độ rộng $h$ tại mỗi quan sát. Ta đo sai số của ước lượng này bằng sai số bình phương tích phân trung bình $E \int (\hat f_h - f)^2 \, dx$. Với hạch chuẩn và dữ liệu chuẩn, số này có công thức:
$$ \frac{1}{2 \sqrt\pi} \Big( \frac{1}{nh} + \frac{1 - \frac1n}{\sqrt{1 + h^2}} - \frac{2 \sqrt 2}{\sqrt{2 + h^2}} + 1 \Big) . $$ {#eq:mnlb-normal-mise}
Công thức này suy ra từ tích phân của tích các mật độ chuẩn (@chk:mnlb-opening). Bảng dưới đây lấy $h$ có sai số nhỏ nhất. Cột cuối ghi số quan sát cần có để đạt một nửa sai số đó.

| $n$ | Sai số của trung bình | $h$ tốt nhất | Sai số cho mật độ | Dữ liệu cho một nửa sai số đó |
| --- | --- | --- | --- | --- |
| $100$ | $0.01$ | $0.445$ | $0.00541$ | $267$ |
| $1000$ | $0.001$ | $0.272$ | $0.00103$ | $2527$ |
| $10000$ | $0.0001$ | $0.170$ | $0.000181$ | $24599$ |

Với mật độ, muốn giảm sai số một nửa, ta cần số dữ liệu gấp khoảng $2.5$ lần. Số lần này giảm chậm về giới hạn $2^{5/4} = 2.38$, vì sai số có cấp $n^{-4/5}$ (@fig:mnlb-price).

## Do phương pháp hay do bài toán?

Có thể một phương pháp khéo hơn sẽ có sai số cấp $\frac1n$. Ta cần một phát biểu về mọi phương pháp. Giả sử hai mật độ khác nhau $2s$ tại một điểm $x_0$, nhưng không kiểm định nào phân biệt được chúng từ $n$ quan sát. Khi đó không ước lượng nào của giá trị tại $x_0$ có thể gần giá trị thật dưới cả hai mật độ. Thật vậy, một ước lượng có sai số nhỏ sẽ cho ta một kiểm định phân biệt được chúng.

Vậy một cận cho mọi kiểm định, như trong Mục 4.9, cho một cận cho mọi ước lượng. Câu trả lời sẽ là: số mũ $\frac45$ thuộc về chính bài toán. Trên một lớp mật độ có một cận chung cho đạo hàm cấp hai, không phương pháp nào có số mũ tốt hơn.

::: check chk:mnlb-opening
1. Gọi $\varphi_a$ là mật độ của $N(0, a)$. Dùng $\int \varphi_a \varphi_b \, dx = \frac{1}{\sqrt{2\pi (a + b)}}$ để tìm $\int E \hat f_h \cdot f \, dx$ với dữ liệu chuẩn và hạch chuẩn. Đây là số hạng nào của @eq:mnlb-normal-mise?
2. Một sai số có cấp $n^{-r}$. Phải tăng $n$ lên bao nhiêu lần để sai số giảm một nửa?
3. Vì sao độ rộng băng tốt nhất giảm khi $n$ tăng?
:::
