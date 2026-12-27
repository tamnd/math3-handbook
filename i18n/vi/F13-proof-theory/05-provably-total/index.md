---
title: "Các hàm toàn phần chứng minh được và hệ thống phân cấp tăng nhanh"
source: content/F13-proof-theory/05-provably-total/index.md
source_hash: "df7a75a0"
translator: agent
reviewed_by: ""
---

Có một chương trình tính $2^x$ với mỗi số $x$. Nó có dừng với mỗi $x$ không? Có, và số học Peano chứng minh được điều này. Một chương trình khác tính hàm Ackermann. Chương trình ấy cũng dừng, và $\mathsf{PA}$ cũng chứng minh được điều này, nhưng chứng minh cần nhiều hơn. Có chương trình nào dừng với mỗi đầu vào mà $\mathsf{PA}$ không có chứng minh nào cho điều đó không? Và nếu có, điều đầu tiên mà một chương trình như vậy làm được còn $\mathsf{PA}$ không theo kịp là điều gì?

Câu trả lời của chương này nói về sự tăng trưởng. Có một danh sách các hàm $F_0, F_1, F_2, \dots, F_\omega, F_{\omega + 1}, \dots$, mỗi số thứ tự dưới $\varepsilon_0$ ứng với một hàm, và mỗi hàm tăng nhanh hơn mọi hàm đứng trước nó. Lý thuyết $\mathsf{PA}$ chứng minh rằng từng hàm trong số đó là toàn phần. Nếu $\mathsf{PA}$ chứng minh rằng một chương trình dừng với mỗi đầu vào thì thời gian chạy của chương trình ở dưới một trong các hàm này. Vậy hàm lấy đường chéo của danh sách nằm ngoài tầm với. @fig:ptot-opening cho thấy bốn hàm ở gần đầu danh sách.

::: figure fig:ptot-opening {fig=f13-ptot-opening width=0.95}
Bốn hàm mà một chương trình tính được. Các vạch chia trên trục đứng là các tháp 1, 2, 4, 16, 65536 và cứ thế tiếp tục, trong đó mỗi số là lũy thừa của 2 với số mũ là số đứng ngay trước, với 0 ở dưới cùng. Trên thang này, hàm tháp là một đường thẳng. Hàm gấp đôi và lũy thừa của 2 đi lên ngày càng chậm, còn hàm Ackermann ra khỏi hình sau đối số 4.
:::

@sec:ptot-definition nói “toàn phần chứng minh được” có nghĩa là gì, và chỉ ra rằng có một hàm toàn phần tính được mà không phải là hàm toàn phần chứng minh được. Hai mục tiếp theo xây dựng hệ thống phân cấp $F_\alpha$ và tách nó thành từng bước đơn lẻ. Trong @sec:ptot-lower, $\mathsf{PA}$ chứng minh rằng mỗi $F_\alpha$ là toàn phần. Chiều kia có hai phần. @sec:ptot-controlled hỏi một dãy các số thứ tự có thể đi xuống trong bao lâu nếu các phần tử của dãy không được dài ra quá nhanh. @sec:ptot-classification lấy một chứng minh trong $\mathsf{PA}$ rằng một chương trình dừng, biến nó thành một phép suy dẫn vô hạn nhờ các tên của Chương 4, và tìm thấy trong phép suy dẫn ấy một dãy như vậy. @sec:ptot-reflection hỏi tin một chứng minh nghĩa là gì, còn @sec:ptot-computing thì tính toán.

## Mục tiêu

Sau chương này bạn có thể:

- nói rõ một hàm là toàn phần chứng minh được trong một lý thuyết nghĩa là gì, và phân biệt hàm với chương trình;
- chỉ ra bằng một lập luận đường chéo rằng không lý thuyết c.e. nào chỉ chứng minh các câu đúng về tính toàn phần mà lại đạt tới mọi hàm toàn phần tính được;
- tính toán với hệ thống phân cấp tăng nhanh và hệ thống phân cấp Hardy, và so sánh hai hàm của một hệ thống phân cấp cùng với một số chính xác mà từ đó trở đi sự so sánh đúng;
- chứng minh trong $\mathsf{PA}$ rằng $F_\alpha$ là toàn phần với một $\alpha$ cho trước dưới $\varepsilon_0$;
- chặn độ dài của một dãy giảm các mã có chuẩn được kiểm soát;
- đi theo một đường đi qua các công thức sai trong một phép suy dẫn vô hạn tới một nhân chứng, và đọc ra từ đó một cận thời gian;
- giải thích vì sao $\mathsf{PA}$ không chứng minh rằng $F_{\varepsilon_0}$ là toàn phần, và niềm tin vào các chứng minh của $\mathsf{PA}$ có liên quan gì tới điều này.

## Kiến thức cần có

Từ F5 bạn cần đệ quy nguyên thủy cùng với hàm Ackermann (@thm:prec-ackermann-dominates), vị từ T của Kleene (@def:murec-t-predicate) và dạng chuẩn (@thm:murec-normal-form). Từ Chương 1 bạn cần lý thuyết $\mathsf{PRA}$ (@def:hilp-pra), các lý thuyết chứa $\mathsf{PRA}$ (@def:hilp-contains-pra) và định lý bất toàn thứ hai (@thm:hilp-second). Từ Chương 3 bạn cần các mã (@def:onot-code), chuẩn (@def:onot-norm), các dãy cơ bản và các đường đi (@def:onot-fundamental-sequence, @lem:onot-norm-step), và quy nạp siêu hạn cho các công thức (@def:onot-ti-schema). Từ Chương 4 bạn cần @thm:gent-lower cho @sec:ptot-lower, và các tên (@def:gent-names và @thm:gent-names) cho @sec:ptot-classification.

Nếu bạn chỉ cần phát biểu của kết quả chính, hãy đọc các mục từ 5.1 đến 5.3 rồi đọc phần đầu của Mục 5.7. Các mục 5.1 và 5.2 không cần gì từ Chương 3 và Chương 4.
