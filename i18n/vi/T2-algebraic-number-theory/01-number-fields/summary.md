---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/01-number-fields/summary.md
source_hash: "6b7f1458"
translator: agent
reviewed_by: ""
---

- Một trường số $K$ là một trường có bậc hữu hạn $n$ trên $\mathbb{Q}$ (@def:nfld-number-field). Nó là $\mathbb{Q}[x]/(f)$ với một $f$ bất khả quy, và một chương trình tính toán trong nó bằng các đa thức modulo $f$ (@alg:nfld-arithmetic).
- Các số nguyên của $K$ là các nghiệm trong $K$ của các đa thức monic trong $\mathbb{Z}[x]$. Chúng tạo thành một vành $\mathcal{O}_K$ (@def:nfld-ring-of-integers), và $\alpha$ thuộc vành đó khi và chỉ khi đa thức tối tiểu của nó có hệ số nguyên (@prop:nfld-minimal-polynomial).
- $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$, mỗi phần tử của $K$ là một số nguyên của $K$ chia cho một số nguyên dương, và mỗi iđêan khác không của $\mathcal{O}_K$ chứa một số nguyên dương (@prop:nfld-fractions).
- Với $d$ không có nhân tử bình phương, các số nguyên của $\mathbb{Q}(\sqrt d)$ là $\mathbb{Z}[\sqrt d]$ với $d \equiv 2, 3 \pmod 4$ và $\mathbb{Z}[(1 + \sqrt d)/2]$ với $d \equiv 1 \pmod 4$ (@ex:nfld-quadratic). Trường $\mathbb{Q}(\sqrt[3]{10})$ có số nguyên $(1 + \sqrt[3]{10} + \sqrt[3]{100})/3$ (@ex:nfld-cbrt10).
- $K$ có $n$ phép nhúng vào $\mathbb{C}$, mỗi nghiệm của $f$ cho một phép nhúng (@prop:nfld-embeddings). Với $r_1$ phép nhúng thực và $r_2$ cặp phức, $r_1 + 2r_2 = n$ (@def:nfld-signature).
- $\mathcal{O}_K$ là một nhóm abel tự do hạng $n$ (@thm:nfld-integral-basis), và mọi iđêan khác không cũng vậy, với thương hữu hạn (@cor:nfld-ideal-rank). Một cơ sở $1, \alpha, \dots, \alpha^{n-1}$ của $\mathcal{O}_K$ không nhất thiết tồn tại (@def:nfld-power-basis).
- Nhà của $\alpha$ là giá trị tuyệt đối lớn nhất của một liên hợp (@def:nfld-house). Chỉ có hữu hạn số nguyên có bậc không quá $n$ và có nhà không quá $B$ (@thm:nfld-bounded), và @alg:nfld-bounded liệt kê chúng mà không làm tròn.
- Một số nguyên khác không có mọi liên hợp trong hình tròn đơn vị đóng là một căn của đơn vị (@thm:nfld-kronecker).
- Các căn của đơn vị trong $K$ tạo thành một nhóm cyclic hữu hạn có cấp chẵn $w_K$, và $\varphi(w_K)$ chia hết $n$ (@prop:nfld-roots-of-unity). Trong các trường bậc hai, $w_K = 4$ với $\mathbb{Q}(i)$, $w_K = 6$ với $\mathbb{Q}(\sqrt{-3})$, và $w_K = 2$ với các trường khác.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}_K$ | vành các số nguyên của $K$ | @sec:nfld-integers |
| $\sigma_i$ | phép nhúng thứ $i$ của $K$ vào $\mathbb{C}$ | @sec:nfld-embeddings |
| $r_1$ | số phép nhúng thực của $K$ | @sec:nfld-embeddings |
| $r_2$ | số cặp phép nhúng phức của $K$ | @sec:nfld-embeddings |
| $\operatorname{house}(\alpha)$ | giá trị tuyệt đối lớn nhất của một liên hợp của $\alpha$ | @sec:nfld-house |
| $\mu_K$ | nhóm các căn của đơn vị trong $K$ | @sec:nfld-roots-of-unity |
| $w_K$ | số căn của đơn vị trong $K$ | @sec:nfld-roots-of-unity |
