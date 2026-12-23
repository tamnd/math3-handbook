---
title: Không gian định chuẩn và không gian Banach
source: content/N7-functional-analysis/01-banach-spaces/index.md
source_hash: "11ca0f04"
translator: agent
reviewed_by: ""
---

Các hàm $f(x) = x^2$ và $g(x) = x$ trên $[0, 1]$ cách nhau bao xa? Độ chênh lớn nhất là $\frac14$, tại $x = \frac12$. Diện tích giữa hai đồ thị là $\int_0^1 (x - x^2) \, dx = \frac16$. Độ chênh căn trung bình bình phương là $\big( \int_0^1 (x - x^2)^2 \, dx \big)^{1/2} = \sqrt{1/30} \approx 0.183$. Mỗi số là một chuẩn của $f - g$, và mỗi chuẩn cho một không gian hàm khác nhau. @fig:bsp-opening cho thấy chuẩn thứ nhất: $f$ nằm trong dải có nửa bề rộng $\frac14$ quanh $g$, và nó chạm mép dải tại $x = \frac12$.

::: figure fig:bsp-opening {fig=n7-bsp-opening width=0.7}
Đường thẳng $g(x) = x$ và parabol $f(x) = x^2$ trên $[0, 1]$, với dải có nửa bề rộng $\varepsilon = \frac14$ quanh $g$. Parabol nằm trong dải, và đoạn thẳng đứng tại $x = \frac12$ là độ chênh lớn nhất $\lVert f - g \rVert_\infty = \frac14$.
:::

Chương này tập hợp các không gian định chuẩn mà phần còn lại của cuốn sách dùng đến, và hỏi không gian nào trong số đó là đầy đủ. Sau đó chương bổ sung bốn công cụ mà N3 chưa cung cấp: thương, hình dạng của hình cầu đơn vị, cơ sở, và đẳng cấu. Trong số chiều hữu hạn, cả bốn đều đơn giản. Trong số chiều vô hạn, mỗi công cụ đều cần một định lý hoặc có một phản ví dụ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính chuẩn trong $\ell^p$, $c_0$, $C[0, 1]$ và $L^p$, và so sánh các không gian theo quan hệ bao hàm;
- chứng minh rằng $\ell^p$ đầy đủ, và dựng bổ sung đầy đủ của một không gian định chuẩn;
- tính một chuẩn thương, và tìm một phép chiếu bị chặn lên một không gian con đóng có đối chiều hữu hạn;
- xác định một không gian có lồi ngặt hay lồi đều không, và tìm điểm gần nhất của một tập lồi đóng;
- xác định một không gian có khả li không, và khai triển một hàm liên tục theo cơ sở Faber-Schauder;
- dựng một đẳng cấu giữa hai không gian định chuẩn, và dùng các điểm cực biên của một hình cầu đơn vị để chứng minh rằng hai không gian không đẳng cự.

## Kiến thức cần có

Từ N3 bạn cần không gian định chuẩn và không gian Banach (@def:nsp-normed-space, @def:nsp-banach-space), tiêu chuẩn chuỗi hội tụ tuyệt đối (@thm:nsp-absolute-series) và ánh xạ tuyến tính bị chặn (@thm:nsp-bounded-continuous). Bạn cũng cần các kết quả về số chiều hữu hạn (@cor:nsp-finite-dim, @thm:nsp-riesz-lemma), không gian khả li (@def:mtop-separable) và bổ sung đầy đủ của một không gian mêtric (@thm:cmpl-completion-exists). Từ N6 bạn cần các không gian $L^p$ với các bất đẳng thức Hölder và Minkowski, và định lý Riesz-Fischer (@thm:lsp-riesz-fischer). Từ A2 bạn cần không gian thương $V/W$ (@def:quo-quotient-space).

Mọi không gian trong chương này đều có vô hướng thực, như trong N3 và N6. Phần lớn các định nghĩa và định lý cũng đúng với vô hướng phức, với vài thay đổi nhỏ.
