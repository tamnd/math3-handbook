---
title: Tóm tắt
source: content/S21-counting-and-probability/04-pascals-triangle/summary.md
source_hash: "4e9b2cda"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, ta lập các hàng số bằng các tổng: mỗi hàng bắt đầu và kết thúc bằng 1, và mỗi số khác là tổng của hai số ở ngay trên nó. Các hàng này chứa các hệ số nhị thức (@cor:pas-sums).
2. Tam giác Pascal có $\binom{n}{k}$ ở vị trí $k$ của hàng $n$. Các hàng và các vị trí bắt đầu từ 0. Các hàng đối xứng, và tổng của hàng $n$ là $2^n$.
3. Quy tắc Pascal: $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$ với $1 \le k \le n - 1$ (@thm:pas-rule). Để chứng minh bằng phép đếm, cố định một đồ vật và phân loại các cách chọn theo việc chúng có chứa đồ vật đó hay không.
4. Một đường đi trên lưới đi sang phải (R) hoặc lên trên (U) ở mỗi bước. Các đường đi từ $(0, 0)$ đến $(a, b)$ ghép với các xâu gồm $a$ chữ cái R và $b$ chữ cái U, nên có $\binom{a + b}{a}$ đường đi như vậy (@thm:pas-paths).
5. Số đường đi đến một điểm là tổng của số đường đi đến điểm bên trái nó và số đường đi đến điểm bên dưới nó. Vậy lưới các số đường đi là tam giác Pascal được xoay đi.
6. Đẳng thức gậy khúc côn cầu: $\binom{k}{k} + \binom{k + 1}{k} + \dots + \binom{n}{k} = \binom{n + 1}{k + 1}$ (@thm:pas-hockey). Với $k = 1$, đẳng thức cho $1 + 2 + \dots + n = \binom{n + 1}{2}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\binom{n}{k}$ | số ở vị trí $k$ của hàng $n$ trong tam giác Pascal | @sec:pas-rows |
| $(a, b)$ | điểm của lưới có $x = a$ và $y = b$ | @sec:pas-paths |
