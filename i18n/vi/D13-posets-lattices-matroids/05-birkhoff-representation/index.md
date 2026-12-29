---
title: "Định lý biểu diễn Birkhoff cho dàn phân phối hữu hạn"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/index.md
source_hash: "c647d805"
translator: agent
reviewed_by: ""
---

Các ước của một số, các tập con của một tập và các tập dưới của một tập sắp thứ tự đều lập thành các dàn phân phối. Chương này chứng minh rằng ví dụ cuối cùng chứa mọi ví dụ khác. Mỗi dàn phân phối hữu hạn $L$ là dàn các tập dưới của một tập sắp thứ tự hữu hạn, và tập sắp thứ tự này là tập các phần tử bất khả quy đối với hội của $L$. Vậy một câu hỏi về một dàn phân phối trở thành một câu hỏi về một tập sắp thứ tự nhỏ hơn, như trong @fig:brk-irreducible. Ta dùng điều này để tìm các ánh xạ giữa các dàn như vậy, số chiều của chúng và các xích của chúng. Sau đó ta chứng minh rằng ba họ từ các chương trước là các dàn phân phối: các cặp ghép ổn định, các phản xích cực đại và các phân hoạch trong một hộp. Chương kết thúc với số các tập dưới của dàn các tập con của một tập có $n$ phần tử. Số này chỉ được biết khi $n \le 9$.

::: figure fig:brk-irreducible {fig=d13-brk-irreducible width=0.75}
Bên trái: một tập sắp thứ tự $Z$ có bốn phần tử $a$, $b$, $c$, $d$ và các quan hệ $a < b$, $c < b$ và $c < d$. Bên phải: tám tập dưới của $Z$, sắp theo quan hệ bao hàm, với $\varnothing$ ở dưới cùng. Bốn tập dưới được đánh dấu là các phần tử bất khả quy đối với hội. Đó là $\{a\}$, $\{c\}$, $\{a, b, c\}$ và $\{c, d\}$, và với thứ tự bao hàm, chúng lập thành một bản sao của $Z$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- liệt kê các tập dưới của một tập sắp thứ tự nhỏ $P$, vẽ dàn $J(P)$, và tìm các xích tối đại và các phần tử bất khả quy đối với hội của nó;
- tìm tập sắp thứ tự gồm các phần tử bất khả quy đối với hội của một dàn phân phối hữu hạn $L$, và chứng minh rằng $L$ đẳng cấu với dàn các tập dưới của tập sắp thứ tự đó;
- biến một ánh xạ bảo toàn thứ tự giữa hai tập sắp thứ tự thành một đồng cấu giữa các dàn các tập dưới của chúng, theo chiều ngược lại, và cho biết những tính chất nào đổi chỗ cho nhau;
- chứng minh rằng $J(P)$ có số chiều $w(P)$, và dùng điều này để quyết định những dàn nào nằm vừa trong một tích của ít xích;
- tính đa thức zeta của một tập sắp thứ tự hữu hạn, các giá trị của nó tại $2$, $1$, $0$ và $-1$, và mối liên hệ của nó với đa thức thứ tự;
- chứng minh rằng các cặp ghép ổn định của một bài toán ghép cặp lập thành một dàn phân phối, và tìm các phần tử bất khả quy đối với hội của một dàn nhỏ như vậy;
- chặn số các tập dưới của một tập sắp thứ tự bằng độ rộng và chiều cao của nó.

## Kiến thức cần có

Bạn cần [[lattice-order|dàn]] (@def:mob-lattice), [[poset-chain|xích]] và độ dài của xích (@def:mob-chain), [[graded-poset|tập sắp thứ tự phân bậc]] (@def:mob-graded) từ Chương 9 của D2. Cũng từ chương đó, bạn cần các đa xích và các lũy thừa của [[zeta-function-poset|hàm zeta]] (@prop:mob-zeta-powers), và [[mobius-function-poset|hàm Möbius]] cùng với định lý Hall (@thm:mob-hall). @sec:brk-three dùng các phân hoạch trong một hộp của Chương 4 của D2 (@thm:qan-partitions-in-box) và các [[stable-matching|cặp ghép ổn định]] của Chương 12 của D1 (@def:stable-matching, @thm:gale-shapley).

Từ cuốn sách này, bạn cần độ rộng và định lý Dilworth (@def:dlw-width, @thm:dlw-dilworth) và [[lattice-of-maximum-antichains|dàn các phản xích cực đại]] (@thm:dlw-maximum-antichains) từ Chương 1. Từ Chương 2, bạn cần các [[linear-extension|mở rộng tuyến tính]] (@def:lnx-extension), các tập dưới (@sec:lnx-counting) và [[order-polynomial|đa thức thứ tự]] (@def:lnx-order-polynomial). Từ Chương 4, bạn cần các [[distributive-lattice|dàn phân phối]] (@def:dml-distributive), các [[sublattice|dàn con]] và các [[lattice-homomorphism|đồng cấu dàn]] (@def:dml-sublattice, @def:dml-homomorphism), và các [[join-irreducible-element|phần tử bất khả quy đối với hội]] (@def:dml-join-irreducible, @prop:dml-irreducible-join). Chỉ @sec:brk-dimension dùng Chương 3, cho số chiều của một tập sắp thứ tự (@def:odm-dimension).
