---
title: Bài tập
source: content/F6-category-theory/09-abelian-categories/exercises.md
source_hash: "725f94d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:abc-module-zero {level=1}
Cho $R$ là một vành. Chứng minh rằng môđun không là một vật không của $\mathsf{Mod}_R$, và cấu xạ không $M \to N$ của @def:abc-zero là ánh xạ $m \mapsto 0$, tức là phần tử không của nhóm $\operatorname{Hom}(M, N)$. Sau đó chứng minh rằng phạm trù các vành giao hoán có đơn vị không có vật không.
:::

::: exercise exr:abc-kernel-equalizer {level=1}
Cho $\mathcal{C}$ là một phạm trù có vật không. Chứng minh rằng $k \colon K \to X$ là một hạt nhân của $f \colon X \to Y$ khi và chỉ khi nó là một bộ cân bằng của $f$ và $0$. Trong $\mathsf{Ab}$, cho $f, g \colon \mathbb{Z}^2 \to \mathbb{Z}$ là $f(x, y) = x + y$ và $g(x, y) = 3x - y$. Tìm bộ cân bằng của $f$ và $g$ như hạt nhân của $f - g$.
:::

::: exercise exr:abc-biproduct-z2 {level=1}
Trong $\mathsf{Ab}$ đặt $B = \mathbb{Z}/2 \oplus \mathbb{Z}/2$. Chứng minh rằng trong một song tích, các phép nhúng xác định các phép chiếu. Sau đó đặt $i_1(x) = (x, 0)$ và $i_2(x) = (x, x)$, và tìm các phép chiếu $p_1, p_2 \colon B \to \mathbb{Z}/2$ làm cho $(B, i_1, i_2, p_1, p_2)$ là một song tích của $\mathbb{Z}/2$ và $\mathbb{Z}/2$.
:::

::: exercise exr:abc-three-groups {level=1}
Xác định mỗi dãy là khớp tại những vị trí nào. Mỗi số $k$ trên một mũi tên là ánh xạ $x \mapsto k x$, và “mod $3$” là phép rút gọn.

1. $0 \to \mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/6 \xrightarrow{\text{mod } 3} \mathbb{Z}/3 \to 0$.
2. $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to 0$.
3. $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$.
:::

::: exercise exr:abc-epi-cancel {level=2}
Cho $\mathcal{C}$ là một phạm trù tiền cộng tính có vật không, và cho $f \colon X \to Y$. Chứng minh rằng $f$ là một toàn cấu khi và chỉ khi mỗi $h$ với $h f = 0$ đều bằng $0$, và khi và chỉ khi $Y \to 0$ là một đối hạt nhân của $f$. Sau đó chứng minh rằng trong $\mathsf{Grp}$, phép bao hàm $\{e, (1\,2)\}$ vào $S_3$ có đối hạt nhân $S_3 \to 0$, nhưng nó không phải là một toàn cấu (@thm:cat-epi-grp).
:::

::: exercise exr:abc-finite-abelian {level=2}
Chứng minh rằng các nhóm abel hữu hạn tạo thành một phạm trù abel, và phép bao hàm của nó vào $\mathsf{Ab}$ là khớp. Các nhóm abel hữu hạn có cấp là lũy thừa của một số nguyên tố cố định $p$ có tạo thành một phạm trù abel không? Còn các nhóm cyclic hữu hạn thì sao?
:::

::: exercise exr:abc-grp-not-additive {level=2}
Chứng minh rằng không có cách nào biến $\mathsf{Grp}$ thành một phạm trù tiền cộng tính. Dùng @thm:abc-biproduct: trong một phạm trù tiền cộng tính, tích của hai vật cũng là đối tích của chúng. So sánh $\mathbb{Z}/2 \times \mathbb{Z}/2$ với tích tự do $\mathbb{Z}/2 \ast \mathbb{Z}/2$. Sau đó chứng minh trực tiếp rằng tích theo từng điểm của hai đồng cấu $S_3 \to S_3$ không nhất thiết là một đồng cấu.
:::

