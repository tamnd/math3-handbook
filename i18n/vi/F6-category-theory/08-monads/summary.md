---
title: Tóm tắt
source: content/F6-category-theory/08-monads/summary.md
source_hash: "faf3c9a3"
translator: agent
reviewed_by: ""
---

- Các đơn tử danh sách, maybe, tập lũy thừa và tác động trên $\mathsf{Set}$ đều có một đơn vị $\eta$ và một phép nhân $\mu$ thỏa một luật đơn vị và một luật kết hợp (@sec:mnd-examples, @def:mnd-monad). Đối đơn tử là khái niệm đối ngẫu.
- Một đơn tử trên một tập sắp thứ tự bộ phận là một toán tử bao đóng, nên bao đóng Kuratowski của một không gian là một đơn tử (@prop:mnd-closure-operator). Mỗi phép liên hợp $F \dashv G$ cho đơn tử $G F$ và đối đơn tử $F G$ (@thm:mnd-from-adjunction).
- Một đại số trên $T$ là một ánh xạ $a \colon T(X) \to X$ với $a \circ \eta = 1$ và $a \circ \mu = a \circ T(a)$ (@def:mnd-algebra). Các đại số danh sách là các vị nhóm (@thm:mnd-list-monoids), và các đại số tập lũy thừa là các dàn đầy đủ (@prop:mnd-power-set-algebras).
- Phạm trù Kleisli có các cấu xạ $X \to T(Y)$ (@def:mnd-kleisli). Với đơn tử maybe, đó là phạm trù các hàm bộ phận (@prop:mnd-maybe-partial), và với đơn tử tập lũy thừa, đó là phạm trù các quan hệ.
- Mọi đơn tử đều đến từ phép liên hợp Eilenberg-Moore và từ phép liên hợp Kleisli (@thm:mnd-eilenberg-moore). Trong các phép liên hợp có đơn tử $T$, phép liên hợp Kleisli là vật đầu và phép liên hợp Eilenberg-Moore là vật cuối, qua các hàm tử so sánh (@thm:mnd-initial-terminal).
- Một bộ đối cân bằng chẻ được bảo toàn bởi mọi hàm tử (@def:mnd-split-coequalizer). Định lý Beck: một liên hợp phải là hàm tử đơn tử khi và chỉ khi nó tạo các bộ đối cân bằng của những cặp mà nó gửi tới các bộ đối cân bằng chẻ (@thm:mnd-beck). Nhóm, vành giao hoán và môđun có tính đơn tử trên $\mathsf{Set}$ (@prop:mnd-grp-monadic), còn không gian tôpô thì không (@prop:mnd-top-not-monadic).
- Các siêu lọc lập thành một đơn tử $\beta$ trên $\mathsf{Set}$, với $\beta X = X$ khi $X$ hữu hạn. Các đại số của nó là các không gian Hausdorff compact (@thm:mnd-manes).
- Một chương trình có hiệu ứng là một cấu xạ Kleisli, và bind là hợp thành Kleisli (@sec:mnd-programs). Đơn tử trạng thái đến từ phép liên hợp lũy thừa.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{C}_T$ | phạm trù Kleisli của một đơn tử $T$ trên một phạm trù $\mathcal{C}$ | @sec:mnd-kleisli |
| $\mathcal{C}^T$ | phạm trù Eilenberg-Moore gồm các đại số trên một đơn tử $T$ trên một phạm trù $\mathcal{C}$ | @sec:mnd-kleisli |
