---
title: Hạng thức, kiểu và mệnh đề
source: content/F4-formal-mathematics/02-terms-and-types/index.md
source_hash: "950a27bc"
translator: agent
reviewed_by: ""
---

Trong Chương 1, bạn đã dùng Lean như một công cụ: bạn gõ một chứng minh, và khung infoview cho thấy phần còn lại. Chương này mở công cụ đó ra. Lean biết một loại đối tượng, hạng thức, và mỗi hạng thức có một kiểu. Một số là một hạng thức có kiểu `ℕ`. Một hàm là một hạng thức có một kiểu hàm. Một mệnh đề cũng là một kiểu, và một chứng minh của mệnh đề là một hạng thức có kiểu đó. @fig:typ-opening đặt hai cách đọc cạnh nhau.

::: figure fig:typ-opening {fig=f4-typ-opening width=1.0}
Hai cách đọc một bức tranh. Bên trái là lý thuyết tập hợp: số 3 là một phần tử của tập $\mathbb{N}$. Bên phải là lý thuyết kiểu: hạng thức `3` có kiểu `ℕ`, và hạng thức `h` có kiểu `2 + 2 = 4`. Một mệnh đề là một kiểu, và một chứng minh của nó là một hạng thức có kiểu đó.
:::

Chương này dựng ngôn ngữ của Lean từ một ý tưởng duy nhất đó. Nó bắt đầu với các hạng thức và kiểu của chúng, và với các hàm. Tiếp theo là các kiểu hàm phụ thuộc, trong đó kiểu của kết quả phụ thuộc vào đối số, và các vũ trụ, tức các kiểu của các kiểu. Với những thứ này, các mệnh đề trở thành kiểu, và mỗi quy tắc logic của F1 trở thành một quy tắc cho các hạng thức. Ba mục cuối tạo ra các kiểu mới: các kiểu quy nạp, phép đệ quy và quy nạp trên chúng, và đẳng thức mà Lean kiểm tra bằng phép tính.

Hãy đọc chương này với Lean đang mở, như trong Chương 1. Hãy gõ từng đoạn mã, đặt con trỏ lên từng dòng, và đọc xem Lean trả lời gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm kiểu của một hạng thức bằng `#check`, và nói vì sao `(2 : ℕ)` và `(2 : ℝ)` là hai hạng thức khác nhau;
- viết hàm bằng `fun`, áp dụng chúng, và đọc kiểu dạng curry `α → β → γ`;
- đọc một kiểu hàm phụ thuộc, và nhìn `∀` như một kiểu như vậy;
- nói vũ trụ là gì, và vì sao `Prop` và `Type` khác nhau;
- viết một chứng minh dưới dạng một hạng thức, cho mỗi phép nối và lượng từ của F1;
- định nghĩa một kiểu quy nạp, và các hàm trên nó bằng khớp mẫu và bằng đệ quy;
- đọc hàm đệ quy nguyên thủy `Nat.rec`, và nhìn phép quy nạp như phép đệ quy vào `Prop`;
- phân biệt khi nào `rfl` chứng minh được một phương trình và khi nào một chứng minh cần quy nạp.

## Kiến thức cần có

Bạn cần Chương 1 của cuốn sách này: trình soạn thảo, khung infoview và bốn loại lỗi. Từ F1, bạn cần phần logic của Chương 1 và 2, phép quy nạp của Chương 7, và hệ Peano cùng định lý đệ quy của Chương 11 (@def:peano-system, @thm:recursion-theorem). F1, @sec:quantifiers-in-lean và @sec:numbers-in-lean đã cho thấy một phần của chương này trong Lean; ở đây nó có lý do của mình.
