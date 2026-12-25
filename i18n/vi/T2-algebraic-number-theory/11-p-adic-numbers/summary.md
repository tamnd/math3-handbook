---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/summary.md
source_hash: "f25c9192"
translator: agent
reviewed_by: ""
---

- Các giá trị tuyệt đối có cùng các dãy hội tụ là lũy thừa của nhau (@prop:padl-equivalent), và các lớp của chúng là các chỗ. Các chỗ của $\mathbb{Q}$ là $\infty$ và các số nguyên tố (@thm:padl-ostrowski).
- Với một số hữu tỉ khác không, tích trên mọi chỗ là $1$ (@prop:padl-product).
- $\mathbb{Z}_p$ là một vành định giá rời rạc compact với phần tử đơn trị hóa $p$ (@prop:padl-ring, @prop:padl-compact). Các phần tử của nó là các dãy chữ số (@thm:padl-expansion), và các dãy tuần hoàn là các số hữu tỉ (@prop:padl-periodic).
- Nếu $f(a)$ nhỏ hơn bình phương của $f'(a)$ thì có một nghiệm gần $a$, và phương pháp Newton tăng gấp đôi số chữ số (@thm:padl-hensel). Một phần tử khả nghịch là một bình phương nếu nó là một bình phương modulo $p$, hoặc modulo $8$ với $p = 2$ (@prop:padl-squares).
- Một chuỗi lũy thừa có nhiều nhất $N$ không điểm trong $\mathbb{Z}_p$, trong đó $N$ là chỉ số cuối cùng với hệ số lớn nhất (@thm:padl-strassmann). Vậy $x^2 + 7 = 2^n$ chỉ có các nghiệm với $n = 3, 4, 5, 7, 15$ (@thm:padl-nagell).
- Một đường cônic trên $\mathbb{Q}$ có một điểm hữu tỉ khi và chỉ khi nó có một điểm tại mọi chỗ (@thm:padl-ternary). Điều này cũng đúng với mọi dạng toàn phương (@thm:padl-hasse-minkowski, được phát biểu), nhưng không đúng với các đường cong bậc ba.
- Bổ sung đầy đủ của $K$ tại một nguyên tố có bậc $ef$ trên $\mathbb{Q}_p$ (@thm:padl-local-degree). Các nguyên tố trên $p$ là các nhân tử của một đa thức tối tiểu trên $\mathbb{Q}_p$ (@thm:padl-factors).
- Các chỗ của $K$ là các nguyên tố của nó và các phép nhúng của nó sai khác phép lấy liên hợp, và công thức tích đúng (@thm:padl-places).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert x \rvert_\infty$ | giá trị tuyệt đối thông thường trên $\mathbb{Q}$ | @sec:padl-absolute-values |
| $\mathbb{Q}_p$ | trường các số $p$-adic | @sec:padl-field |
| $\mathbb{Z}_p$ | vành các số nguyên $p$-adic | @sec:padl-field |
| $\lvert x \rvert_{\mathfrak{p}}$ | giá trị tuyệt đối của nguyên tố $\mathfrak{p}$, với $\lvert p \rvert_{\mathfrak{p}} = p^{-ef}$ | @sec:padl-places |
| $K_{\mathfrak{p}}$ | bổ sung đầy đủ của $K$ tại $\mathfrak{p}$ | @sec:padl-places |
| $\mathcal{O}_{\mathfrak{p}}$ | hình cầu đơn vị đóng của $K_{\mathfrak{p}}$ | @sec:padl-places |
