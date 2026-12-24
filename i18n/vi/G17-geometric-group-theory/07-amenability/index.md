---
title: "Nhóm amenable"
source: content/G17-geometric-group-theory/07-amenability/index.md
source_hash: "438b5685"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông gồm $100$ điểm trong lưới phẳng. Chỉ có $40$ cạnh đi ra khỏi nó, và với các hình vuông lớn hơn, biên trở nên nhỏ so với diện tích. Bây giờ lấy một mảnh hữu hạn của cây của $F_2$. Dù ta chọn mảnh đó thế nào, tính trung bình trên mỗi điểm luôn có nhiều hơn hai cạnh đi ra khỏi nó (@fig:amen-opening).

::: figure fig:amen-opening {fig=g17-amen-opening width=1.0}
Trái: một hình vuông gồm $25$ điểm trong $\mathbb{Z}^2$, và $20$ cạnh đi ra khỏi nó. Phải: hình cầu bán kính $2$ trong cây của $F_2$ với $17$ điểm, và $36$ cạnh đi ra khỏi nó.
:::

Một nhóm mà đồ thị Cayley của nó có các tập hữu hạn với biên tương đối nhỏ được gọi là nhóm *amenable*. Ta sẽ chứng minh rằng khi đó nhóm có một độ đo bất biến cho mọi tập con của nó, còn nếu không thì nó có một nghịch lý thuộc loại Banach-Tarski. Cũng đường ranh giới ấy giữa hai lớp nhóm xuất hiện trong chuẩn của một toán tử và trong các xác suất quay lại của một bước ngẫu nhiên.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các tập hữu hạn có biên nhỏ trong các lưới, trong nhóm người thắp đèn và trong nhóm Heisenberg;
- đi từ các tập hữu hạn đến một độ đo bất biến và ngược lại;
- dựng một phân tích nghịch lý từ một ánh xạ nhận mỗi giá trị hai lần;
- quyết định một nhóm có amenable hay không từ các nhóm con, các nhóm thương và các mở rộng của nó;
- so sánh hằng số đẳng chu với chuẩn của toán tử lấy trung bình và với các xác suất quay lại.

## Kiến thức cần có

Bạn cần đồ thị Cayley và mêtric từ (@def:wmet-word-metric), các ví dụ của @sec:wmet-gallery, phép tựa đẳng cự (@def:qiso-quasi-isometry) và sự tăng trưởng (@def:grow-exponential). Từ giải tích, bạn cần các tích compact (@thm:tych-tychonoff), phép tách các tập lồi (@cor:hahn-closed-convex) và các toán tử tự liên hợp (@thm:sptr-self-adjoint).

Như trong các chương trước, một nhóm tác động lên đồ thị Cayley của nó từ bên trái, và các cạnh đi từ $x$ đến $xs$. Độ dài của $x$ là $|x|$, và $B(n)$ là hình cầu bán kính $n$ quanh $1$. Nhóm tự do $F_2$ có cơ sở $a, b$, còn $F$ không có chỉ số là một tập hữu hạn.
