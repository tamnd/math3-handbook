---
title: "Những byte nhân được với nhau"
source: content/D5-coding-theory/05-finite-fields-coding/01-ffc-opening.md
source_hash: "d8ea7d59"
translator: agent
reviewed_by: ""
---

Một mã tuyến tính trên bảng chữ cái gồm các byte cần một trường có 256 phần tử. Các thặng dư modulo 256 không dùng được, vì ở đó $2 \cdot 128 = 0$. A5 đã dựng $\mathbb{F}_{256}$ từ các đa thức bậc nhỏ hơn 8 trên $\mathbb{F}_2$, với các tích được rút gọn modulo một đa thức bất khả quy bậc 8. Một tổng là một phép XOR, và @alg:ffld-arith tìm một tích bằng tám phép dịch.

::: example ex:ffc-bytes (Tích phụ thuộc vào đa thức)
Lấy các byte $\texttt{57}$ và $\texttt{83}$ viết trong cơ số 16. Với đa thức $x^8 + x^4 + x^3 + x + 1$ của mật mã AES, tích của chúng là $\texttt{C1}$. Mã QR dùng $x^8 + x^4 + x^3 + x^2 + 1$, và ở đó tích của cùng hai byte này là $\texttt{31}$. Hai trường đẳng cấu với nhau, nhưng cả hai bên phải dùng cùng một đa thức.
:::

## Những gì ta dùng từ A5

Trong chương này, $q$ là một lũy thừa của số nguyên tố và $m \ge 1$. Theo @thm:ffld-existence và @thm:ffld-uniqueness, sai khác một đẳng cấu, có đúng một trường $\mathbb{F}_{q^m}$. Theo @thm:ffld-subfields, trường này có đúng một trường con có $q$ phần tử, là tập mọi $a$ với $a^q = a$. Đó là $\mathbb{F}_q$. Ta dùng thêm ba sự kiện.

1. Trong $\mathbb{F}_{q^m}[x]$, đa thức $x^{q^m} - x$ là tích của các $x - a$ trên mọi $a \in \mathbb{F}_{q^m}$ (@prop:ffld-roots-xq).
2. Nhóm $\mathbb{F}_{q^m}^\times$ là nhóm cyclic cấp $q^m - 1$. Một lũy thừa $g^k$ của một phần tử sinh $g$ là một phần tử sinh đúng khi $\gcd(k, q^m - 1) = 1$. Một phần tử $a \ne 0$ là một phần tử sinh đúng khi $a^{(q^m - 1)/\ell} \ne 1$ với mọi số nguyên tố $\ell$ chia hết $q^m - 1$ (@prop:ffld-generators).
3. Ánh xạ $a \mapsto a^q$ là một tự đẳng cấu của $\mathbb{F}_{q^m}$, một lũy thừa của [[frobenius-automorphism|tự đẳng cấu Frobenius]]. Nó giữ cố định đúng các phần tử của $\mathbb{F}_q$. Các phần tử $a, a^q, a^{q^2}, \dots$ là các liên hợp của $a$ trên $\mathbb{F}_q$.

A5 đã tìm [[element-minimal-polynomial|đa thức tối tiểu của một phần tử]] $a$ từ các liên hợp của nó khi $q$ là số nguyên tố (@prop:ffld-conjugates). Ta cần điều này với mọi $q$. Gọi $d \ge 1$ là số nhỏ nhất với $a^{q^d} = a$. Khi đó đa thức tối tiểu của $a$ trên $\mathbb{F}_q$ là
$$ (x - a)(x - a^q) \cdots (x - a^{q^{d-1}}) , \qquad \text{và } d \text{ chia hết } m . $$ {#eq:ffc-minpoly}

Chứng minh vẫn như ở A5. Tích có $d$ nhân tử phân biệt, và ánh xạ $a \mapsto a^q$ hoán vị chúng. Do đó các hệ số của tích nằm trong $\mathbb{F}_q$. Nếu một đa thức trên $\mathbb{F}_q$ có nghiệm $a$ thì nó có nghiệm $a^q$, nên nó chia hết cho tích đó. Vì $a^{q^m} = a$, chu kỳ nhỏ nhất $d$ chia hết $m$.

::: check chk:ffc-opening
1. Những phần tử nào của $\mathbb{F}_{16}$ có hai liên hợp khác nhau trên $\mathbb{F}_2$, và những phần tử nào có hai liên hợp khác nhau trên $\mathbb{F}_4$?
2. Vì sao byte $\texttt{02}$ có nghịch đảo trong $\mathbb{F}_{256}$, nhưng không có nghịch đảo modulo 256?
3. Nhóm $\mathbb{F}_{256}^\times$ có bao nhiêu phần tử sinh?
:::
