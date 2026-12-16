---
title: Tóm tắt
source: content/T1-elementary-number-theory/12-olympiad-methods/summary.md
source_hash: "77e0f54b"
translator: agent
reviewed_by: ""
---

- Nếu $p \mid a^n - 1$, thì cấp của $a$ modulo $p$ chia hết $n$ và $p - 1$ (@prop:oly-order-divides). Cùng với ước nguyên tố nhỏ nhất của $n$, điều này cho thấy $n \mid 2^n - 1$ chỉ khi $n = 1$ (@prop:oly-n-divides-2n).
- Với một số nguyên tố lẻ $p$ có $p \mid a - b$ và $p \nmid ab$, $v_p(a^n - b^n) = v_p(a - b) + v_p(n)$ (@thm:oly-lte). Với $p = 2$ và $n$ chẵn, ta cộng thêm số hạng $v_2(a + b) - 1$ (@thm:oly-lte-two).
- Bước nhảy Vi-ét thay một nghiệm của một phương trình bậc hai bằng nghiệm kia và xuống thang tới một nghiệm nhỏ (@def:oly-vieta-jump). Nó chứng minh rằng $(x^2 + y^2)/(xy + 1)$ là một số chính phương khi nó là một số nguyên (@prop:oly-imo1988), và nó dựng mọi bộ ba Markov từ $(1, 1, 1)$ (@thm:oly-markov-tree).
- $a^n - b^n$ có một ước nguyên tố không chia hết $a^k - b^k$ nào trước đó, trừ $2^6 - 1$ và trường hợp $n = 2$ với $a + b$ là một lũy thừa của 2 (@thm:oly-zsigmondy). Các ước nguyên tố không nguyên thủy của $\Phi_n(a)$ chỉ có thể là ước nguyên tố lớn nhất của $n$, với số mũ một (@prop:oly-zsigmondy-weak).
- Một môđun tốt làm cho các lũy thừa chỉ nhận ít giá trị: số chính phương modulo 8, lũy thừa bậc bốn modulo 16, và lập phương modulo 7 và 9 (@prop:oly-cubes-mod-9). Một đồng dư không thể loại trừ một phương trình có nghiệm; khi đó phân tích thừa số và độ lớn hoàn tất chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi_n(x)$ | đa thức chia đường tròn thứ $n$ | @sec:oly-zsigmondy |
