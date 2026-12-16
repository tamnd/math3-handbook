---
title: "Các mẫu hình số và quy tắc của chúng"
source: content/S20-sequences-and-series/01-number-patterns/index.md
source_hash: "2a3841b6"
translator: agent
reviewed_by: ""
---

Các viên gạch vuông tạo nên các hình của @fig:npt-opening. Hình 1 là một viên gạch. Mỗi hình mới đặt một vòng gạch quanh hình trước nó. Bốn hình đầu tiên dùng 1, 5, 13 và 25 viên gạch. Hình 100 dùng bao nhiêu viên gạch?

::: figure fig:npt-opening {fig=s20-npt-opening width=0.9}
Một mẫu xếp gạch. Mỗi hình là hình trước nó cùng với một vòng gạch mới, sẫm màu hơn, bao quanh. Các hình dùng 1, 5, 13 và 25 viên gạch.
:::

Một quy tắc cho số viên gạch từ số thứ tự của hình sẽ nhanh hơn. Số gạch tăng thêm 4, rồi 8, rồi 12. Các bước tăng lớn dần, nên quy tắc không phải là “mỗi lần cộng thêm cùng một số”. Nó cũng không phải là “nhân với cùng một số”, vì $\frac51 = 5$ nhưng $\frac{13}{5} = 2.6$. Trong chương này ta học cách tìm các quy tắc như vậy và kiểm tra chúng. Ta cũng học một lời cảnh báo: vài con số không bao giờ chứng minh được một quy tắc. Ở @sec:npt-differences, số gạch của hình 100 chỉ cần vài dòng tính.

::: note {for=teachers}
@sec:npt-lists định nghĩa dãy số và các số hạng của nó, và xem một dãy số là một hàm số trên các số nguyên dương $1, 2, 3, \dots$. @sec:npt-formulas dùng công thức của số hạng thứ $n$: tính các số hạng, xét xem một số có phải là một số hạng không, và vẽ dãy số thành các chấm. @sec:npt-differences chứng minh rằng hiệu không đổi cho một công thức bậc nhất và hiệu bậc hai không đổi cho một công thức bậc hai. @sec:npt-many-rules chứng minh rằng các số hạng đầu của một dãy số không bao giờ xác định được số hạng tiếp theo, với ví dụ chính là các miền của một hình tròn. @sec:npt-behaviour định nghĩa dãy số tăng và dãy số giảm, và kiểm tra chúng bằng hiệu và bằng tỉ số. Chương này không định nghĩa giới hạn của dãy số. Chương 10 cho tổng của vô hạn số hạng một ý nghĩa, và N1 Giải tích định nghĩa giới hạn.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. viết các số hạng của một dãy số từ một công thức, từ một quy tắc bước hoặc từ một mẫu, và dùng ký hiệu $a_n$;
2. xét xem một số cho trước có phải là một số hạng của một dãy số không;
3. tính dãy hiệu và các hiệu bậc hai, và từ đó tìm một công thức bậc nhất hoặc bậc hai;
4. giải thích bằng một ví dụ vì sao các số hạng đầu của một dãy số không xác định được các số hạng sau chúng;
5. chứng minh rằng một dãy số là tăng hoặc giảm.

## Kiến thức cần có

Từ S8, Chương 1 đến 3, bạn cần các quy tắc bước, các mẫu tăng dần và quy tắc tổng quát của một mẫu. Từ S17, Chương 1, bạn cần hàm số và ký hiệu $f(n)$ (@def:dom-function). Từ S17, Chương 8, bạn cần đa thức nội suy (@thm:rft-interpolation). Từ S15, Chương 6 và 8, bạn cần giải phương trình bậc hai (@thm:zp-zero-product, @thm:qf-formula).