::: exercise exr:abc-hom-not-right-exact {level=2}
Áp dụng $\operatorname{Hom}(\mathbb{Z}/2, -)$ cho dãy khớp ngắn $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$, và chứng minh rằng kết quả là khớp trừ ở đầu bên phải, như trong @fig:abc-left-exact. Sau đó áp dụng $\operatorname{Hom}(-, \mathbb{Z})$ cho cùng dãy đó, và chứng minh rằng $\operatorname{Hom}(-, \mathbb{Z})$ cũng không khớp phải.
:::

::: exercise exr:abc-split-additive {level=2}
Cho $F \colon \mathcal{A} \to \mathcal{B}$ là một hàm tử cộng tính giữa các phạm trù abel. Chứng minh rằng $F$ gửi dãy chẻ ra $0 \to A \xrightarrow{i_1} A \oplus C \xrightarrow{p_2} C \to 0$ thành một dãy khớp chẻ ra. Suy ra rằng $F$ gửi mỗi dãy khớp chẻ ra thành một dãy khớp chẻ ra. Hãy đưa ra một dãy khớp ngắn các nhóm abel mà $- \otimes \mathbb{Z}/2$ không gửi thành một dãy khớp ngắn.
:::

::: exercise exr:abc-prove-biproduct {level=3}
Hoàn thành chứng minh của @thm:abc-biproduct mà không dùng nguyên lý đối ngẫu. Chứng minh trực tiếp rằng một song tích $(A \oplus B, i_1, i_2, p_1, p_2)$ là một đối tích với các phép nhúng $i_1$ và $i_2$. Sau đó chứng minh rằng một song tích của $n$ vật theo nghĩa của @sec:abc-additive là một tích và một đối tích của $n$ vật đó.
:::

::: exercise exr:abc-prove-five {level=3}
Chứng minh phần 2 của @thm:abc-five: nếu $a_2$ và $a_4$ là toàn cấu và $a_5$ là đơn cấu, thì $a_3$ là toàn cấu. Bắt đầu với $u \in B_3$, và săn nó tới $B_4$, $A_4$, $A_5$ rồi quay lại.
:::

::: exercise exr:abc-prove-snake {level=3}
Hoàn thành chứng minh của @thm:abc-snake. Chứng minh tính khớp tại $\ker b$ và tại $\operatorname{coker} b$. Sau đó chứng minh rằng $\ker a \to \ker b$ là đơn cấu khi $i$ là đơn cấu, và $\operatorname{coker} b \to \operatorname{coker} c$ là toàn cấu khi $p'$ là toàn cấu.
:::

::: exercise exr:abc-prove-adjoint {level=3}
Hoàn thành chứng minh của @prop:abc-adjoint-exact: chứng minh rằng liên hợp trái $F$ là khớp phải. Dùng sự kiện một liên hợp trái bảo toàn đối giới hạn, và $A \to B \to C \to 0$ là khớp khi và chỉ khi $B \to C$ là một đối hạt nhân của $A \to B$.
:::

::: exercise exr:abc-prove-coimage {level=3}
Cho $f \colon M \to N$ là một đồng cấu $R$-môđun. Chứng minh rằng đối ảnh của $f$ theo nghĩa của @sec:abc-abelian là ánh xạ thương $M \to M / \ker f$, và ảnh của nó là phép bao hàm của môđun con $f(M)$, tức là hạt nhân của $N \to N / f(M)$. Chứng minh rằng $\bar f$ là đẳng cấu của định lý đẳng cấu thứ nhất (@thm:modh-isomorphism-theorems). Từ @thm:abc-coimage-image, suy ra rằng $\mathsf{Mod}_R$ là abel.
:::

::: exercise exr:abc-grothendieck {level=4 source=grothendieck1957}
Grothendieck phân loại các phạm trù abel bằng các tiên đề về tổng vô hạn. Một phạm trù abel thỏa AB3 nếu mỗi họ vật đều có một đối tích. Nó thỏa AB4 nếu thêm vào đó, đối tích của các đơn cấu là một đơn cấu. Nó thỏa AB5 nếu nó thỏa AB3 và đối giới hạn trên một tập định hướng của các dãy khớp ngắn là khớp. Các tiên đề AB3\*, AB4\* và AB5\* là các đối ngẫu.

