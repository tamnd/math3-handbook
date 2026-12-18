---
title: Tóm tắt
source: content/N6-measure/03-lebesgue-measure/summary.md
source_hash: "aa4ecbcd"
translator: agent
reviewed_by: ""
---

- Độ đo ngoài Lebesgue $m^*(E)$ là cận dưới đúng của tổng độ dài của các phủ đếm được của $E$ bằng các khoảng mở (@def:omeas-lebesgue-outer). Nó cộng tính dưới đếm được (@prop:omeas-outer-properties), bằng $0$ trên các tập đếm được (@prop:omeas-countable-null) và gán cho một khoảng độ dài của nó (@thm:omeas-interval), nhưng nó không cộng tính.
- Một độ đo ngoài (@def:omeas-outer-measure) giữ lại các tập chia mọi tập thử một cách cộng tính, @eq:omeas-caratheodory. Chúng tạo thành một $\sigma$-đại số mà trên đó độ đo ngoài là một độ đo, và các tập không qua phép thử (@thm:omeas-caratheodory, @prop:omeas-null-measurable).
- Độ đo Lebesgue $m$ là $m^*$ trên $\sigma$-đại số $\mathcal{L}$ các tập đo được của nó (@def:omeas-lebesgue-measure). $\mathcal{L}$ chứa các tập Borel (@prop:omeas-borel-measurable), bất biến dưới phép tịnh tiến và phép co giãn (@prop:omeas-translate-line), và chứa mọi tập con của tập Cantor, tập này có độ đo $0$ (@prop:omeas-cantor).
- Mọi tập đo được nằm giữa một tập đóng và một tập mở có độ đo gần như bằng nhau, và nó là một tập Borel nếu bỏ qua một tập không (@thm:omeas-regularity, @cor:omeas-borel-modulo-null).
- Một tiền độ đo mở rộng được thành một độ đo, và cách mở rộng là duy nhất khi nó $\sigma$-hữu hạn (@thm:omeas-extension). Vậy $m$ là độ đo duy nhất trên các tập Borel gán cho các khoảng độ dài của chúng (@cor:omeas-length-unique).
- Với mọi hàm tăng liên tục phải $F$ có đúng một độ đo Borel $\mu_F$ với $\mu_F((a, b]) = F(b) - F(a)$ (@thm:omeas-stieltjes). Các bước nhảy của $F$ cho các nguyên tử, và hàm Cantor cho một độ đo không có nguyên tử sống trên một tập không (@prop:omeas-cantor-measure).
- Trong $\mathbb{R}^n$, các phủ bằng hộp cho độ đo Lebesgue $m_n$ với $m_n(B) = \operatorname{vol}(B)$ với mọi hộp (@prop:omeas-box). Nó trùng với thể tích Jordan (@prop:omeas-jordan), nhân với $|r|^n$ dưới phép co giãn (@prop:omeas-dilation) và là độ đo Borel bất biến tịnh tiến duy nhất với $m_n([0, 1]^n) = 1$ (@thm:omeas-translation-unique).
- Xác suất đều trên $[0, 1]$ tồn tại và duy nhất, mọi hàm phân phối thuộc về đúng một xác suất trên $\mathbb{R}$ (@cor:omeas-cdf-exists), và hàm phân vị chuyển độ đo Lebesgue trên $(0, 1)$ thành xác suất đó (@prop:omeas-quantile).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $m^*(E)$ | độ đo ngoài Lebesgue của một tập số thực $E$ | @sec:omeas-outer |
| $\mu^*(E)$ | một độ đo ngoài của một tập $E$ | @sec:omeas-caratheodory |
| $\mathcal{M}_{\mu^*}$ | $\sigma$-đại số các tập đo được Carathéodory của $\mu^*$ | @sec:omeas-caratheodory |
| $\mathcal{L}$ | $\sigma$-đại số các tập đo được Lebesgue của đường thẳng | @sec:omeas-lebesgue |
| $\mu_F$ | độ đo Lebesgue-Stieltjes của một hàm tăng liên tục phải $F$ | @sec:omeas-stieltjes |
| $m_n(E)$ | độ đo Lebesgue của một tập $E$ trong $\mathbb{R}^n$ | @sec:omeas-rn |
