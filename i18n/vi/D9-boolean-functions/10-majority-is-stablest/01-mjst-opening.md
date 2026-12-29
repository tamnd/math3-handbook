---
title: "Cách bỏ phiếu công bằng tốt nhất khi không có người dẫn đầu"
source: content/D9-boolean-functions/10-majority-is-stablest/01-mjst-opening.md
source_hash: "1a30ba05"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ có $n$ thành viên bỏ phiếu có ($1$) hoặc không ($-1$), và một quy tắc $f \colon \{-1, 1\}^n \to \{-1, 1\}$ biến các phiếu $x$ thành một kết quả. Các phiếu có phân phối đều. Một chiếc máy đọc từng phiếu và đọc sai với xác suất $\delta$, một cách độc lập ở mỗi phiếu. Máy đọc được $y$, và $(x, y)$ là một cặp tương quan với hệ số $\rho = 1 - 2\delta$ (@def:nstb-correlated). Theo phần 2 của @prop:nstb-stability, máy và câu lạc bộ cho cùng một kết quả với xác suất
$$ \Pr[f(x) = f(y)] = 1 - \operatorname{NS}_\delta[f] = \frac{1 + \operatorname{Stab}_\rho[f]}{2} . $$ {#eq:mjst-agree}
Phần mở đầu của cuốn sách lấy $\delta = \frac14$, nên $\rho = \frac12$. Một độ ổn định với nhiễu lớn bảo vệ quy tắc trước các lỗi.

Với một quy tắc cân bằng, phần 3 của @prop:nstb-stability trả lời câu hỏi này: $\operatorname{Stab}_\rho[f] \le \rho$ với $0 < \rho \le 1$, và với $\rho < 1$, chỉ các hàm độc tài $x_i$ hoặc $-x_i$ đạt tới $\rho$. Nhưng một hàm độc tài trao toàn bộ quyền lực cho một thành viên, vì $\operatorname{Inf}_i[x_i] = 1$ (@def:infl-influence). Một câu lạc bộ công bằng cần một quy tắc cân bằng trong đó mỗi thành viên có độ ảnh hưởng nhỏ. Trong các quy tắc như vậy, quy tắc nào ổn định nhất?

Bảng dưới đây có sáu quy tắc cân bằng cho $15$ người bỏ phiếu tại $\rho = \frac12$. Ba trong số đó là các nửa không gian $\operatorname{sgn}(w x_1 + x_2 + \dots + x_{15})$ với một trọng số lớn $w$. Trọng số $w$ là số lẻ, nên tổng là số lẻ và không bao giờ bằng $0$. Vòng $\mathrm{Maj}_3$ là $\mathrm{Maj}_{15}(m_1, \dots, m_{15})$ với $m_i = \mathrm{Maj}_3(x_i, x_{i+1}, x_{i+2})$, trong đó các chỉ số được lấy theo môđun $15$. Phép thử `TestTable` trong `examples/D9/stablest` tính mỗi dòng từ các trọng lượng Fourier, bằng @eq:nstb-stability.

| Quy tắc | $\operatorname{Stab}_{1/2}[f]$ | Cùng kết quả | $\max_i \operatorname{Inf}_i[f]$ |
| --- | --- | --- | --- |
| hàm độc tài $x_1$ | 0.500000 | 0.750000 | $1$ |
| nửa không gian, $w = 13$ | 0.499881 | 0.749941 | $8191/8192 = 0.99988$ |
| nửa không gian, $w = 9$ | 0.489262 | 0.744631 | $4043/4096 = 0.98706$ |
| nửa không gian, $w = 5$ | 0.405956 | 0.702978 | $6721/8192 = 0.82043$ |
| $\mathrm{Maj}_{15}$ | 0.346046 | 0.673023 | $429/2048 = 0.20947$ |
| vòng $\mathrm{Maj}_3$ | 0.322350 | 0.661175 | $1641/8192 = 0.20032$ |

Theo @thm:nstb-majority, $\operatorname{Stab}_{1/2}[\mathrm{Maj}_n]$ dần tới $\frac{2}{\pi} \arcsin \frac12 = \frac13$ khi $n$ tăng. Trong bảng, chỉ các quy tắc có một độ ảnh hưởng lớn mới vượt quá $\frac13$ hơn $0.05$. Giá trị $0.346$ của $\mathrm{Maj}_{15}$ cũng lớn hơn $\frac13$, nhưng $15$ người bỏ phiếu là ít, và mỗi người vẫn có độ ảnh hưởng $0.209$.

Điều này có phải là một định lý không? Có, và chương này chứng minh nó. Nếu mỗi độ ảnh hưởng của một quy tắc cân bằng không quá $\varepsilon$, thì với mỗi $0 \le \rho < 1$ cố định, $\operatorname{Stab}_\rho[f]$ không quá $\frac{2}{\pi} \arcsin \rho$ cộng một sai số dần tới $0$ cùng với $\varepsilon$. Hàm đa số đạt cận này trong giới hạn, nên *hàm đa số là ổn định nhất*. Từ Mục 10.2 đến Mục 10.4, chương này làm việc trong không gian Gauss, nơi các nửa không gian là tốt nhất. Mục 10.5 trở lại hình lập phương bằng nguyên lý bất biến, và từ Mục 10.6 đến Mục 10.8, chương áp dụng định lý cho các cuộc bỏ phiếu, các lát cắt và các mặt.
