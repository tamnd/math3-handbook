---
title: Tóm tắt
source: content/F1-proofs/08-integers/summary.md
source_hash: "2eb615f8"
translator: agent
reviewed_by: ""
---

- Các số nguyên $\mathbb{Z}$ tuân theo các quy tắc số học (@def:integers) và các quy tắc thứ tự (@def:int-order), cùng với nguyên lý sắp thứ tự tốt. Từ các quy tắc này suy ra $a \cdot 0 = 0$, $(-a)(-b) = ab$, phép giản ước một thừa số khác 0 và các quy tắc về bất đẳng thức.
- Số nguyên $a$ chia hết $b$, viết là $a \mid b$, nếu $b = ak$ với một số nguyên $k$ (@def:divides). Một ước chung của $b$ và $c$ chia hết mọi tổ hợp nguyên $bx + cy$ (@prop:divides-rules).
- Với $b > 0$, mỗi số nguyên $a$ viết được thành $a = qb + r$ với $q$ duy nhất và $0 \leq r < b$ (@thm:division-algorithm). Nguyên lý sắp thứ tự tốt chứng minh sự tồn tại, và cận của $r$ cho tính duy nhất.
- Ước chung lớn nhất của $a$ và $b$ là số lớn nhất trong các ước chung của chúng (@def:gcd). Vì $\gcd(a, b) = \gcd(b, a \bmod b)$ (@lem:gcd-step), thuật toán Euclid tìm được nó (@thm:euclid-algorithm), và cứ hai vòng thì các số giảm đi một nửa (@prop:div-euclid-halving).
- Đẳng thức Bézout: có các số nguyên $x$ và $y$ với $ax + by = \gcd(a, b)$, và ước chung lớn nhất là tổ hợp nguyên dương nhỏ nhất (@thm:bezout). Thuật toán mở rộng tìm được $x$ và $y$ (@alg:extended-euclid).
- Phương trình $ax + by = c$ có nghiệm nguyên khi và chỉ khi $\gcd(a, b) \mid c$ (@prop:div-linear-solvable).
- Hai số nguyên tố cùng nhau có ước chung lớn nhất bằng 1 (@def:coprime). Nếu $a \mid bc$ và $\gcd(a, b) = 1$ thì $a \mid c$ (@lem:div-coprime-divides).
- Mỗi bội chung là một bội của bội chung nhỏ nhất (@prop:div-lcm-divides), và $\gcd(a, b) \operatorname{lcm}(a, b) = ab$ với $a, b > 0$ (@prop:gcd-times-lcm).
- Với một cơ số $b \geq 2$, mỗi $n \geq 1$ có đúng một biểu diễn theo cơ số $b$ là $n = (d_k \dots d_0)_b$ (@prop:base-representation-unique). Phép chia lặp lại tìm các chữ số từ phải sang, và quy tắc Horner biến các chữ số thành số.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Z}$ | tập các số nguyên | @sec:integer-rules |
| $a \mid b$ | $a$ chia hết $b$ | @sec:divisibility |
| $a \nmid b$ | $a$ không chia hết $b$ | @sec:divisibility |
| $a \bmod b$ | số dư của $a$ khi chia cho $b$ | @sec:division-algorithm |
| $\gcd(a, b)$ | ước chung lớn nhất của $a$ và $b$ | @sec:gcd |
| $\operatorname{lcm}(a, b)$ | bội chung nhỏ nhất của $a$ và $b$ | @sec:bezout |
| $(d_k \dots d_0)_b$ | số có các chữ số $d_k, \dots, d_0$ trong cơ số $b$ | @sec:base-representation |
