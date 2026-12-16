---
title: Thác triển giải tích, hàm gamma và hàm zeta
source: content/N5-complex-analysis/12-gamma-zeta/index.md
source_hash: "71ebded6"
translator: agent
reviewed_by: ""
---

Một chuỗi lũy thừa xác định một hàm chỉnh hình trên đĩa hội tụ của nó, và chuỗi thường không cho biết gì về hàm bên ngoài đĩa. Chuỗi hình học $\sum z^n$ chỉ hội tụ với $|z| < 1$, nhưng tổng $\frac{1}{1 - z}$ của nó chỉnh hình trên $\mathbb{C} \setminus \{1\}$. Định lý đồng nhất nói rằng có nhiều nhất một thác triển như vậy lên một miền cho trước. Chương này làm cho ý tưởng đó trở nên chính xác và áp dụng nó cho hai hàm của lý thuyết số và giải tích.

Hàm thứ nhất là [[gamma-function|hàm gamma]] của N1. Tích phân Euler chỉ xác định nó với $\operatorname{Re} z > 0$, và quy tắc $\Gamma(z + 1) = z \Gamma(z)$ mang nó tới toàn mặt phẳng trừ các số nguyên $0, -1, -2, \dots$. Hàm thứ hai là hàm zeta $\zeta(s) = \sum n^{-s}$, chỉ hội tụ với $\operatorname{Re} s > 1$. Riemann thác triển nó lên $\mathbb{C} \setminus \{1\}$ và tìm ra một tính đối xứng giữa $s$ và $1 - s$. Các không điểm của hàm đã thác triển chi phối sự phân bố của các số nguyên tố. @fig:gz-opening cho thấy $|\zeta|$ trên đường thẳng $\operatorname{Re} s = \frac12$, nơi có mọi không điểm tìm được cho tới nay.

::: figure fig:gz-opening {fig=n5-gz-opening width=0.75}
Môđun $|\zeta(\frac12 + it)|$ với $0 \le t \le 40$. Nó bằng $1.4604$ tại $t = 0$ và đạt khoảng $2.94$ gần $t = 35.4$. Nó triệt tiêu tại sáu điểm của khoảng, $14.1347$, $21.0220$, $25.0109$, $30.4249$, $32.9351$ và $37.5862$. Đây là các không điểm đầu tiên của $\zeta$ trong nửa mặt phẳng trên.
:::

Ba mục đầu trình bày thác triển dọc các đường, định lý đơn đạo và các chuỗi không thể thác triển. Hai mục trình bày hàm gamma, và ba mục cuối trình bày hàm zeta và các số nguyên tố.

Các chương trình của chương tính $\Gamma$ trong mặt phẳng phức bằng xấp xỉ Lanczos, và $\zeta$ bằng một chuỗi đan dấu được tăng tốc. Với chúng, các chương trình định vị các không điểm của @fig:gz-opening.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa phần tử hàm, thác triển dọc một đường và định lý đơn đạo, và thác triển $\sqrt z$ và $\log z$ dọc các đường cho trước;
- chứng tỏ rằng một chuỗi có các khoảng trống lớn không thể thác triển ra ngoài đường tròn hội tụ của nó;
- thác triển hàm gamma lên $\mathbb{C}$ trừ các số nguyên $n \le 0$, và tìm các cực điểm và thặng dư của nó;
- chứng minh các công thức tích, công thức phản xạ và công thức nhân đôi của $\Gamma$, và tính các tích phân beta;
- chứng minh tích Euler của $\zeta$, thác triển $\zeta$ lên $\mathbb{C} \setminus \{1\}$, phát biểu phương trình hàm, và tính $\zeta(-n)$;
- chứng minh rằng $\zeta$ không có không điểm trên đường thẳng $\operatorname{Re} s = 1$, và phát biểu định lý số nguyên tố và giả thuyết Riemann.

## Kiến thức cần có

Từ N1 bạn cần hàm gamma và hằng số Euler (@def:gamma-function, @prop:gamma-factorial, @cor:euler-constant), tích phân suy rộng (@def:improper-integral), tích phân Gauss (@thm:gaussian-integral) và công thức Stirling (@thm:stirling). Từ N3 bạn cần tiêu chuẩn M (@prop:nsp-m-test). Từ Chương 2 bạn cần [[disc-of-convergence|đĩa hội tụ]] và các nhánh của lôgarit (@thm:cps-cauchy-hadamard, @def:cps-branch-log, @def:cps-power). Từ Chương 3 bạn cần đồng luân và các miền đơn liên (@def:cint-homotopy, @thm:cint-simply-connected). Từ Chương 4 bạn cần [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass về giới hạn (@thm:cif-weierstrass) và các tích phân chỉnh hình (@prop:cif-integral-holomorphic). Từ Chương 5 và 6 bạn cần cực điểm, các số Bernoulli và các tổng thặng dư (@def:laur-pole, @prop:laur-bernoulli, @prop:res-keyhole, @prop:res-basel).
