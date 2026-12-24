---
title: "Bài tập"
source: content/G17-geometric-group-theory/06-bass-serre-theory/exercises.md
source_hash: "0e00f750"
translator: agent
reviewed_by: ""
---

::: exercise exr:bsth-circle {level=1}
Cho $n \in \mathbb{Z}$ tác động lên đường thẳng bởi $x \mapsto x + 3n$. Mô tả đồ thị thương, và kiểm tra @eq:bsth-rank.
:::

::: exercise exr:bsth-five-letters {level=1}
Tìm dạng chuẩn tắc của $su^5s^3u^{-2}su^3sus$ trong $\mathbb{Z}/2 * \mathbb{Z}/3 = \langle s, u \mid s^2, u^3 \rangle$, và dạng chuẩn tắc của nghịch đảo của nó.
:::

::: exercise exr:bsth-valences {level=1}
Cây của $\mathbb{Z}/4 *_{\mathbb{Z}/2} \mathbb{Z}/6$ có các bậc nào? Với những tích hỗn hợp nào thì cây là một đường thẳng?
:::

::: exercise exr:bsth-fa-quotient {level=1}
Chứng tỏ rằng mỗi nhóm thương của một nhóm có tính chất FA cũng có tính chất FA.
:::

::: exercise exr:bsth-free-in-amalgam {level=2}
Cho $[A : C] \geq 2$ và $[B : C] \geq 3$. Chứng tỏ rằng $A *_C B$ chứa một nhóm tự do hạng $2$. Bắt đầu với $a \in A \setminus C$ và với các phần tử $b, b' \in B \setminus C$ sao cho $bC \neq b'C$.
:::

::: exercise exr:bsth-centre {level=2}
Cho $C \neq A$ và $C \neq B$. Chứng tỏ rằng tâm của $A *_C B$ nằm trong $C$.
:::

::: exercise exr:bsth-trefoil {level=2}
Chứng tỏ rằng tâm của nhóm của nút ba lá $\langle a, b \mid a^2 = b^3 \rangle$ là một nhóm cyclic vô hạn.
:::

::: exercise exr:bsth-hnn-torsion {level=2}
Dùng bổ đề Britton và không dùng cây, chứng tỏ rằng mỗi phần tử có cấp hữu hạn của một mở rộng HNN là liên hợp của một phần tử của nhóm cơ sở.
:::

::: exercise exr:bsth-bs-finite {level=3}
Chứng tỏ rằng $BS(m, n)$ chỉ có thể hữu hạn thặng dư khi $|m| = 1$, $|n| = 1$ hoặc $|m| = |n|$. So sánh các nhóm con $\langle a^m \rangle$ và $\langle a^n \rangle$ trong một thương hữu hạn.
:::

::: exercise exr:bsth-fa-amalgam {level=3}
Cho $H$ là một nhóm con của $A *_C B$ có tính chất FA. Chứng tỏ rằng $H$ nằm trong một liên hợp của $A$ hoặc của $B$. Suy ra rằng mỗi đồng cấu từ $SL(3, \mathbb{Z})$ đến $SL(2, \mathbb{Z})$ là tầm thường.
:::

::: exercise exr:bsth-area {level=3}
Chứng tỏ rằng từ $[t^nat^{-n}, a]$ có diện tích $2^{n+1} - 2$ trong $BS(1, 2)$. Với cận dưới, tại mỗi $g$, hãy đếm xem một từ chạy qua cạnh từ $g$ đến $ga$ bao nhiêu lần, và dùng $\mathbb{Z}[G]$ làm sổ ghi.
:::

::: exercise exr:bsth-two-generators {level=4 source=higmanneumann1949}
Chứng tỏ rằng mỗi nhóm đếm được là một nhóm con của một nhóm có hai phần tử sinh.
:::

::: exercise exr:bsth-random-matrices {level=2 compute=true}
Viết $200$ ma trận ngẫu nhiên của $SL(2, \mathbb{Z})$ thành các từ theo $S$ và $U$, và kiểm tra các từ này. Chúng dài bao nhiêu?
:::

::: exercise exr:bsth-lean-orders {level=2 lean=true}
Chứng minh trong Lean rằng các ma trận $S$ và $U$ của @thm:bsth-sl2 thỏa mãn $S^2 = U^3 = -I$ và có cấp $4$ và $6$.
:::

## Cùng trao đổi

1. Hãy giải thích mà không dùng công thức vì sao một nhóm tác động lên một cây dễ hiểu hơn một nhóm tác động lên một lưới.
2. Một từ trong $BS(2, 3)$ là một chuyến đi trong một cây. Với người đi, một chỗ kẹp trông như thế nào? Vì sao một chuyến đi dài chỉ có thể kết thúc ở điểm xuất phát nếu có một chỗ kẹp?
