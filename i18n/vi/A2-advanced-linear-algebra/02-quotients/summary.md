---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/02-quotients/summary.md
source_hash: "e254c157"
translator: agent
reviewed_by: ""
---

- Một lớp kề của một không gian con $W$ là một tập $v + W$. Hai lớp kề thì bằng nhau hoặc rời nhau, và $u + W = v + W$ khi và chỉ khi $u - v \in W$ (@prop:quo-coset-equal). Tập nghiệm của một hệ có nghiệm $Ax = b$ là một lớp kề của $\ker A$.
- Các lớp kề tạo thành không gian thương $V/W$, với $(u + W) + (v + W) = (u + v) + W$ và $c(v + W) = cv + W$. Các quy tắc này không phụ thuộc vào các đại diện. Ánh xạ thương $q(v) = v + W$ là tuyến tính và toàn ánh, với hạt nhân $W$.
- Nếu một cơ sở của $W$ được mở rộng thành một cơ sở của $V$, thì các lớp kề của các vectơ mới tạo thành một cơ sở của $V/W$. Trong trường hợp hữu hạn chiều, $\dim V/W = \dim V - \dim W$ (@thm:quo-dimension).
- Trong $F^n/W$, mỗi lớp kề có một dạng chuẩn, tìm được bằng cách rút gọn theo cơ sở bậc thang rút gọn của $W$ (@alg:quo-normal-form).
- Một ánh xạ tuyến tính bằng không trên $W$ phân tích qua $V/W$ theo đúng một cách (@thm:quo-universal). Định lý đẳng cấu thứ nhất: $V/\ker T \cong \operatorname{im} T$. Nó lại cho ta định lý hạng và số khuyết.
- Định lý đẳng cấu thứ hai: $U/(U \cap W) \cong (U + W)/W$. Định lý thứ ba: $(V/U)/(W/U) \cong V/W$ với $U \subseteq W$. Các không gian con của $V/U$ tương ứng với các không gian con của $V$ chứa $U$.
- Đối chiều của $W$ là $\dim V/W$. Nó có thể hữu hạn trong không gian vô hạn chiều. Các bội của một đa thức $p$ có đối chiều $\deg p$ trong $F[x]$, và số dư là dạng chuẩn.
- Một dãy ánh xạ là khớp khi mỗi ảnh là hạt nhân tiếp theo. Mọi dãy khớp ngắn $0 \to U \to V \to W \to 0$ của các không gian vectơ đều chẻ ra, nên $\dim V = \dim U + \dim W$. Với các nhóm abel, điều này có thể không đúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V/W$ | không gian thương của một không gian vectơ theo một không gian con | @sec:quo-quotient-space |
| $\operatorname{codim} W$ | đối chiều của một không gian con | @sec:quo-codimension |
