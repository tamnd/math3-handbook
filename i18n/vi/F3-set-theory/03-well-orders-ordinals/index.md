---
title: Thứ tự tốt và số thứ tự
source: content/F3-set-theory/03-well-orders-ordinals/index.md
source_hash: "d189fd66"
translator: agent
reviewed_by: ""
---

Khi đếm các phần tử của một tập hữu hạn, bạn xếp chúng thành một hàng: phần tử thứ nhất, phần tử thứ hai, và cứ thế tới phần tử cuối cùng. Con số bạn đạt được không phụ thuộc vào thứ tự đếm. Với các tập vô hạn thì thứ tự có ý nghĩa. Bạn có thể xếp các số tự nhiên thành một hàng theo cách thông thường, hoặc giữ lại số 0 và đặt nó sau tất cả các số khác, và hai hàng này có hình dạng khác nhau. Hàng thứ nhất không có phần tử cuối, còn hàng thứ hai thì có. @fig:wo-opening cho thấy bốn hàng loại này.

::: figure fig:wo-opening {fig=f3-wo-opening width=0.95}
Bốn thứ tự tốt, vẽ thành các hàng điểm trong $[0, 1]$. Hàng $\omega$ là các số tự nhiên, dồn dần về đầu bên phải. Hàng $\omega + 1$ có thêm một điểm sau tất cả các điểm đó. Hàng $\omega \cdot 2$ có hai bản sao của $\omega$, bản này nối tiếp bản kia. Hàng $\omega^2$ có một bản sao của $\omega$ cho mỗi số tự nhiên, và các bản sao dồn dần về đầu bên phải.
:::

Các hàng trong hình là các thứ tự tốt: mỗi phần khác rỗng của một hàng có một phần tử đầu tiên. Chương này chỉ ra rằng các thứ tự tốt có thể so sánh với nhau như các con số. Trong hai thứ tự tốt, thứ tự này có cùng hình dạng với thứ tự kia, hoặc với một phần của thứ tự kia dừng lại sớm hơn. Sau đó chương gán cho mỗi hình dạng một tập, số thứ tự của hình dạng đó, giống như số tự nhiên $n$ là tập $\{0, 1, \dots, n - 1\}$. Các số thứ tự nối dài các số tự nhiên vượt qua $\omega$, và chúng tạo thành một đường thẳng không có điểm cuối. Đường đó quá dài để là một tập, và đây là nghịch lý Burali-Forti. Các mục cuối đặt nhiều số thứ tự đếm được thành các tập số hữu tỉ, và trình bày chúng trong Lean.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một thứ tự tuyến tính có phải là thứ tự tốt hay không, bằng tay và bằng @alg:wo-check;
- chứng minh rằng một ánh xạ tăng từ một thứ tự tốt vào chính nó không bao giờ đi xuống, và rút ra các hệ quả;
- chứng minh rằng trong hai thứ tự tốt, thứ tự này đẳng cấu với thứ tự kia hoặc với một đoạn đầu của nó;
- định nghĩa các số thứ tự von Neumann, và chứng minh rằng chúng được sắp tuyến tính bởi $\in$;
- tìm kiểu thứ tự của một thứ tự tốt, và phân biệt số thứ tự kế tiếp với số thứ tự giới hạn;
- giải thích vì sao không có tập của mọi số thứ tự;
- đặt một số thứ tự đếm được như $\omega^2$ vào $\mathbb{Q}$;
- đọc các phát biểu Mathlib `IsWellOrder`, `Ordinal.type`, `Ordinal.typein` và `not_small_ordinal`.

## Kiến thức cần có

Bạn cần các thứ tự của F1, Chương 6 (@def:partial-order, @def:total-order), phần tử nhỏ nhất và nguyên lý sắp thứ tự tốt của F1, Chương 7 (@def:least-element, @thm:well-ordering), và các tập đếm được từ F1, Chương 10. Từ cuốn sách này bạn cần các tiên đề tách, hợp và thay thế của Chương 1, và các số tự nhiên dưới dạng tập của Chương 2: $0 = \varnothing$, $n + 1 = n \cup \{n\}$ và tập $\omega$. Mục 3.8 dùng phần Lean của F1, Chương 12.
