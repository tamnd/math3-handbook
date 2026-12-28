---
title: "Tóm tắt"
source: content/F13-proof-theory/09-bounded-arithmetic/summary.md
source_hash: "d93e83dc"
translator: agent
reviewed_by: ""
---

- Một hạng thức với $+$ và $\cdot$ làm cho một số dài thêm theo một thừa số hằng. Ký hiệu $\#$ nhân các độ dài với nhau, và các hạng thức có ký hiệu này có các đa thức làm độ dài (@prop:barm-growth).
- Nếu $\mathsf{I}\Delta_0$ chứng minh rằng một số nào đó tồn tại, thì một hạng thức chặn số ấy (@thm:barm-parikh). Vì vậy $\mathsf{I}\Delta_0$ không chứng minh rằng $2^x$ tồn tại (@cor:barm-no-exponential).
- Đệ quy theo các chữ số có $|z|$ bước. Cùng với một cận cho các giá trị, nó cho đúng các hàm tính được trong thời gian đa thức (@thm:barm-cobham).
- Một công thức $\Sigma^b_1$ có một lượng từ tồn tại có cận, đứng trước một công thức không có lượng từ. Các công thức này định nghĩa các tập thuộc NP (@thm:barm-np). Với $i$ lượng từ luân phiên nhau, ta được mức $i$ của hệ phân cấp đa thức.
- Quy nạp đa thức đi từ một nửa của $x$ đến $x$. Lý thuyết $\mathsf{S}^i_2$ có phép quy nạp này cho các công thức $\Sigma^b_i$, và $\mathsf{T}^i_2$ có quy nạp thông thường cho chúng. Các lý thuyết ấy tạo thành một cái thang (@prop:barm-s-in-t, @thm:barm-t-in-s).
- Từ một chứng minh trong $\mathsf{S}^1_2$ của $\forall x \, \exists y \, A$ với $A$ thuộc $\Sigma^b_1$, ta được một hàm thuộc $\mathsf{FP}$ tìm ra $y$ (@thm:barm-witnessing). Cận của công thức quy nạp trở thành cận của phép đệ quy.
- Nếu $\mathsf{S}^1_2$ chứng minh rằng một tập thuộc NP và thuộc coNP, thì tập ấy thuộc P (@cor:barm-delta).
- Nếu $\mathsf{T}^i_2 = \mathsf{S}^{i + 1}_2$ với một $i \ge 1$ nào đó, thì hệ phân cấp đa thức sụp đổ (@thm:barm-collapse). Không ai biết có hai lý thuyết nào của cái thang bằng nhau hay không (tháng 12 năm 2026).
- Một chương trình thực hiện các phép đệ quy bị chặn và đếm số bước (@alg:barm-recursion).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{I}\Delta_0$ | số học với quy nạp cho các công thức bị chặn | @sec:barm-parikh |
| $\lvert x \rvert$ | số chữ số nhị phân của $x$ | @sec:barm-smash |
| $x \mathbin{\#} y$ | $2^{\lvert x \rvert \cdot \lvert y \rvert}$ | @sec:barm-smash |
| $\mathsf{FP}$ | các hàm tính được trong thời gian đa thức | @sec:barm-cobham |
| $\mathcal{C}$ | các hàm được tạo ra bằng phép hợp và đệ quy bị chặn theo ký hiệu | @sec:barm-cobham |
| $\mathrm{sh}(x, z)$ | số $x$ bỏ đi $\lvert z \rvert$ chữ số cuối | @sec:barm-cobham |
| $\mathrm{top}(x, u)$ | số do $u$ chữ số đầu của $x$ tạo thành | @sec:barm-theories |
| $\Sigma^b_i$, $\Pi^b_i$ | các lớp công thức theo các lượng từ bị chặn | @sec:barm-formulas |
| $\mathsf{BFP}$ | lý thuyết nền, với một ký hiệu cho mỗi hàm thuộc $\mathsf{FP}$ | @sec:barm-theories |
| $\langle y, z \rangle$, $\ell$, $r$ | cặp của hai số, và hai phần của nó | @sec:barm-theories |
| $\mathsf{S}^i_2$, $\mathsf{T}^i_2$ | các lý thuyết với quy nạp đa thức và với quy nạp thông thường cho $\Sigma^b_i$ | @sec:barm-theories |
| $\mathsf{S}_2$ | hợp của mọi $\mathsf{S}^i_2$ | @sec:barm-theories |
