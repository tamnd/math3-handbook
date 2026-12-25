---
title: Độ mạnh của Lean
source: content/F7-type-theory/13-strength/04-tstr-strength.md
source_hash: "7ff05eff"
translator: agent
reviewed_by: ""
---

Mô hình tập hợp của Lean cần một tập hợp cho mỗi vũ trụ. Mục này chỉ ra vì sao các tập này cần các bản số không đạt tới được, và so sánh Lean với lý thuyết tập hợp.

## Các vũ trụ cần bản số không đạt tới được

Một vũ trụ của mô hình tập hợp phải là một tập $U$ đóng dưới các quy tắc của Lean. Nếu $A \in U$ và $B(a) \in U$ với mỗi $a \in A$, thì $\prod_{a \in A} B(a) \in U$. Ngoài ra $U$ chứa $\mathbb{N}$ và các kiểu W trên các phần tử của nó. Carneiro nhận xét rằng một tập như vậy là một vũ trụ Grothendieck, và một tầng $V_\lambda$ của phân cấp tích lũy có các tính chất này khi $\lambda$ là một bản số không đạt tới được [@carneiro2019]. @fig:tstr-universes minh họa các tầng.

::: figure fig:tstr-universes {fig=f7-tstr-universes width=1.0}
Các vũ trụ của Lean như các tầng của phân cấp tích lũy. `Prop` là tập gồm hai giá trị chân lý. `Type 0` là $V_{\kappa_0}$ và `Type 1` là $V_{\kappa_1}$, tại các bản số không đạt tới được $\kappa_0 < \kappa_1$. Một tích của ít hơn $\kappa_0$ phần tử của $V_{\kappa_0}$ vẫn nằm trong $V_{\kappa_0}$, nên `Type 0` đóng dưới Π. Tầng $V_\omega$ của các tập hữu hạn là không đủ, vì nó không chứa $\mathbb{N}$.
:::

Không thể tránh các bản số không đạt tới được. Lean chứng minh được $\mathrm{Con}_{\mathsf{ZFC}}$, như @prop:tstr-lean-zfc phát biểu ở dưới. Nếu ZFC chứng minh được rằng Lean có một mô hình tập hợp đúng đắn, thì nó sẽ chứng minh được rằng mỗi câu của số học mà Lean chứng minh được là đúng. Khi đó nó sẽ chứng minh được $\mathrm{Con}_{\mathsf{ZFC}}$, điều này mâu thuẫn với @thm:inc-second nếu ZFC phi mâu thuẫn. Vậy một mô hình tập hợp của Lean cần một tiên đề vượt ra ngoài ZFC.

## Định lý của Werner

Viết $\mathsf{ZFC}_n$ cho ZFC cùng với tiên đề rằng có $n$ bản số không đạt tới được. Werner đánh số các vũ trụ bắt đầu từ $\mathrm{Type}_1$, với $\mathrm{Prop} : \mathrm{Type}_1$, nên $\mathrm{Type}_1$ của ông là `Type 0` của Lean. Viết $\mathrm{CIC}_n$ cho phép tính các cấu trúc quy nạp với $n$ vũ trụ $\mathrm{Type}_1, \ldots, \mathrm{Type}_n$. Werner so sánh hai thứ bậc theo cả hai chiều, với luật bài trung và hai tiên đề của lý thuyết kiểu, tiên đề mô tả (TTDA) và tiên đề chọn (TTCA) [@werner1997].

::: theorem thm:tstr-werner (Tập hợp trong kiểu, kiểu trong tập hợp, theo Werner) {lean="none: phát biểu cần các mô hình của CIC trong ZFC với các bản số không đạt tới, mà Lean không định nghĩa"}
1. Nếu $\mathsf{ZFC}_{n-1}$ phi mâu thuẫn, thì $\mathrm{CIC}_n$ với luật bài trung, TTDA và TTCA cũng phi mâu thuẫn, với $n \ge 1$.
2. ZFC có thể được mã hóa trong $\mathrm{CIC}_3$ với luật bài trung, TTDA và TTCA.
:::

Định lý được phát biểu không kèm chứng minh. Phần 1 là một mô hình tập hợp, như trong @sec:tstr-set-model, với các vũ trụ được đọc như các tầng $V_{\kappa}$ tại các bản số không đạt tới được (Định lý 16 của Werner). Phần 2 mã hóa một tập hợp như một cây bị chặn dưới tốt, theo phương pháp của Aczel (@sec:tstr-weak), và Werner đã kiểm tra nó trong Coq (Định lý 19). Werner nhận xét rằng phép mã hóa chỉ dùng hai vũ trụ, nên $\mathrm{CIC}_2$ với các tiên đề này là đủ cho ZFC. Với $n$ bản số không đạt tới được, Werner chép phép mã hóa vào một vũ trụ thấp hơn và phát biểu rằng $\mathsf{ZFC}_n$ có thể được mã hóa trong $\mathrm{CIC}_{n+2}$ với luật bài trung và TTDA (Định lý 20). Kết quả này mới chỉ là dự kiến: chứng minh rằng bản sao cho một bản số không đạt tới được chưa được hoàn tất trong Coq. @fig:tstr-werner minh họa hai chiều này.

