---
title: "Vì sao chứng minh cũ không dùng được"
source: content/F13-proof-theory/04-gentzen/01-gent-opening.md
source_hash: "293931a7"
translator: agent
reviewed_by: ""
---

Chương 1 bắt đầu với một tập nhỏ các quy tắc cho các đẳng thức, và chứng minh rằng $0 = 1$ không có phép suy dẫn nào từ các quy tắc ấy (@prop:hilp-toy-consistent). Chứng minh đó ngắn. Mỗi dòng của một phép suy dẫn có một tính chất mà máy kiểm tra được, còn $0 = 1$ không có tính chất ấy. Ta hãy thử làm như vậy với số học Peano.

## Kế hoạch thứ nhất: tính đúng

Một dòng của một chứng minh trong $\mathsf{PA}$ là một công thức có lượng từ. Tính chất chung của mọi dòng là đúng trong các số tự nhiên. Muốn kiểm tra rằng $\forall x \, A(x)$ đúng, ta phải kiểm tra $A(0), A(1), A(2), \dots$, và không máy nào làm xong việc này. Với nhiều lượng từ hơn, nhiệm vụ còn khó hơn.

Tính chất ấy không nhất thiết phải quyết định được. Ta có thể thử định nghĩa nó trong $\mathsf{PA}$ và chứng minh trong $\mathsf{PA}$ rằng các tiên đề có tính chất này và các quy tắc giữ nó. Định lý Tarski nói rằng việc này thất bại ngay ở bước đầu tiên: không công thức nào của số học định nghĩa được tính đúng của các câu của số học (@thm:inc-tarski). Lý thuyết tập hợp định nghĩa được tính đúng này, và vì vậy lý thuyết tập hợp chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn. Nhưng đây là một chứng minh dùng những phương tiện mạnh hơn lý thuyết mà nó nói tới.

## Kế hoạch thứ hai: khử các phép cắt

Chương 2 có một chứng minh khác về tính phi mâu thuẫn. Sau phép khử cắt, mỗi công thức trong một phép suy dẫn là một công thức con của một công thức trong dãy suy diễn cuối (@cor:focl-subformula). Vậy dãy suy diễn rỗng không suy dẫn được. Ở đây không cần đến tính đúng.

