---
title: "Tóm tắt"
source: content/P5-information-theory/06-universal-coding/summary.md
source_hash: "cd9c1824"
translator: agent
reviewed_by: ""
---

- Một mã cho các từ có độ dài $n$ và một phân phối trên các từ này là như nhau, sai khác không quá 2 bit. Chi phí thêm trung bình là độ dư thừa, và chi phí thêm trên một văn bản là độ hối tiếc (@def:lziv-regret).
- Mã đếm trước có độ hối tiếc không vượt quá $\log (n + 1)$ (@prop:lziv-two-part). Đó cũng chính là phân phối của quy tắc cộng 1 vào mỗi số đếm.
- Ước lượng cộng $\frac12$ có độ hối tiếc không vượt quá $\frac12 \log n + 1$ trên mỗi văn bản gồm $n$ bit (@thm:lziv-kt). Với các ngữ cảnh gồm $k$ bit, cái giá này xuất hiện $2^k$ lần (@prop:lziv-contexts).
- Mỗi phân phối phải trả ít nhất $\frac12 \log n - 1.9$ bit tại một đồng xu nào đó (@thm:lziv-minimax-lower).
- Phép tách Lempel-Ziv tách một văn bản thành các cụm, mỗi cụm gồm một cụm cũ và một chữ cái mới. Một văn bản gồm $n$ chữ cái có nhiều nhất $(1 + \delta_n) \frac n{\log_m n}$ cụm (@lem:lziv-phrase-count).
- Trên mỗi văn bản, $c \log c$ không vượt quá chi phí của mỗi mô hình bậc $k$ cộng với $n \, \eta_k(n)$ (@prop:lziv-individual). Vậy mã này đạt tới tốc độ entropy của mỗi nguồn ergodic (@thm:lziv-optimal).
- Với một nguồn ergodic, thời gian trung bình cho tới khi một chữ cái quay lại là nghịch đảo của xác suất của nó (@thm:lziv-kac). Một con trỏ chỉ tới vị trí gần nhất của một từ có số bit xấp xỉ bằng lôgarit của nghịch đảo của xác suất của từ đó (@thm:lziv-past).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_\theta$ | phân phối của $n$ lần tung một đồng xu có xác suất $\theta$ cho số 1 | @sec:lziv-redundancy |
| $q^*$ | phân phối chọn số đếm trước, bằng trung bình của tất cả các $p_\theta$ | @sec:lziv-redundancy |
| $\kappa(a, b)$ | tích của các xác suất khi có $a$ số 0 và $b$ số 1 | @sec:lziv-kt |
| $c(x^n)$ | số cụm của $x^n$ | @sec:lziv-parsing |
| $L(x^n)$ | độ dài của từ mã Lempel-Ziv, tính bằng bit | @sec:lziv-parsing |
| $\delta_n$ | số hiệu chỉnh trong cận của số cụm | @sec:lziv-parsing |
| $C_Q(x^n)$ | chi phí của $x^n$ với một mô hình $Q$ bậc $k$ | @sec:lziv-optimal |
| $c_{\ell, s}$ | số cụm có $\ell$ chữ cái và trạng thái $s$ | @sec:lziv-optimal |
| $\eta_k(n)$ | phần mất thêm cho mỗi chữ cái so với các mô hình bậc $k$ | @sec:lziv-optimal |
| $R$ | thời gian cho tới khi một chữ cái hoặc một từ quay lại | @sec:lziv-recurrence |
| $E(k)$ | từ mã của số nguyên $k$ | @sec:lziv-recurrence |