::: figure fig:tstr-werner {fig=f7-tstr-werner width=1.0}
Hai chiều của @thm:tstr-werner. Trái, các lý thuyết tập hợp $\mathsf{ZFC}_0, \mathsf{ZFC}_1, \mathsf{ZFC}_2$, và phải, các lý thuyết kiểu $\mathrm{CIC}_1$ tới $\mathrm{CIC}_4$. Một mũi tên từ $\mathsf{ZFC}_n$ tới $\mathrm{CIC}_{n+1}$ là một mô hình tập hợp. Một mũi tên từ $\mathrm{CIC}_{n+2}$ tới $\mathsf{ZFC}_n$ là một phép mã hóa, điều mà Werner dự kiến với $n \ge 1$. Nếu các mũi tên dự kiến này đúng, hai chiếc thang đan xen nhau, nên hợp của chúng phi mâu thuẫn ngang nhau.
:::

## Mô hình của Carneiro cho Lean

Carneiro viết ra lý thuyết kiểu của Lean 3 và dựng mô hình tập hợp của nó [@carneiro2019].

::: theorem thm:tstr-carneiro (Mô hình tập hợp của Lean, theo Carneiro) {lean="none: Lean không định nghĩa mô hình tập hợp của Lean với các bản số giới hạn mạnh"}
Cho $\kappa_0 < \kappa_1 < \cdots$ là các bản số giới hạn mạnh, trong đó đủ nhiều bản số là không đạt tới được. Đọc `Prop` là $\{\emptyset, \{\emptyset\}\}$ và `Type u` là $V_{\kappa_u}$ cho ta một mô hình đúng đắn của mỗi phép suy dẫn trong lý thuyết kiểu của Lean 3 với ba tiên đề của nó. Vậy Lean phi mâu thuẫn nếu ZFC cùng các tiên đề rằng có $n$ bản số không đạt tới được, với mỗi $n$, là phi mâu thuẫn (Hệ quả 6.8).
:::

Định lý được phát biểu không kèm chứng minh, và nó là phần 1 của @thm:lkern-carneiro. Một chứng minh của $\bot$ chỉ dùng hữu hạn vũ trụ, nên hữu hạn bản số không đạt tới được là đủ cho nó. Carneiro không cố định số chính xác các bản số không đạt tới được.

::: proposition prop:tstr-lean-zfc (Lean mạnh hơn ZFC) {lean="none: thư viện này chỉ có các sự kiện về một bản số không đạt tới được, chưa có phát biểu rằng ZFC nhất quán"}
Lean chứng minh được tính phi mâu thuẫn của ZFC. Chính xác hơn, Lean với $n + 2$ vũ trụ chứng minh được $\mathrm{Con}_{\mathsf{ZFC}_n}$.
:::

Mệnh đề được phát biểu không kèm chứng minh. Carneiro khẳng định nó vì phép mã hóa lý thuyết tập hợp của Werner đã được làm lại trong Lean với vài thay đổi nhỏ [@carneiro2019]. Cùng với @thm:tstr-carneiro, nó đặt Lean lên chiếc thang của @fig:tstr-opening.

## Mathlib

Mathlib dựng mô hình của các tập hợp bên trong Lean. Kiểu `PSet.{u}` là một cấu trúc với hàm tạo `PSet.mk`, hàm này nhận một kiểu `α : Type u` và một hàm `α → PSet.{u}`. Nó là một kiểu W của các cây, và `ZFSet.{u}` là thương của nó theo đẳng thức ngoại diên. Định lý `Cardinal.IsInaccessible.univ` phát biểu rằng bản số `Cardinal.univ.{u, v}` là không đạt tới được. Bản số này là số các bản số của `Type u`, nhìn từ một vũ trụ cao hơn. Trong mô hình tập hợp, nó là bản số không đạt tới được $\kappa_u$. @exr:tstr-lean-zfset đọc hai tên này cùng các cấp vũ trụ của chúng.

::: check chk:tstr-strength
1. Vì sao `ZFSet.{0}` nằm trong `Type 1` mà không nằm trong `Type 0`?
2. Theo @thm:tstr-werner, một mô hình tập hợp của $\mathrm{CIC}_3$ dùng những bản số không đạt tới được nào?
:::
