---
title: Tóm tắt
source: content/F3-set-theory/04-transfinite-recursion/summary.md
source_hash: "f80bb0a9"
translator: agent
reviewed_by: ""
---

- Quy nạp siêu hạn chứng minh một mệnh đề cho mỗi điểm của một thứ tự tốt, và cho mỗi số thứ tự, từ một bước duy nhất: nếu nó đúng dưới $\alpha$, thì nó đúng tại $\alpha$ (@thm:tfr-induction). Bước này tách thành các trường hợp $0$, số thứ tự kế tiếp và giới hạn (@prop:tfr-induction-three). Cần trường hợp giới hạn để vượt qua $\omega$.
- Một quan hệ là bị chặn dưới tốt khi mỗi tập con khác rỗng có một phần tử tối tiểu (@def:tfr-well-founded). Quy nạp có hiệu lực trên mỗi quan hệ bị chặn dưới tốt (@prop:tfr-well-founded-induction). Quan hệ thuộc là bị chặn dưới tốt trên mỗi tập theo tiên đề chính quy, và mỗi lớp khác rỗng có một phần tử $\in$-tối tiểu (@prop:tfr-epsilon-well-founded).
- Hạng của một điểm của một quan hệ bị chặn dưới tốt hữu hạn là độ dài của xích giảm dài nhất từ nó. @alg:tfr-rank tính nó bằng đệ quy và tìm các chu trình.
- Một hàm lớp được cho bởi một công thức (@def:tfr-class-function). Với mỗi hàm lớp $G$ có đúng một hàm lớp $F$ trên các số thứ tự với $F(\alpha) = G(F \restriction \alpha)$ (@thm:tfr-recursion, @prop:tfr-recursion-unique). Chứng minh ghép các xấp xỉ, và nó dùng tiên đề thay thế để gom chúng lại tại một giới hạn. Điều tương tự đúng trên một quan hệ bị chặn dưới tốt (@thm:tfr-recursion-wf).
- Đệ quy với ba trường hợp cho $F(0)$, $F(\alpha + 1)$ từ $F(\alpha)$, và $F(\lambda)$ từ các giá trị trước đó (@prop:tfr-three-cases). Các ví dụ là các lần lặp của một hàm, tổng $\alpha + \beta$ với $1 + \omega = \omega \ne \omega + 1$, và các tầng $V_\alpha$.
- Một hàm chuẩn tắc là tăng ngặt và liên tục tại các giới hạn (@def:tfr-normal). Nó có $f(\alpha) \ge \alpha$, và $\sup_n f^n(\alpha)$ là điểm bất động nhỏ nhất của nó lớn hơn hoặc bằng $\alpha$ (@thm:tfr-fixed-point). Điểm bất động nhỏ nhất của $\alpha \mapsto \omega + \alpha$ là $\omega^2$.
- Một quan hệ bị chặn dưới tốt và ngoại diên trên một tập đẳng cấu với $\in$ trên đúng một tập bắc cầu, qua phép co $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$ (@def:tfr-extensional, @thm:tfr-mostowski). Phép co của một thứ tự tốt là kiểu thứ tự của nó. @alg:tfr-collapse tính phép co của một quan hệ hữu hạn dưới dạng mã Ackermann.
- Trong Mathlib, `WellFounded.fix` là đệ quy trên một quan hệ bị chặn dưới tốt, `Ordinal.limitRecOn` là đệ quy với ba trường hợp, `Order.IsNormal` là một hàm chuẩn tắc và `Ordinal.nfp` là điểm bất động tiếp theo. Mathlib không có phép co Mostowski.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{pred}_{R}(x)$ | tập các phần tử đứng trước $x$ theo một quan hệ $R$ | @sec:tfr-well-founded |
| $\operatorname{rk}_{R}(x)$ | hạng của $x$ trong một quan hệ bị chặn dưới tốt $R$ | @sec:tfr-well-founded |
| $\pi$ | phép co Mostowski của một quan hệ bị chặn dưới tốt và ngoại diên | @sec:tfr-mostowski |
