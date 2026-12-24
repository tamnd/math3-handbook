---
title: "Tóm tắt"
source: content/A7-commutative-algebra/03-noetherian-artinian/summary.md
source_hash: "1a3beceb"
translator: agent
reviewed_by: ""
---

- Các thương, các địa phương hóa, các đại số hữu hạn sinh và các tích hữu hạn của các vành Noether đều là Noether (@prop:nart-stability). Trong một vành Noether, quy nạp Noether chứng minh một tính chất cho mọi iđêan từ một bước (@prop:nart-noetherian-induction).
- Trong một vành Noether, một lũy thừa của $\operatorname{rad}(I)$ nằm trong $I$, và căn lũy linh là lũy linh (@prop:nart-radical-power). Điều này không đúng trong $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$.
- Định lý Cohen: một vành là Noether khi các iđêan nguyên tố của nó hữu hạn sinh (@thm:nart-cohen). Một vành có mọi iđêan nguyên tố đều chính là một vành iđêan chính (@prop:nart-principal-primes).
- Trong một vành Artin, mọi iđêan nguyên tố đều tối đại (@prop:nart-primes-maximal), chỉ có hữu hạn iđêan tối đại (@prop:nart-finite-maximal), và căn lũy linh, tức là giao của chúng, là lũy linh (@cor:nart-artinian-radical).
- Nếu một tích các iđêan tối đại bằng $0$, thì vành là Noether đúng khi nó là Artin, và khi đó nó có độ dài hữu hạn (@lem:nart-chain-length).
- Định lý Akizuki: một vành là Artin đúng khi nó là Noether và mọi iđêan nguyên tố đều tối đại (@thm:nart-akizuki).
- Một vành Artin là tích của các địa phương hóa của nó tại hữu hạn iđêan tối đại của nó, và cách tách thành các vành địa phương này là duy nhất (@thm:nart-structure). Vành đó có $2^r$ phần tử lũy đẳng, với $r$ là số iđêan tối đại.
- Một vành địa phương Artin $(A, \mathfrak{m}, k)$ có $\mathfrak{m}^n = 0$ và $\ell(A) = \sum_i \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1}$ (@prop:nart-local-length).
- Một đại số hữu hạn chiều trên một trường $k$ có $\dim_k A = \sum_i \ell(A_{\mathfrak{m}_i}) [A/\mathfrak{m}_i : k]$ (@prop:nart-finite-algebra).
- Một vành Noether là Artin đúng khi phổ của nó hữu hạn và rời rạc (@cor:nart-discrete).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ell(M)$ | độ dài của một môđun $M$, tức là độ dài của một dãy hợp thành | @sec:nart-akizuki |
| $(P : a)$ | iđêan các $x$ với $xa$ thuộc $P$ | @sec:nart-cohen |
| $(A, \mathfrak{m}, k)$ | một vành địa phương $A$ với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k$ | @sec:nart-local |
