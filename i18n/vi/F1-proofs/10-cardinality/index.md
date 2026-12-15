---
title: Lực lượng
source: content/F1-proofs/10-cardinality/index.md
source_hash: "b7aab12e"
translator: agent
reviewed_by: ""
---

Một khách sạn có một phòng cho mỗi số tự nhiên $1, 2, 3, \dots$, và phòng nào cũng có khách. Một vị khách mới đến. Khách sạn không còn phòng trống, nhưng người quản lý yêu cầu vị khách ở phòng $n$ chuyển sang phòng $n + 1$, với mọi $n$ cùng một lúc. Sau khi chuyển, phòng 1 trống, mỗi khách cũ đều có phòng, và không có hai khách nào ở chung một phòng. Rồi một chiếc xe buýt đến, chở một khách mới cho mỗi số tự nhiên. Người quản lý chuyển vị khách ở phòng $n$ sang phòng $2n$, và dành các phòng số lẻ cho hành khách trên xe buýt. @fig:hilbert-hotel vẽ cả hai lần chuyển. Trong một khách sạn có hữu hạn phòng, cả hai lần chuyển đều không thể làm được.

::: figure fig:hilbert-hotel {fig=f1-hilbert-hotel width=1.0}
Khách sạn Hilbert. (a) Một khách mới: vị khách ở phòng $n$ chuyển sang phòng $n + 1$, và phòng 1 trở nên trống. (b) Vô số khách mới: vị khách ở phòng $n$ chuyển sang phòng $2n$, và các phòng số lẻ trở nên trống cho hành khách trên xe buýt.
:::

Câu chuyện này là của David Hilbert, và nó cho thấy các tập vô hạn không hành xử như các tập hữu hạn. Một phần của một tập vô hạn có thể lớn bằng cả tập. Để làm cho cụm từ “lớn bằng” trở nên chính xác, chương này dùng các song ánh của Chương 5: hai tập có cùng cỡ khi có một song ánh giữa chúng. Chỉ với một định nghĩa này, ta đã so sánh được các tập vô hạn. Tập các số hữu tỉ có cùng cỡ với tập các số tự nhiên, dù các số hữu tỉ nằm dày đặc trên đường thẳng. Tập các dãy gồm các số 0 và 1 thì lớn hơn, và tập các số thực cũng vậy. Hơn nữa, với mỗi tập có một tập lớn hơn, đó là tập lũy thừa của nó, nên không có vô hạn nào lớn nhất. Các chứng minh đều ngắn, và hai trong số đó, lập luận đường chéo và chứng minh định lý Cantor, thuộc loại những chứng minh nổi tiếng nhất của toán học. Mục cuối cho thấy Lean phát biểu các kết quả này như thế nào và chứng minh định lý Cantor ra sao.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh hai tập có cùng cỡ bằng cách tìm một song ánh, và chứng minh quan hệ “cùng cỡ” là một quan hệ tương đương;
- giải thích vì sao số phần tử của một tập hữu hạn được xác định tốt, và dùng nguyên lý chuồng bồ câu;
- chứng minh một tập là đếm được bằng cách liệt kê các phần tử của nó, bằng một đơn ánh vào $\mathbb{N}$ hoặc bằng một toàn ánh từ $\mathbb{N}$;
- chứng minh $\mathbb{N} \times \mathbb{N}$, $\mathbb{Z}$ và $\mathbb{Q}$ là đếm được, và tính hàm ghép cặp Cantor cùng hàm ngược của nó;
- chứng minh hợp và tích của các tập đếm được là đếm được, và chỉ ra chỗ tiên đề chọn xuất hiện;
- chứng minh một tập là không đếm được bằng lập luận đường chéo;
- chứng minh định lý Cantor về tập lũy thừa và định lý Schröder-Bernstein, và dùng chúng để so sánh các tập;
- phát biểu giả thuyết continuum và nói được những gì đã biết về nó;
- đọc các chứng minh Lean ngắn về song ánh, tập đếm được và định lý Cantor.

## Kiến thức cần có

Bạn cần các hàm của Chương 5: đơn ánh, toàn ánh và song ánh (@def:injective, @def:surjective, @def:bijective), hàm hợp (@prop:comp-injective, @prop:comp-surjective) và hàm ngược (@thm:bijective-iff-inverse). Từ Chương 4, bạn cần tập con, tích Descartes, tập lũy thừa, hợp của một họ được đánh chỉ số, và nghịch lý Russell (@thm:russell). Từ Chương 6, bạn cần quan hệ tương đương (@def:equivalence-relation). Từ Chương 7, bạn cần chứng minh bằng quy nạp (@thm:induction), định nghĩa đệ quy và nguyên lý sắp thứ tự tốt (@thm:well-ordering), và @sec:unions-products dùng phép phân tích ra thừa số nguyên tố của Chương 9 (@thm:fundamental-theorem-arithmetic). Các ví dụ với số thực và khoảng chỉ dùng đại số phổ thông.
