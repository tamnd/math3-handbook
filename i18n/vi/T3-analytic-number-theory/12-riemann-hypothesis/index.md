---
title: "Giả thuyết Riemann: những điều đã biết"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/index.md
source_hash: "8d9de508"
translator: agent
reviewed_by: ""
---

@fig:anrh-opening cho thấy 30 không điểm đầu tiên của hàm zeta trong dải tới hạn. Tất cả đều nằm trên đường thẳng chính giữa. Năm 1859, Riemann viết rằng điều này có lẽ đúng với mọi không điểm [@riemann1859]. Tính đến tháng 12 năm 2026, điều đó chưa có chứng minh nào đã được bình duyệt, và cũng chưa ai tìm thấy một không điểm không nằm trên đường thẳng này.

::: figure fig:anrh-opening {fig=t3-anrh-opening width=0.95}
Dải $0 < \sigma < 1$, được vẽ với $t$ hướng sang phải. Các chấm: các không điểm $\frac12 \pm i\gamma$ ứng với 30 độ cao đầu tiên $\gamma$, tới $\gamma_{30} = 101.3179$. Các hình vuông: bốn điểm đối xứng làm ví dụ. Một không điểm nằm ngoài đường thẳng sẽ kéo theo ba không điểm khác theo cách này.
:::

Có vô hạn không điểm nằm trên đường thẳng này, và chỉ có ít không điểm có thể ở xa nó. Chương này chứng minh cả hai khẳng định và cho thấy chúng nói gì về các số nguyên tố. Chương cũng giải thích cách một máy tính chứng minh rằng không có không điểm nào tới một độ cao cho trước bị bỏ sót.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển giả thuyết Riemann thành các khẳng định về $\mu(n)$, về các số nguyên tố và về bội chung nhỏ nhất;
- chứng minh rằng $\zeta(s)$ có vô hạn không điểm với phần thực $\frac12$;
- đếm các không điểm nằm ngoài đường tới hạn bằng bổ đề Littlewood, và dùng số đếm này cho các số nguyên tố trong các khoảng ngắn;
- suy ra giả thuyết Lindelöf từ giả thuyết Riemann;
- dùng máy tính để chứng minh rằng một danh sách các không điểm là đầy đủ;
- với mỗi kết quả chính, nói được nó đã được chứng minh, là một phỏng đoán, hay chỉ được chứng minh dưới một giả thuyết.

## Kiến thức cần có

Bạn cần hàm zeta trong dải tới hạn (Chương 2), @thm:anxf-riemann-von-mangoldt, công thức tường minh (@thm:anxf-explicit), miền không chứa không điểm của Littlewood (@thm:anex-littlewood) và định lý giá trị trung bình (@thm:anls-mean-value). Từ giải tích phức, ta dùng nguyên lý cực đại (@cor:cif-maximum-boundary) và công thức Jensen (@thm:ent-jensen).

Như trước đây, $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$, và $\rho = \beta_\rho + i\gamma_\rho$ là một không điểm không tầm thường, được đếm kể cả cấp. Chữ $\varepsilon$ chỉ một số dương bất kỳ, và các hằng số có thể phụ thuộc vào nó.
