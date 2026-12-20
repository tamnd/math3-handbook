---
title: Đơn tử và các đại số của chúng
source: content/F6-category-theory/08-monads/index.md
source_hash: "0beb70ac"
translator: agent
reviewed_by: ""
---

Một phép liên hợp $F \dashv G$ từ $\mathcal{C}$ đến $\mathcal{D}$ cho hàm tử $G \circ F$ trên $\mathcal{C}$. Với vị nhóm tự do trên một tập, $G(F(X))$ là tập các từ trên các chữ cái của $X$. Một từ gồm các từ có thể được làm phẳng thành một từ, và một chữ cái là một từ có độ dài một. Hai ánh xạ này thỏa các luật của một vị nhóm, ở một tầng cao hơn: phép làm phẳng có tính kết hợp, và các chữ cái là đơn vị của nó. Một hàm tử cùng với hai ánh xạ như vậy là một đơn tử. @fig:mnd-list vẽ ánh xạ làm phẳng cho các danh sách, và các danh sách các danh sách mà nó gửi tới $[a, b, b]$.

::: figure fig:mnd-list {fig=f6-mnd-list width=0.9}
Phép nhân của đơn tử danh sách làm phẳng một danh sách các danh sách. Bên trái: $\mu$ gửi danh sách các danh sách $[[a, b], [\,], [b], [a, a, b]]$ tới danh sách $[a, b, b, a, a, b]$. Nó giữ thứ tự của các phần tử và bỏ đi các dấu ngoặc, và độ dài $6$ của kết quả là tổng $2 + 0 + 1 + 3$ của các độ dài. Bên phải: $4$ danh sách gồm các danh sách khác rỗng mà $\mu$ gửi tới $[a, b, b]$, mỗi danh sách ứng với một tập các điểm cắt trong số $2$ khe. Chương trình làm phẳng mỗi danh sách các danh sách có nhiều nhất $3$ phần tử, mỗi phần tử có độ dài nhiều nhất $3$ trên $\{a, b\}$. Nó kiểm tra rằng số nghịch ảnh khác rỗng của một từ độ dài $n$ là $2^{n-1}$ với $n$ từ $1$ đến $5$.
:::

Đơn tử xuất hiện cả khi không thấy phép liên hợp nào. Các danh sách, các tập con, các giá trị có thể bị thiếu và các tác động của một nhóm đều cho các đơn tử trên $\mathsf{Set}$. Bao đóng của một không gian là một đơn tử trên tập sắp thứ tự bộ phận các tập con của nó. Các siêu lọc trên một tập cho một đơn tử, và các đại số của nó là các không gian Hausdorff compact. Một đơn tử có các đại số, và các đại số trên đơn tử danh sách là các vị nhóm. Vậy một đơn tử mô tả cấu trúc đại số mà không cần gọi tên các phép toán của cấu trúc đó.

Mỗi đơn tử đến từ một phép liên hợp, theo hai cách ở hai thái cực. Phạm trù Kleisli chỉ giữ các đại số tự do, còn phạm trù Eilenberg-Moore giữ tất cả các đại số. Định lý Beck cho biết khi nào phạm trù $\mathcal{D}$ của một phép liên hợp là phạm trù các đại số của đơn tử của nó. Nhóm, vành và môđun vượt qua phép thử này, còn không gian tôpô thì không. Trong lập trình, Moggi dùng đơn tử cho các chương trình có hiệu ứng, và hợp thành Kleisli là phép hợp thành của các chương trình như vậy.

Một gói Go `monad` tính toán với các đơn tử trên các tập hữu hạn cho bởi bảng. Nó kiểm tra các luật của đơn tử, hợp thành các mũi tên Kleisli, liệt kê các đại số của một đơn tử trên một tập hữu hạn và liệt kê các siêu lọc của một tập hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa một đơn tử và một đối đơn tử, và kiểm tra các luật cho các đơn tử danh sách, maybe, tập lũy thừa và tác động trên các tập nhỏ;
- chứng minh rằng một đơn tử trên một tập sắp thứ tự bộ phận là một toán tử bao đóng, và rằng mỗi phép liên hợp cho một đơn tử và một đối đơn tử;
- định nghĩa các đại số trên một đơn tử, và xác định chúng cho các đơn tử danh sách, tập lũy thừa, maybe và tác động và cho một toán tử bao đóng;
- dựng phạm trù Kleisli và phạm trù Eilenberg-Moore, chứng minh rằng mọi đơn tử đều đến từ một phép liên hợp, và tìm các hàm tử so sánh;
- phát biểu và chứng minh định lý đơn tử của Beck, và quyết định xem các hàm tử quên của nhóm, vành, môđun và không gian có phải là hàm tử đơn tử hay không;
- dựng đơn tử siêu lọc và phát biểu định lý Manes về các không gian Hausdorff compact;
- viết các chương trình có hiệu ứng thông qua các đơn tử danh sách, maybe và trạng thái bằng Go và bằng Lean.

## Kiến thức cần có

Từ Chương 1, bạn cần [[monoid|vị nhóm]], [[preorder|tiền thứ tự]] và [[split-epimorphism|toàn cấu chẻ]]. Từ Chương 2, bạn cần [[functor|hàm tử]] và [[natural-transformation|phép biến đổi tự nhiên]]. Từ Chương 3, bạn cần [[equivalence-of-categories|tương đương phạm trù]] và tiêu chuẩn của @thm:eqv-criterion. Từ Chương 5, bạn cần [[coequalizer|bộ đối cân bằng]] và [[creates-limits|sự tạo giới hạn]]. Từ Chương 6, bạn cần [[adjunction|phép liên hợp]], cùng với đơn vị, đối đơn vị và các đẳng thức tam giác của chúng, và [[galois-connection|liên thông Galois]]. Từ A3, bạn cần [[group-action|tác động nhóm]] (A3, Chương 4). Từ F3, bạn cần [[set-filter|bộ lọc]] và siêu lọc (F3, @def:club-ultrafilter). Từ G1, bạn cần [[kuratowski-closure-operator|toán tử bao đóng Kuratowski]] (G1, @thm:tsp-closure-axioms) và các [[hausdorff-space|không gian Hausdorff]] [[top-compact-space|compact]] được mô tả bằng siêu lọc (G1, @thm:fil-compact-ultrafilters).
