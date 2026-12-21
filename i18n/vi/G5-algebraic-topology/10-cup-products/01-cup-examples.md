---
title: "Một vành mịn hơn các nhóm"
source: content/G5-algebraic-topology/10-cup-products/01-cup-examples.md
source_hash: "7c966894"
translator: agent
reviewed_by: ""
---

Các đối xích là những hàm, và các hàm thì nhân được với nhau. Mục này đưa ra hai không gian có cùng các nhóm mà phép nhân phân biệt được.

## Hai không gian có cùng các nhóm

Cho $T^2 = S^1 \times S^1$ là mặt xuyến và cho $W = S^1 \vee S^1 \vee S^2$ là tổng nêm của hai đường tròn và một mặt cầu (@fig:cup-opening). Cả hai đều là phức CW với một ô $0$ chiều, hai ô $1$ chiều và một ô $2$ chiều. Mặt xuyến là hình vuông với từ $a b a^{-1} b^{-1}$, và ô $2$ chiều của nó chạy dọc theo $a$ và $b$ mỗi chiều một lần. Trong $W$, ô $2$ chiều được dán bằng ánh xạ hằng vào điểm gốc.

Trong cả hai phức, mọi ánh xạ biên tế bào đều bằng $0$. Với mặt xuyến, @prop:cell-surfaces cho $d_2 = 0$, vì mỗi chữ cái xuất hiện một lần với mỗi dấu. Với $W$, ánh xạ dán của ô $2$ chiều là ánh xạ hằng, nên bậc của nó trên mỗi đường tròn bằng $0$. Các ô $1$ chiều là các vòng, nên $d_1 = 0$ trong cả hai. Do đó
$$ H_0 \cong \mathbb{Z} , \qquad H_1 \cong \mathbb{Z}^2 , \qquad H_2 \cong \mathbb{Z} $$
với cả hai không gian, và $H_n = 0$ với $n \ge 3$. Các nhóm này là tự do, nên @prop:coh-free-case cho cùng các nhóm đối đồng điều $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ với cả hai.

Nhóm cơ bản phân biệt được chúng. Nhóm $\pi_1(T^2) \cong \mathbb{Z}^2$ là abel (@cor:fgrp-torus). Nhóm $\pi_1(W)$ là tự do trên hai phần tử sinh, theo @prop:svk-wedge và tính đơn liên của $S^2$. Một nhóm tự do hạng $2$ không abel, nên hai không gian này không tương đương đồng luân.

## Các hàm nhân với nhau

Một đối xích bậc $0$ trên $X$ với giá trị trong một vành $R$ là một hàm từ các điểm của $X$ vào $R$, và hai hàm như vậy có tích theo từng điểm. Một đối xích bậc $1$ là một hàm trên các đường, tức các đơn hình kỳ dị $1$ chiều. Để nhân hai đối xích như vậy ta cần một đối xích bậc $2$, tức một hàm trên các đơn hình kỳ dị $2$ chiều. Một đơn hình $2$ chiều $\sigma$ có các đỉnh $v_0$, $v_1$, $v_2$ theo thứ tự. Cạnh $[v_0, v_1]$ của nó đến trước và cạnh $[v_1, v_2]$ của nó đến sau. Quy tắc của Mục 10.2 nhân giá trị của $\varphi$ trên cạnh thứ nhất với giá trị của $\psi$ trên cạnh thứ hai.

Trên mặt xuyến, tích này có một hình ảnh. Cho $A'$ và $B'$ là đường cong đóng thẳng đứng và đường cong đóng nằm ngang của @fig:cup-torus-delta. Đối chu trình $\alpha$ đếm có dấu số lần một đường cắt qua $A'$, và $\beta$ đếm số lần cắt qua $B'$. Mục 10.3 chứng tỏ rằng $\alpha \smile \beta$ có giá trị $\pm 1$ trên mặt xuyến, chính là số điểm mà $A'$ gặp $B'$.

Trong $W$, mọi tích của hai lớp bậc $1$ đều bằng $0$, như Mục 10.3 chứng minh. Vậy các tích phân biệt được hai không gian này.

::: check chk:cup-examples
1. Hãy viết các phức xích tế bào của $T^2$ và $W$, và kiểm tra các nhóm ở trên.
2. Hãy chứng tỏ rằng mặt $M_2$ giống $2$ và tổng nêm của bốn đường tròn và một mặt cầu có cùng các nhóm đồng điều.
3. Cho $\varphi$ và $\psi$ là các đối xích bậc $0$, tức các hàm trên các điểm. Hãy chứng tỏ rằng quy tắc của mục này, với $p = q = 0$, cho tích theo từng điểm.
:::
