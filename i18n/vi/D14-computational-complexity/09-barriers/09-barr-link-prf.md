---
title: "Liên kết: hàm giả ngẫu nhiên"
source: content/D14-computational-complexity/09-barriers/09-barr-link-prf.md
source_hash: "ad87fcef"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của C9 Mật mã học. Các chương sau không phụ thuộc vào mục này.

## Từ một bộ sinh đến một họ hàm {#sec:barr-link-ggm link=C9}

@thm:barr-razborov-rudich giả thiết có một họ hàm có khóa. C9 xây dựng những họ như vậy từ các bộ sinh. Một bộ sinh $G$ nhân đôi một hạt giống $\lambda$ bit, và cây GGM đi từ khóa xuống một lá, mỗi tầng theo một bit của đầu vào (@alg:owfn-ggm). Lấy $\lambda = k$, đầu vào có $k$ bit, và lấy bit đầu tiên của lá làm giá trị. Khi đó mỗi giá trị tốn $k$ lần chạy $G$. Nếu $G$ chạy trong thời gian đa thức, thì @thm:ckts-from-machines cho các mạch có cỡ đa thức cho $F_k$, nên họ này thuộc $\mathrm{P/poly}$.

Tính an toàn là một chuyện khác. Trong C9, một kẻ tấn công là hiệu quả, và lợi thế của nó phải không đáng kể (@def:owfn-prf). @def:barr-family đòi hỏi nhiều hơn: các phép thử có cỡ $2^{k^\varepsilon}$, và một lợi thế dưới $2^{-k^\varepsilon}$. Dạng chính xác của @thm:owfn-ggm cho điều này từ một bộ sinh mạnh tương ứng. Giả sử rằng với mọi $k$ đủ lớn, không mạch nào có cỡ $2^{k^\delta}$ có lợi thế $2^{-k^\delta}$ đối với $G$. Cho một phép thử $C$ có cỡ $S = 2^{k^\varepsilon}$ có lợi thế $a \geq 2^{-k^\varepsilon}$. Nó hỏi không quá $q \leq S$ câu hỏi. Bộ phân biệt trong chứng minh có lợi thế $a / (qk) \geq 2^{-2k^\varepsilon} / k$. Nó rút các từ ngẫu nhiên, nhưng có một cách chọn các từ này tốt ít nhất bằng giá trị trung bình, và ta đưa cách chọn này vào mạch dưới dạng hằng số. Cỡ của nó là $S$ cộng với $qk$ bản sao của một mạch cho $G$, tức là $2^{k^\varepsilon}$ nhân với một đa thức theo $k$. Với $\varepsilon < \delta / 2$ và $k$ đủ lớn, cả hai số này mâu thuẫn với giả thiết về $G$. Vậy họ này giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$.

Bước từ một hàm một chiều đến một bộ sinh cũng có trong C9 (@prop:owfn-hill). Bước này mất nhiều hơn về cỡ, nhưng một lũy thừa $k^\varepsilon$ ở số mũ vẫn còn lại. Razborov và Rudich bắt đầu từ một bộ sinh, như ta làm ở đây [@razborovrudich1997].

::: check chk:barr-link-prf
1. Vì sao họ hàm chỉ dùng bit đầu tiên của một lá? Điều gì sẽ thay đổi trong @def:barr-family nếu dùng cả $k$ bit?
2. Chứng minh của @thm:owfn-ggm dùng các từ ngẫu nhiên. Vì sao một mạch được dùng các từ cố định thay cho chúng?
:::
