---
title: "Các ví dụ"
source: content/G27-dimension-and-continua/04-covering-dimension/08-covd-examples.md
source_hash: "0111b1e8"
translator: agent
reviewed_by: ""
---

Các công cụ của chương này cho cận trên với nhiều không gian. Cận dưới đòi hỏi nhiều hơn: một phủ mà không phủ mịn hơn nào có thể làm mỏng, hoặc một ánh xạ vào một mặt cầu không mở rộng được.

## Đa diện và đồ thị

Một đa diện mà mỗi đơn hình của nó có không quá $n + 1$ đỉnh thì có chiều không quá $n$ (@lem:covd-polyhedron). Chứng minh đã cắt đa diện thành các đơn hình đóng, đặt mỗi đơn hình vào một khối lập phương, và dùng định lý về tích và định lý tổng. Nếu có một đơn hình có $n + 1$ đỉnh thì đa diện chứa một bản sao của một đơn hình $n$ chiều. Chương về các không gian Euclid chỉ ra rằng bản sao này, và do đó cả đa diện, có chiều đúng bằng $n$.

Một đồ thị hữu hạn có ít nhất một cạnh là một đa diện có chiều $1$: các cạnh của nó là các cung chỉ gặp nhau tại các đầu mút. Đồ thị chứa một cung, đồng phôi với $[0, 1]$, nên chiều của nó là $1$ theo @ex:covd-interval và @prop:covd-closed. Một đồ thị vô hạn trong đó mỗi đỉnh nằm trên hữu hạn cạnh cũng có chiều $1$, theo định lý tổng hữu hạn địa phương (@exr:covd-graph).

## Đường thẳng Sorgenfrey

Đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ có chiều $0$. Mục 4.6 đã chứng minh điều này bằng các phủ mịn hơn gồm các khoảng nửa mở rời nhau và định lý Dowker, và @exr:covd-sorgenfrey chứng minh nó từ định nghĩa. Đường thẳng $\mathbb{R}$ có chiều $1$, và tôpô của nó thô hơn. Vậy một tôpô mịn hơn có thể làm giảm chiều.

Bình phương $\mathbb{R}_{\ell}^2$ không chuẩn tắc (@prop:sax-sorgenfrey-plane), nên $\dim$ theo nghĩa của @def:covd-dim không nói gì về nó. Vậy tích của hai không gian có chiều $0$ có thể là một không gian mà $\dim$ không được định nghĩa.

## Hợp và compact hóa Stone-Čech

Một không gian chuẩn tắc là hợp của hữu hạn tập đóng có chiều không quá $n$ thì có chiều không quá $n$ (@thm:covd-countable-sum). Với các tập mở, điều này cũng đúng nếu các tập mở đó chuẩn tắc (@exr:covd-open-union). Không gian $\mathbb{R} \setminus \mathbb{Q}$ có chiều $0$, và $\mathbb{Q}$ cũng vậy (@exr:covd-rationals), trong khi hợp của chúng là $\mathbb{R}$ có chiều $1$. Vậy hợp của hai tập có chiều $0$ có thể có chiều $1$ khi các tập không đóng.

Theo @prop:covd-beta, $\dim \beta \mathbb{N} = 0$ và $\dim \beta \mathbb{R} = 1$. Các không gian compact này không khả mêtric. Trong $\beta \mathbb{N}$, không có dãy con nào của $1, 2, 3, \dots$ hội tụ, vì không có dãy con nào là hằng kể từ một chỉ số nào đó (@prop:stch-no-sequences). Một không gian mêtric compact thì compact dãy (@thm:cpt-sequential-equivalence). Bao đóng của $\mathbb{N}$ trong $\beta \mathbb{R}$ là một compact hóa Stone-Čech của $\mathbb{N}$, vì $\mathbb{N}$ đóng trong không gian chuẩn tắc $\mathbb{R}$ (@cor:stch-closure-beta). Vậy $\beta \mathbb{R}$ cũng không khả mêtric, và chương về các không gian Euclid không đi tới các không gian này.

## Một bảng

| Không gian | dim | Ở đâu |
|---|---|---|
| Không gian $T_1$ hữu hạn khác rỗng | $0$ | @exr:covd-finite |
| Không gian rời rạc khác rỗng | $0$ | @exr:covd-discrete |
| Tập Cantor | $0$ | @ex:covd-cantor |
| $\mathbb{Q}$ và $\mathbb{R} \setminus \mathbb{Q}$ | $0$ | @exr:covd-rationals |
| Đường thẳng Sorgenfrey | $0$ | Mục 4.6, @exr:covd-sorgenfrey |
| $[0, 1]$ và $\mathbb{R}$ | $1$ | @ex:covd-interval, @ex:covd-line |
| Đường tròn $S^1$ | $1$ | @exr:covd-circle |
| Đồ thị có ít nhất một cạnh | $1$ | @exr:covd-graph |
| $\beta \mathbb{N}$, $\beta \mathbb{R}$ | $0$, $1$ | @ex:covd-beta-n |
| $[0, 1]^m$ | không quá $m$ | @cor:covd-cube |
| Đa diện, đơn hình có không quá $n + 1$ đỉnh | không quá $n$ | @lem:covd-polyhedron |

Hai hàng có chữ “không quá” trở thành đẳng thức trong chương về các không gian Euclid.

::: check chk:covd-examples
1. Hãy cho một không gian có chiều $0$ có tập nền là $\mathbb{R}$, và một không gian có chiều $1$ có tập nền là $\mathbb{R}$.
2. Vì sao định lý tổng đếm được không thể chứng minh $\dim \mathbb{R} \le 0$ từ $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$?
:::
