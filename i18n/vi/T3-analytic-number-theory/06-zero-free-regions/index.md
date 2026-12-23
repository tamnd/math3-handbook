---
title: "Miền không chứa không điểm"
source: content/T3-analytic-number-theory/06-zero-free-regions/index.md
source_hash: "15662111"
translator: agent
reviewed_by: ""
---

Hàm $\zeta(s)$ không có không điểm trên đường thẳng $\sigma = 1$, và từ đó ta được định lý số nguyên tố (Chương 3). Nhưng định lý này không nói gì về độ lớn của sai số. Một không điểm $\rho = \beta + i\gamma$ tạo ra trong $\psi(x)$ một sóng có độ lớn khoảng $\frac{x^\beta}{|\rho|}$. Vì thế sai số phụ thuộc vào việc các không điểm đến gần đường thẳng này đến mức nào. Ta có thể chứng minh rằng chúng phải ở cách đường thẳng này bao xa?

::: figure fig:anzr-opening {fig=t3-anzr-opening width=0.95}
Vị trí của $100$ không điểm đầu tiên trong nửa trên của dải, tới độ cao $236.5$. Trục ngang cho $1 - \sigma$ theo thang lôgarit, nên đường thẳng $\sigma = 1$ nằm xa vô hạn ở bên phải. Không có không điểm nào nằm ở phía được tô của đường cong nét liền (Kadiri). Chứng minh trong chương này chỉ đạt tới đường cong nét đứt.
:::

Mọi không điểm đã tính được đều nằm trên đường thẳng $\sigma = \frac12$. Các chứng minh chỉ đạt tới một dải mỏng ở phía bên kia của @fig:anzr-opening, và dải này mỏng dần khi độ cao tăng. Chương này tìm một dải như vậy cho $\zeta(s)$ và cho mọi $L(s, \chi)$. Chứng minh không loại trừ được một không điểm thực của một đặc trưng thực. Các Chương 7 và 8 phải tính đến không điểm này.

## Mục tiêu

Sau chương này bạn có thể:

- chặn một hàm chỉnh hình và đạo hàm của hàm đó qua phần thực của hàm (Borel và Carathéodory);
- viết $\frac{f'}{f}$ gần một điểm thành một tổng theo các không điểm gần điểm đó, với một sai số tường minh;
- chứng minh rằng $\zeta(s)$ không có không điểm với $\sigma \ge 1 - \frac{c}{\log(|t| + 2)}$, với một giá trị bằng số của $c$;
- nói vì sao một không điểm thực của một đặc trưng thực có thể đến gần $1$ hơn, và vì sao điều này xảy ra nhiều nhất một lần;
- biến một cận của $\zeta(s)$ ở bên trái đường thẳng $\sigma = 1$ thành một miền không chứa không điểm;
- kiểm tra bằng máy tính rằng một hình chữ nhật không chứa không điểm nào, và rằng $L(\sigma, \chi)$ không có không điểm thực.

## Kiến thức cần có

Từ N5 bạn cần nguyên lý môđun cực đại, nguyên lý acgumen và lôgarit của các hàm chỉnh hình. Từ cuốn này bạn cần [[euler-product|tích Euler]] và chuỗi của $\frac{\zeta'}{\zeta}$ (Chương 1), công thức Euler-Maclaurin (Mục 2.3) và các không điểm thấp nhất của $\zeta(s)$ (Mục 2.8). Từ Chương 4 bạn cần các [[real-dirichlet-character|đặc trưng thực]] và [[primitive-dirichlet-character|đặc trưng nguyên thủy]], cùng các cận đầu tiên của $L(s, \chi)$. Mục 6.7 dùng cận dưới của $L(1, \chi)$ trong Mục 5.4.

Như trước, $s = \sigma + it$, và $\log$ là lôgarit tự nhiên. Ta viết một không điểm là $\rho = \beta + i\gamma$, và một tổng hoặc một tích theo các không điểm lặp lại mỗi không điểm theo cấp của nó. Chữ $q \ge 1$ là môđun của một đặc trưng, và $\mathcal{L} = \log(q (|t| + 2))$. Mọi hằng số đều là hằng số tuyệt đối nếu ta không nêu tham số nào. Chúng cũng hữu hiệu: từ chứng minh, ta có thể tính được từng hằng số.
