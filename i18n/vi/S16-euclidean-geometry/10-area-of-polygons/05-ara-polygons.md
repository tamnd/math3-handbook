---
title: "Diện tích của một đa giác bất kỳ"
source: content/S16-euclidean-geometry/10-area-of-polygons/05-ara-polygons.md
source_hash: "6ee15a0d"
translator: agent
reviewed_by: ""
---

Mọi đa giác đều có thể cắt thành các tam giác, và diện tích của nó là tổng diện tích các tam giác đó. Với một đa giác lồi, việc cắt rất dễ. Với một đa giác có chỗ lõm, việc đó cần một lập luận.

## Đa giác lồi

::: proposition prop:ara-convex (Diện tích của một đa giác lồi)
Cho $A_1 A_2 \dots A_n$ là một đa giác lồi. Các đường chéo kẻ từ $A_1$ cắt nó thành các tam giác $A_1 A_2 A_3$, $A_1 A_3 A_4$, $\dots$, $A_1 A_{n-1} A_n$ không chồng lên nhau (@fig:ara-polygon (a)), và diện tích của nó là tổng diện tích các tam giác này.
:::

::: proof
@sec:pll-polygons đã chỉ ra rằng mỗi đỉnh $A_k$ với $3 \le k \le n - 1$ nằm trong góc $\angle A_2 A_1 A_n$, và các tia $A_1 A_3, \dots, A_1 A_{n-1}$ nối tiếp nhau theo thứ tự. Vậy các tam giác nằm trong các góc tạo bởi hai tia liên tiếp, các góc này không có điểm trong chung, và các tam giác lấp đầy đa giác. Tiên đề 7 (c) cộng diện tích của chúng lại.
:::

::: figure fig:ara-polygon {fig=s16-ara-polygon width=0.8}
(a) Các đường chéo kẻ từ một đỉnh cắt một lục giác lồi thành 4 tam giác. (b) Một đa giác có chỗ lõm, được cắt thành các tam giác bằng các đường chéo nằm bên trong nó.
:::

Còn một cách thứ hai. Nếu nối một điểm $O$ nằm trong đa giác lồi với tất cả các đỉnh thì đa giác được cắt thành $n$ tam giác $O A_1 A_2$, $O A_2 A_3$, $\dots$, $O A_n A_1$, mỗi tam giác ứng với một cạnh. Cách cắt này cho một công thức ngắn khi $O$ cách đều tất cả các cạnh.

::: proposition prop:ara-inradius (Một điểm cách đều tất cả các cạnh)
Nếu một điểm $O$ nằm trong một đa giác lồi có cùng khoảng cách $r$ đến các đường thẳng chứa tất cả các cạnh, và đa giác có chu vi $p$, thì diện tích của nó là $\tfrac12 p r$.
:::

::: proof
Mỗi tam giác $O A_k A_{k+1}$ có đáy $A_k A_{k+1}$ và chiều cao $r$. Cộng các diện tích $\tfrac12 \cdot A_k A_{k+1} \cdot r$ theo tất cả các cạnh. Tổng các đáy là $p$.
:::

Chương 9 chỉ ra rằng mọi tam giác đều có một điểm như vậy, là tâm đường tròn nội tiếp của nó (@thm:ctr-incentre), và với một tam giác, công thức là $\operatorname{area}(ABC) = rs$ với nửa chu vi $s$ (@sec:ctr-incentre). Mọi đa giác đều cũng có một điểm như vậy, là tâm của nó. Với một hình vuông có cạnh $a$, tâm có $r = \tfrac12 a$, và công thức cho $\tfrac12 \cdot 4a \cdot \tfrac12 a = a^2$.

## Đa giác có chỗ lõm

