---
title: "Tóm tắt"
source: content/T5-local-fields/03-hensels-lemma/summary.md
source_hash: "8b171cc6"
translator: agent
reviewed_by: ""
---

- Cho $K$ là trường đầy đủ và $f \in \mathcal{O}[x]$ với $\bar f \neq 0$. Một phép phân tích $\bar f$ thành các nhân tử nguyên tố cùng nhau được nâng thành một phép phân tích $f = gh$ trên $\mathcal{O}$, trong đó $g$ giữ nguyên bậc (@thm:lhen-factorization). Nhóm giá trị có thể trù mật.
- Khi $g$ có hệ số cao nhất 1 thì chỉ có một cách nâng, trên mọi vành địa phương (@cor:lhen-unique-factors). Các rút gọn nguyên tố cùng nhau khi và chỉ khi $\operatorname{Res}(g, h)$ khả nghịch (@lem:lhen-coprime).
- Với một đa thức bất khả quy trên một trường đầy đủ, hệ số lớn nhất là hệ số đầu hoặc hệ số cuối. Nếu nó có hệ số cao nhất 1 và hạng tử tự do nguyên thì mọi hệ số đều nguyên (@cor:lhen-ends).
- Nếu $\lvert f(a) \rvert < \lvert f'(a) \rvert^2$ thì có đúng một nghiệm cách $a$ một khoảng nhỏ hơn $\lvert f'(a) \rvert$, và phương pháp Newton nhân đôi số chữ số (@prop:lhen-newton).
- Một trường địa phương có trường thặng dư gồm $q$ phần tử chứa đúng $q - 1$ căn của đơn vị có cấp nguyên tố cùng nhau với $p$ (@prop:lhen-roots-of-unity). Nếu $\lvert u - 1 \rvert < \lvert m \rvert^2$ thì $u$ là một lũy thừa bậc $m$ (@prop:lhen-powers).
- Với $n$ phương trình và $n$ ẩn, định thức $J$ của các đạo hàm thay cho $f'$ (@thm:lhen-several). Đối với các nhân tử, từ đó ta có điều kiện $\lVert f - g_0h_0 \rVert < \lvert \operatorname{Res}(g_0, h_0) \rvert^2$ (@cor:lhen-resultant).
- Trên một trường địa phương, các đa thức có một nghiệm chung trong $\mathcal{O}^n$ khi và chỉ khi chúng có một nghiệm chung modulo mỗi $\pi^m$. Đối với các dạng, ta dùng các nghiệm nguyên thủy (@prop:lhen-compactness).
- Một nghiệm trơn modulo $\pi$ được nâng, và trên nó có $q^{(n - 1)(m - 1)}$ nghiệm modulo $\pi^m$ (@prop:lhen-smooth). Trên một nghiệm kỳ dị, không có quy tắc nào như vậy (@ex:lhen-node).
- Một vành địa phương là vành Hensel nếu các nghiệm đơn được nâng. Với các vành định giá hạng một, tính chất này tương đương với việc nâng được các nhân tử nguyên tố cùng nhau và với điều kiện của Newton (@thm:lhen-henselian). Các phần tử đại số của $\mathbb{Z}_p$ tạo thành một vành Hensel không đầy đủ (@prop:lhen-algebraic).
- Để phân tích $f \in \mathbb{Z}[x]$, ta phân tích modulo một số nguyên tố, nâng với độ chính xác nhân đôi (@alg:lhen-lift), và kiểm tra các tích của các nhân tử đã nâng. Cận $(M + 2)^d$ cho biết bao nhiêu chữ số là đủ (@lem:lhen-coefficient-bound).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}$ | vành định giá của $K$, viết tắt của $\mathcal{O}_K$ | @sec:lhen-opening |
| $\bar f$ | rút gọn của đa thức $f$ modulo iđêan tối đại | @sec:lhen-factorization |
| $\lVert f \rVert$ | chuẩn Gauss của $f$, giá trị tuyệt đối lớn nhất của một hệ số | @sec:lhen-ends |
| $\operatorname{Res}(g, h)$ | kết thức, định thức của phép nhân với $h$ modulo $g$ | @sec:lhen-factorization |
| $J(x)$ | định thức của ma trận các đạo hàm của $n$ đa thức | @sec:lhen-several |
