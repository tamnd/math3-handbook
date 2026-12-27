---
title: "Bài tập"
source: content/A15-finite-group-theory/01-permutation-groups/exercises.md
source_hash: "3d00c57e"
translator: agent
reviewed_by: ""
---

::: exercise exr:prim-cyclic-twelve {level=1}
Nhóm cyclic $\mathbb{Z}/12$ tác động lên chính nó bằng phép cộng. Tìm mọi hệ khối của nó. Có bao nhiêu hệ không tầm thường? Khối nhỏ nhất chứa $0$, $3$ và $9$ là gì, và khối nhỏ nhất chứa $0$, $4$ và $6$ là gì?
:::

::: exercise exr:prim-abelian-regular {level=1}
Cho $G \le \operatorname{Sym}(X)$ bắc cầu và abel. Chứng minh rằng $G$ chính quy. Tìm một nhóm con abel cấp 4 của $S_4$ không chính quy, và cho biết điều kiện nào không thỏa mãn.
:::

::: exercise exr:prim-rank-pairs {level=1}
Cho $S_n$ với $n \ge 4$ tác động lên $\binom n2$ tập gồm hai điểm. Tìm các quỹ đạo con, cỡ của chúng và hạng. Với những $n$ nào thì tác động là nguyên thủy?
:::

::: exercise exr:prim-pairings {level=1}
Có ba cách chia $\{1, 2, 3, 4\}$ thành hai cặp. Mô tả tác động của $S_4$ lên ba cách chia cặp này: hạt nhân, ảnh và nhóm con ổn định của một điểm. Tác động có nguyên thủy không? Bạn được nhóm con tối đại nào của $S_4$?
:::

::: exercise exr:prim-regular-centralizer {level=2}
Cho $R$ là một nhóm con chính quy của $\operatorname{Sym}(X)$, và cho $C$ là tâm hóa tử của nó trong $\operatorname{Sym}(X)$. Chứng minh rằng $C$ chính quy, rằng $R$ là tâm hóa tử của $C$, và rằng $C = R$ khi và chỉ khi $R$ abel.
:::

::: exercise exr:prim-two-cosets {level=2}
Cho $G$ tác động bắc cầu lên $X$ với $|X| \ge 2$, cho $x \in X$, và cho $g \in G$ là một phần tử bất kỳ không giữ cố định $x$. Chứng minh rằng tác động là 2-bắc cầu khi và chỉ khi $G = G_x \cup G_x g G_x$.
:::

::: exercise exr:prim-derived {level=2}
Cho $G$ là một nhóm hoán vị nguyên thủy không abel. Chứng minh rằng nhóm con hoán tử $G'$ của nó bắc cầu. Chứng minh rằng điều kiện "không abel" là cần thiết. Suy ra rằng một nhóm nguyên thủy giải được và không abel có một nhóm con chuẩn tắc $N \ne 1$ với $N \le G'$ và có cấp bằng bậc của nhóm.
:::

::: exercise exr:prim-wreath-maximal {level=2}
Cho $m, k \ge 2$, và chia một tập $X$ gồm $mk$ điểm thành $k$ phần, mỗi phần $m$ điểm. Cho $W$ là nhóm gồm mọi hoán vị của $X$ hoán vị các phần. Sai khác cách đặt tên các điểm, đó là $S_m \wr S_k$. Chứng minh rằng các phần là những khối không tầm thường duy nhất của $W$, và rằng $W$ là một nhóm con tối đại của $S_{mk}$.
:::

::: exercise exr:prim-agl-two {level=2}
Cho $V = \mathbb{F}_2^n$ với $n \ge 2$. Chứng minh rằng $\mathrm{AGL}(V)$ là 3-bắc cầu trên $2^n$ vectơ. Với những $n$ nào thì nó là 4-bắc cầu?
:::

::: exercise exr:prim-s5-in-s6 {level=2}
Nhóm $S_5$ tác động bằng phép liên hợp lên các 5-nhóm con Sylow của nó.

1. Chứng minh rằng có sáu nhóm con như thế, và rằng tác động trung thành và bắc cầu. Vậy $S_6$ có một nhóm con bắc cầu đẳng cấu với $S_5$.
2. Một chuyển vị của $S_5$ có kiểu chu trình nào trên sáu nhóm con ấy?
3. Cho $M$ là một nhóm con bất kỳ của $S_6$ có cấp 120, chẳng hạn $\mathrm{PGL}_2(5)$. Cho $S_6$ tác động lên sáu lớp kề của $M$, và suy ra rằng $M \cong S_5$.
:::

::: exercise exr:prim-suborbit-two {level=2}
Cho $G$ là một nhóm hoán vị nguyên thủy bậc $n$ có một quỹ đạo con cỡ 2. Chứng minh rằng $n$ là một số nguyên tố lẻ và $G$ là nhóm nhị diện cấp $2n$. Hãy chọn $y$ trong quỹ đạo con đó của $G_x$, và trước hết chứng minh rằng $G_x \cap G_y$ chuẩn tắc trong $G_x$ và trong $G_y$.
:::

