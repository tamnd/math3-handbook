---
title: Tóm tắt
source: content/F5-computability/05-lambda-calculus/summary.md
source_hash: "a84f4560"
translator: agent
reviewed_by: ""
---

- λ-hạng thức được xét sai khác tương đương α, và phép thế tránh bắt biến (@def:lcalc-term, @prop:lcalc-substitution).
- Một bước co một redex $(\lambda x.\, M) N$ thành $M[N/x]$. Một dạng chuẩn β không có redex nào, và $\Omega$ không có dạng chuẩn (@def:lcalc-beta, @def:lcalc-normal-form, @alg:lcalc-reduce).
- Phép β-rút gọn có tính hợp lưu (@thm:lcalc-church-rosser), nên dạng chuẩn là duy nhất, và thứ tự chuẩn tìm ra chúng (@thm:lcalc-unique-normal-form, @thm:lcalc-standardization).
- Các số Church mang số học, và hàm đứng trước lặp trên các cặp (@prop:lcalc-arithmetic, @prop:lcalc-predecessor).
- Phép đệ quy là một điểm bất động, $\mathsf{Y} F$ hoặc $\Theta F$ (@thm:lcalc-fixed-point, @prop:lcalc-y-combinator).
- Các hàm λ-định nghĩa được chính là các hàm đệ quy bộ phận (@thm:lcalc-equivalence).
- Phép trừu tượng hóa ngoặc biến mọi λ-hạng thức thành $\mathsf{S}$ và $\mathsf{K}$ (@thm:lcalc-bracket).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M \mathrel{=_\alpha} N$ | tương đương α, bằng nhau sai khác tên các biến ràng buộc | @sec:lcalc-terms |
| $M \to_\beta N$ | một bước β-rút gọn | @sec:lcalc-beta |
| $M \twoheadrightarrow_\beta N$ | phép β-rút gọn trong không hoặc nhiều bước | @sec:lcalc-beta |
| $M \mathrel{=_\beta} N$ | phép chuyển đổi β, quan hệ tương đương nhỏ nhất chứa phép β-rút gọn | @sec:lcalc-beta |
| $\Omega$ | hạng thức $(\lambda x.\, x x)(\lambda x.\, x x)$, chỉ rút gọn về chính nó | @sec:lcalc-beta |
| $M \Rightarrow N$ | phép rút gọn song song các λ-hạng thức, co một tập bất kỳ các redex cùng lúc | @sec:lcalc-church-rosser |
| $c_n$ | số Church của $n$, hạng thức $\lambda f x.\, f^n x$ | @sec:lcalc-numerals |
| $\mathsf{Y}$ | tổ hợp tử điểm bất động của Curry $\lambda f.\, (\lambda x.\, f (x x))(\lambda x.\, f (x x))$ | @sec:lcalc-fixed-points |
| $\Theta$ | tổ hợp tử điểm bất động của Turing $A A$, với $A = \lambda x f.\, f (x x f)$ | @sec:lcalc-fixed-points |
| $\mathsf{S}$ | tổ hợp tử $\lambda x y z.\, x z (y z)$ | @sec:lcalc-combinators |
| $\mathsf{K}$ | tổ hợp tử $\lambda x y.\, x$ | @sec:lcalc-combinators |
