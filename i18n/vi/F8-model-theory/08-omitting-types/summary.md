---
title: "Tóm tắt"
source: content/F8-model-theory/08-omitting-types/summary.md
source_hash: "bb5c41a4"
translator: agent
reviewed_by: ""
---

- Một công thức cô lập một kiểu bộ phận nếu công thức ấy phi mâu thuẫn và kéo theo mỗi công thức của kiểu. Một kiểu đầy đủ là cô lập khi và chỉ khi kiểu ấy là một điểm cô lập của không gian kiểu tương ứng (@def:omty-isolated, @prop:omty-isolated-point). Trên một lý thuyết đầy đủ, mỗi mô hình thực hiện mỗi kiểu cô lập (@prop:omty-isolated-realized).
- Trong một ngôn ngữ đếm được, đếm được kiểu không cô lập có thể cùng bị bỏ qua trong một mô hình đếm được (@thm:omty-omitting-types).
- Một mô hình là nguyên tố nếu có một phép nhúng sơ cấp từ mô hình ấy vào mỗi mô hình. Với một lý thuyết đầy đủ trong một ngôn ngữ đếm được, một mô hình đếm được là nguyên tố khi và chỉ khi mô hình ấy là nguyên tử, và hai mô hình nguyên tố thì đẳng cấu với nhau (@thm:omty-prime-atomic). Một mô hình nguyên tố tồn tại khi và chỉ khi các kiểu cô lập là trù mật (@thm:omty-prime-exists). Nếu không có mô hình nguyên tố nào, thì một không gian kiểu nào đó có $2^{\aleph_0}$ điểm (@cor:omty-no-prime-many).
- Một lý thuyết đầy đủ trong một ngôn ngữ đếm được là nhỏ nếu mỗi $S_n(T)$ đếm được. Lý thuyết ấy có một mô hình bão hòa đếm được khi và chỉ khi lý thuyết ấy nhỏ (@thm:omty-small). Khi đó mỗi mô hình đếm được nằm giữa $\mathfrak{M}_{\mathrm{pr}}$ và $\mathfrak{M}_{\mathrm{sat}}$.
- Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được. Các phát biểu sau nói cùng một điều: $T$ là $\aleph_0$-phạm trù; mỗi $S_n(T)$ hữu hạn; mỗi kiểu là cô lập; với mỗi $n$, có hữu hạn công thức theo $n$ biến, sai khác tương đương. Một điều kiện tương đương nữa là các tự đẳng cấu của một mô hình đếm được nào đó có hữu hạn quỹ đạo trên các bộ $n$ phần tử với mỗi $n$ (@thm:omty-ryll-nardzewski). Khi đó ta có thể đếm các kiểu theo các mẫu (@alg:omty-count-types).
- Lý thuyết Ehrenfeucht có ba mô hình đếm được (@prop:omty-ehrenfeucht). Không lý thuyết đầy đủ nào trong một ngôn ngữ đếm được có đúng hai mô hình đếm được (@thm:omty-never-two).
- Trong một ngôn ngữ đếm được, mỗi $S_n(T)$ đếm được hoặc có $2^{\aleph_0}$ điểm (@thm:omty-number-of-types). Một lý thuyết đầy đủ không nhỏ có $2^{\aleph_0}$ mô hình đếm được (@cor:omty-not-small). Định lý Morley: số các mô hình đếm được nhiều nhất là $\aleph_1$ hoặc bằng $2^{\aleph_0}$ (@thm:omty-morley-aleph-one). Giả thuyết Vaught nói rằng số này nhiều nhất là $\aleph_0$ hoặc bằng $2^{\aleph_0}$.
- Mỗi mô hình đếm được của $\mathsf{PA}$ có một mở rộng cuối sơ cấp thực sự (@thm:omty-end-extension). Vậy có một mô hình của $\mathsf{PA}$ có cỡ $\aleph_1$ trong đó dưới mỗi phần tử có đếm được phần tử (@cor:omty-omega-one-like). Trong một mô hình của $\mathsf{PA} \cup \{\neg G_{\mathsf{PA}}\}$, có một phần tử không chuẩn thỏa mãn công thức “là một chứng minh của $G_{\mathsf{PA}}$” (@prop:omty-not-godel).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\Sigma(x)$ | một kiểu bộ phận theo các biến $x$ | 8.2 |
| $p_\infty$ | kiểu của một phần tử ở xa $0$ trong $(\mathbb{Z}, S)$ | 8.2 |
| $\mathfrak{M}_{\mathrm{pr}}$ | mô hình nguyên tố của một lý thuyết đầy đủ | 8.5 |
| $\mathfrak{M}_{\mathrm{sat}}$ | mô hình bão hòa đếm được của một lý thuyết nhỏ | 8.5 |
| $S(n, k)$ | số Stirling loại hai | 8.6 |
| $I(T, \aleph_0)$ | số các mô hình vô hạn đếm được của $T$, sai khác một đẳng cấu | 8.7 |
| $T_a$ | lý thuyết của một mô hình với các hằng mới cho một bộ $a$ | 8.7 |
| $\Sigma_a$ | kiểu của một phần tử nằm dưới $a$ mà không phải là phần tử cũ | 8.9 |
| $G$ | câu Gödel $G_{\mathsf{PA}}$ của $\mathsf{PA}$ | 8.9 |
