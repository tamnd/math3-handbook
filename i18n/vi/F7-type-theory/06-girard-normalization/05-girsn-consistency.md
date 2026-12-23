---
title: "Tính phi mâu thuẫn"
source: content/F7-type-theory/06-girard-normalization/05-girsn-consistency.md
source_hash: "cc820e3a"
translator: agent
reviewed_by: ""
---

Qua tương ứng Curry-Howard, một hạng thức đóng có kiểu $\forall X.X$ là một chứng minh của mệnh đề sai trong logic mệnh đề bậc hai (@sec:sysf-logic). Mục này chỉ ra rằng không có hạng thức như vậy, rồi hỏi chứng minh tốn những gì.

## Kiểu rỗng không có hạng thức đóng

::: proposition prop:girsn-no-closed-normal (Các hạng thức chuẩn tắc đóng)
Mọi hạng thức thuần túy đóng ở dạng chuẩn tắc đều là một phép trừu tượng hóa.
:::

::: proof
Một hạng thức ở dạng chuẩn tắc mà không là một phép trừu tượng hóa thì là một biến hoặc một phép áp dụng. Vậy nó có dạng $y\,P_1 \cdots P_k$ với $k \ge 0$, vì một phép áp dụng $(\lambda z.Q)\,P_1$ ở đầu sẽ là một β-redex. Biến đầu $y$ là tự do, nên hạng thức không đóng.
:::

::: lean prop:girsn-no-closed-normal
:::

::: theorem thm:girsn-consistency (Tính phi mâu thuẫn)
Không hạng thức đóng nào của Hệ F, theo phong cách Church hay Curry, có kiểu $\forall X.X$. Vậy logic mệnh đề bậc hai không suy ra được $\bot$: nó phi mâu thuẫn.
:::

::: proof
Một hạng thức đóng theo phong cách Church có kiểu $\forall X.X$ có bản xóa kiểu là một hạng thức đóng theo phong cách Curry có cùng kiểu. Vậy chỉ cần xét phong cách Curry. Cho $\vdash M : \forall X.X$ với $M$ đóng. @thm:girsn-adequacy không có biến nào cho $M \in [\![\forall X.X]\!]\rho$ với mọi phép gán $\rho$, và tập này là $\mathrm{N}_0$ (@sec:girsn-interpretation). Vậy $M \in \mathrm{SN}$, và không phép rút gọn nào của $M$ kết thúc ở một phép trừu tượng hóa. Dạng chuẩn tắc của $M$ là đóng, vì phép rút gọn không thêm biến tự do nào, và nó không là một phép trừu tượng hóa. Điều này mâu thuẫn với @prop:girsn-no-closed-normal. Một dẫn xuất của $\bot = \forall X.X$ trong logic mệnh đề bậc hai, không từ giả thiết nào, sẽ cho một hạng thức đóng có kiểu này theo @sec:sysf-logic.
:::

::: lean thm:girsn-consistency
:::

Chứng minh dùng tính thích đáng cho một phép gán và ứng viên nhỏ nhất, và không dùng chiến lược rút gọn nào. @sec:sysf-logic đã cho một con đường thứ hai, từ các dạng chuẩn tắc: một hạng thức chuẩn tắc đóng có kiểu $\forall X.X$ sẽ là $\Lambda X.N$ với $N$ là một hạng thức chuẩn tắc đóng có kiểu $X$, điều không thể tồn tại. Với @thm:girsn-girard, con đường đó cũng trọn vẹn.

## Chứng minh cần những gì

