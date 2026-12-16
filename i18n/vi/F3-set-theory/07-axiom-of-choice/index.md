---
title: Tiên đề chọn, bổ đề Zorn và định lý sắp thứ tự tốt
source: content/F3-set-theory/07-axiom-of-choice/index.md
source_hash: "d605da97"
translator: agent
reviewed_by: ""
---

Bốn mệnh đề trông khác nhau. Mỗi họ tập khác rỗng có một hàm chọn ra một điểm từ mỗi tập. Mỗi tập có một thứ tự tốt. Mỗi thứ tự bộ phận trong đó mỗi xích có một cận trên thì có một phần tử tối đại. Hai tập bất kỳ có lực lượng so sánh được với nhau. Trên các tiên đề của ZF, bốn mệnh đề này tương đương: từ một mệnh đề bất kỳ trong chúng, bạn chứng minh được ba mệnh đề còn lại. @fig:cho-opening cho thấy các mũi tên mà chương này chứng minh.

::: figure fig:cho-opening {fig=f3-cho-opening width=0.8}
Tiên đề chọn, định lý sắp thứ tự tốt, bổ đề Zorn và tính so sánh được của các tập. Mỗi mũi tên là một phép kéo theo trên ZF, kèm theo mục chứng minh nó. Từ mỗi ô có một đường đi theo các mũi tên tới mỗi ô khác, nên bốn mệnh đề tương đương.
:::

Chương 1 đã phát biểu tiên đề chọn cùng với các tiên đề khác của ZFC (@def:zfc-choice). Chương này đưa ra các dạng tương đương và các ứng dụng của nó. Định lý sắp thứ tự tốt của Zermelo suy ra từ tiên đề chọn bằng một phép đệ quy siêu hạn, và định lý Hartogs của Chương 6 làm cho phép đệ quy dừng. Bổ đề Zorn suy ra theo cùng cách đó. Bổ đề Zorn là dạng mà phần lớn đại số dùng: nó cho một thứ tự toàn phần mở rộng một thứ tự bộ phận, một tập độc lập tối đại trong một đồ thị, và một cơ sở của mỗi không gian vectơ. Các mục cuối xem xét những dạng yếu hơn của tiên đề chọn, những gì chúng chứng minh được, và Mathlib, nơi tiên đề chọn là một tiên đề của logic.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu tiên đề chọn dưới dạng một hàm chọn, một tích khác rỗng, một nghịch đảo phải của một toàn ánh và một tập gặp mỗi tập của một họ rời nhau đúng một lần;
- chứng minh định lý sắp thứ tự tốt và bổ đề Zorn từ tiên đề chọn, bằng đệ quy siêu hạn;
- chứng minh rằng tiên đề chọn, định lý sắp thứ tự tốt, bổ đề Zorn và tính so sánh được tương đương trên ZF;
- dùng bổ đề Zorn, bổ đề Tukey và nguyên lý cực đại Hausdorff để chứng minh rằng các đối tượng tối đại tồn tại;
- tính một mở rộng tuyến tính và một xích tối đại của một poset hữu hạn, bằng @alg:cho-linear-extension và @alg:cho-maximal-chain;
- nói được tiên đề chọn đếm được và tiên đề chọn phụ thuộc chứng minh được gì, và ở đâu một chứng minh thực hiện vô hạn lần chọn;
- đọc các phát biểu Mathlib `Classical.choice`, `zorn_le`, `zorn_subset` và `Function.Embedding.total`.

## Kiến thức cần có

Bạn cần thứ tự bộ phận và thứ tự toàn phần, cận trên và phần tử tối đại từ F1, Chương 6 (@def:partial-order, @def:total-order, @def:upper-bound, @def:maximal-element), và nghịch đảo phải từ F1, Chương 5 (@def:left-inverse). Bạn cần tiên đề chọn từ Chương 1 (@def:zfc-choice), thứ tự tốt và số thứ tự từ Chương 3 (@def:wo-well-order, @thm:wo-ordinal-type), đệ quy siêu hạn từ Chương 4 (@thm:tfr-recursion), và định lý Hartogs cùng bản số từ Chương 6 (@thm:crd-hartogs, @def:crd-cardinal).
