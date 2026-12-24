---
title: Tóm tắt
source: content/A5-galois-theory/01-field-extensions/summary.md
source_hash: "bffd43b6"
translator: agent
reviewed_by: ""
---

- Một mở rộng trường $L/K$ là một trường $L$ cùng với một trường con $K$ (@def:fext-extension). Khi đó $L$ là một không gian vectơ trên $K$, và số chiều của nó là bậc $[L : K]$. Mở rộng là hữu hạn khi bậc hữu hạn. Các trường trung gian tạo thành dàn các trường trung gian; $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có năm trường như vậy.
- $K(S)$ là trường con nhỏ nhất của $L$ chứa $K$ và $S$ (@def:fext-adjoin). Nó là mở rộng đơn khi $S$ là một phần tử. $\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2 + \sqrt 3)$ (@prop:fext-sqrt2-sqrt3).
- Một phần tử $\alpha$ là đại số trên $K$ khi nó là nghiệm của một đa thức khác không trên $K$, và là siêu việt trong trường hợp ngược lại (@def:fext-algebraic). Đa thức tối tiểu $m_\alpha$ của nó là phần tử sinh monic của hạt nhân của $f \mapsto f(\alpha)$, và nó bất khả quy.
- $K(\alpha) \cong K[x]/(m_\alpha)$, với cơ sở $1, \alpha, \dots, \alpha^{n-1}$, nên $[K(\alpha) : K] = \deg m_\alpha$ (@thm:fext-simple-structure, @thm:fext-degree-minpoly). Với $\alpha$ siêu việt, $K(\alpha)$ là một bản sao của trường các hàm hữu tỉ.
- Tích trong $K(\alpha)$ là tích modulo $m_\alpha$, và nghịch đảo đến từ thuật toán Euclid mở rộng: $1/(1 + \sqrt[3]{2} + \sqrt[3]{4}) = \sqrt[3]{2} - 1$.
- Phép nhân với $\alpha$ là một ánh xạ tuyến tính có đa thức tối tiểu là $m_\alpha$; trên $K(\alpha)$, ma trận của nó là ma trận đồng hành của $m_\alpha$. Định thức và vết của nó là chuẩn của mở rộng và vết của mở rộng (@def:fext-norm-trace). Chuẩn có tính nhân, và $N(1 + \sqrt[3]{2}) = 3$.
- Công thức tháp $[L : K] = [L : E][E : K]$ làm cho các bậc chia hết nhau. Vậy $[\mathbb{Q}(\sqrt[3]{2}, \omega) : \mathbb{Q}] = 6$, và $\sqrt 2 + \sqrt[3]{3}$ có bậc 6. Trường hợp thành $EF$ thỏa $[EF : F] \le [E : K]$, và $[EF : K] = [E : K][F : K]$ khi các bậc này nguyên tố cùng nhau (@prop:fext-compositum-degree).
- Một mở rộng hữu hạn là đại số (@thm:fext-finite-algebraic). Đa thức tối tiểu là quan hệ phụ thuộc tuyến tính đầu tiên giữa các lũy thừa. Các phần tử đại số tạo thành một trường con (@thm:fext-algebraic-subfield), nên các số đại số tạo thành một trường $\overline{\mathbb{Q}}$, trường này đại số nhưng không hữu hạn trên $\mathbb{Q}$. Đại số trên đại số thì đại số (@thm:fext-algebraic-tower).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L/K$ | một mở rộng trường: một trường $L$ với một trường con $K$ | @sec:fext-extensions |
| $[L : K]$ | bậc của $L$ trên $K$, số chiều của $L$ như một không gian trên $K$ | @sec:fext-extensions |
| $K(S)$, $K(\alpha)$ | trường con nhỏ nhất của $L$ chứa $K$ và $S$, hoặc $K$ và $\alpha$ | @sec:fext-adjoin |
| $m_\alpha$, $m_{\alpha, K}$ | đa thức tối tiểu của một phần tử $\alpha$ trên $K$ | @sec:fext-algebraic |
| $\mu_\beta$ | ánh xạ tuyến tính $x \mapsto \beta x$ của $L$ trên $K$ | @sec:fext-compute |
| $N_{L/K}(\beta)$ | chuẩn của mở rộng tại $\beta$, định thức của phép nhân với $\beta$ | @sec:fext-compute |
| $\operatorname{Tr}_{L/K}(\beta)$ | vết của mở rộng tại $\beta$, vết của phép nhân với $\beta$ | @sec:fext-compute |
| $EF$ | trường hợp thành của hai trường con $E$ và $F$ của một trường | @sec:fext-tower |
| $\overline{\mathbb{Q}}$ | trường các số đại số trong ℂ | @sec:fext-finite-algebraic |
