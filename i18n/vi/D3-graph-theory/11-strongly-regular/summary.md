---
title: "Tóm tắt"
source: content/D3-graph-theory/11-strongly-regular/summary.md
source_hash: "5722c856"
translator: agent
reviewed_by: ""
---

- Một đồ thị chính quy mạnh với các tham số $(n, k, a, c)$ là $k$-chính quy, hai đỉnh kề nhau có $a$ đỉnh kề chung, và hai đỉnh không kề nhau có $c$ đỉnh kề chung. Các ví dụ là $C_5$, đồ thị Petersen $(10, 3, 0, 1)$, các đồ thị quân xe, $T(m)$, đồ thị Clebsch và phần bù của tất cả các đồ thị này.
- Một phép đếm hai cách cho $k(k - a - 1) = (n - k - 1)c$.
- Định nghĩa chính là phương trình ma trận $A^2 = kI + aA + c(J - I - A)$. Một đồ thị chính quy mạnh liên thông có đúng ba trị riêng: $k$ một lần, và các nghiệm $r$ và $s$ của $x^2 - (a - c)x - (k - c) = 0$. Các bội $f$ và $g$ của chúng suy ra từ $1 + f + g = n$ và $k + fr + gs = 0$.
- Vì $f$ và $g$ là số nguyên, hoặc đồ thị là một đồ thị hội nghị $(4c + 1, 2c, c - 1, c)$, hoặc $r$ và $s$ là số nguyên. Các điều kiện Krein và cận tuyệt đối loại bỏ thêm các bộ tham số.
- Đồ thị Paley $P(p)$, với một số nguyên tố $p \equiv 1 \pmod 4$, nối $x$ và $y$ khi $x - y$ là một số chính phương khác 0. Nó tự bù và là một đồ thị hội nghị.
- Một đồ thị có bậc lớn nhất $k$ và đường kính 2 có nhiều nhất $k^2 + 1$ đỉnh. Các đồ thị Moore đạt cận này và là chính quy mạnh với $(k^2 + 1, k, 0, 1)$. Theo Hoffman và Singleton, $k \in \{2, 3, 7, 57\}$. Đồ thị Petersen là đồ thị duy nhất với $k = 3$.
- Định lý tình bạn: một đồ thị hữu hạn trong đó hai đỉnh bất kỳ có đúng một đỉnh kề chung là một cối xay gió. Nếu không có tâm, đồ thị sẽ là chính quy mạnh với $a = c = 1$, và các bội sẽ không phải là số nguyên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T(m)$ | đồ thị tam giác $T(m)$, đồ thị đường của đồ thị đầy đủ $K_m$ | @sec:srg-definition |
| $P(p)$ | đồ thị Paley $P(p)$ của một số nguyên tố $p$ với $p \equiv 1 \pmod 4$ | @sec:srg-paley |