::: exercise exr:prim-rank-bound {level=2}
Cho $G$ là một nhóm hoán vị nguyên thủy có bậc $n$ và hạng $r$, với một quỹ đạo con cỡ $d > 1$. Chứng minh rằng
$$
n \le 1 + d + d^2 + \dots + d^{r - 1} .
$$
So sánh hai vế cho $S_5$ trên mười cặp và cho $D_7$ trên bảy điểm.
:::

::: exercise exr:prim-cycle-n-1 {level=2}
Một nhóm nguyên thủy bậc $n \ge 3$ chứa một chu trình có độ dài $n - 1$. Chứng minh rằng nó là 2-bắc cầu. Chứng minh rằng một 7-chu trình trong một nhóm nguyên thủy bậc 8 không buộc nhóm phải chứa $A_8$, và cho biết vì sao điều này không mâu thuẫn với @thm:prim-jordan-prime.
:::

::: exercise exr:prim-bochert {level=3}
Cho $G \le \operatorname{Sym}(X)$ nguyên thủy bậc $n$, và giả sử $G$ không chứa $\operatorname{Alt}(X)$, nhóm các hoán vị chẵn. Cho $Y$ là một tập có ít điểm nhất có thể sao cho $G_{(Y)} = 1$.

1. Cho $s$ và $t$ là các hoán vị sao cho có đúng một điểm bị cả hai di chuyển. Chứng minh rằng $sts^{-1}t^{-1}$ là một 3-chu trình.
2. Chứng minh rằng $|Y| \le n/2$. Nếu điều này sai, hãy tìm một phần tử $s \ne 1$ của $G$ chỉ di chuyển các điểm của $Y$, và một phần tử $t$ chỉ di chuyển một điểm trong số đó.
3. Suy ra rằng $|\operatorname{Sym}(X) : G| \ge \lfloor (n + 1)/2 \rfloor!$.
:::

::: exercise exr:prim-sharply-four {level=3}
Cho $G$ là một nhóm hoán vị 4-bắc cầu chính xác bậc $n$. Chứng minh rằng $G = S_5$ khi $n = 5$ và $G = A_6$ khi $n = 6$. Chứng minh rằng không có nhóm nào như thế khi $n = 7$. Cùng lập luận ấy nói gì về một nhóm 4-bắc cầu bậc 7 nói chung?
:::

::: exercise exr:prim-two-transitive-normal {level=3}
Cho $G$ là một nhóm hoán vị 2-bắc cầu bậc $n \ge 2$. Chứng minh rằng $G$ chỉ có một nhóm con chuẩn tắc tối tiểu $N$. Chứng minh rằng hoặc $N$ là nhóm abel sơ cấp và chính quy, hoặc $C_G(N) = 1$. Suy ra: nếu $n$ không phải là lũy thừa của một số nguyên tố, thì $G$ đẳng cấu với một nhóm con của $\operatorname{Aut}(N)$ chứa mọi tự đẳng cấu trong của $N$. Tìm $N$ cho hai nhóm bậc 6 là $S_6$ và $\mathrm{PGL}_2(5)$.
:::

::: exercise exr:prim-random-pairs {level=4 source=dixon1969 compute=true}
Chọn ngẫu nhiên hai hoán vị của 12 điểm, độc lập và có phân phối đều. Viết một chương trình quyết định xem chúng sinh ra $S_{12}$, $A_{12}$, một nhóm không bắc cầu, một nhóm không nguyên thủy hay một nhóm nguyên thủy khác. Chạy nó với nhiều cặp và ước lượng năm xác suất. Những nhóm bắc cầu không phải là nhóm khổng lồ có các cấp nào? Tính chính xác xác suất để được một nhóm bắc cầu, bằng một công thức truy hồi theo quỹ đạo của một điểm.
:::

::: exercise exr:prim-lean-two-transitive {level=2 lean=true}
Cho $G$ tác động lên một tập $X$ có ít nhất hai điểm, sao cho với hai cặp bất kỳ gồm các điểm khác nhau, có một phần tử của $G$ gửi cặp này tới cặp kia. Chứng minh trong Lean rằng tác động là nguyên thủy. Mathlib gọi một tác động nguyên thủy là `MulAction.IsPreprimitive`. Hãy dùng định nghĩa của khối, `MulAction.isBlock_iff_smul_eq_of_mem`.
:::

## Cùng trao đổi

- *Dạy lại.* Lấy mười hai lá bài và làm các cách tráo $r$ và $s$. Nhờ ai đó nêu tên hai lá bài và hai vị trí. Đưa các lá bài đến đó bằng phương pháp của @sec:prim-opening, và giải thích vì sao cách này luôn thành công.
- Tô màu các đỉnh, các cạnh hoặc các mặt của một hình lập phương sao cho mỗi phép quay của hình lập phương hoán vị các màu. Tác động nào trong ba tác động là nguyên thủy?
- Phép kiểm tra của @sec:prim-computing cho một chứng minh khi nó nói "có", và cho một xác suất khi nó nói "không". Ở đâu khác bạn cũng chấp nhận một câu trả lời như thế, và xác suất phải nhỏ đến mức nào?
- Dự án: Viết một chương trình tìm mọi hệ khối của một nhóm bắc cầu. Thử nó với các nhóm của hai cách tráo hoàn hảo cho các cỗ bài có $4, 6, 8, \dots, 24$ lá, và mô tả điều bạn thấy.
