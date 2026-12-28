---
title: "Bài tập"
source: content/A15-finite-group-theory/10-onan-scott/exercises.md
source_hash: "7d83bee3"
translator: agent
reviewed_by: ""
---

::: exercise exr:onan-natural-types {level=1}

1. $S_n$ trên $n$ điểm thuộc kiểu nào, với mỗi $n \ge 2$?
2. Chứng minh rằng $\mathrm{PGL}_2(7)$ trên 8 điểm của đường thẳng xạ ảnh thuộc kiểu hầu đơn. Hãy dùng việc $x \mapsto -x$ chỉ giữ cố định hai điểm.
:::

::: exercise exr:onan-two-minimal-sixty {level=1}
Chứng minh rằng nếu một nhóm nguyên thủy có hai nhóm con chuẩn tắc tối tiểu, thì nó tác động lên ít nhất 60 điểm. Có bao nhiêu nhóm như thế với bậc 60, sai khác một đẳng cấu hoán vị?
:::

::: exercise exr:onan-cube-degree {level=1}
Cho $H$ là một nhóm nguyên thủy bậc $m$ và cấp $h$ không chính quy. Tìm bậc của $H \wr S_3$ với tác động tích, cấp của nó, và cấp của nhóm con ổn định của một điểm. Bậc nhỏ nhất xuất hiện theo cách này là bao nhiêu?
:::

::: exercise exr:onan-solvable {level=1}
Từ @thm:onan-scott, hãy suy ra rằng một nhóm nguyên thủy giải được thuộc kiểu afin. Sau đó tìm cấp lớn nhất của một nhóm nguyên thủy giải được bậc 4 và bậc 7.
:::

::: exercise exr:onan-goursat-count {level=2}
Dùng @lem:onan-goursat để đếm các nhóm con của $S_3 \times S_3$. Bao nhiêu nhóm trong số đó là tích trực tiếp con của $S_3$ và $S_3$?
:::

::: exercise exr:onan-normal-products {level=2}
Cho $N = T_1 \times \dots \times T_k$ với các nhóm đơn không abel $T_i$, không nhất thiết đẳng cấu với nhau. Chứng minh rằng mỗi nhóm con chuẩn tắc của $N$ là tích của một số nhóm trong các nhóm $T_i$. Với $(\mathbb{Z}/p)^2$, chứng minh hỏng ở chỗ nào?
:::

::: exercise exr:onan-lattice-graph {level=2}
Cho $m \ge 2$. Chứng minh rằng $S_m \wr S_2$ có hạng 3 trên $m^2$ điểm của tác động tích. Hãy mô tả hai đồ thị quỹ đạo ngoài đường chéo. Sau đó dùng @thm:prim-higman để tìm xem với những $m$ nào nhóm là nguyên thủy.
:::

::: exercise exr:onan-cube-corners {level=2}
Cho $S_2 \wr S_3$ tác động lên 8 đỉnh của một hình lập phương bằng tác động tích. Tìm mọi hệ khối.
:::

::: exercise exr:onan-two-transitive {level=2}
Chứng minh rằng một nhóm 2-bắc cầu thuộc kiểu afin hoặc kiểu hầu đơn.
:::

::: exercise exr:onan-squarefree {level=2}
Cho $n > 1$ là một số không có ước chính phương. Chứng minh rằng một nhóm nguyên thủy bậc $n$ thuộc kiểu hầu đơn, hoặc $n$ là một số nguyên tố và nhóm thuộc kiểu afin.
:::

::: exercise exr:onan-degree-two-p {level=2}
Cho $p$ là một số nguyên tố lẻ. Chứng minh rằng một nhóm nguyên thủy bậc $2p$ không giải được và đế của nó là một nhóm đơn không abel. Điều này có đúng với $p = 2$ không?
:::

::: exercise exr:onan-diagonal-stabilizer {level=2}
Cho $W = W(T, k)$, và cho $x = [1, \dots, 1]$. Theo @prop:onan-normalizer, $W_x \cong \operatorname{Aut}(T) \times S_k$.

