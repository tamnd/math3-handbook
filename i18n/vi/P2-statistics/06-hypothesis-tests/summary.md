---
title: Tóm tắt
source: content/P2-statistics/06-hypothesis-tests/summary.md
source_hash: "90a0ce92"
translator: agent
reviewed_by: ""
---

- Một kiểm định của $H_0 : \theta \in \Theta_0$ với $H_1 : \theta \in \Theta_1$ bác bỏ $H_0$ khi một thống kê kiểm định rơi vào một miền bác bỏ được cố định trước (@def:hyt-hypotheses, @def:hyt-test). Không bác bỏ $H_0$ không chứng minh được nó (@pit:hyt-accept).
- Kích thước là xác suất lớn nhất để bác bỏ một giả thuyết không đúng, và hàm lực $\beta(\theta)$ cho xác suất bác bỏ tại mỗi $\theta$ (@def:hyt-size, @def:hyt-power-function). Với kiểm định z, $\beta(\mu) = \Phi(\sqrt n\, d - z_\alpha)$ (@prop:hyt-power-normal).
- Giá trị p là mức nhỏ nhất mà tại đó dữ liệu bác bỏ (@def:hyt-p-value). Dưới giả thuyết không, nó có phân phối đều, hoặc lớn hơn với dữ liệu rời rạc (@thm:hyt-p-uniform). Nó không phải là xác suất để giả thuyết không đúng (@pit:hyt-p-not-probability).
- Với một giả thuyết không đơn và một giả thuyết đối đơn, kiểm định bác bỏ khi $\frac{f_1}{f_0}$ lớn là tốt nhất (@def:hyt-randomized, @thm:hyt-neyman-pearson).
- Trong một họ có tỉ số hợp lý đơn điệu, kiểm định một phía bác bỏ khi thống kê lớn là một kiểm định UMP (@def:hyt-ump, @def:hyt-mlr, @thm:hyt-karlin-rubin). Với một giả thuyết đối hai phía, không tồn tại kiểm định UMP (@prop:hyt-no-two-sided-ump).
- Các kiểm định t, kiểm định Welch và kiểm định F phục vụ cho dữ liệu chuẩn (@prop:hyt-t-test, @prop:hyt-two-sample). Hãy chọn phía của kiểm định trước khi xem dữ liệu (@pit:hyt-one-sided-after).
- Kiểm định tỉ số hợp lý so sánh mức khớp tốt nhất dưới $H_0$ với mức khớp tốt nhất trên toàn bộ (@def:hyt-lrt, @prop:hyt-t-test-lrt). Theo định lý Wilks, $-2 \log \Lambda_n$ tiến về $\chi^2_r$, trong đó $r$ là số tham số mà $H_0$ cố định (@thm:hyt-wilks), nhưng không đúng trên biên của $\Theta$ (@pit:hyt-wilks-boundary).
- Thống kê Pearson xấp xỉ tỉ số hợp lý cho các số đếm (@prop:hyt-pearson-lr). Mỗi tham số được ước lượng làm mất một bậc tự do, và một bảng $r$ nhân $c$ có $(r - 1)(c - 1)$ bậc tự do (@prop:hyt-pearson-df, @prop:hyt-independence-test). Hãy gộp các ô có số đếm kỳ vọng nhỏ (@pit:hyt-small-counts).
- Các giá trị mà một họ kiểm định chấp nhận tạo thành một tập tin cậy, và một tập tin cậy cho một kiểm định (@thm:hyt-duality).
- Hiệu chỉnh Bonferroni và thủ tục Holm kiểm soát tỉ lệ sai lầm theo họ với mọi kiểu phụ thuộc, và thủ tục Holm bác bỏ ít nhất là nhiều như vậy (@def:hyt-fwer, @alg:hyt-holm, @prop:hyt-holm). Một hiệu ứng có ý nghĩa có thể quá nhỏ để đáng kể (@pit:hyt-significant-not-important).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_0$ | giả thuyết không, mệnh đề $\theta \in \Theta_0$ | @sec:hyt-logic |
| $H_1$ | giả thuyết đối, mệnh đề $\theta \in \Theta_1$ | @sec:hyt-logic |
| $\Theta_0$ | tập các giá trị tham số của giả thuyết không | @sec:hyt-logic |
| $\beta(\theta)$ | hàm lực, xác suất để kiểm định bác bỏ tại $\theta$ | @sec:hyt-logic |
| $p(t)$ | giá trị p của một kiểm định tại thống kê quan sát được $t$ | @sec:hyt-p-values |
| $\phi(x)$ | một hàm kiểm định, xác suất để một kiểm định ngẫu nhiên hóa bác bỏ tại $x$ | @sec:hyt-neyman-pearson |
| $\Lambda_n$ | thống kê tỉ số hợp lý của một mẫu cỡ $n$ | @sec:hyt-likelihood-ratio |
