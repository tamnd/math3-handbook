---
title: "Bài tập"
source: content/G17-geometric-group-theory/01-cayley-graphs/exercises.md
source_hash: "07118b11"
translator: agent
reviewed_by: ""
---

::: exercise exr:wmet-two-five {level=1}
Liệt kê các phần tử của hình cầu bán kính $2$ quanh $0$ trong $\mathbb{Z}$ với các phần tử sinh $2$ và $5$. Số $1$ có nằm trong đó không?
:::

::: exercise exr:wmet-plane-sphere {level=1}
Chứng minh rằng $\mathbb{Z}^2$ có $4n$ phần tử có độ dài $n \ge 1$ với các phần tử sinh $(1, 0)$ và $(0, 1)$. Nếu thêm phần tử sinh $(1, 1)$ thì có bao nhiêu phần tử như vậy? Vẽ hình cầu bán kính $2$ cho cả hai trường hợp.
:::

::: exercise exr:wmet-six {level=1}
Vẽ đồ thị Cayley đơn của $\mathbb{Z}/2 \times \mathbb{Z}/3$ với các phần tử sinh $(1, 0), (0, 1)$, và với phần tử sinh duy nhất $(1, 1)$.
:::

::: exercise exr:wmet-loop-eight {level=1}
Tìm một từ rút gọn có độ dài $8$ theo $x$ và $y$ mà bằng $1$ trong $\mathbb{Z}^2$ và có diện tích $4$ trong $\langle x, y \mid [x, y] \rangle$.
:::

::: exercise exr:wmet-triangle-tree {level=2}
Cho $G = \mathbb{Z}/2 * \mathbb{Z}/3$, với các phần tử sinh $c$ có cấp $2$ và $u$ có cấp $3$. Chứng minh rằng đồ thị Cayley đơn với $S = \{ c, u \}$ gồm các tam giác rời nhau, một tam giác cho mỗi lớp kề $g\langle u \rangle$, được nối với nhau bởi các cạnh đơn. Chứng minh rằng đồ thị trở thành một cây nếu bạn co mỗi tam giác thành một điểm.
:::

::: exercise exr:wmet-more-isometries {level=2}
Tìm một phép đẳng cự của $\mathbb{Z}$ với mêtric từ của $\{ 1 \}$ mà cố định $0$ và khác ánh xạ đồng nhất. Suy ra rằng không phải mọi phép đẳng cự của một mêtric từ đều là một phép nhân bên trái. Tất cả các phép đẳng cự của $\mathbb{Z}$ là những ánh xạ nào?
:::

::: exercise exr:wmet-heisenberg-plane {level=2}
Trong $H(\mathbb{Z})$, chứng minh rằng $\langle x \rangle$ không méo, và $\langle x, z \rangle \cong \mathbb{Z}^2$ bị méo.
:::

::: exercise exr:wmet-rationals {level=2}
Chứng minh rằng nhóm $\mathbb{Q}$ với phép cộng không hữu hạn thặng dư, nhưng nó là nhóm Hopfian. Vì sao điều này không mâu thuẫn với @thm:wmet-malcev?
:::

::: exercise exr:wmet-finite-dehn {level=3}
Cho $G$ là một nhóm hữu hạn. Chứng minh rằng hàm Dehn của mỗi phép trình bày hữu hạn của $G$ thỏa $\delta(n) \le Cn$ với một hằng số $C$ và mọi $n$.
:::

::: exercise exr:wmet-extension {level=3}
Cho $N$ là một nhóm con chuẩn tắc của $G$ sao cho $N$ và $G/N$ có trình bày hữu hạn. Chứng minh rằng $G$ có trình bày hữu hạn. Dùng @thm:wmet-finite-index và @lem:wmet-finitely-many để suy ra: nếu một nhóm con có chỉ số hữu hạn trong $G$ có trình bày hữu hạn thì $G$ cũng vậy.
:::

::: exercise exr:wmet-simple-group {level=3}
Chứng minh rằng một nhóm đơn có trình bày hữu hạn có bài toán từ giải được.
:::

::: exercise exr:wmet-automorphisms {level=4 source=baumslag1963}
Cho $G$ là một nhóm hữu hạn sinh và hữu hạn thặng dư. Chứng minh rằng nhóm $\operatorname{Aut}(G)$ các tự đẳng cấu của nó là hữu hạn thặng dư.
:::

::: exercise exr:wmet-heisenberg-spheres {level=2 compute=true}
Tính số phần tử có độ dài $0, 1, \dots, 9$ trong $H(\mathbb{Z})$ với các phần tử sinh $x, y$, và với các phần tử sinh $x, y, z$. Hai danh sách này so với nhau như thế nào?
:::

::: exercise exr:wmet-lean-heisenberg {level=2 lean=true}
Viết các ma trận $X$ và $Y$ của @sec:wmet-dehn trong Lean, và chứng minh rằng $X^nY^m = Z^{nm}Y^mX^n$ với mọi số tự nhiên $n$ và $m$. Kết luận rằng $X^nY^mX^{-n}Y^{-m} = Z^{nm}$.
:::

## Cùng trao đổi

1. Một người bạn nói: “Đồ thị Cayley chỉ là một bức tranh của bảng nhân.” Bạn thấy được những điều nào của chương này trong đồ thị, mà khó thấy trong bảng?
2. Một bản đồ thành phố với các khoảng cách dọc theo các con phố là một không gian mêtric gợi đến một mêtric từ. Điều gì đóng vai trò của các phần tử sinh? Ta mất điều gì nếu một số con phố là đường một chiều?
3. Để chứng tỏ rằng một từ bằng $1$, bạn có thể đưa ra một chứng minh, tức là một danh sách các từ quan hệ. Để chứng tỏ rằng nó khác $1$, bạn có thể đưa ra một thương hữu hạn. Trong hai cách, người khác kiểm tra cách nào dễ hơn?
