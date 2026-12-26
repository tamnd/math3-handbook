---
title: "Đẳng cấu, phép dịch Bernoulli và định lý Ornstein"
source: content/N16-ergodic-theory/09-ornstein-theorem/index.md
source_hash: "8aa7fa7c"
translator: agent
reviewed_by: ""
---

Tại mỗi thời điểm, một nguồn gửi đi một trong bốn ký hiệu, mỗi ký hiệu có xác suất $\frac14$. Một nguồn thứ hai gửi đi một trong năm ký hiệu, với các xác suất $\frac12, \frac18, \frac18, \frac18, \frac18$. Mỗi ký hiệu của nguồn thứ nhất mang $2$ bit. Với nguồn thứ hai, ký hiệu thường gặp mang $1$ bit và các ký hiệu khác mang $3$ bit, và trung bình lại là $2$ bit (@fig:orn-opening). Có hay không một từ điển từ các văn bản của nguồn thứ nhất sang các văn bản của nguồn thứ hai mà không mất mát gì?

::: figure fig:orn-opening {fig=n16-orn-opening width=0.95}
Hai phân phối. Chiều rộng của một cột là xác suất của một ký hiệu, và chiều cao của nó là lượng thông tin tính bằng bit. Diện tích là lượng thông tin trung bình của một ký hiệu, và nó là $2$ bit ở cả hai bên.
:::

Năm 1959 Meshalkin tìm ra một từ điển như vậy cho hai nguồn này. Năm 1970 Ornstein chứng minh rằng hai nguồn bất kỳ thuộc loại này luôn có một từ điển, nếu chúng có cùng lượng thông tin trung bình. Vậy entropy quyết định khi nào hai phép dịch Bernoulli hai phía là cùng một hệ. Chương này trình bày đầy đủ từ điển thứ nhất, và chứng minh định lý thứ hai từ một bổ đề mà ta phát biểu cùng với nguồn trích dẫn của nó.

## Mục tiêu

Sau chương này bạn có thể:

- dùng các bất biến để kết luận rằng hai hệ không đẳng cấu;
- biến một ánh xạ giữa các σ-đại số thành một ánh xạ giữa các điểm;
- mã hóa một phép dịch Bernoulli thành một phép dịch Bernoulli khác bằng các dấu ngoặc khớp nhau, và giải mã trở lại;
- đo xem hai quá trình dừng cách nhau bao xa;
- tìm một đẳng cấu dưới dạng một điểm của một không gian compact gồm các phép nối;
- xếp một hệ vào đúng chỗ giữa các hệ ergodic và các phép dịch Bernoulli.

## Kiến thức cần có

Từ tập này bạn cần các nhân tử và các không gian chuẩn (@def:mps-factor, @def:mps-standard, @lem:mps-inverse), tính trộn yếu (@thm:wmx-forms), không gian các độ đo bất biến (@prop:uqe-set), và entropy (@thm:kse-entropy-rules, @prop:kse-rate, @thm:kse-kolmogorov-sinai). Từ P3 bạn cần nguyên lý phản xạ cho một bước ngẫu nhiên (@thm:brown-walk-reflection), và từ N3 bạn cần định lý Baire (@cor:baire-category).

Mọi phép dịch trong chương này là hai phía, trừ khi ta nói khác. Với một tập hữu hạn $A$, phép dịch $\sigma$ tác động trên $A^{\mathbb{Z}}$, và $p^{\mathbb{Z}}$ là độ đo trên $A^{\mathbb{Z}}$ làm cho các ký hiệu độc lập với phân phối $p$. Ta gọi hệ $(A^{\mathbb{Z}}, p^{\mathbb{Z}}, \sigma)$ là phép dịch của $p$. Với $A = \{0, \dots, k - 1\}$ đây là độ đo $\mu_p$ trên $\Sigma_k^{\pm}$ của @def:mps-bernoulli. Các phân phối của ký hiệu có các xác suất dương, nên không có ký hiệu nào thừa. Lôgarit là lôgarit tự nhiên, và “bit” nghĩa là ta chia cho $\log 2$. Khi đọc lần đầu, bạn có thể thừa nhận @thm:orn-sinai.
