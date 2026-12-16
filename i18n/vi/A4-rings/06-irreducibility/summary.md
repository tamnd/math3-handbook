---
title: Tóm tắt
source: content/A4-rings/06-irreducibility/summary.md
source_hash: "0b8ae695"
translator: agent
reviewed_by: ""
---

- Một đa thức bậc 2 hoặc 3 trên một trường bất khả quy khi và chỉ khi nó không có nghiệm (@thm:irrt-degree-three). Trên $\mathbb{Q}$, một đa thức nguyên bản có các nghiệm hữu tỉ nằm trong số các phân số $r/s$ với $r \mid a_0$ và $s \mid a_n$. Từ bậc 4 trở đi, không có nghiệm không có nghĩa là bất khả quy: $x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2)$.
- Rút gọn modulo một số nguyên tố $p$ biến $\mathbb{Z}[x]$ lên $\mathbb{F}_p[x]$ (@def:irrt-reduction). Nếu $f$ nguyên bản, $p$ không chia hết hệ số cao nhất của nó, và $\overline{f}$ bất khả quy trên $\mathbb{F}_p$, thì $f$ bất khả quy trên $\mathbb{Q}$ (@thm:irrt-mod-p). Bậc của các nhân tử modulo nhiều số nguyên tố giới hạn bậc của một nhân tử trên $\mathbb{Z}$, và một giao rỗng chứng minh tính bất khả quy (@prop:irrt-mod-p-degrees).
- Tiêu chuẩn Eisenstein: nếu $p$ chia hết mọi hệ số trừ hệ số cao nhất, và $p^2$ không chia hết hệ số tự do, thì một đa thức nguyên bản $f$ bất khả quy (@thm:irrt-eisenstein). Chứng minh rút gọn modulo $p$, ở đó $\overline{f} = \overline{a_n} x^n$. Vậy $x^n - p$ bất khả quy với mọi $n$, và một phép dịch $x \mapsto x + a$ mở rộng phép kiểm tra (@prop:irrt-shift). Với phép dịch, $\Phi_p(x)$ bất khả quy với mọi số nguyên tố $p$ (@prop:irrt-cyclotomic-prime).
- Trên $\mathbb{F}_p$, đa thức $x^{p^n} - x$ là tích các đa thức monic bất khả quy có bậc chia hết $n$, mỗi đa thức một lần (@prop:irrt-frobenius-product). Vậy $p^n = \sum_{d \mid n} d N_p(d)$, công thức Gauss (@thm:irrt-count). Đa thức bất khả quy tồn tại ở mọi bậc, và cứ khoảng $n$ đa thức monic bậc $n$ thì có một đa thức bất khả quy (@cor:irrt-exists).
- Đa thức $x^4 + 1$ bất khả quy trên $\mathbb{Q}$, và khả quy modulo mọi số nguyên tố (@prop:irrt-x4-plus-1). Modulo một số nguyên tố lẻ, một trong các số $-1$, $2$ và $-2$ là một bình phương (@lem:irrt-squares), và mỗi trường hợp cho một phân tích. Vậy phép rút gọn modulo các số nguyên tố không bao giờ chứng minh được rằng $x^4 + 1$ bất khả quy.
- Để phân tích trên $\mathbb{F}_p$, loại bỏ các nhân tử lặp bằng $\gcd(f, Df)$, tách theo bậc bằng $\gcd(f, x^{p^d} - x)$, và tách các nhân tử cùng bậc bằng phương pháp Berlekamp. Để phân tích trên $\mathbb{Z}$, phân tích modulo một số nguyên tố, nâng các nhân tử lên modulo $p^k$, và kiểm tra các tích của các nhân tử đã nâng. Cận của @prop:irrt-factor-bound cho biết $p^k$ phải lớn đến mức nào.
- Modulo một số nguyên tố $q$ không chia hết $n$, mọi nhân tử bất khả quy của $\Phi_n(x)$ có bậc bằng cấp của $q$ modulo $n$ (@prop:irrt-cyclotomic-mod-q). Nói riêng, $\Phi_n$ có một nghiệm modulo $q$ khi và chỉ khi $q \equiv 1 \pmod n$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{f}$ | rút gọn modulo $p$ của $f$ trong $\mathbb{Z}[x]$ | @sec:irrt-mod-p |
| $\Phi_p(x)$ | đa thức chia đường tròn $x^{p-1} + \dots + x + 1$ của một số nguyên tố $p$ | @sec:irrt-eisenstein |
| $N_p(n)$ | số đa thức monic bất khả quy bậc $n$ trên $\mathbb{F}_p$ | @sec:irrt-finite-fields |
| $\Phi_n(x)$ | đa thức chia đường tròn của $n$, từ T1 | @sec:irrt-cyclotomic |
