---
title: Địa phương hóa
source: content/A7-commutative-algebra/02-localization/index.md
source_hash: "f6923b48"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}/6$ phần tử $2$ không khả nghịch. Ta có thể làm cho nó khả nghịch được không? Nếu $2$ có nghịch đảo thì $3 = \tfrac12 \cdot 2 \cdot 3 = \tfrac12 \cdot 0 = 0$. Vậy cái giá phải trả để nghịch đảo $2$ là làm cho $3$ bằng không, và phần còn lại là $\mathbb{Z}/3$, trong đó $2 \cdot 2 = 1$ (@fig:lclz-opening). Phổ mất một điểm: $\operatorname{Spec}\mathbb{Z}/6$ có hai điểm $(2)$ và $(3)$, còn vành mới chỉ giữ lại $(3)$.

::: figure fig:lclz-opening {fig=a7-lclz-opening width=0.95}
Phép nghịch đảo $2$ trong $\mathbb{Z}/6$. Mỗi phần tử của $\mathbb{Z}/6$ được nối với ảnh của nó trong $\mathbb{Z}/6[\tfrac12]$. Các phần tử $0$ và $3$ gặp nhau, vì $2 \cdot 3 = 0$. Trong hai điểm của $\operatorname{Spec}\mathbb{Z}/6$, điểm $(2)$, nơi $2$ triệt tiêu, bị cắt bỏ.
:::

Phép địa phương hóa biến các phần tử của một tập đã chọn thành phần tử khả nghịch, theo cách tiết kiệm nhất. Nó cần một quy tắc mới cho các phân số bằng nhau, vì một vành có thể có ước của không. Nghịch đảo một phần tử $f$ thì giữ lại tập mở $D(f)$ của phổ. Nghịch đảo mọi phần tử nằm ngoài một iđêan nguyên tố $\mathfrak{p}$ thì giữ lại các iđêan nguyên tố nằm trong $\mathfrak{p}$. Nó cho một vành chỉ có một iđêan tối đại, đó là vành địa phương tại điểm $\mathfrak{p}$. Nhiều câu hỏi về môđun có thể được xét lần lượt tại từng điểm. Các điểm nơi một môđun “sống” tạo thành giá của nó, và các điểm nằm trên một iđêan nguyên tố cho trước tạo thành một thớ. Gần một điểm, bổ đề Nakayama đếm số phần tử sinh mà một môđun cần.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong một vành các thương $S^{-1}A$ của một vành bất kỳ, và dùng tính chất phổ dụng của nó;
- tìm các địa phương hóa của $\mathbb{Z}/n$, của $\mathbb{Z}$ và của $k[x, y]$ tại các phần tử và tại các iđêan nguyên tố;
- cho tương ứng các iđêan nguyên tố của $S^{-1}A$ với các iđêan nguyên tố của $A$ không giao với $S$, và chứng minh rằng $A_{\mathfrak{p}}$ là vành địa phương có số chiều $\operatorname{ht}(\mathfrak{p})$;
- kiểm tra rằng một môđun bằng $0$, hoặc một dãy là khớp, bằng cách xét lần lượt từng iđêan nguyên tố;
- tính giá của một môđun, và các thớ của một đồng cấu vành như $\mathbb{Z} \to \mathbb{Z}[i]$;
- tìm số phần tử sinh của một môđun gần một iđêan nguyên tố, từ các iđêan Fitting của nó.

## Kiến thức cần có

Bạn cần Chương 1: [[prime-spectrum|phổ]], các tập $V(I)$ và $D(f)$ của [[zariski-topology|tôpô Zariski]], và [[krull-dimension|chiều Krull]] cùng với [[prime-height|độ cao]]. Từ A4 bạn cần các [[multiplicative-set|tập nhân]] và [[ring-of-fractions|vành các thương]] của một miền nguyên (Chương 3), cùng các [[noetherian-ring|vành Noether]] (Chương 11). Từ A6 bạn cần [[localized-module|môđun địa phương hóa]] cùng tính khớp của nó (Chương 7), [[tensor-product-modules|tích tensor]] cùng [[extension-of-scalars|mở rộng vô hướng]] (Chương 5). Bạn cũng cần các [[fitting-ideal|iđêan Fitting]] (Chương 8), các [[local-ring|vành địa phương]] (Chương 9) và [[nakayama-lemma|bổ đề Nakayama]] (Chương 12).
