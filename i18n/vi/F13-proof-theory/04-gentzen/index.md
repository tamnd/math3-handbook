---
title: "Chứng minh của Gentzen về tính phi mâu thuẫn của số học Peano"
source: content/F13-proof-theory/04-gentzen/index.md
source_hash: "c07e9029"
translator: agent
reviewed_by: ""
---

Số học Peano có thể chứng minh $0 = 1$ không? Không ai nghĩ như vậy, và một nhà lý thuyết tập hợp có một lập luận ngắn. Mọi tiên đề đều đúng với các số tự nhiên, các quy tắc logic giữ tính đúng, còn $0 = 1$ thì sai. Lập luận này đúng đắn. Nhưng nó dùng tính đúng của các câu có thể chứa bao nhiêu lượng từ cũng được, và chính $\mathsf{PA}$ không nói được về nhiều như thế. Nếu bạn nghi ngờ $\mathsf{PA}$, lập luận này không giúp gì cho bạn.

Năm 1936, G. Gentzen đưa ra một chứng minh khác. Chứng minh này làm việc với các đối tượng hữu hạn và với một nguyên lý không có trong $\mathsf{PA}$: một dãy các mã dưới $\varepsilon_0$ không giảm mãi mãi. Ý tưởng là khử các phép cắt của Chương 2 khỏi một chứng minh của $0 = 1$, và gán cho mỗi giai đoạn của công việc này một số thứ tự ngày càng nhỏ hơn. @fig:gent-opening cho thấy vì sao phương pháp của Chương 2 chưa đủ. Quy tắc quy nạp làm phương pháp ấy dừng lại.

::: figure fig:gent-opening {fig=f13-gent-opening width=1.0}
Một phép cắt ở dưới quy tắc quy nạp. Tiền đề bên trái $0 + z = z$ đến từ phép quy nạp, và tiền đề bên phải dùng nó cho một bước. Công thức cắt là một literal, tức là nhỏ đến mức nhỏ nhất có thể đối với một công thức. Nhưng phép cắt không thể đi lên ở phía bên trái, vì các tiền đề của phép quy nạp không chứa $0 + z = z$ đối với biến $z$.
:::

Lối ra là một đường vòng qua các phép suy dẫn vô hạn. Ta thay biến bằng mọi số, và thay một tiền đề bằng vô hạn tiền đề. Trong @sec:gent-omega-rule và @sec:gent-embedding, mỗi chứng minh trong $\mathsf{PA}$ trở thành một phép suy dẫn như vậy, và trong @sec:gent-elimination các phép cắt biến mất. Bây giờ các chiều cao là các số thứ tự, và chúng luôn ở dưới $\varepsilon_0$. Các chiều cao cũng cho biết $\mathsf{PA}$ không chứng minh được điều gì (@sec:gent-boundedness), và một phép dựng của Gentzen chỉ ra rằng ta không mất gì (@sec:gent-jump). Trong @sec:gent-names, các phép suy dẫn vô hạn nhận những tên hữu hạn, và đường vòng trở thành một chương trình. Kết quả là một chứng minh tính phi mâu thuẫn trong lý thuyết yếu $\mathsf{PRA}$ cùng với một nguyên lý nữa, đó là nguyên lý giảm của @sec:onot-arithmetic cho một hàm.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao phép khử cắt của Chương 2 dừng lại ở quy tắc quy nạp, và quy tắc ω bỏ trở ngại này như thế nào;
- biến một chứng minh trong số học Peano thành một phép suy dẫn vô hạn, và nêu chiều cao cùng hạng cắt của nó;
- theo dõi các chiều cao trong quá trình khử các phép cắt, và nói vì sao các chiều cao luôn ở dưới $\varepsilon_0$;
- chứng minh rằng $\mathsf{PA}$ với một biến tập hợp không chứng minh được quy nạp siêu hạn đến $\varepsilon_0$;
- viết một chứng minh trong $\mathsf{PA}$ của quy nạp siêu hạn đến một mã cho trước dưới $\varepsilon_0$;
- tính toán với các tên hữu hạn của các phép suy dẫn vô hạn, và theo dõi các số thứ tự giảm dần;
- nói chính xác lý thuyết nào chứng minh tính phi mâu thuẫn của $\mathsf{PA}$, và lý thuyết ấy cần nguyên lý nào.

## Kiến thức cần có

Từ Chương 2 bạn cần phép tính của @sec:focl-calculus và chứng minh của phép khử cắt (@thm:focl-cut-elimination). Từ Chương 3 bạn cần các mã (@def:onot-code), tổng tự nhiên (@prop:onot-natural-sum), những điều mà $\mathsf{PRA}$ chứng minh về các mã (@prop:onot-arithmetization) và hai cách nói rằng thứ tự này là một thứ tự tốt (@def:onot-ti-schema và @def:onot-descent). Từ Chương 1 bạn cần lý thuyết $\mathsf{PRA}$, bản dịch vào $\mathsf{PA}$ (@def:hilp-contains-pra) và định lý bất toàn thứ hai (@thm:hilp-second). Từ F2 bạn cần các tiên đề của $\mathsf{PA}$ (@def:pa-peano-arithmetic). Từ F3 bạn cần đệ quy dọc theo các số thứ tự (@thm:tfr-recursion) và các luật của lũy thừa $2^\alpha$ (@prop:oar-exp-laws).

Nếu bạn chỉ cần chứng minh tính phi mâu thuẫn, hãy đọc các mục từ 4.1 đến 4.5, rồi đọc Mục 4.8. Cho đến trước hệ quả cuối cùng, Mục 4.7 không cần Mục 4.6.