1. Cho $k = 2$, và đồng nhất $X$ với $T$. Chứng minh rằng $u, v \in T$ nằm trong cùng một quỹ đạo của $W_x$ khi và chỉ khi $v = a(u)$ hoặc $v = a(u^{-1})$ với một $a \in \operatorname{Aut}(T)$ nào đó.
2. Tìm hạng của $W(A_5, 2)$ và của $W(A_6, 2)$.
3. Tìm $|W(A_5, 3)|$ và cấp của nhóm con ổn định của một điểm.
:::

::: exercise exr:onan-socle-five {level=3}
Tìm mọi nhóm nguyên thủy có đế $A_5 \times A_5$, sai khác một đẳng cấu hoán vị. Có bao nhiêu nhóm với mỗi bậc?
:::

::: exercise exr:onan-cyclic-regular {level=3}

1. Cho $|Y| = m \ge 3$ và $l \ge 2$. Chứng minh rằng không phần tử nào của $\operatorname{Sym}(Y) \wr S_l$ với tác động tích là một chu trình duy nhất có độ dài $m^l$.
2. Chứng minh rằng nếu một nhóm nguyên thủy có một nhóm con cyclic chính quy, thì nhóm nguyên thủy đó không thuộc kiểu tích và cũng không thuộc kiểu tích vòng hoa xoắn.
3. Thừa nhận định lý của Burnside và Schur: nếu một nhóm nguyên thủy có một nhóm con cyclic chính quy, thì nó là 2-bắc cầu, hoặc bậc của nó là một số nguyên tố [@evdokimov2005]. Chứng minh rằng nếu một nhóm nguyên thủy có một nhóm con cyclic chính quy, thì nó thuộc kiểu afin hoặc kiểu hầu đơn.
:::

::: exercise exr:onan-trivial-twist {level=3}
Cho $T$ là một nhóm đơn không abel, $L \le K$ và $k = |K : L|$. Cho $\varphi \colon L \to \operatorname{Aut}(T)$ là đồng cấu tầm thường.

1. Chứng minh rằng nhóm cơ sở là $T^k$, và rằng $K$ tác động lên nó bằng cách hoán vị các tọa độ giống như nó hoán vị các lớp kề của $L$.
2. Chứng minh rằng $T \wr_\varphi K$ không nguyên thủy trên các lớp kề của $K$.
:::

::: exercise exr:onan-agl-maximal {level=3}
Chứng minh rằng $\mathrm{AGL}_3(2)$, xem như một nhóm các hoán vị của 8 vectơ của $\mathbb{F}_2^3$, nằm trong $A_8$. Sau đó chứng minh rằng nó là một nhóm con tối đại của $A_8$. Nó có tối đại trong $S_8$ không?
:::

::: exercise exr:onan-random-pairs {level=4 compute=true}
Viết một chương trình cho nhiệm vụ sau. Đầu vào là một cặp hoán vị của $n$ điểm, $5 \le n \le 12$. Đầu ra là danh sách các nhóm nguyên thủy bậc $n$, sai khác phép liên hợp, có một liên hợp chứa cả hai hoán vị. Với mỗi nhóm, chương trình cho biết kiểu của nó. Với các cặp ngẫu nhiên, mỗi nhóm nguyên thủy bậc 8 khác $A_8$ và $S_8$ xuất hiện thường xuyên đến đâu?
:::

::: exercise exr:onan-lean-goursat {level=2 lean=true}
Cho $A$ và $B$ là các nhóm đơn, và cho $D$ là một nhóm con của $A \times B$ có phép chiếu lên $A$ và phép chiếu lên $B$ đều là toàn ánh.

1. Chứng minh rằng $D = A \times B$, hoặc $D$ là đồ thị của một đẳng cấu $A \to B$.
2. Chứng minh điều này trong Lean với Mathlib. Các nhóm $A_0$ và $B_0$ của @lem:onan-goursat là `Subgroup.goursatFst` và `Subgroup.goursatSnd`.
:::