Với $\mathsf{PA}$, ta phải nói điều gì xảy ra với các tiên đề. Nếu các tiên đề ở lại trong dãy suy diễn cuối với một dấu phủ định thì một phép suy dẫn không có cắt của $\neg B_1, \dots, \neg B_k, \; 0 = 1$ không cho biết gì: các công thức $\neg B_i$ có thể có những công thức con bất kỳ. Vì vậy ta lấy các tiên đề quy nạp ra khỏi dãy suy diễn và biến chúng thành một quy tắc. Từ bước đầu và bước chuyển, ta suy ra kết luận cho một hạng thức $t$ bất kỳ:
$$ \text{từ} \quad \Gamma, A(0) \quad \text{và} \quad \Gamma, \neg A(y), A(S(y)) \quad \text{suy ra} \quad \Gamma, A(t) . $$ {#eq:gent-induction-rule}
Ở đây biến $y$ không tự do trong $\Gamma$ và không có trong $A(x)$. Đây là *quy tắc quy nạp*. Khi có các phép cắt, quy tắc này mạnh ngang với các tiên đề (@exr:gent-induction-rule).

Bây giờ ta muốn khử các phép cắt. Hãy xem một phép suy dẫn của $\forall x \; S(0 + x) = S(x)$. Trước hết nó chứng minh $0 + z = z$ bằng quy nạp, sau đó nó dùng kết quả này cho một bước. Gọi $D$ là tập gồm các phủ định của Q4 và Q5, các tiên đề về phép cộng trong @def:pa-robinson.

| Dòng | Dãy suy diễn | Quy tắc |
| --- | --- | --- |
| 1 | $D, \ 0 + 0 = 0$ | tồn tại, từ một tiên đề |
| 2 | $D, \ 0 + y \ne y, \ 0 + S(y) = S(y)$ | hai lần tồn tại, từ một tiên đề |
| 3 | $D, \ 0 + z = z$ | quy nạp, từ các dòng 1 và 2 |
| 4 | $0 + z \ne z, \ S(0 + z) = S(z)$ | tiên đề |
| 5 | $D, \ S(0 + z) = S(z)$ | cắt trên $0 + z = z$, từ các dòng 3 và 4 |
| 6 | $D, \ \forall x \; S(0 + x) = S(x)$ | với mọi, với biến riêng $z$ |

Chứng minh của @lem:focl-reduction sẽ đưa phép cắt lên cao hơn. Ở bên phải là một tiên đề, nên không có gì ở trên nó. Ở bên trái, chứng minh ấy cần công thức $0 + z = z$ trong các tiền đề của quy tắc cuối. Nhưng các tiền đề này nói về $0$ và về $y$ (@fig:gent-opening). Phép cắt bị kẹt, mặc dù công thức của nó là một literal.

Trong ví dụ này có một phép suy dẫn khác không có cắt: hãy dùng phép quy nạp cho chính công thức $S(0 + x) = S(x)$. Sửa được như vậy là do may mắn. Một phép quy nạp thường cần một công thức nói nhiều hơn điều cần chứng minh, và khi đó theo cách này ta không tránh được phép cắt dùng để rút điều cần chứng minh ra khỏi công thức ấy.

## Nếu z là một số thì sao?

Hãy đặt số 3 vào chỗ của $z$ trong các dòng 3 đến 5. Khi đó ta hoàn toàn không cần phép quy nạp. Viết $A(x)$ thay cho $0 + x = x$. Dòng 2 đúng với mỗi $y$, nên ta có các phép suy dẫn của
$$ A(0), \qquad \neg A(0), A(1), \qquad \neg A(1), A(2), \qquad \neg A(2), A(3), $$
tất cả đều có thêm $D$ ở bên cạnh. Ba phép cắt cho ta $A(3)$, và đây là những phép cắt thông thường. Chúng có thể đi lên. Vậy phép quy nạp bị kẹt chỉ vì biến $z$. Về sau biến này biến mất, nhờ quy tắc cho $\forall$ ở dòng 6.

Đây là ý tưởng của chương này. Ta không dùng một biến để nói “số bất kỳ”. Thay cho dòng 6, ta lấy vô hạn tiền đề, mỗi số một tiền đề:
$$ \text{từ} \quad \Gamma, A(0), \quad \Gamma, A(1), \quad \Gamma, A(2), \quad \dots \quad \text{suy ra} \quad \Gamma, \forall x \, A(x) . $$
Khi đó trong phép suy dẫn không có biến nào ở ngoài các lượng từ, và mỗi phép quy nạp được khai triển thành các phép cắt.

Cái giá phải trả là một phép suy dẫn bây giờ là một cây vô hạn. Chiều cao của nó cũng có thể vô hạn. Với $A(3)$ ta cần 3 phép cắt, còn với $A(n)$ ta cần $n$ phép cắt, nên không số hữu hạn nào chặn được chiều cao của mọi tiền đề. Chứng minh của phép khử cắt là một phép quy nạp theo chiều cao, và bây giờ nó là một phép quy nạp theo các số thứ tự. Ta phải trả lời ba câu hỏi:

- Những số thứ tự nào xuất hiện với tư cách là chiều cao? Câu trả lời ở Mục 4.4 và Mục 4.5: tất cả đều dưới $\varepsilon_0$.
- Số thứ tự lớn này có cần thiết không, hay cận của ta chưa tốt? Mục 4.6 và Mục 4.7 chỉ ra rằng không số thứ tự nào nhỏ hơn dùng được.
- Ta được lợi gì, nếu các đối tượng là vô hạn? Mục 4.8 trở lại với các đối tượng hữu hạn, và khi đó một nguyên lý về các mã là điều duy nhất mà $\mathsf{PA}$ không có.

::: check chk:gent-opening

1. Đặt số 2 vào chỗ của $z$ trong các dòng 3 đến 5. Những phép cắt nào thay cho phép quy nạp, và trên những công thức nào?
2. Quy tắc quy nạp cho phép một hạng thức $t$ bất kỳ. Với những hạng thức nào thì ta khai triển được quy tắc này thành các phép cắt như trên?
3. Lý thuyết tập hợp chứng minh theo kế hoạch thứ nhất rằng $\mathsf{PA}$ phi mâu thuẫn. Điều này có mâu thuẫn với định lý Tarski không?
:::
