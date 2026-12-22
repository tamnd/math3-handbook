---
title: Một phạm trù lớn đến đâu?
source: content/F6-category-theory/01-categories/07-cat-size.md
source_hash: "942f65fe"
translator: agent
reviewed_by: ""
---

@def:cat-category đòi hỏi một lớp các vật và một tập các cấu xạ giữa mỗi hai vật. Mục này giải thích sự khác nhau giữa lớp và tập, và cố định quy ước mà phần còn lại của cuốn sách dùng. Lý do phải cẩn thận là nghịch lý Russell, mà F3 đã gặp ở chương đầu tiên.

## Các vật của Set không tạo thành một tập

::: proposition prop:cat-no-set-of-sets (Các tập không tạo thành một tập)
Các vật của $\mathsf{Set}$ không tạo thành một tập. Điều này cũng đúng với $\mathsf{Grp}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$ và $\mathsf{Top}$.
:::

::: proof
Các vật của $\mathsf{Set}$ là mọi tập, và không có tập nào chứa mọi tập (F3, @thm:zfc-no-universal-set). Với $\mathsf{Grp}$, mỗi tập $S$ cho nhóm tầm thường trên tập một điểm $\{S\}$. Nếu các nhóm tạo thành một tập thì hợp của các tập nền của chúng sẽ là một tập. Tập đó sẽ chứa mọi tập $S$, vì $S \in \{S\}$, và điều này lại không thể xảy ra. Các phạm trù khác có cùng chứng minh, với vành tầm thường, không gian vectơ không và không gian một điểm trên $\{S\}$.
:::

::: lean prop:cat-no-set-of-sets
:::

Vậy $\operatorname{ob} \mathsf{Set}$ là một lớp thực sự (F3, @def:zfc-class). Một lớp được cho bởi một công thức, và ta có thể nói về các phần tử của nó, nhưng không được gom nó thành một tập hay lấy tập lũy thừa của nó. Vì vậy một phạm trù như $\mathsf{Set}$ không phải là một tập có cấu trúc như một nhóm. Nó là một lớp các vật cùng với một họ các tập hom.

## Nhỏ và nhỏ địa phương

::: definition def:cat-small (Phạm trù nhỏ và phạm trù nhỏ địa phương)
Một phạm trù $\mathcal{C}$ là một **phạm trù nhỏ** khi các vật của nó tạo thành một tập. Nó là một **phạm trù nhỏ địa phương** khi mỗi tập hom $\mathcal{C}(X, Y)$ là một tập. Một phạm trù không nhỏ được gọi là *lớn*.
:::

::: lean def:cat-small
:::

@def:cat-category đã đòi hỏi mỗi $\mathcal{C}(X, Y)$ là một tập, nên trong cuốn sách này mọi phạm trù đều nhỏ địa phương. Những cuốn sách cho phép tập hom là lớp gọi các phạm trù của ta là nhỏ địa phương và thêm chữ này khi cần.

::: example ex:cat-size (Kích thước)
1. Các phạm trù của @sec:cat-small là nhỏ: $\mathsf{B}M$ có một vật, phạm trù của một tiền thứ tự có các phần tử của nó làm vật, và $\mathrm{Mat}_K$ có các vật $0, 1, 2, \dots$.
2. Các phạm trù $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$ và $\mathsf{Top}$ là lớn và nhỏ địa phương. Với các tập $X$ và $Y$, các hàm $X \to Y$ tạo thành một tập con của tập lũy thừa của $X \times Y$, nên tạo thành một tập. Các đồng cấu và các ánh xạ liên tục là các tập con của nó.
3. $\mathsf{FinSet}$ là lớn, vì mỗi tập một điểm $\{S\}$ là một tập hữu hạn. Các tập hữu hạn $\{0, 1, \dots, n - 1\}$ và mọi ánh xạ giữa chúng tạo thành một phạm trù con đầy nhỏ của $\mathsf{FinSet}$. Chương 3 chứng minh rằng nó có cùng hình dạng với $\mathsf{FinSet}$.
4. Nếu $\mathcal{C}$ nhỏ thì $\mathcal{C}^{\mathrm{op}}$, $\mathcal{C} \times \mathcal{D}$ với $\mathcal{D}$ nhỏ, các lát cắt $\mathcal{C}/X$ và mọi phạm trù con của $\mathcal{C}$ đều nhỏ.
:::

Đến lượt mình, các phạm trù nhỏ tạo thành một phạm trù, với các hàm tử của Chương 2 làm cấu xạ. Phạm trù đó là lớn. Một phạm trù của mọi phạm trù sẽ chứa chính nó như một vật, và nó gặp cùng nghịch lý như tập của mọi tập. Vì vậy cuốn sách dùng quy ước sau.

