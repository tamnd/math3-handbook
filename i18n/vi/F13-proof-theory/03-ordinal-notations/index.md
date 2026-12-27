---
title: "Hệ ký hiệu số thứ tự đến ε₀"
source: content/F13-proof-theory/03-ordinal-notations/index.md
source_hash: "f4ad1189"
translator: agent
reviewed_by: ""
---

Đặt lên bàn một cái hộp có ghi số 2. Số đó là mức của hộp. Trong mỗi nước đi, bạn lấy một hộp ra khỏi bàn. Nếu mức của hộp ấy là 2 hoặc 1 thì bạn đặt lên bàn ba hộp mới, mỗi hộp thấp hơn đúng một mức. Nếu mức của hộp ấy là 0 thì bạn không đặt gì thêm. @fig:onot-opening cho thấy bốn nước đi đầu tiên của một ván chơi. Sau một số nước đi, bàn sẽ trống. Có tất cả bao nhiêu nước đi?

::: figure fig:onot-opening {fig=f13-onot-opening width=1.0}
Bốn nước đi đầu tiên của một ván chơi. Mỗi hộp mang số chỉ mức của nó, và hộp có viền đậm là hộp mà nước đi tiếp theo lấy ra. Bên dưới mỗi trạng thái là số thứ tự mà chương này gán cho trạng thái đó. Số thứ tự này nhỏ đi trong mỗi nước đi.
:::

Câu trả lời cho câu hỏi này là một số. Trong một trò chơi tự do hơn, không số nào làm được việc đó, vì số hộp mới do người chơi chọn ngay trong khi chơi. Trò chơi ấy cũng kết thúc, và lý do là một số thứ tự nhỏ đi trong mỗi nước đi.

Các số thứ tự của những trò chơi như vậy có các tên hữu hạn. Những tên này là các xâu ký hiệu, hay các cây hữu hạn, và máy có thể so sánh chúng cũng như tính toán với chúng. Chương 4 dùng những tên này để chứng minh rằng số học Peano phi mâu thuẫn, còn Chương 5 và 6 dùng chúng để đo xem các hàm có thể tăng nhanh đến mức nào. Chương này xây dựng các công cụ. @sec:onot-codes định nghĩa các tên, và ta gọi chúng là các mã. Ba mục tiếp theo cộng các mã, đếm các mã và đi xuống từ các mã. Trong @sec:onot-arithmetic, một lý thuyết yếu học cách dùng các mã. @sec:onot-pathological cho thấy điều gì có thể hỏng khi một thứ tự được chọn không khéo. @sec:onot-multisets trở lại với các hộp, với các mức lấy từ một thứ tự bị chặn dưới tốt bất kỳ.

## Mục tiêu

Sau chương này bạn có thể:

- viết mỗi số thứ tự dưới $\varepsilon_0$ thành một mã, và so sánh hai mã bằng tay cũng như bằng một chương trình;
- cộng các mã theo hai cách, và nói được mỗi tổng trong hai tổng ấy dùng để làm gì;
- tính chuẩn của một mã, và liệt kê mọi mã có một chuẩn nhỏ cho trước;
- đi xuống từ một mã với một số cố định, và nói được đường đi gặp những mã nào;
- nói được $\mathsf{PRA}$ chứng minh được những điều nào về các mã, và một lý thuyết có quy nạp siêu hạn đến một mã nghĩa là gì;
- giải thích vì sao kiểu của một thứ tự nói lên rất ít nếu ta không nói rõ thứ tự ấy được cho như thế nào;
- chứng minh rằng một chương trình dừng, bằng một thứ tự trên các đa tập hữu hạn.

## Kiến thức cần có

Từ F3 bạn cần các thứ tự tốt và kiểu của chúng (@def:wo-order-type), các quan hệ bị chặn dưới tốt (@def:tfr-well-founded), số học số thứ tự (@prop:oar-add-laws và @prop:oar-exp-laws), dạng chuẩn Cantor (@thm:oar-cantor-normal-form) và số thứ tự $\varepsilon_0$ (@prop:oar-epsilon-zero). Từ F5 bạn cần các hàm đệ quy nguyên thủy, cùng với phép mã hóa các dãy (@prop:prec-coding) và phép đệ quy trên mọi giá trị nhỏ hơn (@prop:prec-course-of-values). Từ Chương 1 bạn cần lý thuyết $\mathsf{PRA}$ (@def:hilp-pra) cùng với @lem:hilp-indicator và @lem:hilp-computes. Phần cuối của @sec:onot-arithmetic và @sec:onot-pathological còn dùng câu $\mathrm{Con}_{\mathsf{PA}}$ (@sec:hilp-arithmetization) và định lý bất toàn thứ hai (@thm:hilp-second). Hai trong số các bài tập khó hơn dùng bài toán dừng (@thm:halt-halting) và bổ đề giới hạn (@thm:ahier-limit). Bạn không cần Chương 2.
