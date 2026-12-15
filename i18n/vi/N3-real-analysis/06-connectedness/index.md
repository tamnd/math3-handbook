---
title: Tính liên thông
source: content/N3-real-analysis/06-connectedness/index.md
source_hash: "9e204352"
translator: agent
reviewed_by: ""
---

Định lý giá trị trung gian của N1 nói rằng một hàm liên tục trên một khoảng nhận mọi giá trị nằm giữa hai giá trị của nó. Chứng minh của nó dùng tính đầy đủ của $\mathbb{R}$, và nó không còn đúng trên một tập có khe, chẳng hạn $[0, 1] \cup [2, 3]$. Chương này tìm ra tính chất của khoảng đứng sau định lý. Một không gian là liên thông khi nó không tách thành hai tập mở khác rỗng rời nhau, như trong @fig:mcon-opening.

::: figure fig:mcon-opening {fig=n3-mcon-opening width=1}
Bên trái, một tập liên thông $A$ của mặt phẳng. Bên phải, một tập $B$ gồm hai mảnh. Các hình tròn nét đứt $U$ và $V$ là mở và rời nhau, và mỗi hình tròn chứa một mảnh, nên chúng tách $B$, và $B$ không liên thông.
:::

Các tập con liên thông của $\mathbb{R}$ là các khoảng, và các ánh xạ liên tục biến các tập liên thông thành các tập liên thông. Hai sự kiện này cùng nhau cho định lý giá trị trung gian trong mỗi không gian mêtric. Mỗi không gian rã ra thành các mảnh liên thông lớn nhất của nó, các thành phần liên thông. Trong $\mathbb{Q}$, trong tập Cantor và trong $\mathbb{Q}_p$, các mảnh này là các điểm đơn lẻ.

Một dạng thứ hai của tính chất này đòi hỏi hai điểm bất kỳ được nối bởi một đường đi, một ánh xạ liên tục từ $[0, 1]$. Dạng này mạnh hơn, và hai dạng trùng nhau với các tập mở của $\mathbb{R}^n$. Chương kết thúc với các ứng dụng: tính liên thông phân biệt các không gian như $\mathbb{R}$ và $\mathbb{R}^2$, hay các chữ cái T, O và X, mà không phép đồng phôi nào làm khớp được.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một tập có liên thông hay không, và tìm một phép tách của một tập không liên thông;
- chứng minh rằng các tập con liên thông của $\mathbb{R}$ là các khoảng, và suy ra định lý giá trị trung gian từ điều này;
- dùng ảnh, hợp có một điểm chung và bao đóng để chỉ ra rằng các tập là liên thông;
- tìm các thành phần liên thông của một tập, và các ε-thành phần của một tập hữu hạn bằng một chương trình;
- phân biệt các tập liên thông với các tập liên thông đường, với đường cong sin của nhà tô pô làm ví dụ;
- dùng tính liên thông và các điểm cắt để chỉ ra rằng hai không gian không đồng phôi.

## Kiến thức cần có

Từ Chương 2, bạn cần tập mở và tập đóng, bao đóng, và các tập mở của một không gian con (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-closure, @thm:mtop-closure-limits, @prop:mtop-relatively-open). Từ Chương 4, bạn cần các tập compact và tập Cantor (@def:cpt-compact, @thm:cpt-cantor-set). Từ Chương 5, bạn cần các ánh xạ liên tục và các phép đồng phôi (@def:mcont-continuous, @thm:mcont-open-preimage, @def:mcont-homeomorphism, @def:mcont-topological-property). Từ N1, bạn cần cận trên đúng, các khoảng và định lý giá trị trung gian (@def:reals-supremum, @def:reals-interval, @thm:intermediate-value).
