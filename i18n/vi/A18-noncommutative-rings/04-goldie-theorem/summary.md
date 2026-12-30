---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/04-goldie-theorem/summary.md
source_hash: "8e5b4138"
translator: agent
reviewed_by: ""
---

- Một môđun con $N \subseteq_e M$ là cốt yếu khi nó có giao khác không với mọi môđun con khác không. Mỗi môđun con có một phần bù $C$, và khi đó $N \oplus C \subseteq_e M$ (@prop:gold-complement). Tính cốt yếu truyền sang các môđun con lớn hơn, các giao hữu hạn, các nghịch ảnh và các tổng trực tiếp hữu hạn (@prop:gold-essential-rules).
- Một môđun là đều khi hai môđun con khác không bất kỳ có giao khác không. Nếu $M$ không chứa tổng trực tiếp vô hạn nào thì $M$ có một tổng trực tiếp cốt yếu của $n$ môđun con đều, và $n = \operatorname{u.dim} M$ không phụ thuộc vào cách chọn (@thm:gold-uniform-dimension). Một môđun con là cốt yếu khi và chỉ khi nó có cùng chiều đều với $M$ (@prop:gold-dimension-rules).
- Một vành là Goldie trái khi $\operatorname{u.dim} R < \infty$ và các linh hóa tử trái thỏa điều kiện dây chuyền tăng. Các vành Noether trái và các vành con có chiều hữu hạn của chúng là Goldie trái (@prop:gold-goldie-rings). Vành các ma trận với các phần tử trong $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{Q}$ là Goldie trái nhưng không Noether trái.
- Iđêan suy biến trái $\operatorname{Sing}(R)$ là một iđêan. Khi các linh hóa tử trái $\ell(a)$ của các phần tử thỏa điều kiện dây chuyền tăng, nó là nil, và trong một vành nửa nguyên tố Goldie trái nó bằng $0$ (@prop:gold-singular).
- Trong một vành nửa nguyên tố Goldie trái, $\ell(c) = 0$ kéo theo $c$ chính quy (@prop:gold-left-regular), và mỗi iđêan trái cốt yếu chứa một phần tử chính quy (@thm:gold-regular-element).
- Định lý Goldie: các phần tử chính quy tạo thành một tập mẫu số trái có vành các thương $Q(R)$ nửa đơn khi và chỉ khi $R$ là nửa nguyên tố và Goldie trái (@thm:gold-goldie). Khi đó $Q(R)$ là đơn khi và chỉ khi $R$ là nguyên tố.
- $\operatorname{u.dim} R$ là độ dài của $Q(R)$, và với $R$ nguyên tố ta có $Q(R) \cong M_n(D)$ với $n = \operatorname{u.dim} R$ (@prop:gold-rank). Các nhân tử của $Q(R)$ ứng với các iđêan nguyên tố tối tiểu của $R$ (@prop:gold-minimal-primes).
- Các phần tử xoắn tạo thành một môđun con (@prop:gold-torsion). Các vành thương nguyên tố của các vành Noether trái nằm trong các vành ma trận trên các vành chia. Định lý Small xét các vành không nửa nguyên tố (@thm:gold-small).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r(X)$ | linh hóa tử phải của một tập con $X$ của một vành, tập các $r$ có $xr = 0$ với mọi $x \in X$ | @sec:gold-opening |
| $\operatorname{u.dim} M$ | chiều đều của một môđun $M$ | @sec:gold-uniform-dimension |
| $\operatorname{Sing}(R)$ | iđêan suy biến trái của một vành $R$, tập các $a$ có $\ell(a)$ cốt yếu | @sec:gold-annihilators |
| $Q(R)$ | vành các thương trái của một vành nửa nguyên tố Goldie trái $R$ đối với các phần tử chính quy của nó | @sec:gold-goldie |
| $T(M)$ | môđun con xoắn của một môđun $M$, gồm các phần tử bị một phần tử chính quy triệt tiêu | @sec:gold-applications |
| $C(N)$ | tập các phần tử của $R$ chính quy modulo căn nguyên tố $N$ | @sec:gold-next |
