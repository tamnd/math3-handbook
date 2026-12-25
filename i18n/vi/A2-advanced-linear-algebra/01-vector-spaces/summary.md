---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/01-vector-spaces/summary.md
source_hash: "4900b0f7"
translator: agent
reviewed_by: ""
---

- Các số dư modulo $n$ lập thành một trường khi và chỉ khi $n$ là số nguyên tố (@thm:fld-fp-field). Nghịch đảo trong $\mathbb{F}_p$ đến từ đẳng thức Bézout và được tính bằng thuật toán Euclid mở rộng (@alg:fld-inverse-mod-p).
- Đặc số của một trường là số $m > 0$ nhỏ nhất với $m \cdot 1 = 0$, hoặc bằng 0 khi không có số nào như vậy. Nó bằng 0 hoặc là một số nguyên tố, và trường nguyên tố, trường con nhỏ nhất, là một bản sao của $\mathbb{Q}$ hoặc của $\mathbb{F}_p$.
- Không gian vectơ, phép khử và hạng hoạt động trên mọi trường. Hạng của một ma trận nguyên có thể giảm theo modulo một số nguyên tố chia hết mọi định thức con cấp lớn nhất của nó.
- Một họ $(v_i)_{i \in I}$ có thể có tập chỉ số bất kỳ. Các tổ hợp của nó có giá hữu hạn. Nó độc lập tuyến tính khi không có tổ hợp hữu hạn không tầm thường nào bằng không, và một cơ sở là một họ độc lập tuyến tính sinh ra không gian. Các đơn thức lập thành một cơ sở của $F[x]$; không gian các dãy $F^{\mathbb{N}}$ không có cơ sở đếm được.
- Bổ đề Zorn: một tập sắp thứ tự bộ phận khác rỗng trong đó mọi xích đều có cận trên thì có một phần tử tối đại. Nó cho mọi không gian một cơ sở, bổ sung mọi tập độc lập tuyến tính thành một cơ sở, và cho mọi không gian con một phần bù (@thm:fld-basis-exists).
- Hai cơ sở của một không gian có cùng lực lượng, đó là số chiều (@thm:fld-dimension-invariant). Số chiều phụ thuộc vào trường: $\dim_{\mathbb{R}} \mathbb{C} = 2$, và $\mathbb{R}$ có số chiều không đếm được trên $\mathbb{Q}$.
- Số không gian con có số chiều $k$ trong $\mathbb{F}_q^n$ là hệ số nhị thức Gauss @eq:fld-gaussian-binomial.
- Các ánh xạ tuyến tính từ $V$ vào $W$ lập thành một không gian $\operatorname{Hom}(V, W)$. Một ánh xạ tuyến tính được xác định bởi các giá trị của nó trên một cơ sở, và các giá trị này có thể chọn tùy ý (@thm:fld-free-on-basis). Trong trường hợp hữu hạn chiều, $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$.
- Một không gian trên $K$ là một không gian trên mỗi trường con $F$ của $K$. Công thức tháp: $\dim_F V = [K : F] \cdot \dim_K V$ (@thm:fld-tower). Một trường hữu hạn có $p^n$ phần tử, trong đó $p$ là đặc số của nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{F}_p$ | trường các số nguyên modulo một số nguyên tố $p$ | @sec:fld-fields |
| $\operatorname{char} F$ | đặc số của một trường | @sec:fld-fields |
| $F[x]$ | các đa thức theo $x$ có hệ số thuộc một trường | @sec:fld-spaces |
| $\dim_F V$ | số chiều của một không gian trên một trường cho trước | @sec:fld-dimension |
| $\operatorname{Hom}(V, W)$ | không gian các ánh xạ tuyến tính từ một không gian vào một không gian khác | @sec:fld-hom |
| $\operatorname{End}(V)$ | không gian các ánh xạ tuyến tính từ một không gian vào chính nó | @sec:fld-hom |
| $[K : F]$ | bậc của một mở rộng trường | @sec:fld-change-of-field |
