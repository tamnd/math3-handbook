---
title: "Bài tập"
source: content/G17-geometric-group-theory/07-amenability/exercises.md
source_hash: "95cc6958"
translator: agent
reviewed_by: ""
---

::: exercise exr:amen-cube {level=1}
Cho $F$ là hình lập phương gồm các điểm $(p, q, r) \in \mathbb{Z}^3$ với $0 \leq p, q, r < n$. Tính $|\partial F| / |F|$ đối với sáu phần tử sinh thông thường.
:::

::: exercise exr:amen-product {level=1}
Chứng tỏ rằng $F_2 \times \mathbb{Z}$ không amenable, mặc dù nó có một nhóm con chuẩn tắc $\mathbb{Z}$ là amenable.
:::

::: exercise exr:amen-tree-balls {level=1}
Tính $|\partial F| / |F|$ với hình cầu $F = B(r)$ trong $F_2$, và tìm giới hạn khi $r \to \infty$.
:::

::: exercise exr:amen-squares {level=1}
Chứng tỏ rằng mỗi độ đo cộng tính hữu hạn bất biến trên $\mathbb{Z}$ cho tập $Q = \{ 0, 1, 4, 9, \dots \}$ các số chính phương độ đo $0$.
:::

::: exercise exr:amen-two-normal {level=2}
Cho $M$ và $N$ là các nhóm con chuẩn tắc amenable của $G$. Chứng tỏ rằng $MN$ là amenable.
:::

::: exercise exr:amen-return-integers {level=2}
Cho $S = \{ 1, -1 \}$ trong $\mathbb{Z}$. Gọi $p_{2n}(1)$ là xác suất trở về $0$ sau $2n$ bước. Chứng tỏ rằng $\sqrt{\pi n} \, p_{2n}(1) \to 1$. Chuẩn $\|A\|$ bằng bao nhiêu?
:::

::: exercise exr:amen-sl2 {level=2}
Chứng tỏ rằng $SL(2, \mathbb{Z})$ không amenable, trước hết bằng @ex:hypg-sanov. Sau đó đưa ra một chứng minh không dùng nhóm tự do. Chuyển một độ đo bất biến sang quỹ đạo của vectơ $(1, 0)$, và dùng hai tập $|x| > |y|$ và $|x| < |y|$ của mặt phẳng.
:::

::: exercise exr:amen-finite-normal {level=2}
Cho $N$ là một nhóm con chuẩn tắc hữu hạn của $G$. Chứng tỏ rằng $G$ là amenable khi và chỉ khi $G/N$ là amenable. Đừng giả thiết rằng $G$ hữu hạn sinh.
:::

::: exercise exr:amen-solvable-sets {level=3}
Viết các phần tử của $BS(1, 2)$ thành các ánh xạ $u \mapsto 2^ku + d$ với $k \in \mathbb{Z}$ và $d \in \mathbb{Z}[\frac12]$. Các phần tử sinh là $a \colon u \mapsto u + 1$ và $t \colon u \mapsto 2u$ cùng với nghịch đảo của chúng. Tìm các tập hữu hạn $F_n$ với $|\partial F_n| / |F_n| \leq \frac4n$, và tính chính xác tỉ số.
:::

::: exercise exr:amen-compact {level=3}
Một nhóm amenable $G$ tác động bằng các phép đồng phôi lên một không gian mêtric compact khác rỗng $X$. Chứng tỏ rằng có một độ đo xác suất Borel $\nu$ trên $X$ sao cho $\nu(gE) = \nu(E)$ với mọi $g \in G$ và mọi tập Borel $E$. Xét tác động của $F_2$ lên không gian các từ rút gọn vô hạn của nó (nhân từ bên trái rồi rút gọn). Chứng tỏ rằng tác động này không bảo toàn độ đo xác suất nào.
:::

::: exercise exr:amen-four-pieces {level=3}
Chứng tỏ rằng một phân tích nghịch lý có ít nhất bốn mảnh. Chứng tỏ rằng một nhóm có một phân tích nghịch lý với đúng bốn mảnh thì chứa một nhóm tự do hạng $2$.
:::

::: exercise exr:amen-chou {level=4 source=chou1980}
Cho $G$ là một nhóm amenable sơ cấp hữu hạn sinh mà mỗi phần tử có cấp hữu hạn. Chứng tỏ rằng $G$ hữu hạn. Suy ra rằng nhóm Grigorchuk $\mathfrak{G}$ là amenable nhưng không amenable sơ cấp.
:::

::: exercise exr:amen-ball-norms {level=2 compute=true}
Tính các số $\lambda_R$ của @prop:amen-finite-bounds với $R \leq 10$, cho nhóm Heisenberg với $x^{\pm 1}, y^{\pm 1}$ và cho $F_2$. Chứng tỏ rằng với $F_2$, chỉ cần xét các hàm của $|x|$, nên một ma trận có $R + 1$ hàng cho $\lambda_R$. Các số này tiến gần đến $\|A\|$ nhanh như thế nào?
:::

::: exercise exr:amen-lean-gap {level=2 lean=true}
Với $F_2$, bất đẳng thức thứ nhất của @eq:amen-cheeger nói rằng $\frac18 \leq 1 - \frac{\sqrt3}{2}$. Chứng minh điều này trong Lean.
:::

## Cùng trao đổi

1. Dùng các đồng xu để giải thích vì sao một hình vuông lớn của lưới phẳng thì nghèo còn cây thì giàu.
2. Một người bạn nói rằng một nhóm có tăng trưởng theo hàm mũ không thể là amenable, vì các hình cầu của nó có biên lớn. Điều này sai ở đâu?
