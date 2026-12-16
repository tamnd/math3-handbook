---
title: "Tam giác Pascal"
source: content/S21-counting-and-probability/04-pascals-triangle/index.md
source_hash: "fc8ba52b"
translator: agent
reviewed_by: ""
---

Viết số 1 ở trên cùng. Bên dưới nó, viết các hàng số. Mỗi hàng bắt đầu và kết thúc bằng 1, và mỗi số khác là tổng của hai số ở ngay trên nó. Những số nào xuất hiện trong các hàng?

::: figure fig:pas-opening {fig=s21-pas-opening width=0.75}
Các hàng 0 đến 7 của tam giác. Hai số 10 ở hàng 5 cho số $10 + 10 = 20$ ở hàng 6.
:::

@fig:pas-opening cho thấy tám hàng đầu tiên. Hàng 5 là $1, 5, 10, 10, 5, 1$. Đây là các số $\binom{5}{0}, \binom{5}{1}, \dots, \binom{5}{5}$ của Chương 3, và mỗi hàng khác cũng cho các hệ số nhị thức. Chương này chứng minh điều đó, và dùng tam giác để đếm các đường đi trên lưới và tìm các tổng của hệ số nhị thức.

::: note {for=teachers}
@sec:pas-rows định nghĩa tam giác bằng các hệ số nhị thức và đọc các kết quả của Chương 3 trong các hàng của nó. @sec:pas-rule chứng minh quy tắc Pascal theo hai cách. Chứng minh bằng phép đếm phân loại các cách chọn theo việc chúng có chứa một đồ vật cố định hay không. Chứng minh bằng đại số cộng hai phân số. Khi đó tam giác các tổng chính là tam giác các hệ số nhị thức. Ở @sec:pas-paths, một đường đi trên lưới ghép với một xâu các bước sang phải và lên trên, nên số đường đi là một hệ số nhị thức. @sec:pas-patterns chứng minh đẳng thức gậy khúc côn cầu. Hãy để học sinh tự lập các hàng bằng tay đến hàng 10 trước khi dùng máy tính.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. viết các hàng của tam giác Pascal bằng phép cộng, và đọc các hệ số nhị thức trong đó;
2. chứng minh quy tắc Pascal bằng phép đếm và bằng đại số;
3. đếm các đường đi trên lưới chỉ đi sang phải và lên trên;
4. tìm các tổng dọc theo một đường chéo của tam giác bằng đẳng thức gậy khúc côn cầu.

## Những gì bạn cần

Từ Chương 3, bạn cần các [[binomial-coefficient-school|hệ số nhị thức]] và công thức của chúng (@thm:cmb-formula), tính đối xứng $\binom{n}{k} = \binom{n}{n - k}$ (@thm:cmb-symmetry) và tổng các hàng (@cor:cmb-sum). Từ Chương 2, bạn cần các từ có chữ cái lặp lại (@thm:pmn-repeats). Hai chứng minh dùng quy nạp, như ở S20.
