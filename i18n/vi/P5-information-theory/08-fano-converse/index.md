---
title: "Bất đẳng thức Fano và phần đảo"
source: content/P5-information-theory/08-fano-converse/index.md
source_hash: "1bd4fbb0"
translator: agent
reviewed_by: ""
---

Một người chọn một trong 1000 số, mỗi số với xác suất như nhau. Bạn được xin một gợi ý mang 3 bit thông tin, rồi bạn đoán. Gợi ý có thể khéo léo đến mức nào tùy bạn. Bạn đoán đúng thường xuyên đến đâu?

Số được chọn chứa $\log 1000 = 9.97$ bit, nên khoảng 7 bit vẫn chưa được biết. Bất đẳng thức Fano biến các bit còn thiếu thành sai số: ít nhất 59 phần trăm các lần đoán của bạn là sai. Cận này không hỏi gợi ý được tạo ra thế nào hay bạn đoán ra sao.

Một mã cho một kênh có nhiễu chơi cùng trò chơi đó, như @fig:cnvs-block cho thấy. Thông điệp là số bí mật, từ nhận được là gợi ý, và bộ giải mã là người đoán. Chương 7 cho biết gợi ý có thể mang bao nhiêu bit. Vậy ta được một cận cho sai số của mọi mã, kể cả những mã mà chưa ai tìm ra.

::: figure fig:cnvs-block {fig=p5-cnvs-block width=1.0}
Một mã cho một kênh. Bộ mã hóa biến thông điệp $m$ thành một từ gồm $n$ chữ cái, kênh làm thay đổi một số chữ cái, và bộ giải mã đoán thông điệp dựa vào từ đầu ra.
:::

Một định lý nói rằng “không mã nào làm được điều này” được gọi là một phần đảo. Chương này chứng minh hai phần đảo cho dung lượng. Phần đảo thứ nhất giữ sai số cách xa 0 khi tốc độ lớn hơn dung lượng, còn phần đảo thứ hai đẩy sai số tới 1. Ta cũng hỏi liệu một bên gửi quan sát được bên nhận có thể làm tốt hơn không.

Bất đẳng thức Fano không cần đến kênh. Mục cuối cùng dùng bất đẳng thức này trong thống kê, nơi tự nhiên là bên gửi và dữ liệu là từ nhận được. Trong thống kê, bất đẳng thức Fano cho biết một ước lượng từ $n$ quan sát có thể chính xác nhất đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- chặn độ bất định còn lại sau một phép đoán bằng xác suất để phép đoán đó sai, và ngược lại;
- chặn hiệu của hai entropy bằng khoảng cách biến phân toàn phần của hai phân phối;
- mô tả một mã bằng tốc độ, sai số trung bình và sai số lớn nhất của mã, và tìm bộ giải mã tốt nhất cho một bộ mã hóa cho trước;
- chứng minh rằng một mã có tốc độ lớn hơn dung lượng phải có sai số, cả theo khối và theo bit;
- nói được vì sao phản hồi không làm tăng dung lượng của một kênh không nhớ, và phản hồi có ích cho việc gì;
- chứng minh rằng khi tốc độ lớn hơn dung lượng, các mã dài hầu như luôn sai;
- suy ra một cận dưới cho sai số của mọi hàm ước lượng từ một tập các phân phối khó phân biệt.

## Kiến thức cần có

Chương 1: @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions, @thm:entr-concave. Chương 2: @def:mutu-divergence, @thm:mutu-nonnegative, @prop:mutu-forms, @thm:mutu-chain-rule, @thm:mutu-jointly-convex, @def:mutu-markov-triple, @thm:mutu-data-processing. Các bài tập còn dùng @thm:mutu-pinsker. Chương 7: @def:cpty-dmc, @def:cpty-capacity, @thm:cpty-kkt, @prop:cpty-examples, @thm:cpty-symmetric, @cor:cpty-minimax, @thm:cpty-n-letters. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:hoeffding, @thm:jensen, @def:geometric, và [[total-variation-distance|khoảng cách biến phân toàn phần]] $d_{TV}$ cùng với @prop:markov-tv-formula và @lem:coupling-inequality. Mục cuối cùng dùng một không gian mêtric từ N3.

Mọi bảng chữ cái đều hữu hạn và khác rỗng, $\log$ là lôgarit cơ số 2, và $\ln$ là lôgarit tự nhiên. Hàm $h$ là entropy nhị phân, $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, và $C$ là dung lượng của kênh đó. Như trước đây, $W_x$ là hàng của đầu vào $x$.

Các chương trình nằm trong `examples/P5/converse/`.