1. Mọi phạm trù đều nhỏ địa phương.
2. Mọi biểu đồ đều nhỏ: khi Chương 5 lấy giới hạn của một biểu đồ, biểu đồ đó có một tập các vật và một tập các cấu xạ.
3. Một phạm trù có các vật là các phạm trù thì có các phạm trù nhỏ làm vật.

## Vũ trụ

Quy ước này dùng được, nhưng nó bất tiện ở một chỗ. Chương 4 nghiên cứu phạm trù các hàm tử từ $\mathcal{C}^{\mathrm{op}}$ đến $\mathsf{Set}$, và Chương 2 lập các phạm trù hàm tử nói chung. Khi $\mathcal{C}$ lớn, một phạm trù như vậy có thể có các tập hom là lớp thực sự. Một lối thoát là làm việc bên trong một tập lớn có hành vi giống vũ trụ của mọi tập.

Một *vũ trụ Grothendieck* là một tập $U$ chứa $\mathbb{N}$ và đóng với các phép toán của lý thuyết tập hợp. Tức là, các phần tử của các phần tử của $U$, các cặp, các tập lũy thừa và hợp của các họ đánh chỉ số bởi một phần tử của $U$ lại thuộc $U$. F3 đã chỉ ra nguồn gốc của những tập như vậy. Nếu $\kappa$ là một bản số không đạt tới được (F3, @def:cum-inaccessible) thì $V_\kappa$ là một mô hình của ZFC (F3, @thm:cum-inaccessible-model), và nó là một vũ trụ. Cố định một vũ trụ $U$, và gọi một tập là *nhỏ* khi nó là một phần tử của $U$. Khi đó $\mathsf{Set}$ có thể hiểu là phạm trù các tập nhỏ, có các vật tạo thành tập $U$. Mọi cách dựng của cuốn sách đều nằm trong các tập, và các phạm trù của mọi thứ nhỏ trở thành các tập ở một cấp cao hơn.

Cái giá là một tiên đề vượt ra ngoài ZFC: ZFC không chứng minh được rằng tồn tại một bản số không đạt tới được. Grothendieck chấp nhận tiên đề rằng mọi tập đều là phần tử của một vũ trụ nào đó. Phần lớn các định lý trong cuốn sách này không cần nó, và quy ước ở trên là đủ. Ta chỉ nêu tên vũ trụ ở những chỗ mà nếu không thì một cách dựng sẽ vượt ra ngoài các lớp.

## Vũ trụ trong Lean

Lean có cùng vấn đề và giải quyết nó bằng các cấp vũ trụ (F3, @def:stl-universe-level). Mỗi kiểu sống trong một vũ trụ `Type u`, và `Type u : Type (u + 1)`. Định nghĩa phạm trù của Mathlib có hai cấp vũ trụ:

1. các vật của `C` tạo thành một kiểu `C : Type u`;
2. mỗi tập hom `X ⟶ Y` là một kiểu trong `Type v`.

`Category.{v} C` là lớp kiểu của các cấu trúc phạm trù trên `C` với các tập hom trong `Type v`. `SmallCategory C` là trường hợp $v = u$ với `C : Type u`: các tập hom sống trong cùng vũ trụ với các vật, như với một phạm trù nhỏ. `LargeCategory C` là trường hợp `C : Type (u + 1)` với các tập hom trong `Type u`, như với phạm trù của mọi kiểu trong `Type u`, dạng Lean của $\mathsf{Set}$. Vậy các cấp vũ trụ của Lean đóng vai trò của vũ trụ $U$, với một cấp cho mỗi kích thước. Chương 13 trở lại các cấp vũ trụ trong lý thuyết phạm trù của Mathlib.

::: pitfall pit:cat-size-paradox (Không phải mọi họ đều là một phạm trù của cuốn sách)
“Phạm trù của mọi phạm trù” và “tập các vật của $\mathsf{Set}$” không tồn tại. Khi một cách dựng cần các vật của một phạm trù tạo thành một tập, hãy kiểm tra rằng phạm trù đó nhỏ, hoặc cố định một vũ trụ. Khi một chứng minh Lean thất bại với một lỗi về cấp vũ trụ, đó là cùng vấn đề này xuất hiện dưới dạng của Lean.
:::

::: check chk:cat-size
1. Phạm trù các tập mở của $\mathbb{R}$ có nhỏ không?
2. $\mathsf{B}M$ có nhỏ không, với $M$ là vị nhóm gồm mọi ánh xạ $\mathbb{R} \to \mathbb{R}$?
3. Vì sao $\mathsf{Vect}_{\mathbb{R}}$ nhỏ địa phương?
:::
