---
title: Độc lập tuyến tính, cơ sở và số chiều
source: content/A1-linear-algebra/05-dimension/index.md
source_hash: "c490815f"
translator: agent
reviewed_by: ""
---

Lấy ba mũi tên trong không gian. Nếu mũi tên thứ ba nằm trong mặt phẳng của hai mũi tên đầu, thì ba mũi tên chỉ sinh ra mặt phẳng đó, và mũi tên thứ ba không thêm gì vào bao tuyến tính. Nếu mũi tên thứ ba chĩa ra khỏi mặt phẳng, thì ba mũi tên sinh ra cả không gian. @fig:dimension-opening vẽ hai trường hợp này. Trong trường hợp đầu, danh sách có nhiều vectơ hơn mức bao tuyến tính của nó cần. Trong trường hợp sau, không thể bỏ đi vectơ nào.

::: figure fig:dimension-opening {fig=a1-dimension-opening width=0.95}
Ba mũi tên trong $\mathbb{R}^3$. (a) Mũi tên $\mathbf{w}$ nằm trong mặt phẳng của $\mathbf{u}$ và $\mathbf{v}$, nên ba mũi tên chỉ sinh ra mặt phẳng đó. (b) Mũi tên $\mathbf{w}$ chĩa ra khỏi mặt phẳng, và ba mũi tên sinh ra $\mathbb{R}^3$.
:::

Chương này làm cho hai trường hợp trên trở nên chính xác. Một danh sách là độc lập tuyến tính khi không vectơ nào của nó là tổ hợp của các vectơ còn lại, và một cơ sở là một danh sách độc lập sinh ra cả không gian. Định lý chính nói rằng mọi cơ sở của một không gian có cùng số vectơ. Số đó là số chiều của không gian: bằng 3 với $\mathbb{R}^3$, bằng $n + 1$ với $\mathcal{P}_n$, bằng $n - r$ với không gian null của một ma trận cỡ $m \times n$ có hạng $r$. Một cơ sở gán cho mỗi vectơ một danh sách tọa độ, nên mọi không gian có số chiều $n$ đều vận hành giống $\mathbb{R}^n$. Chương kết thúc với bốn không gian con của một ma trận cùng số chiều của chúng, và với số chiều của tổng hai không gian con.

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng phép khử để xác định một danh sách vectơ có độc lập tuyến tính hay không;
- phát biểu bổ đề trao đổi và dùng nó để so sánh độ dài của các danh sách độc lập với độ dài của các hệ sinh;
- tìm một cơ sở của một không gian con từ một hệ sinh, và bổ sung một danh sách độc lập thành một cơ sở;
- tính số chiều của các không gian gồm các danh sách số, các ma trận và các đa thức, cùng các không gian con của chúng;
- tìm tọa độ của một vectơ trong một cơ sở;
- tìm một cơ sở và số chiều của từng không gian trong bốn không gian con của một ma trận, và giải thích vì sao hạng hàng bằng hạng cột;
- tính số chiều của tổng hai không gian con từ số chiều của giao của chúng.

## Kiến thức cần có

Bạn cần [[span|bao tuyến tính]] ở Chương 1, [[reduced-echelon-form|dạng bậc thang rút gọn]], [[rank-of-matrix|hạng]] và [[special-solution|các nghiệm đặc biệt]] ở Chương 2, [[inverse-matrix|ma trận nghịch đảo]] và [[transpose]] ở Chương 3. Từ Chương 4, bạn cần [[vector-space|không gian vectơ]], [[subspace|không gian con]], [[column-space|không gian cột]], [[null-space|không gian null]] và [[subspace-sum|tổng của hai không gian con]]. Hai kết quả của Chương 2 gánh phần lớn công việc. Một hệ thuần nhất có nhiều ẩn hơn số phương trình thì có nghiệm khác không (@cor:more-unknowns), và các nghiệm đặc biệt biểu diễn mỗi nghiệm của $A\mathbf{x} = \mathbf{0}$ theo đúng một cách (@thm:rank-nullity). Từ tập sách đi kèm về chứng minh, chương này dùng phép chứng minh bằng phản chứng và phép quy nạp.