1. Chứng minh rằng $\mathsf{Ab}$ thỏa AB5, và do đó thỏa AB4 và AB3.
2. Chứng minh rằng $\mathsf{Ab}$ thỏa AB4\* nhưng không thỏa AB5\*. Với phần cuối, hãy lấy giới hạn theo $n$ của các dãy khớp ngắn $0 \to p^n \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/p^n \to 0$.
3. Chứng minh rằng phạm trù các nhóm abel hữu hạn không thỏa AB3.
:::

::: exercise exr:abc-mitchell {level=4 source=mitchell1964}
Cho $\mathcal{A}$ là một phạm trù abel và $S$ là một tập các vật. Hãy dựng một phạm trù con đầy nhỏ $\mathcal{A}_0$ chứa $S$, là abel, và có vật không, các song tích, các hạt nhân và các đối hạt nhân của $\mathcal{A}$. Chọn một hạt nhân, một đối hạt nhân và một song tích cho mỗi cấu xạ và mỗi cặp vật, thêm chúng vào qua một dãy đếm được các vòng, và lấy hợp. Sau đó dùng @thm:abc-freyd-mitchell để chứng minh @thm:abc-five trong $\mathcal{A}$.
:::

::: exercise exr:abc-compute {level=2 compute=true}
Dùng kiểu `Snake` của gói `abelian` với cả hai hàng là $0 \to \mathbb{Z}/3 \xrightarrow{3} \mathbb{Z}/9 \xrightarrow{\text{mod } 3} \mathbb{Z}/3 \to 0$. Cho mỗi ánh xạ dọc là phép nhân với $k$, với $k = 1, \dots, 8$. Với mỗi $k$, gọi `Sequence` để tìm cấp của sáu nhóm của @thm:abc-snake, và gọi `Delta` trên các phần tử của $\ker c$. Giải thích bảng bằng tay, và tìm $\delta$ với $k = 3$.
:::

::: exercise exr:abc-lean {level=2 lean=true}
Trong Mathlib, một phạm trù tiền cộng tính là lớp `Preadditive`, và `Preadditive.sub_comp` nói rằng `(g - h) ≫ f = g ≫ f - h ≫ f`. Mathlib viết `g ≫ f` cho $f \circ g$. Chứng minh một chiều của phần 2 của @prop:abc-mono-kernel: nếu `g ≫ f = 0` kéo theo `g = 0`, thì $f$ là đơn cấu.

```lean
import Mathlib.CategoryTheory.Preadditive.Basic
open CategoryTheory

example {C : Type*} [Category C] [Preadditive C] {X Y : C} (f : X ⟶ Y)
    (h : ∀ {Z : C} (g : Z ⟶ X), g ≫ f = 0 → g = 0) : Mono f := by
  sorry
```
:::

::: lean exr:abc-lean
:::

## Cùng trao đổi

- Trong $\mathsf{Ab}$, tích và đối tích của hai nhóm trùng nhau, còn trong $\mathsf{Grp}$ thì chúng khác nhau. Hãy giải thích cho một người bạn phần nào của cấu trúc của $\mathsf{Ab}$ làm cho chúng trùng nhau.
- Một phạm trù abel không có phần tử, vậy mà các phép săn của @sec:abc-chase lại dùng phần tử. Hãy thảo luận định lý nhúng giải quyết điều này như thế nào, và liệu một chứng minh bằng phần tử có kém chặt chẽ hơn một chứng minh bằng mũi tên không.
- Các nhóm abel tự do có hạng hữu hạn tạo thành một phạm trù cộng tính có hạt nhân và đối hạt nhân, nhưng nó không phải là abel. Điều gì sai, và điều đó nói gì về xoắn?
- Hàm tử $\operatorname{Hom}(\mathbb{Z}/2, -)$ mất tính khớp ở đầu bên phải. Hãy mô tả bằng lời nó mất thông tin gì, và một hàm tử dẫn xuất có thể ghi lại thông tin đó như thế nào.
- Một dự án nhỏ: với gói `abelian`, liệt kê mọi dãy khớp ngắn $0 \to \mathbb{Z}/2 \to B \to \mathbb{Z}/4 \to 0$ với $B$ là một nhóm cấp $8$ có dạng $\mathbb{Z}/n_1 \oplus \mathbb{Z}/n_2$, và xác định những dãy nào chẻ ra.
