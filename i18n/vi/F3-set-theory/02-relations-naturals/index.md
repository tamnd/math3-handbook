---
title: Quan hệ, hàm và các số tự nhiên bên trong ZFC
source: content/F3-set-theory/02-relations-naturals/index.md
source_hash: "20255677"
translator: agent
reviewed_by: ""
---

Chương 1 đã đưa ra các tiên đề của ZFC, và mọi đối tượng của lý thuyết đều là tập hợp. Nhưng F1 dùng nhiều thứ hơn tập hợp. F1 dùng cặp có thứ tự, hàm, quan hệ và các số tự nhiên, và coi mỗi thứ là một loại đối tượng mới với các quy tắc riêng. Chương này biến mỗi thứ đó thành một tập hợp. Một cặp trở thành tập $\{\{a\}, \{a, b\}\}$, một hàm trở thành một tập các cặp, và các số tự nhiên trở thành các tập của @fig:zrel-opening: $0 = \emptyset$, và mỗi số là tập các số nhỏ hơn nó.

::: figure fig:zrel-opening {fig=f3-zrel-opening width=0.85}
Số tự nhiên 4 dưới dạng một tập hợp. Mỗi hộp là một tập, và các hộp bên trong nó là các phần tử của nó. Hộp 4 chứa các hộp 0, 1, 2 và 3, hộp 3 chứa 0, 1 và 2, và cứ thế xuống tới hộp 0, là hộp rỗng. Vậy $4 = \{0, 1, 2, 3\}$, và mỗi số tự nhiên là tập các số tự nhiên nhỏ hơn nó.
:::

Vì sao phải làm việc này? Có hai lý do. Thứ nhất, nó cho thấy các tiên đề là đủ: mỗi đối tượng của F1 tồn tại trong ZFC, nên mỗi định lý của F1 là một định lý của ZFC. Thứ hai, các phép dựng của chương này là khuôn mẫu cho phần còn lại của cuốn sách. Các số tự nhiên của Mục 2.4 là các số thứ tự đầu tiên của Chương 3, và định lý đệ quy của Mục 2.5 lớn lên thành phép đệ quy siêu hạn của Chương 4.

Chương này đi từ cặp tới quan hệ và hàm, rồi tới các số tự nhiên cùng với quy nạp, đệ quy và số học. Chương kết thúc với các số nguyên, các số hữu tỉ và các số thực, mỗi loại được dựng thành một tập, và với cùng các đối tượng đó trong Lean.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa cặp có thứ tự như một tập hợp và chứng minh tính chất chính của nó;
- dựng tích, quan hệ, hàm và tập $B^A$ của mọi hàm từ $A$ vào $B$ bằng các tiên đề của ZFC;
- phân biệt tập bắc cầu với các tập không bắc cầu;
- định nghĩa $\omega$ và các số tự nhiên von Neumann, và chứng minh các mệnh đề về chúng bằng quy nạp;
- chứng minh định lý đệ quy trong ZF, và định nghĩa phép cộng và phép nhân bằng đệ quy;
- chứng minh rằng thứ tự của các số tự nhiên là quan hệ $\in$;
- mô tả cách dựng $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ thành các tập hợp;
- đọc cặp, tích, hàm và số tự nhiên trong Mathlib.

## Kiến thức cần có

Bạn cần Chương 1, nhất là các tiên đề của Mục 1.3 tới 1.6. Từ F1 bạn cần cặp có thứ tự và tích (@def:sets-ordered-pair, @def:cartesian-product), hàm và quan hệ (F1, Chương 5 và 6), và quy nạp (F1, Chương 7). Bạn cũng cần các hệ Peano và định lý đệ quy của F1, Chương 11 (@def:peano-system, @thm:recursion-theorem). Mục 2.8 dùng phần Lean của Mục 1.8.
