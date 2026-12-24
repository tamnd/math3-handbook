---
title: Tóm tắt
source: content/A5-galois-theory/05-finite-fields/summary.md
source_hash: "13607df4"
translator: agent
reviewed_by: ""
---

- Một trường hữu hạn có $p^n$ phần tử, trong đó $p$ là đặc số của nó và $n$ là bậc của nó trên $\mathbb{F}_p$ (@prop:fld-finite-field-size). Nếu $f$ bất khả quy bậc $n$ trên $\mathbb{F}_p$ thì $\mathbb{F}_p[x]/(f)$ là một trường có $p^n$ phần tử, chẳng hạn $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ (@ex:ffld-f8) và $\mathbb{F}_9 = \mathbb{F}_3[i]$ (@ex:ffld-f9). $\mathbb{F}_4$ không phải là $\mathbb{Z}/4$ (@pit:ffld-not-zmod).
- Mọi phần tử của một trường có $q$ phần tử thỏa $a^q = a$, và $x^q - x = \prod_a (x - a)$ (@prop:ffld-roots-xq). Với mỗi lũy thừa nguyên tố $q$, một trường có $q$ phần tử tồn tại (@thm:ffld-existence), và hai trường như vậy bất kỳ đều đẳng cấu (@thm:ffld-uniqueness).
- Nhóm $\mathbb{F}_q^\times$ là nhóm cyclic, có $\varphi(q - 1)$ phần tử sinh, và $a$ là một phần tử sinh đúng khi $a^{(q-1)/\ell} \neq 1$ với mọi số nguyên tố $\ell \mid q - 1$ (@prop:ffld-generators). Số mũ $\operatorname{ind}_g(a)$ là lôgarit rời rạc (@def:ffld-generator). Trong $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$, lớp của $x$ là một phần tử sinh (@ex:ffld-f16).
- Các trường con của $\mathbb{F}_{p^n}$ là các trường $\{a : a^{p^m} = a\}$ có $p^m$ phần tử, mỗi trường ứng với một $m \mid n$ (@thm:ffld-subfields). Dàn của chúng là dàn các ước của $n$.
- Ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ là một tự đẳng cấu của $\mathbb{F}_{p^n}$ (@def:ffld-frobenius). Nó sinh ra $\operatorname{Aut}(\mathbb{F}_{p^n}/\mathbb{F}_p)$, nhóm cyclic cấp $n$, và $\operatorname{Fr}^m$ sinh ra các tự đẳng cấu trên $\mathbb{F}_{p^m}$ (@thm:ffld-galois-cyclic).
- Các liên hợp của $a$ trên $\mathbb{F}_p$ là $a, a^p, a^{p^2}, \dots$, quỹ đạo của nó dưới $\operatorname{Fr}$, và đa thức tối tiểu của nó là tích của $x - b$ trên quỹ đạo (@prop:ffld-conjugates).
- $x^{p^n} - x$ là tích của các đa thức bất khả quy monic trên $\mathbb{F}_p$ có bậc chia hết $n$ (@thm:ffld-factor-xq). Vậy $\sum_{d \mid n} dN_p(d) = p^n$, và nghịch đảo Möbius cho $N_2(10) = 99$ và $N_3(5) = 48$.
- Phép thử Rabin: $f$ bậc $n$ bất khả quy đúng khi $f$ chia hết $x^{p^n} - x$ và $\gcd(f, x^{p^{n/\ell}} - x) = 1$ với mỗi số nguyên tố $\ell \mid n$ (@prop:ffld-rabin).
- Một thanh ghi dịch phản hồi tuyến tính nhân với $x$ trong $\mathbb{F}_2[x]/(f)$ (@def:ffld-lfsr). Chu kỳ của nó là cấp của $x$, và bằng $2^n - 1$ đúng khi $f$ bất khả quy và $x$ sinh ra nhóm các phần tử khả nghịch (@prop:ffld-lfsr-period). Trong tám thanh ghi độ dài 4, hai thanh ghi đạt chu kỳ 15 (@ex:ffld-lfsr-four).
- AES tính toán trong $\mathbb{F}_{256} = \mathbb{F}_2[x]/(x^8 + x^4 + x^3 + x + 1)$, với các byte là các phần tử. Phép nhân là các phép dịch và các phép XOR (@alg:ffld-arith), và nghịch đảo của $\texttt{53}$ là $\texttt{CA}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{F}_q$ | trường hữu hạn có $q$ phần tử, với $q$ là một lũy thừa của số nguyên tố | @sec:ffld-order |
| $\operatorname{ind}_g(a)$ | chỉ số của một phần tử khả nghịch theo cơ sở là một căn nguyên thủy, tức lôgarit rời rạc của nó | @sec:ffld-cyclic |
| $\operatorname{Fr}$ | ánh xạ Frobenius $a \mapsto a^p$ của một vành có đặc số $p$ | @sec:ffld-frobenius |
