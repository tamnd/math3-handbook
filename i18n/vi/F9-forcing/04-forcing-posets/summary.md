---
title: "Tóm tắt"
source: content/F9-forcing/04-forcing-posets/summary.md
source_hash: "cb9c6207"
translator: agent
reviewed_by: ""
---

- Trong một poset forcing, $p \le q$ nói rằng $p$ mạnh hơn. Hai điều kiện là tương thích nếu chúng có một mở rộng chung, và một phản xích gồm các điều kiện đôi một không tương thích (@def:fpos-poset).
- Một tập là trù mật nếu mỗi điều kiện có một mở rộng thuộc tập đó, và là tiền trù mật nếu mỗi điều kiện tương thích với một phần tử của tập đó (@def:fpos-dense). Trong mỗi tập trù mật có một phản xích tối đại (@lem:fpos-maximal-antichain).
- Có một bộ lọc gặp mỗi tập của một danh sách đếm được các tập trù mật (@lem:fpos-rasiowa-sikorski). Vậy một mô hình bắc cầu đếm được $M$ có các bộ lọc generic, và các bộ lọc này không thuộc $M$ nếu poset không có nguyên tử (@prop:fpos-not-in-model).
- Một bộ lọc generic trên $\operatorname{Fn}(I, J)$ có thể được tính từ một hàm từ $I$ đến $J$, và bộ lọc này cho lại hàm đó (@prop:fpos-generic-function). Hàm này có thể là một số thực mới, một ánh xạ từ $\omega$ lên $\lambda$, hoặc một danh sách các số thực khác nhau.
- Để một bộ lọc là generic, chỉ cần bộ lọc đó gặp các tập mở trù mật, hoặc các phản xích tối đại, của $M$ (@prop:fpos-equivalent). Một bộ lọc generic gặp mỗi tập thuộc $M$ mà trù mật dưới một phần tử của bộ lọc (@prop:fpos-dense-below).
- Các tập trù mật của $\operatorname{Fn}(\omega, 2)$ ứng với các tập mở trù mật của $2^\omega$ (@thm:fpos-baire), và phép đẳng cấu của hai thứ tự trù mật đếm được đến từ một bộ lọc (@thm:fpos-back-and-forth).
- Mỗi poset có một phép nhúng trù mật vào tập các phần tử khác $0$ của một đại số Boole đầy đủ, và đại số này là duy nhất (@thm:fpos-completion).
- Một phép nhúng trù mật chuyển các bộ lọc generic theo cả hai chiều (@lem:fpos-dense-embedding). Mọi poset đếm được không có nguyên tử đều làm cùng một việc (@thm:fpos-countable-atomless).
- Poset $\operatorname{Fn}(I, J, \kappa)$ là thuần nhất yếu (@prop:fpos-cohen-homogeneous). Vậy các điều kiện đặc biệt không ảnh hưởng đến những phát biểu không nhắc đến điều kiện nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{P}$ | một poset forcing với thứ tự $\le$ và phần tử lớn nhất $\mathbb{1}$ | @sec:fpos-posets |
| $p \perp q$ | hai điều kiện $p$ và $q$ không tương thích | @sec:fpos-posets |
| $\operatorname{Fn}(I, J, \kappa)$ | các hàm từ một phần của $I$ đến $J$ có ít hơn $\kappa$ phần tử; $\operatorname{Fn}(I, J)$ gồm các hàm hữu hạn | @sec:fpos-posets |
| $\mathord{\downarrow} D$ | các điều kiện nằm dưới một phần tử nào đó của $D$ | @sec:fpos-posets |
| $N_p$ | tập các $x \in 2^\omega$ với $p \subseteq x$ | @sec:fpos-baire |
| $B^+$ | các phần tử khác $0$ của đại số Boole $B$ | @sec:fpos-completion |
| $\neg U$ | tập mở lớn nhất không có điểm chung với $U$ | @sec:fpos-completion |
| $\operatorname{RO}(X)$ | đại số các tập mở chính quy của $X$ | @sec:fpos-completion |
