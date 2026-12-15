---
title: Tóm tắt
source: content/F1-proofs/03-proofs/summary.md
source_hash: "ee3b5f1d"
translator: agent
reviewed_by: ""
---

- Một chứng minh là một chuỗi hữu hạn các mệnh đề. Mỗi mệnh đề là một tiên đề, một định nghĩa, một định lý đã có, một giả thiết, hoặc suy ra từ các mệnh đề trước đó bằng một quy tắc của logic (@def:proof). Các ví dụ không phải là chứng minh.
- Một số nguyên $n$ là số chẵn nếu $n = 2k$ và là số lẻ nếu $n = 2k + 1$ với một số nguyên $k$ (@def:even, @def:odd). Mỗi số nguyên là số chẵn hoặc số lẻ, và không số nguyên nào vừa chẵn vừa lẻ (@prop:even-or-odd).
- Một chứng minh trực tiếp của “nếu $P$ thì $Q$” giả sử $P$, khai triển các định nghĩa, và đi tới $Q$. Tổng của hai số nguyên lẻ là số chẵn (@prop:sum-of-odds-even), và tích của chúng là số lẻ (@prop:pf-odd-product).
- Một chứng minh bằng phản đảo chứng minh “nếu không $Q$ thì không $P$”. Nó chỉ ra rằng $n^2$ chẵn chỉ khi $n$ chẵn (@prop:square-even-iff).
- Một chứng minh bằng phản chứng giả sử phủ định và đi tới một mệnh đề sai. Nó chỉ ra rằng không có số hữu tỉ nào có bình phương bằng 2, nên $\sqrt2$ là số vô tỉ (@thm:no-rational-square-two).
- Một chứng minh chia trường hợp chứng minh kết luận trong từng trường hợp, và các trường hợp phải phủ hết mọi khả năng. Một chứng minh vét cạn kiểm tra lần lượt hữu hạn trường hợp.
- Một phản ví dụ bác bỏ một mệnh đề “với mọi”. Nó phải thỏa giả thiết và không thỏa kết luận. Công thức $n^2 + n + 41$ cho số nguyên tố với $n$ từ 0 đến 39 và thất bại tại $n = 40$.
- Trong Lean, `intro` lấy một đối tượng tùy ý hoặc một giả thiết, `rcases` lấy ra một nhân chứng hoặc tách các trường hợp, `exact` khép lại một mục tiêu, `apply` dùng một định lý, và `by_contra` mở đầu một chứng minh bằng phản chứng.

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Q}$ | tập các số hữu tỉ | @sec:proof-by-contradiction |
