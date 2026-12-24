---
title: "Liên kết: phương trình Pell"
source: content/F5-computability/13-hilberts-tenth-problem/07-mrdp-link-t1.md
source_hash: "a2adbe99"
translator: agent
reviewed_by: ""
---

## Phương trình Pell trong T1 {#sec:mrdp-link-pell link=T1}

Mục này liên kết chương với [[pell-equation|phương trình Pell]] trong T1 (@def:pell-equation), và phần còn lại của tập sách không phụ thuộc vào nó. T1 giải $x^2 - d y^2 = 1$ với mọi $d \ge 2$ không là số chính phương. Theo @thm:pell-all-solutions, các nghiệm nguyên là các cặp với $x + y \sqrt{d} = \pm \varepsilon^n$, $n \in \mathbb{Z}$, trong đó $\varepsilon = x_1 + y_1 \sqrt{d}$ là nghiệm cơ bản (@def:pell-fundamental), nghiệm dương có $y_1$ nhỏ nhất. Với $d = a^2 - 1$, nghiệm đó là $(a, 1)$, vì $y = 1$ đã cho $x^2 = a^2$. Khi đó các nghiệm trong $\mathbb{N}$ là các $\varepsilon^n$ với $n \ge 0$, nên @thm:mrdp-pell-solutions là trường hợp $d = a^2 - 1$ của định lý trong T1. Các công thức cộng của @sec:mrdp-pell với $m = 1$ chính là @prop:pell-recurrence với $(x_1, y_1) = (a, 1)$.

Trường hợp $d = a^2 - 1$ hợp với chứng minh vì nghiệm cơ bản là một đa thức theo $a$, và phần 2 của @prop:mrdp-congruences có thể thay đổi $a$ mà vẫn giữ các số dư. Với $d$ tổng quát, T1 tìm nghiệm cơ bản bằng liên phân số.

Chương 9 của T1 xử lý các [[diophantine-equation|phương trình Diophantus]] theo từng họ một, bằng phân tích thừa số, đồng dư thức, đánh giá độ lớn và phương pháp xuống thang. @thm:mrdp-tenth nói rằng điều này là không tránh được, vì không có một phương pháp duy nhất nào quyết định được tất cả chúng.


## Các vành khác {#sec:mrdp-link-rings link=T1}

Trên $\mathbb{Z}$, bài toán giống như trên $\mathbb{N}$, theo @sec:mrdp-problem. Trên $\mathbb{Q}$, tính đến tháng 12 năm 2026 chưa có câu trả lời nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 6 tháng 10 năm 2026, tuyên bố rằng trên $\mathbb{Q}$ cũng không có thuật toán nào [@openai2026aa], và chương này không dùng đến nó. Julia Robinson đã chứng tỏ rằng $\mathbb{Z}$ định nghĩa được trong trường $\mathbb{Q}$ bằng một công thức bậc nhất [@robinson1949], nên toàn bộ lý thuyết bậc nhất của $\mathbb{Q}$ là không quyết định được (@prop:ginc-robinson-q). Công thức của bà dùng các lượng từ với mọi, nên nó không cho một định nghĩa Diophantus nào của $\mathbb{Z}$ trong $\mathbb{Q}$. Trên vành các số nguyên của một trường số, Koymans và Pagano đã chứng minh năm 2024 rằng không có thuật toán nào, và do đó điều này đúng với mọi vành vô hạn hữu hạn sinh trên $\mathbb{Z}$ [@koymanspagano2024]. Alpöge, Bhargava, Ho và Shnidman đã đưa ra một chứng minh độc lập cho các vành số nguyên [@alpogebhargavahoshnidman2025].
