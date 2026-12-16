---
title: Phát biểu các định lý bất toàn, và con đường tới F5
source: content/F2-logic/11-incompleteness/index.md
source_hash: "87046dd6"
translator: agent
reviewed_by: ""
---

Chương 10 đã chỉ ra rằng $\mathsf{PA}$ chứng minh được các luật số học, và đã phát biểu hai câu đúng mà $\mathsf{PA}$ không chứng minh được. Chương này giải thích vì sao không có tập tiên đề liệt kê được nào chứng minh được mọi câu đúng của số học. Phương pháp có ba bước. Các công thức và các phép suy dẫn trở thành các số. Khi đó các phát biểu về công thức và phép suy dẫn trở thành các phát biểu về số, mà các công thức của $\mathcal{L}_A$ có thể diễn đạt. Cuối cùng, ta có thể làm cho một công thức nói về chính số của nó, và câu nói rằng “tôi không chứng minh được” không thể quyết định được.

::: figure fig:inc-opening {fig=f2-inc-opening width=0.95}
Mã hóa bằng số. Một công thức là một xâu ký hiệu. Mỗi ký hiệu có một mã, và công thức nhận số $2^{a_1 + 1} 3^{a_2 + 1} 5^{a_3 + 1} \cdots$ dựng từ các mã $a_1, a_2, a_3, \dots$ của các ký hiệu của nó. Một phép suy dẫn là một cây các công thức, và nó nhận một số dựng theo cùng cách từ các số của các công thức của nó: một mã của các mã.
:::

@fig:inc-opening cho thấy cách mã hóa. @sec:inc-numbering gán cho mỗi công thức và mỗi phép suy dẫn một số, và chỉ ra rằng một chương trình kiểm tra các phép suy dẫn thông qua các số của chúng. @sec:inc-beta chỉ ra rằng một công thức với $+$ và $\cdot$ có thể nói về các dãy số hữu hạn. @sec:inc-representable định nghĩa khi nào một công thức biểu diễn một hàm trong $\mathsf{Q}$, và phát biểu rằng mỗi hàm tính được đều được biểu diễn. @sec:inc-diagonal chứng minh bổ đề đường chéo, cho ra những câu nói về chính chúng. @sec:inc-tarski chứng minh rằng chân lý trong $\mathfrak{N}$ không định nghĩa được trong $\mathfrak{N}$. @sec:inc-statements chứng minh hai định lý bất toàn từ hai kết quả được phát biểu. @sec:inc-road liệt kê những gì các định lý không nói, chứng minh rằng tính khả chứng không quyết định được, và liệt kê những gì tập F5 Tính toán được chứng minh.

Một số kết quả của chương này được phát biểu mà không có chứng minh, vì chứng minh của chúng cần một định nghĩa chính xác về chương trình. Mỗi kết quả như vậy được đánh dấu “phát biểu”. Các chứng minh dùng chúng sẽ đầy đủ khi các kết quả đó được chứng minh.

## Mục tiêu

Sau chương này, bạn có thể:

- tính số Gödel của một công thức ngắn, và giải mã một số thành một công thức;
- dùng hàm $\beta$ của Gödel để mã hóa một dãy hữu hạn bằng hai số;
- nói được thế nào là một hàm hay một tập biểu diễn được trong $\mathsf{Q}$;
- chứng minh bổ đề đường chéo từ tính biểu diễn được của phép thế;
- chứng minh định lý Tarski rằng chân lý trong $\mathfrak{N}$ không định nghĩa được;
- chứng minh định lý bất toàn thứ nhất từ định lý biểu diễn, và phát biểu dạng Rosser và định lý thứ hai;
- nói được những gì các định lý bất toàn không khẳng định.

## Kiến thức cần có

Bạn cần Chương 10: các tiên đề của $\mathsf{Q}$ (@def:pa-robinson), các số hạng số (@def:pa-numeral), @prop:pa-numerals và sự kiện sau @prop:pa-delta-zero-absolute rằng $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng. Từ Chương 5, bạn cần các xâu chính thức của công thức (@def:fol-formula) và tính đọc duy nhất (@prop:fol-formula-readability). Từ Chương 6, bạn cần các phép suy dẫn (@def:fnd-derivable) và chương trình kiểm tra (@alg:fnd-eigenvariable), và từ Chương 7 là định lý đầy đủ (@thm:henk-completeness). Từ F1, bạn cần sự phân tích thừa số nguyên tố (@thm:fundamental-theorem-arithmetic), định lý phần dư Trung Hoa (@thm:chinese-remainder) và lập luận đường chéo (@thm:cantor-diagonal).
