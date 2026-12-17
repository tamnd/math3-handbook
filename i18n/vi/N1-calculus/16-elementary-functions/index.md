---
title: Các hàm sơ cấp
source: content/N1-calculus/16-elementary-functions/index.md
source_hash: "84d4cc9d"
translator: agent
reviewed_by: ""
---

Ở phổ thông, $2^x$ được định nghĩa trước hết cho $x$ nguyên, sau đó cho $x$ là phân số thông qua căn. Rồi nó được mở rộng “theo tính liên tục” cho mọi số thực $x$, một bước không ai giải thích. Sin là tỉ số của hai cạnh trong một tam giác vuông, và đạo hàm của nó là côsin “vì hình vẽ cho thấy như vậy”. Số $\pi$ là tỉ số giữa độ dài của một đường tròn và bề rộng của nó, với một khái niệm độ dài mà không ai định nghĩa. Các chương trước dùng $\pi = 3.14159\ldots$ với nghĩa phổ thông này, và chỉ trong các ví dụ. Chương này cho $\pi$ định nghĩa của nó trong @def:pi của @sec:elem-pi. Chương này xây dựng lại tất cả các hàm đó từ chuỗi lũy thừa, và chứng minh từng sự kiện mà ở phổ thông ta chấp nhận không chứng minh. @fig:elem-exp-log cho thấy cặp hàm đầu tiên: hàm mũ và hàm ngược của nó, hàm lôgarit.

::: figure fig:elem-exp-log {fig=n1-exp-log width=0.8}
Hàm mũ và hàm lôgarit tự nhiên. Đồ thị của hai hàm đối xứng với nhau qua đường thẳng $y = x$ (nét đứt). Các điểm $(0, 1)$ và $(1, e)$ trên đồ thị của $\exp$ ứng với các điểm $(1, 0)$ và $(e, 1)$ trên đồ thị của $\ln$.
:::

Hàm mũ là tổng của chuỗi $\sum x^n/n!$. Tích Cauchy của Chương 4 cho quy tắc $\exp(x + y) = \exp x \exp y$, và phép lấy đạo hàm từng số hạng của Chương 15 cho $\exp' = \exp$. Hàm lôgarit là hàm ngược của $\exp$, và nó trùng với tích phân của $1/t$. Từ đó ta có lũy thừa với số mũ thực $a^x = \exp(x \ln a)$, cùng mọi quy tắc của lũy thừa. Sin và côsin là hai chuỗi lũy thừa khác. Từ chuỗi của chúng ta có đạo hàm của chúng, đẳng thức $\sin^2 + \cos^2 = 1$, các công thức cộng, và số $\pi$, được định nghĩa là hai lần không điểm dương đầu tiên của côsin (@def:pi). Tiếp theo là hàm tang, hàm arctang và các hàm hyperbolic, và chương kết thúc với chứng minh rằng $e$ và $\pi$ là số vô tỉ. Một chương trình Go tính $\exp$, $\ln$ và $\sin$ với sai số không quá 2 đơn vị ở chữ số cuối.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa $\exp$, $\ln$, $a^x$, $\sin$, $\cos$, $\tan$, $\arctan$, $\sinh$ và $\cosh$, và chứng minh đạo hàm cùng các đẳng thức chính của chúng từ định nghĩa;
- chứng minh rằng $\pi$, được định nghĩa là hai lần không điểm dương đầu tiên của côsin, là một chu kỳ của $\sin$ và $\cos$, và đưa ra các cận cho nó;
- so sánh tốc độ tăng của hàm mũ, hàm lũy thừa và hàm lôgarit, và tính các giới hạn như $(1 + x/n)^n \to e^x$;
- tính $\exp$, $\ln$ và $\sin$ bằng số dấu phẩy động, nhờ phép rút gọn đối số và một chuỗi ngắn, kèm theo một ước lượng sai số;
- chứng minh rằng $e$ và $\pi$ là số vô tỉ.

## Kiến thức cần có

Bạn cần chuỗi và hội tụ tuyệt đối (@def:series-converges, @def:absolute-convergence) và tích Cauchy (@thm:cauchy-product) của Chương 4, cùng với định lý giá trị trung gian (@thm:intermediate-value) và tính liên tục của hàm ngược (@thm:continuous-inverse) của Chương 6. Từ Chương 7 đến Chương 11, bạn cần đạo hàm và các quy tắc tính đạo hàm, với quy tắc dây chuyền (@thm:chain-rule) và đạo hàm của hàm ngược (@thm:inverse-derivative). Bạn cũng cần mối liên hệ giữa dấu của đạo hàm và tính đơn điệu (@prop:derivative-sign-monotone), và định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second). Từ Chương 15, bạn cần phép lấy đạo hàm từng số hạng của chuỗi lũy thừa (@thm:power-series-differentiable). Số $e$ là giới hạn của $(1 + 1/n)^n$ ở Chương 3 (@def:euler-number).
