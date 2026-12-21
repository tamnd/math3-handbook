---
title: "Liên kết: cỡ của các vũ trụ"
source: content/F7-type-theory/10-universes/07-univ-sizes.md
source_hash: "2f339d17"
translator: agent
reviewed_by: ""
---

Mục này gặp F3, tập đã dựng phân cấp tích lũy của các tập hợp và gặp các vũ trụ của Lean từ phía các tập hợp. Nó đọc mỗi vũ trụ như một tập hợp và hỏi tập hợp đó lớn đến đâu. Các chương sau không phụ thuộc vào nó.

## Cỡ của các vũ trụ {#sec:univ-link-f3 link=F3}

F3 đã gặp các vũ trụ của Lean dưới dạng các [[universe-level|cấp vũ trụ]] của @def:stl-universe-level: `Type u : Type (u + 1)`, và một kiểu lượng hóa trên `Type u` nằm cao hơn một cấp. Chương này thêm `Prop` ở cấp 0, các biểu thức cấp với `imax`, và quy tắc rằng `Prop` là phi vị từ. F3 cũng định nghĩa một [[inaccessible-cardinal|bản số không đạt tới được]] (@def:cum-inaccessible): một bản số giới hạn mạnh chính quy không đếm được $\kappa$. Nếu $\kappa$ không đạt tới được, thì tầng $V_\kappa$ của phân cấp tích lũy là một mô hình của ZFC (@thm:cum-inaccessible-model).

Mô hình tập hợp của Lean đọc một kiểu như một tập hợp, một hạng thức như một phần tử, và một kiểu Π như tập các hàm phụ thuộc. Một mệnh đề được đọc như một tập hợp có nhiều nhất một phần tử, nên `Prop` được đọc như tập $\{\emptyset, \{\emptyset\}\}$ gồm hai giá trị chân lý. Khi đó mọi chứng minh của một mệnh đề có cùng một giá trị, điều này xác nhận tính không phân biệt chứng minh theo định nghĩa (@prop:univ-irrelevance). Một kiểu Π có giá trị trong `Prop` là một mệnh đề, nên mô hình cũng đọc nó như một giá trị chân lý: là $\{\emptyset\}$ nếu mọi thừa số đều khác rỗng, và là $\emptyset$ trong trường hợp ngược lại, như @sec:tstr-set-model giải thích.

`Type u` được đọc như $V_{\kappa_u}$, trong đó $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ là các bản số không đạt tới được. Vũ trụ phải đóng dưới các kiểu Π trên các phần tử của nó. Một tích của ít hơn $\kappa$ tập hợp, mỗi tập có ít hơn $\kappa$ phần tử, có ít hơn $\kappa$ phần tử khi $\kappa$ là một bản số giới hạn mạnh chính quy, và đây là chỗ tính không đạt tới được xuất hiện. Vũ trụ `Type u` là một phần tử của `Type (u + 1)`, nên $V_{\kappa_u} \in V_{\kappa_{u+1}}$, và các bản số phải tăng dần. Carneiro dựng một mô hình như vậy của lý thuyết kiểu của Lean trong ZFC với các bản số không đạt tới được, một bản số cho mỗi vũ trụ [@carneiro2019]. @fig:univ-sizes cho thấy bức tranh này.

::: figure fig:univ-sizes {fig=f7-univ-sizes width=1.0}
Các vũ trụ của Lean trong mô hình tập hợp. `Prop` là tập gồm hai giá trị chân lý. `Type`, `Type 1` và `Type 2` là các tầng $V_{\kappa_0} \in V_{\kappa_1} \in V_{\kappa_2}$ của phân cấp tích lũy, tại các bản số không đạt tới được. Mỗi vũ trụ là một phần tử của vũ trụ kế tiếp, và mỗi vũ trụ đóng dưới các kiểu Π trên các phần tử của nó.
:::

Mathlib phát biểu tính nhỏ bên trong Lean. Với `α : Type v`, mệnh đề `Small.{u} α` nói rằng `α` tương đương với một kiểu nào đó của `Type u`. Trong mô hình tập hợp, `Small.{u} α` nói rằng tập hợp của `α` có ít hơn $\kappa_u$ phần tử. Định lý `not_small_type : ¬Small.{u} (Type (max u v))` nói rằng `Type u` không có bản sao nào trong `Type u`, điều này khớp với $|V_{\kappa_u}| = \kappa_u$. Đó là dạng kiểu của quy tắc của ZFC rằng lớp của mọi tập hợp không phải là một tập hợp, và dạng Lean của @thm:univ-hurkens cho một chứng minh cùng loại.

Mô hình cho thấy Lean nhất quán nếu ZFC cùng các bản số không đạt tới được này nhất quán. Cần một sức mạnh nào đó vượt quá ZFC. Các vũ trụ của Lean chứa một mô hình của ZFC (`ZFSet` trong Mathlib). Vì vậy một chứng minh trong ZFC rằng Lean nhất quán sẽ chứng minh trong ZFC rằng ZFC nhất quán, trái với định lý thứ hai của Gödel (@thm:inc-second). Chương 13 so sánh sức mạnh của Lean với sức mạnh của lý thuyết tập hợp.

::: check chk:univ-sizes
1. Trong mô hình tập hợp, tập hợp của `∀ α : Type, Nonempty α → Nonempty α` có bao nhiêu phần tử?
2. Vì sao `Type 0` không thể được đọc như $V_\omega$, tập các tập hữu hạn di truyền?
:::
