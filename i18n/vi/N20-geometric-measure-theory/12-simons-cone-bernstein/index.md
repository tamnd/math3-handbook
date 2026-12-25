---
title: "Nón Simons và bài toán Bernstein"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/index.md
source_hash: "f8c4464c"
translator: agent
reviewed_by: ""
---

Một mặt có diện tích nhỏ nhất trong $\mathbb{R}^3$ không có điểm góc và không có đỉnh nhọn. Trong $\mathbb{R}^8$, điều này sai, và ví dụ đầu tiên là một nón trên tích của hai mặt cầu ba chiều. @fig:scon-opening cho thấy câu hỏi với ba nón như vậy. Mỗi mặt có tính đối xứng của nón là một đường cong trong một góc phần tư của mặt phẳng, và nón là đường chéo. Liệu một đường cong khác từ cùng điểm đó tới một trục có thể rẻ hơn không?

::: figure fig:scon-opening {fig=n20-scon-opening width=0.95}
Các đường cong trong góc phần tư với trọng số $(uv)^k$. Đoạn thẳng từ $(1, 1)$ tới $0$ là nón. Đường cong kia là một mặt ở trạng thái cân bằng kết thúc trên trục. (a) $k = 1$: nó rẻ hơn đường chéo. (b) $k = 2$: nó rẻ hơn $0.00003$. (c) $k = 3$: trong tính toán, đường cong ở trạng thái cân bằng xuất phát từ trục không gặp đường chéo. Theo @prop:scon-curves, đường chéo là rẻ nhất.
:::

Chương này chứng minh định lý chính của cuốn sách: một tập có chu vi nhỏ nhất trong $\mathbb{R}^n$ có biên trơn với $n \le 7$, và tập kỳ dị của nó có số chiều không quá $n - 8$ với $n$ lớn hơn. Chương cũng chứng minh rằng con số $8$ là đúng. Một câu hỏi thứ hai có cùng câu trả lời: một hàm trên toàn bộ $\mathbb{R}^m$ có đồ thị là một mặt cực tiểu thì là hàm affine với $m \le 7$.

## Mục tiêu

Sau chương này bạn có thể:

- tính diện tích của một mặt có tính đối xứng như một độ dài có trọng số;
- tính biến phân bậc hai của diện tích, và kiểm tra xem một siêu mặt cực tiểu có ổn định không;
- suy ra đồng nhất thức Simons, và kiểm tra nó trên các ví dụ;
- chứng minh rằng một nón cực tiểu ổn định trong $\mathbb{R}^n$ là một siêu phẳng với $3 \le n \le 7$;
- chứng minh định lý chính quy cho các tập cực tiểu hóa chu vi từ các định lý của Chương 11;
- dùng một trường vectơ có divergence mang một dấu xác định để chứng minh rằng một tập có chu vi nhỏ nhất;
- chứng minh định lý Bernstein cho tới số chiều $7$, và định lý Moser trong mọi số chiều;
- nói những kết quả mới nào đã được công bố chính thức và những kết quả nào mới là tuyên bố;
- tính các đường cong có độ dài có trọng số nhỏ nhất và trị riêng đầu tiên của biến phân bậc hai.

## Kiến thức cần có

Từ G4: luồng của các trường vectơ và định lý Stokes trên đa tạp (@thm:stk-stokes). Từ N11: phương trình mặt cực tiểu (@def:eql-minimal-surface) và định lý Liouville cho các phương trình có hệ số đo được bị chặn (@cor:edg-liouville).

Từ Chương 3: công thức diện tích (@thm:arco-area). Từ Chương 6: chu vi (@def:fper-perimeter), công thức Gauss-Green (@eq:fper-normal), và chu vi của một tập có biên trơn (@prop:fper-lipschitz).

Từ Chương 11: các tập cực tiểu hóa chu vi và các tập kỳ dị của chúng (@def:mnsr-minimizer, @cor:mnsr-reduced-regular), các nón xuất hiện như giới hạn (@thm:mnsr-cones, @cor:mnsr-regular-cone), tích với đường thẳng (@lem:mnsr-product), phép giảm số chiều (@thm:mnsr-dimension-reduction), nón trong các số chiều thấp (@prop:mnsr-cones-low), và đồ thị (@thm:mnsr-graph-minimizes). Mục 12.5 cũng nhắc tới @thm:mnsr-epsilon, và hai bài tập dùng @prop:mnsr-density và @thm:mnsr-lipschitz-smooth.

“Mục 12.3” và các cách viết tương tự chỉ các mục của chương này. Ta luôn viết $n$ cho số chiều của không gian, nên một siêu mặt có số chiều $n - 1$. Độ cong trung bình $H$ là *tổng* của các độ cong chính. Thể tích của hình cầu đơn vị của $\mathbb{R}^n$ là $\omega_n$, và $S^k$ là mặt cầu đơn vị của $\mathbb{R}^{k+1}$. Chu vi của $E$ trong một tập mở $W$ là $P(E; W)$.