Số học bậc hai $\mathsf{PA}_2$ có các biến cho số và cho tập số, các tiên đề của số học Peano với phép quy nạp cho mọi tập, và các tiên đề hiểu. Với mọi công thức $\varphi(n)$, có thể lượng hóa trên các tập, tập $\{ n \mid \varphi(n) \}$ tồn tại. Các hạng thức được mã hóa bằng số, nên một tập hạng thức là một tập số. Định nghĩa của một ứng viên là một công thức của $\mathsf{PA}_2$. Với một kiểu cố định $A$, tập $[\![A]\!]\rho$ tồn tại theo tiên đề hiểu, với một công thức lượng hóa trên mọi ứng viên, trong đó có chính tập đang được định nghĩa. Với một hạng thức có kiểu cố định $M$, chứng minh của tính thích đáng dùng hữu hạn kiểu, và $\mathsf{PA}_2$ chứng minh được rằng $M$ chuẩn hóa mạnh. Như @sec:girsn-interpretation đã nhận xét, phát biểu đều cho mọi hạng thức cần diễn giải của mọi kiểu cùng một lúc, và đó không là một công thức của $\mathsf{PA}_2$.

Giới hạn này không bỏ đi được. Bài báo năm 1971 và luận án của Girard cho một diễn giải của $\mathsf{PA}_2$ trong Hệ F, theo kiểu diễn giải Dialectica của Gödel cho số học bậc nhất trong Hệ T. Mỗi định lý của $\mathsf{PA}_2$ trở thành một phát biểu về các hạng thức của Hệ F, và một chứng minh của $0 = 1$ sẽ cho một hạng thức có dạng chuẩn tắc không thể có [@girard1971; @girard1972]. Lập luận này có thể thực hiện trong $\mathsf{PA}_2$.

::: theorem thm:girsn-unprovable (Sức mạnh của định lý Girard) {lean="none: phát biểu cần số học bậc hai và tính phi mâu thuẫn của nó, mà Lean không định nghĩa"}
$\mathsf{PA}_2$ chứng minh được rằng nếu mọi hạng thức của Hệ F đều chuẩn hóa mạnh thì $\mathsf{PA}_2$ phi mâu thuẫn. Vậy, nếu $\mathsf{PA}_2$ phi mâu thuẫn, nó không chứng minh được @thm:girsn-girard.
:::

Câu thứ nhất là định lý của Girard, được phát biểu ở đây không kèm chứng minh [@girard1972; @girard1989]. Câu thứ hai suy ra từ câu thứ nhất và từ định lý bất toàn thứ hai của Gödel. @thm:inc-second được phát biểu cho các lý thuyết trong ngôn ngữ của số học, nhưng chứng minh của nó chỉ dùng các điều kiện suy dẫn được. Các điều kiện này đúng cho $\mathsf{PA}_2$, với các công thức của nó được mã hóa bằng số, vì $\mathsf{PA}_2$ chứa $\mathsf{PA}$ và có một tập tiên đề quyết định được. Một chứng minh tính chuẩn hóa trong $\mathsf{PA}_2$ sẽ cho một chứng minh tính phi mâu thuẫn của chính nó trong $\mathsf{PA}_2$. @fig:girsn-strength đặt kết quả này cạnh cùng kết quả đó cho Hệ T và số học Peano.

::: figure fig:girsn-strength {fig=f7-girsn-strength width=1.0}
Hai định lý chuẩn hóa và các lý thuyết không chứng minh được chúng. Bên trái, Hệ T của Gödel trong @exr:stlc-tait1967, mà phương pháp của Tait chuẩn hóa: số học Peano chứng minh được tính chuẩn hóa của mỗi hạng thức, nhưng không của mọi hạng thức, vì Hệ T diễn giải được số học Peano. Bên phải, Hệ F: số học bậc hai chứng minh được tính chuẩn hóa của mỗi hạng thức, nhưng không của mọi hạng thức, vì Hệ F diễn giải được số học bậc hai. Trong mỗi cột, lý thuyết chứng minh được rằng tính chuẩn hóa của mọi hạng thức kéo theo tính phi mâu thuẫn của chính nó, nên theo định lý bất toàn thứ hai của Gödel nó không chứng minh được tính chuẩn hóa của mọi hạng thức.
:::
