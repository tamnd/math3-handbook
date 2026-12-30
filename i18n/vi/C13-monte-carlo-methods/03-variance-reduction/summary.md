---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/03-variance-reduction/summary.md
source_hash: "cd5d80a3"
translator: agent
reviewed_by: ""
---

- Mỗi phương pháp giữ cho ước lượng không chệch, hoặc gần như không chệch, và làm hằng số $\sigma^2$ trong $\sigma^2/n$ nhỏ đi, với cùng chi phí tính bằng số giá trị của $f$.
- Bất đẳng thức Harris (@lem:vred-monotone-correlation): các hàm tăng của các tọa độ độc lập thì tương quan dương. Vậy với một hàm $f$ đơn điệu, một cặp đối nghịch không bao giờ tệ hơn hai điểm độc lập (@thm:vred-antithetic-monotone).
- Một biến điều khiển $h$ có kỳ vọng đã biết loại bỏ phần $\rho^2$ của phương sai tại hệ số tốt nhất $\beta^*$ (@prop:vred-control-optimal). Hệ số bình phương tối thiểu $\hat{\beta}$ tính từ chính mẫu đó có cùng phân phối giới hạn (@thm:vred-control-estimated). Với một ngưỡng dưới cho $S_{hh}$ và các hàm $f$, $h$ bị chặn, độ chệch của nó không quá $C/n$ (@prop:vred-regression-estimator).
- Phân tầng với phân bổ tỉ lệ loại bỏ phương sai giữa các tầng (@prop:vred-proportional). Phân bổ Neyman loại bỏ thêm độ phân tán của các $\sigma_k$ (@prop:vred-neyman).
- Một điểm trong mỗi hình lập phương của $k^d$ hình lập phương nhỏ cho sai số không quá $L\sqrt{d}\,n^{-1/2 - 1/d}/\sqrt{12}$ với một hàm $f$ Lipschitz (@thm:vred-stratified-lipschitz). Đây là bậc tốt nhất cho các quy tắc ngẫu nhiên hóa của Chương 1.
- Một mẫu siêu lập phương Latin phân tầng từng tọa độ. Với một hàm $f$ cộng tính, phương sai của nó bằng phương sai của một mẫu phân tầng trên mỗi tọa độ (@prop:vred-latin-additive), và nó không bao giờ tệ hơn $n - 1$ điểm thô (@thm:vred-latin-owen).
- Lấy điều kiện không bao giờ làm tăng phương sai (@prop:vred-conditional). Số ngẫu nhiên chung có ích cho hai hàm thay đổi theo cùng một hướng (@prop:vred-common-random-numbers).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{\theta}_{\mathrm{anti}}$ | ước lượng biến đối nghịch với $m$ cặp | @sec:vred-antithetic |
| $\hat{\theta}_\beta$ | ước lượng điều khiển với hệ số $\beta$ | @sec:vred-control |
| $\beta^*$ | hệ số tốt nhất $\operatorname{Cov}(f, h)/\operatorname{Var} h$ | @sec:vred-control |
| $S_{fh}, S_{hh}$ | hiệp phương sai mẫu của $f$ và $h$, và phương sai mẫu của $h$ | @sec:vred-control |
| $R^2$ | bình phương hệ số tương quan bội của $f$ với các biến điều khiển | @sec:vred-control |
| $p_k, \sigma_k^2$ | xác suất của tầng $k$, và phương sai của $f$ trong tầng đó | @sec:vred-stratified |
| $\hat{\theta}_{\mathrm{str}}$ | ước lượng phân tầng | @sec:vred-stratified |
| $\hat{\theta}_{\mathrm{cube}}$ | một điểm đều trong mỗi hình lập phương của $k^d$ hình lập phương nhỏ | @sec:vred-cube |
| $\hat{\theta}_{\mathrm{LHS}}$ | lấy mẫu siêu lập phương Latin | @sec:vred-latin |
| $\hat{\theta}_{\mathrm{reg}}$ | ước lượng hồi quy với ngưỡng dưới $\tau$ | @sec:vred-compare |