::: remark rem:ara-diagonal (Mọi đa giác đều có thể cắt thành các tam giác)
Sau đây là phác thảo chứng minh rằng mọi đa giác có các cạnh không cắt nhau đều có thể cắt thành các tam giác bằng các đường chéo nằm bên trong nó. Chỉ cần tìm một đường chéo như vậy là đủ, vì một đường chéo nằm bên trong đa giác cắt nó thành hai đa giác có ít đỉnh hơn, và ta có thể lặp lại. Lấy một đỉnh $V$ mà tại đó góc trong nhỏ hơn $180^\circ$; đỉnh thấp nhất trong hình vẽ là được. Gọi $U$ và $W$ là hai đỉnh kề với nó. Nếu không có đỉnh nào khác nằm trong tam giác $UVW$ thì $UW$ là một đường chéo nằm bên trong đa giác. Nếu có, lấy đỉnh xa đường thẳng $UW$ nhất, chẳng hạn $X$. Khi đó $VX$ là một đường chéo nằm bên trong đa giác. Theo cách này, một đa giác có $n$ đỉnh được cắt thành $n - 2$ tam giác, như ở @fig:ara-polygon (b). Năm 1975, Gary Meisters đưa ra một chứng minh có liên quan: mọi đa giác như vậy có ít nhất bốn đỉnh đều có một “tai”, là một đỉnh mà hai đỉnh kề của nó có thể nối bằng một đường chéo nằm bên trong đa giác [@meisters1975].
:::

Vậy mọi đa giác đều có diện tích, và ta có thể tính nó từ một cách cắt thành tam giác bất kỳ. Trong thực hành, một mẹo khác thường nhanh hơn: đặt đa giác vào một hình chữ nhật rồi bỏ đi các mảnh nằm ngoài đa giác.

::: example ex:ara-coordinates (Một đa giác trên lưới ô vuông)
Ngũ giác có các đỉnh $(1, 0)$, $(5, 1)$, $(6, 4)$, $(3, 6)$ và $(0, 3)$, tính bằng xentimét, nằm trong hình vuông có các góc $(0, 0)$ và $(6, 6)$, có diện tích 36 (@fig:ara-coordinates). Phần hình vuông nằm ngoài ngũ giác chia thành sáu mảnh dọc theo các đường lưới. Tại góc $(0, 0)$ có một tam giác vuông với các cạnh góc vuông $1$ và $3$. Cạnh đỉnh $(5, 1)$ có các tam giác vuông với các cạnh góc vuông $4$ và $1$ và với các cạnh góc vuông $1$ và $3$, cùng hình vuông đơn vị nằm giữa chúng. Tại $(6, 6)$ có một tam giác vuông với các cạnh góc vuông $2$ và $3$, và tại $(0, 6)$ có một tam giác vuông với các cạnh góc vuông $3$ và $3$. Tổng diện tích của chúng là $1.5 + 2 + 1.5 + 1 + 3 + 4.5 = 13.5$. Theo @prop:ara-parts, ngũ giác có diện tích $36 - 13.5 = 22.5$ cm².
:::

::: figure fig:ara-coordinates {fig=s16-ara-coordinates width=0.42}
Ngũ giác trong hình vuông có cạnh 6. Sáu mảnh tô đậm nằm ngoài ngũ giác có diện tích 13.5, nên ngũ giác có diện tích $36 - 13.5 = 22.5$.
:::

::: remark rem:ara-safe (Tiên đề 7 có an toàn không?)
@sec:ara-axioms đã hỏi liệu hai cách cắt một miền có thể cho hai tổng khác nhau không. Nếu có thể, sẽ không tồn tại hàm diện tích nào, và Tiên đề 7 sẽ mâu thuẫn với Tiên đề 1 đến Tiên đề 6. Điều đó không xảy ra. David Hilbert đã chứng minh trong cuốn *Cơ sở của hình học* rằng tổng các giá trị $\tfrac12 \cdot \text{đáy} \cdot \text{chiều cao}$ theo các tam giác của một cách cắt là như nhau với mọi cách cắt một đa giác thành các tam giác [@hilbert1902]. Với tọa độ, có một công thức cho diện tích trực tiếp từ các đỉnh, và @exr:ara-shoelace chứng minh công thức đó cho một tam giác. Vậy ta có thể tin vào tiên đề: nó mô tả một số thật sự tồn tại.
:::

::: check chk:ara-polygons
1. Các đường chéo kẻ từ một đỉnh cắt một bát giác lồi thành bao nhiêu tam giác?
2. Một đa giác lồi có chu vi 30 cm, và một điểm nằm trong nó cách mỗi cạnh 4 cm. Diện tích của nó bằng bao nhiêu?
3. Tìm diện tích của tứ giác có các đỉnh $(0, 0)$, $(4, 0)$, $(4, 3)$ và $(1, 4)$.
:::
