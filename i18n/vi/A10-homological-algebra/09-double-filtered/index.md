---
title: "Các dãy phổ của một phức kép và của một phức có lọc"
source: content/A10-homological-algebra/09-double-filtered/index.md
source_hash: "4ad0c106"
translator: agent
reviewed_by: ""
---

Ta có thể đọc một phức kép theo cột hoặc theo hàng. Hai cách đọc đi qua các trang khác nhau và kết thúc ở cùng một đối đồng điều (@fig:dbcx-opening).

::: figure fig:dbcx-opening {fig=a10-dbcx-opening width=0.95}
Một phức kép và phần còn lại của nó sau bước thứ nhất, khi làm cột trước và khi làm hàng trước. Các chấm là các phần tử của một cơ sở, và một mũi tên nối một phần tử với ảnh của nó. Đối đồng điều toàn phần có số chiều $2$.
:::

Chương này dựng dãy phổ của một phức có lọc với các trang tường minh, và chứng minh khi nào nó tìm được đối đồng điều. Một phức kép cho hai dãy như vậy.

## Mục tiêu

Sau chương này, bạn có thể:

- viết mỗi trang của một phức có lọc thành một thương, và tính vi phân của trang trên các phần tử đại diện;
- nói khi nào dãy của một bộ lọc hội tụ, và chỉ ra bằng một ví dụ điều gì hỏng trong trường hợp khác;
- viết cả hai trang thứ hai của một phức kép, và tìm $d_2$ bằng một bậc thang;
- chứng minh các bổ đề về biểu đồ và các định lý cân bằng bằng cách so sánh hai trang;
- liên hệ $\operatorname{Tor}$ và $\operatorname{Ext}$ trên hai vành, và tính toán với thương theo một phần tử;
- dùng dãy phổ Künneth trên một vành không phải là miền iđêan chính.

## Kiến thức cần có

Bạn cần Chương 8: các trang và song bậc của chúng (@def:spsq-spectral-sequence), cặp khớp của một phức có lọc (@eq:spsq-filtered-couple), và sự hội tụ (@def:spsq-convergence). Từ Chương 1, chúng ta dùng phức toàn phần và dấu của nó (@def:chcx-total). Từ Chương 5, chúng ta dùng $\operatorname{Tor}$, $\operatorname{Ext}$ và tính cân bằng của chúng (@thm:exto-tor-balance, @thm:exto-ext-balance). Các vành và các môđun là các vành và môđun của A6.
