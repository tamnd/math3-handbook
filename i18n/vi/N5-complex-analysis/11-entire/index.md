---
title: Hàm nguyên và tích Weierstrass
source: content/N5-complex-analysis/11-entire/index.md
source_hash: "428d4ea5"
translator: agent
reviewed_by: ""
---

Một đa thức được xác định bởi các không điểm của nó, sai khác một thừa số hằng: $p(z) = c \prod_k (z - a_k)$. Euler hỏi liệu điều tương tự có đúng cho hàm sin không. Các không điểm của nó là các số nguyên, và ông viết
$$ \sin \pi z = \pi z \Big( 1 - \frac{z^2}{1^2} \Big) \Big( 1 - \frac{z^2}{2^2} \Big) \Big( 1 - \frac{z^2}{3^2} \Big) \cdots , $$
một đa thức có bậc vô hạn. @fig:ent-opening cho thấy các tích riêng phần đầu tiên trên đường thẳng thực. Mỗi tích có đúng các không điểm cần có, và các tích tiến gần $\sin \pi x$ hơn khi có thêm thừa số.

::: figure fig:ent-opening {fig=n5-ent-opening width=0.58}
Các tích riêng phần $P_N(x) = \pi x \prod_{n=1}^{N} (1 - x^2/n^2)$ với $N = 1$, $3$ và $10$ (nét mảnh), và $\sin \pi x$ (nét đậm), với $-3 \le x \le 3$. Tích $P_N$ có các không điểm $0, \pm 1, \dots, \pm N$. Tại $x = 1/2$ các giá trị là $1.178$, $1.074$ và $1.024$, và giới hạn là $1$.
:::

Chương này làm cho ý tưởng của Euler trở nên chính xác với mỗi [[entire-function|hàm nguyên]]. Hai mục đầu nói khi nào một tích vô hạn hội tụ và chứng minh công thức của Euler, với tích Wallis và $\sum 1/n^2 = \pi^2/6$ là các hệ quả.

Các thừa số $1 - z/a$ không phải lúc nào cũng đủ: nếu các không điểm $a_n$ tăng chậm, tích $\prod (1 - z/a_n)$ phân kỳ. Weierstrass thêm vào các thừa số mũ, và dựng một hàm nguyên với các không điểm tùy ý không có điểm giới hạn. Định lý Mittag-Leffler làm điều tương tự cho các cực điểm và các phần chính.

Nửa sau của chương nối các không điểm của một hàm với sự tăng trưởng của nó, qua công thức Jensen, cấp và định lý Hadamard. Mục cuối chuyển sang đĩa, nơi các tích Blaschke hữu hạn đóng vai trò của các đa thức.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định khi nào một tích vô hạn hội tụ, và khi nào một tích các hàm chỉnh hình là chỉnh hình;
- chứng minh công thức tích cho hàm sin, và dùng nó cho các tổng và cho tích Wallis;
- dựng một hàm nguyên với các không điểm cho trước, và một hàm phân hình với các cực điểm và các phần chính cho trước;
- dùng công thức Jensen để đếm không điểm;
- tìm cấp của một hàm nguyên, và dùng định lý Hadamard để viết nó dưới dạng một tích;
- mô tả các ánh xạ chỉnh hình từ đĩa lên chính nó liên tục tới tận đường tròn;
- tính các tích riêng phần của hàm sin cùng sai số của chúng, và kiểm tra công thức Jensen bằng công thức hình thang.

## Kiến thức cần có

Từ N1 bạn cần sự [[absolute-convergence|hội tụ tuyệt đối]] của chuỗi và tích Wallis (@thm:wallis-product). Từ Chương 2 bạn cần lôgarit chính (@def:cps-principal-log) và tiêu chuẩn M (@prop:cps-m-test). Từ Chương 3 bạn cần lôgarit trên các miền đơn liên (@cor:cint-log-simply-connected). Từ Chương 4 bạn cần [[order-of-zero|cấp của không điểm]] (@def:cif-order-of-zero), [[liouville-theorem|định lý Liouville]] và sự [[locally-uniform-convergence|hội tụ đều địa phương]] với @thm:cif-weierstrass. Từ Chương 5 bạn cần [[principal-part|phần chính]] của một cực điểm và [[meromorphic-function|hàm phân hình]]. Từ Chương 6 bạn cần các tổng của @sec:res-sums. Từ Chương 8 bạn cần [[mean-value-property|tính chất giá trị trung bình]] và công thức Schwarz (@prop:harm-schwarz-formula). Từ Chương 9 bạn cần [[disc-automorphism|tự đẳng cấu của đĩa]] (@thm:conf-disc-automorphisms).
