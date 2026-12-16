---
title: Tóm tắt
source: content/F3-set-theory/07-axiom-of-choice/summary.md
source_hash: "1aacd616"
translator: agent
reviewed_by: ""
---

- Một hàm chọn cho một tập $\mathcal{F}$ gồm các tập khác rỗng chọn $f(X) \in X$ với mỗi $X \in \mathcal{F}$ (@def:cho-choice-function). Trên ZF, tiên đề chọn tương đương với việc một tích các tập khác rỗng là khác rỗng, với việc mỗi toàn ánh có một nghịch đảo phải, và với việc mỗi họ rời nhau có một tập đại diện (@prop:cho-forms).
- Với tiên đề chọn, mỗi tập có một thứ tự tốt (@thm:cho-well-ordering). Chứng minh liệt kê tập bằng một phép đệ quy siêu hạn áp dụng một hàm chọn cho phần còn lại, và định lý Hartogs làm cho nó dừng. Vậy mỗi tập có một bản số (@cor:cho-cardinal).
- Một xích là một tập con mà trên đó thứ tự là toàn phần (@def:cho-chain). Bổ đề Zorn: nếu mỗi xích của một thứ tự bộ phận có một cận trên thì có một phần tử tối đại (@thm:cho-zorn). Chứng minh leo lên bằng các cận trên chặt và dừng nhờ định lý Hartogs. Với các poset hữu hạn, @alg:cho-maximal-chain tìm một xích tối đại mà không cần tiên đề chọn.
- Tính so sánh được của hai tập bất kỳ cho các thứ tự tốt (@prop:cho-comparability). Tiên đề chọn, định lý sắp thứ tự tốt, bổ đề Zorn và tính so sánh được tương đương trên ZF (@thm:cho-equivalence).
- Mỗi thứ tự bộ phận có một mở rộng tuyến tính (@thm:cho-szpilrajn); @alg:cho-linear-extension dựng một mở rộng như thế cho một poset hữu hạn. Một họ có đặc trưng hữu hạn khi một tập thuộc họ đúng khi các tập con hữu hạn của nó thuộc họ (@def:cho-finite-character). Bổ đề Tukey và nguyên lý cực đại Hausdorff suy ra từ bổ đề Zorn (@prop:cho-tukey, @prop:cho-hausdorff), và chúng cho các tập độc lập tối đại và các cơ sở của không gian vectơ.
- Tiên đề chọn đếm được và tiên đề chọn phụ thuộc là các tiên đề yếu hơn (@def:cho-countable-choice, @def:cho-dependent-choice). Tiên đề chọn đếm được chứng minh rằng một hợp đếm được các tập đếm được là đếm được (@prop:cho-countable-union). Tiên đề chọn phụ thuộc chứng minh rằng một quan hệ không có dãy giảm vô hạn nào là bị chặn dưới tốt (@prop:cho-descending).
- ZF không chứng minh và cũng không bác bỏ được tiên đề chọn, nếu ZF phi mâu thuẫn (Gödel, Cohen). Với tiên đề chọn, một quả cầu có thể được cắt thành hữu hạn mảnh ghép lại thành hai quả cầu (Banach và Tarski).
- Trong Mathlib, tiên đề chọn là tiên đề `Classical.choice` của logic, và `zorn_le`, `zorn_subset`, `WellOrderingRel`, `Function.Embedding.total` và `extend_partialOrder` phát biểu các kết quả của chương này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{CC}$ | tiên đề chọn đếm được | @sec:cho-weak-forms |
| $\mathsf{DC}$ | tiên đề chọn phụ thuộc | @sec:cho-weak-forms |
