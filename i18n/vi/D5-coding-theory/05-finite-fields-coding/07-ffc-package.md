---
title: "Gói gf"
source: content/D5-coding-theory/05-finite-fields-coding/07-ffc-package.md
source_hash: "716aaeb0"
translator: agent
reviewed_by: ""
---

Các chương trình của Chương 6 đến Chương 13 dùng gói Go `gf` trong `examples/D5/gf`. Các trường của gói có nhiều nhất $2^{16}$ phần tử.

## Phần tử và đa thức

Một phần tử của $\mathbb{F}_{p^m}$ là một số nguyên từ $0$ đến $p^m - 1$. Các chữ số của nó trong cơ số $p$ là các hệ số của một đa thức bậc nhỏ hơn $m$, với hệ số tự do là chữ số cuối.

- Hàm `New(p, mod)` tạo trường của một đa thức bất khả quy trên $\mathbb{F}_p$, còn `Of(q)` tự chọn một đa thức nguyên thủy.
- Các hàm `Add`, `Sub`, `Mul`, `Inv`, `Div`, `Pow`, `Trace`, `Exp`, `Log` và `Zech` tính toán với các phần tử, còn `Root(n)` có cấp $n$.
- Một `Poly` liệt kê các hệ số của nó, hệ số tự do đứng đầu. Các hàm `PolyMul`, `PolyDivMod`, `PolyGCD`, `Euclid`, `Eval`, `Interpolate`, `Chien` và `Roots` làm việc với nó.
- Các hàm `Primitive`, `MinPoly`, `Cosets` và `Fourier` là các thuật toán còn lại của chương này.

## Các phép thử kiểm tra gì

Các phép thử so sánh gói với các bảng của A5 cho $\mathbb{F}_{16}$ và $\mathbb{F}_9$. Chúng cũng kiểm tra các con số của chương này, và kiểm tra phép biến đổi cùng @prop:ffc-euclid-degrees trên đầu vào ngẫu nhiên. Với $q = 2, 3, 4, 5$ và mọi $n \le 63$ nguyên tố cùng nhau với $q$ có trường phân rã nhiều nhất $2^{16}$ phần tử, tích các đa thức tối tiểu bằng $x^n - 1$.

## Những gì chương này bỏ qua

Một cơ sở chuẩn tắc gồm các liên hợp của một phần tử, nên ánh xạ $a \mapsto a^q$ quay vòng các tọa độ. Lidl và Niederreiter [@lidl1997] trình bày các cơ sở chuẩn tắc. Các trường quá lớn để lập bảng cần những cách nhân nhanh khác.

::: check chk:ffc-package
1. Số nguyên nào biểu diễn $2x + 1$ trong $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + x + 2)$?
2. Vì sao `Of(256)` không trả về trường của AES?
:::
