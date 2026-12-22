---
title: Số học số thứ tự và dạng chuẩn Cantor
source: content/F3-set-theory/05-ordinal-arithmetic/index.md
source_hash: "9ed41bf4"
translator: agent
reviewed_by: ""
---

Bắt đầu với số 4 và viết nó trong cơ số 2, thành $2^2$. Bây giờ đổi mỗi số 2 thành số 3, ta được $3^3 = 27$, rồi trừ đi 1. Bạn được 26. Viết 26 trong cơ số 3, đổi mỗi số 3 thành số 4, và lại trừ đi 1. Các số tăng rất nhanh: 4, 26, 41, 60, 83, 109, và cứ thế. Vậy mà cuối cùng dãy vẫn về 0. Chứng minh của sự kiện này đặt một số thứ tự cạnh mỗi số, và các số thứ tự giảm ở mỗi bước. @fig:oar-opening vẽ các số hạng đầu tiên.

::: figure fig:oar-opening {fig=f3-oar-opening width=0.95}
Dãy Goodstein bắt đầu từ 4. Khung bên trái cho các giá trị đầu tiên, trên thang lôgarit; chúng tăng trong một thời gian dài. Khung bên phải cho số thứ tự của mỗi số hạng, đọc từ cùng cách viết đó với $\omega$ thay cho cơ số. Các số thứ tự giảm ở mỗi bước, và một dãy giảm các số thứ tự là hữu hạn.
:::

Để chứng minh này có hiệu lực, bạn cần cộng, nhân và nâng lũy thừa các số thứ tự. Chương này định nghĩa ba phép toán bằng đệ quy siêu hạn, và chỉ ra rằng mỗi phép toán cũng có một ý nghĩa như một thứ tự. Một tổng đặt một thứ tự tốt sau một thứ tự tốt khác, và một tích đặt các bản sao của một thứ tự tốt thành một hàng. Phần lớn các luật của số tự nhiên vẫn đúng, nhưng không phải tất cả: $1 + \omega = \omega$, trong khi $\omega + 1$ lớn hơn $\omega$. Sau đó chương viết mỗi số thứ tự ở một dạng chuẩn, dạng chuẩn Cantor, là một cách viết trong cơ số $\omega$. Các số thứ tự dưới $\varepsilon_0$ có dạng chuẩn là các cây hữu hạn, và một chương trình có thể so sánh, cộng và nhân chúng. Các mục cuối chứng minh định lý Goodstein và phát biểu cùng các sự kiện đó trong Lean.

## Mục tiêu

Sau chương này bạn có thể:

- cộng, nhân và nâng lũy thừa các số thứ tự, bằng đệ quy và như các kiểu thứ tự;
- chỉ ra những luật số học nào đúng cho số thứ tự, và đưa ra một phản ví dụ cho mỗi luật không đúng;
- chia một số thứ tự cho một số thứ tự khác không, có dư;
- viết một số thứ tự ở dạng chuẩn Cantor, và so sánh, cộng và nhân các số thứ tự ở dạng đó, bằng tay và bằng @alg:oar-compare, @alg:oar-add và @alg:oar-mul;
- mô tả $\varepsilon_0$ như số thứ tự $\varepsilon$ nhỏ nhất với $\omega^\varepsilon = \varepsilon$;
- chứng minh rằng mỗi dãy Goodstein đều về 0;
- đọc các phát biểu Mathlib `Ordinal.one_add_omega0`, `Ordinal.div_add_mod` và `Ordinal.CNF`.

## Kiến thức cần có

Bạn cần các số thứ tự của Chương 3: thứ tự tốt và kiểu thứ tự của chúng (@def:wo-order-type), thứ tự của các số thứ tự và cận trên nhỏ nhất của một tập các số thứ tự (@prop:wo-sup), và số thứ tự kế tiếp và số thứ tự giới hạn (@prop:wo-three-kinds). Bạn cần quy nạp và đệ quy siêu hạn từ Chương 4 (@thm:tfr-induction, @thm:tfr-recursion), cùng với hàm chuẩn tắc và điểm bất động của chúng (@def:tfr-normal, @thm:tfr-fixed-point). Mục 5.8 dùng Lean của F1, Chương 12, và của Mục 3.8.
