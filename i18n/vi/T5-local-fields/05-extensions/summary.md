---
title: "Tóm tắt"
source: content/T5-local-fields/05-extensions/summary.md
source_hash: "9724a257"
translator: agent
reviewed_by: ""
---

- Trên một trường đầy đủ, hai chuẩn bất kỳ trên một không gian vectơ hữu hạn chiều đều tương đương, và không gian đó đầy đủ (@thm:lext-norms). Vậy một mở rộng hữu hạn $L$ của một trường đầy đủ có nhiều nhất một giá trị tuyệt đối thác triển giá trị tuyệt đối đã cho (@cor:lext-unique).
- Với $K$ đầy đủ và phi Archimedes, giá trị tuyệt đối này tồn tại: $\lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n}$, và $\mathcal{O}_L$ là bao đóng nguyên của $\mathcal{O}_K$ (@thm:lext-extension). Các phần tử liên hợp có cùng độ lớn (@cor:lext-conjugates).
- Đối với một trường đầy đủ với một định giá rời rạc, ta có $n = ef$, và các phần tử $w_i\Pi^j$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$ (@thm:lext-ef). Các số $e$ và $f$ có tính nhân trong các tháp mở rộng (@prop:lext-tower).
- Nếu giá trị tuyệt đối chỉ có một cách thác triển thì độ khuyết là $\frac n{ef}$. Nó có thể lớn hơn $1$ nếu $K$ không đầy đủ, hoặc nếu định giá không rời rạc (@ex:lext-defect, @ex:lext-defect-complete).
- Một cạnh của đa giác Newton với hệ số góc $-m$ và độ dài $l$ ứng với đúng $l$ nghiệm có định giá $m$ (@thm:lext-newton-polygon). Trên một trường đầy đủ, mỗi hệ số góc cho một nhân tử (@cor:lext-slopes), và một nhân tử đơn của đa thức thặng dư cho một nhân tử bất khả quy với $e$ và $f$ đã biết (@prop:lext-residual).
- Nếu $a$ tách được và $b$ gần $a$ hơn mọi phần tử liên hợp khác của $a$ thì $K(a) \subseteq K(b)$ (@thm:lext-krasner). Vậy các đa thức gần nhau cho cùng một trường (@prop:lext-near-polynomials), và mỗi mở rộng hữu hạn của $\mathbb{Q}_p$ là một bổ sung đầy đủ của một trường số (@cor:lext-number-field).
- Đối với một mở rộng tách được hữu hạn $L$ của một trường $K$ bất kỳ với một chỗ $v$, đại số $L \otimes_K K_v$ là tích của các bổ sung đầy đủ $L_w$ với $w \mid v$ (@thm:lext-tensor). Bậc và vết là tổng của các bậc và vết địa phương, và chuẩn là một tích (@cor:lext-local-norm).
- Trong một mở rộng Galois, nhóm Galois hoán vị các chỗ nằm trên $v$ một cách bắc cầu, và $D_w \cong \operatorname{Gal}(L_w/K_v)$ (@thm:lext-decomposition).
- Trường $\bar{\mathbb{Q}}_p$ không đầy đủ (@prop:lext-not-complete). Bổ sung đầy đủ $\mathbb{C}_p$ của nó đóng đại số (@thm:lext-complex).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert x \rVert$ | một chuẩn trên một không gian vectơ trên một trường có giá trị tuyệt đối | @sec:lext-norms |
| $e(L/K)$ | chỉ số phân nhánh, tức là chỉ số của nhóm giá trị của $K$ trong nhóm giá trị của $L$ | @sec:lext-ef |
| $f(L/K)$ | bậc thặng dư, tức là bậc của mở rộng các trường thặng dư | @sec:lext-ef |
| $L_w$ | bổ sung đầy đủ của $L$ tại chỗ $w$ | @sec:lext-several |
| $w \mid v$ | chỗ $w$ của $L$ nằm trên chỗ $v$ của $K$ | @sec:lext-several |
| $D_w$ | nhóm phân rã của $w$, tức là nhóm ổn định của $w$ trong nhóm Galois | @sec:lext-galois |
| $\mathbb{C}_p$ | trường các số phức $p$-adic, bổ sung đầy đủ của một bao đóng đại số của $\mathbb{Q}_p$ | @sec:lext-complex |
