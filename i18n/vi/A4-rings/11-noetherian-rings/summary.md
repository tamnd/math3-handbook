---
title: Tóm tắt
source: content/A4-rings/11-noetherian-rings/summary.md
source_hash: "66bfa0d6"
translator: agent
reviewed_by: ""
---

- Một môđun thỏa điều kiện dây chuyền tăng khi mọi dây chuyền các môđun con $N_1 \subseteq N_2 \subseteq \cdots$ đều dừng. Điều này xảy ra khi và chỉ khi mọi môđun con đều hữu hạn sinh, và khi và chỉ khi mọi tập khác rỗng các môđun con đều có một phần tử tối đại (@thm:noeth-equivalent). Một vành Noether là một vành có tính chất này cho các iđêan của nó. Các trường và các PID là vành Noether (@prop:noeth-pid), còn $\mathbb{Z}[x_1, x_2, \dots]$ thì không (@ex:noeth-infinitely-many).
- Một môđun $M$ với một môđun con $N$ là môđun Noether khi và chỉ khi $N$ và $M/N$ là môđun Noether (@prop:noeth-module-extension). Vậy một môđun hữu hạn sinh trên một vành Noether là môđun Noether (@prop:noeth-fg-module), và một thương của một vành Noether là vành Noether (@prop:noeth-quotient). Một vành con của một vành Noether thì không nhất thiết.
- Định lý cơ sở Hilbert: nếu $R$ là vành Noether, thì $R[x]$ cũng vậy (@thm:noeth-hilbert-basis). Chứng minh dùng dây chuyền tăng các iđêan hệ số cao nhất $L_d(I)$. Vậy $F[x_1, \dots, x_n]$, $\mathbb{Z}[x_1, \dots, x_n]$ và mọi đại số hữu hạn sinh trên chúng đều là vành Noether (@cor:noeth-polynomials).
- Một iđêan đơn thức chứa một đa thức khi và chỉ khi nó chứa mỗi hạng tử của đa thức đó (@lem:noeth-monomial-membership). Bổ đề Dickson: mọi iđêan đơn thức được sinh bởi hữu hạn đơn thức, và mọi dãy vô hạn trong $\mathbb{N}^n$ có hai số hạng $\alpha(i) \leq \alpha(j)$ với $i < j$ (@thm:noeth-dickson). Các phần tử sinh tối tiểu là các góc của hình bậc thang. Các đơn thức chuẩn, nằm dưới hình bậc thang, tạo thành một cơ sở của thương (@prop:noeth-standard-basis).
- Với các đơn thức cao nhất theo thứ tự từ điển, bổ đề Dickson cho một chứng minh thứ hai của định lý cơ sở trên một trường (@prop:noeth-leading-terms). Đây là điểm khởi đầu của cơ sở Gröbner.
- Đa tạp affine $V(S)$ là tập các không điểm chung của một tập $S$ các đa thức. Mọi đa tạp là tập không điểm của hữu hạn đa thức, mọi dây chuyền giảm các đa tạp đều dừng (@prop:noeth-varieties-stop), và mọi đa tạp là hợp hữu hạn của các đa tạp bất khả quy (@prop:noeth-components).
- Trong một miền Noether, mọi phần tử khác không và không khả nghịch là một tích các phần tử bất khả quy (@prop:noeth-factorization-exists). Tính duy nhất có thể sai, như trong $\mathbb{Z}[\sqrt{-5}]$. Trong một vành Noether, mọi iđêan thực sự nằm trong một iđêan tối đại, không cần bổ đề Zorn (@prop:noeth-maximal-ideal).
- Một iđêan $Q \neq R$ là nguyên sơ khi mọi ước của không của $R/Q$ đều lũy linh. Căn của nó là một iđêan nguyên tố (@prop:noeth-primary-radical). Trong $\mathbb{Z}$, các iđêan nguyên sơ là $(0)$ và các $(p^k)$ (@prop:noeth-primary-z). Trong một vành Noether, mọi iđêan thực sự là giao hữu hạn của các iđêan nguyên sơ (@thm:noeth-lasker-noether), nhưng phép phân tích không nhất thiết duy nhất: $(x^2, xy) = (x) \cap (x^2, y) = (x) \cap (x, y)^2$.
- Một vành Artin là một vành trong đó các dây chuyền giảm các iđêan đều dừng. Các vành hữu hạn và $F[x]/(f)$ là vành Artin (@prop:noeth-artinian-examples), $\mathbb{Z}$ thì không, và một miền Artin là một trường (@prop:noeth-artinian-domain).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_d(I)$ | iđêan các hệ số cao nhất của các đa thức bậc $d$ trong một iđêan $I$ của $R[x]$, cùng với $0$ | @sec:noeth-hilbert |
| $V(S)$ | tập không điểm của một tập $S$ các đa thức, một đa tạp affine | @sec:noeth-varieties |
| $I(X)$ | iđêan các đa thức triệt tiêu tại mọi điểm của $X$ | @sec:noeth-varieties |
