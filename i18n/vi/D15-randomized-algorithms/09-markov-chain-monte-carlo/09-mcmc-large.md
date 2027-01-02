---
title: "Các xích trên không gian lớn"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/09-mcmc-large.md
source_hash: "c006d483"
translator: agent
reviewed_by: ""
---

Metropolis và các cộng sự của ông không lấy mẫu các cách tô màu. Họ lấy mẫu vị trí của $224$ đĩa tròn cứng trong một hình vuông trên máy tính MANIAC ở Los Alamos [@metropolis1953]. Quy tắc của @def:mcmc-metropolis áp dụng theo cùng cách cho một phân phối có mật độ $g$ trên $\mathbb{R}^d$. Từ $x$, đề xuất $y = x + Z$ với một phân phối đối xứng cho $Z$, và chấp nhận $y$ với xác suất $\min(1, g(y)/g(x))$. Hastings cho phép các đề xuất không đối xứng [@hastings1970]. Trên một không gian như vậy, không có danh sách hữu hạn các trạng thái và không có phép ghép cặp nào gặp nhau trong một bước, nên các công cụ của chương này thay đổi. Một công cụ thường dùng là một hàm $V \ge 1$ mà xích kéo xuống bên ngoài một tập hữu hạn, như trong độ trôi hình học của P4 (@prop:drift-geometric). Nó cho sự hội tụ với tốc độ hình học, với các hằng số thường không tường minh.

Các xích của chương này cho các mẫu. Chương 10 biến các mẫu thành các số đếm: một bộ lấy mẫu gần đều cho các cách tô màu hay các cặp ghép cho một ước lượng của số lượng của chúng.

::: check chk:mcmc-large

1. Với mật độ $g(x) = e^{-x^2/2}$ trên $\mathbb{R}$ và một đề xuất $y = x \pm 1$ với xác suất $\frac12$ cho mỗi giá trị, xác suất chấp nhận một nước đi từ $x = 0$ tới $y = 1$ là bao nhiêu?
:::
