---
title: "Độ đo có dấu và định lý Radon-Nikodym"
source: content/N6-measure/09-radon-nikodym/index.md
source_hash: "0cea081b"
translator: agent
reviewed_by: ""
---

Một mật độ $f \ge 0$ cho một độ đo $A \mapsto \int_A f \, d\mu$ (@prop:mct-density-measure). Điều gì xảy ra nếu $f$ đổi dấu? Lấy $f(x) = \pi \cos \pi x + \frac12$ trên $[0, 3]$, được vẽ trong @fig:radn-opening. Hàm tập $\nu(A) = \int_A f \, dx$ vẫn cộng tính đếm được, nhưng nó có thể âm. Hàm phân phối $F(x) = \sin \pi x + \frac{x}{2}$ của nó lúc tăng lúc giảm. Chương này nghiên cứu các độ đo có dấu như vậy, rồi đặt câu hỏi ngược lại: những độ đo nào có mật độ?

::: figure fig:radn-opening {fig=n6-radn-opening width=0.95}
Trái: mật độ $f(x) = \pi \cos \pi x + \frac12$ trên $[0, 3]$. Miền giữa $f$ và trục được tô màu ở chỗ $f > 0$ và tô xám ở chỗ $f < 0$. Phải: $F(x) = \nu([0, x]) = \sin \pi x + \frac{x}{2}$. Nó tăng ở chỗ $f > 0$ và giảm ở chỗ $f < 0$. Các đường nét đứt bên phải đánh dấu các không điểm $x_0 \approx 0.551$, $2 - x_0$ và $2 + x_0$ của $f$.
:::

Trước hết ta định nghĩa độ đo có dấu cùng các tập dương và tập âm của nó (@sec:radn-signed). Mỗi độ đo có dấu tách không gian thành một phần dương và một phần âm (@sec:radn-hahn), và do đó nó là hiệu của hai độ đo sống trên hai tập rời nhau (@sec:radn-jordan). Một độ đo $\nu$ liên tục tuyệt đối đối với $\mu$ khi nó không gán khối lượng nào cho các tập không của $\mu$ (@sec:radn-absolute). Định lý Radon-Nikodym nói rằng khi đó $\nu$ có một mật độ $d\nu / d\mu$ (@sec:radn-theorem). Trong trường hợp tổng quát $\nu$ tách thành một phần có mật độ và một phần kỳ dị (@sec:radn-lebesgue-decomposition). Cùng định lý đó cho các kỳ vọng có điều kiện (@sec:radn-conditional), và nó cho P1 các mật độ và kỳ vọng có điều kiện tổng quát (@sec:radn-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- tìm các tập dương và tập âm, phân tích Jordan và biến phân toàn phần của một độ đo có dấu;
- chứng minh các định lý của Hahn và Jordan, và đối chiếu chúng với phân tích Jordan của một hàm có biến phân bị chặn;
- kiểm tra hai độ đo có liên tục tuyệt đối hay kỳ dị lẫn nhau hay không;
- chứng minh định lý Radon-Nikodym bằng một phiếm hàm trên $L^2$, và dùng quy tắc dây chuyền cho đạo hàm của các độ đo;
- tách một độ đo trên $\mathbb{R}$ thành phần liên tục tuyệt đối, phần kỳ dị liên tục và phần nguyên tử;
- dựng kỳ vọng có điều kiện theo một σ-đại số, và chứng minh rằng nó tồn tại và duy nhất.

## Kiến thức cần có

Từ Chương 2 bạn cần độ đo, độ đo σ-hữu hạn, tính duy nhất của độ đo và các tập Borel của đường thẳng (@def:salg-measure, @thm:salg-continuity, @thm:salg-uniqueness, @cor:salg-line). Từ Chương 3 bạn cần độ đo Lebesgue-Stieltjes, độ đo Cantor và tính chính quy (@thm:omeas-stieltjes, @prop:omeas-cantor-measure, @thm:omeas-regularity). Từ Chương 5 bạn cần các hàm khả tích (@def:lint-integrable, @prop:lint-zero-ae, @prop:lint-translation), tính liên tục tuyệt đối của tích phân (@thm:lint-absolute-continuity), và tích phân Riemann và tích phân suy rộng (@thm:lint-riemann, @thm:lint-improper). Từ Chương 6 bạn cần định lý hội tụ đơn điệu và dạng chuỗi của nó (@thm:mct-monotone, @cor:mct-series-signed), độ đo có mật độ (@prop:mct-density-measure) và bổ đề thứ nhất của Borel và Cantelli (@prop:mct-borel-cantelli). Từ Chương 8 bạn cần bất đẳng thức Hölder và các phiếm hàm bị chặn trên $L^2$ (@thm:lsp-holder, @prop:lsp-l2-functional). Từ N3 bạn cần các hàm có biến phân bị chặn (@thm:bv-jordan, @prop:bv-variation-continuous). Với @sec:radn-link-p1, sẽ có ích nếu bạn biết phân phối, mật độ và kỳ vọng có điều kiện của P1 (@def:distribution, @def:density, @def:ce-general).
