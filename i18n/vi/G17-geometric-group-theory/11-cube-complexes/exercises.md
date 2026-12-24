---
title: "Bài tập"
source: content/G17-geometric-group-theory/11-cube-complexes/exercises.md
source_hash: "8da37394"
translator: agent
reviewed_by: ""
---

::: exercise exr:spcc-triangle {level=1}
Mô tả $A_\Gamma$ và $S_\Gamma$ nếu $\Gamma$ là một tam giác, và nếu $\Gamma$ gồm ba đỉnh không có cạnh nào. Tính $\chi(S_\Gamma)$ trong cả hai trường hợp.
:::

::: exercise exr:spcc-euler {level=1}
Cho $\Gamma$ là một chu trình có năm đỉnh. Tính đặc trưng Euler của $S_\Gamma$ và số $m$ lớn nhất với $\mathbb{Z}^m \leq A_\Gamma$.
:::

::: exercise exr:spcc-reduce {level=1}
Cho $\Gamma$ là đường đi $a, b, c, d$. Tìm một từ rút gọn cho mỗi từ $b\,a\,c\,a^{-1}b^{-1}c^{-1}$, $c\,a\,b\,d\,a^{-1}c^{-1}$ và $d\,a\,c\,b\,c^{-1}a^{-1}d^{-1}$. Từ nào trong số đó liên hợp với một từ có một chữ cái?
:::

::: exercise exr:spcc-corner {level=1}
Tìm phức liên kết của một góc trong khối lập phương đặc $[0, 1]^3$, trong bề mặt của nó, và trong hợp của ba mặt của nó tại một góc, với chính góc đó. Những phức liên kết nào là phức cờ?
:::

::: exercise exr:spcc-abelian {level=2}
Chứng tỏ rằng $A_\Gamma$ là abel khi và chỉ khi hai đỉnh bất kỳ của $\Gamma$ được nối với nhau.
:::

::: exercise exr:spcc-abelianization {level=2}
Chứng tỏ rằng abel hóa của $A_\Gamma$ là $\mathbb{Z}^{|V|}$. Vậy các nhóm đẳng cấu $A_\Gamma$, $A_{\Gamma'}$ có các đồ thị với cùng số đỉnh. Cũng chứng tỏ rằng mỗi nhóm $A_\Gamma$ không tầm thường có một toàn cấu lên $\mathbb{Z}$.
:::

::: exercise exr:spcc-centre {level=2}
Chứng tỏ rằng tâm của $A_\Gamma$ được sinh bởi các đỉnh được nối với mọi đỉnh khác. Với một phần tử $g$ thuộc tâm và một đỉnh $u$, hãy so sánh các từ $u^kw$ và $w\,u^k$, trong đó $w$ là một từ rút gọn của $g$ và $k$ lớn.
:::

::: exercise exr:spcc-tree {level=2}
Chứng tỏ rằng trong một cây hữu hạn, mỗi siêu phẳng là một điểm. Cho $X$ là một phức lập phương đơn liên trong đó mỗi siêu phẳng là một điểm. Chứng tỏ rằng $X$ là một cây.
:::

::: exercise exr:spcc-powers {level=3}
Cho $u$ và $v$ là hai đỉnh của $\Gamma$ không được nối với nhau, và cho $m, n \geq 1$. Chứng tỏ rằng $u^m$ và $v^n$ sinh ra một nhóm tự do $H$ hạng $2$, và rằng $H$ tách được trong $A_\Gamma$. Với những $m, n$ nào thì $H$ có chỉ số hữu hạn trong $\langle u, v \rangle$?
:::

::: exercise exr:spcc-free-product {level=3}
Chứng tỏ rằng $A_\Gamma$ là một tích tự do của hai nhóm không tầm thường khi và chỉ khi $\Gamma$ không liên thông. Với một đồ thị liên thông $\Gamma$ có một cạnh, hãy xét các mặt phẳng $g\langle u, v \rangle$ trong đồ thị Cayley, trong đó $uv$ là một cạnh, và đếm số đầu.
:::

::: exercise exr:spcc-retract {level=3}
Cho $G$ là hữu hạn thặng dư, cho $H \leq G$, và cho $\rho \colon G \to H$ là một đồng cấu với $\rho(h) = h$ với mọi $h \in H$. Chứng tỏ rằng $H$ tách được. Suy ra rằng $A_\Delta$ tách được trong $A_\Gamma$ với mỗi đồ thị con cảm sinh $\Delta$.
:::

::: exercise exr:spcc-coxeter {level=4 source=davisjanuszkiewicz2000}
Một nhóm Coxeter vuông góc được cho bởi các phần tử sinh cấp $2$ và các hệ thức nói rằng một số cặp phần tử sinh giao hoán với nhau. Chứng tỏ rằng $A_\Gamma$ đẳng cấu với một nhóm con có chỉ số hữu hạn trong một nhóm Coxeter vuông góc. Hãy dùng các tự đẳng cấu của $A_\Gamma$ biến một đỉnh thành nghịch đảo của nó.
:::

::: exercise exr:spcc-least-index {level=2 compute=true}
Cho $H = \langle a^2, b \rangle \leq F_2$. Với mỗi từ rút gọn $w$ có không quá $5$ chữ cái và không thuộc $H$, tìm chỉ số nhỏ nhất của một nhóm con $K \geq H$ với $w \notin K$. Mỗi chỉ số xuất hiện bao nhiêu lần?
:::

::: exercise exr:spcc-lean-extend {level=2 lean=true}
Chứng minh trong Lean: một ánh xạ đơn ánh từ một phần của một kiểu hữu hạn vào kiểu này mở rộng được thành một hoán vị. Đây là @thm:spcc-completion cho một chữ cái.
:::

## Cùng trao đổi

1. Một nhóm bạn đứng thành một hàng, và hai người đứng cạnh nhau có thể đổi chỗ khi và chỉ khi họ quen nhau. Điều này liên quan gì đến một dạng chuẩn tắc?
2. Bản đồ của một thành phố chỉ vẽ một số đường phố của nó. Làm thế nào để thêm các đường phố sao cho mọi ngã tư trông giống nhau, và vì sao điều này giúp chứng tỏ rằng hai chuyến đi kết thúc ở hai nơi khác nhau?
