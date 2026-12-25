---
title: "Bài tập"
source: content/D5-coding-theory/11-assmus-mattson/exercises.md
source_hash: "fff185a0"
translator: agent
reviewed_by: ""
---

::: exercise exr:asm-eight {level=1}
Mã Hamming mở rộng $[8, 4, 4]$ có 14 từ trọng số 4. Không dùng các định lý của chương này, hãy chứng minh rằng giá của chúng tạo thành một thiết kế $3$-$(8, 4, 1)$.
:::

::: exercise exr:asm-lambda-two {level=1}
Hãy tính $\lambda_2$, $\lambda_1$ và $b$ của một $S(3, 4, 8)$. Có bao nhiêu khối không chứa điểm nào trong hai điểm cho trước?
:::

::: exercise exr:asm-eleven {level=1}
Hãy tìm số khối của một $S(4, 5, 11)$, trước hết bằng @thm:asm-lambda-s, sau đó từ các khối của một $S(5, 6, 12)$ đi qua một điểm.
:::

::: exercise exr:asm-recursion {level=2}
Cho một thiết kế $t$-$(v, k, \lambda)$ và một tập con $s$ phần tử $S$ với $s < t$. Hãy đếm các cặp $(p, B)$ gồm một điểm $p \notin S$ và một khối $B$ chứa $S$ và $p$. Chứng minh $(k - s) \lambda_s = (v - s) \lambda_{s+1}$, rồi suy ra @thm:asm-lambda-s bằng quy nạp.
:::

::: exercise exr:asm-quadruples {level=2}
Cho $v \ge 4$. Chứng minh rằng một $S(3, 4, v)$ chỉ có thể tồn tại khi $v$ chia cho 6 dư 2 hoặc 4. Với những $v$ nào thì @ex:asm-hamming-family cho một hệ như vậy?
:::

::: exercise exr:asm-symmetric {level=2}
Một thiết kế $2$-$(v, k, \lambda)$ với $2 \le k < v$ có đúng $b = v$ khối. Chứng minh rằng hai khối khác nhau bất kỳ có chung đúng $\lambda$ điểm. Trước hết hãy chỉ ra $\lambda_1 = k$, rồi tính $M^{\mathsf T} M = M^{-1} (M M^{\mathsf T}) M$.
:::

::: exercise exr:asm-affine {level=2}
Cho $m \ge 2$ và $0 \le r \le m$. Chứng minh rằng các ánh xạ $x \mapsto Ax + a$ của $\mathbb{F}_2^m$, với $A$ khả nghịch, biến $\operatorname{RM}(r, m)$ thành chính nó. Chứng minh rằng chúng có thể biến mỗi tập ba điểm thành mỗi tập ba điểm khác. Các từ của $\operatorname{RM}(r, m)$ cho những thiết kế nào?
:::

::: exercise exr:asm-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho `blocks` là một `Finset` gồm các tập hữu hạn những điểm của một kiểu hữu hạn. Hãy dùng `Finset.sum_comm` để chứng minh rằng tổng kích thước của các khối bằng tổng theo các điểm $x$ của số khối chứa $x$.
:::

::: exercise exr:asm-one-weight {level=3}
Cho $C$ là một mã nhị phân $[n, k, d]$ với $d \ge 2$, và đặt $t = d - 1$. Giả sử $C^{\perp}$ có đúng một trọng số khác không $w_1 \le n - t$. Hãy chứng minh trực tiếp từ @thm:macw-krawtchouk rằng mỗi tập con $t$ phần tử nằm trong đúng
$$ \lambda = n - t - 2w_1 + \frac{2w_1}{2^{n-t-k}} $$ {#eq:asm-one-weight}
giá của các từ trọng số $d$. Hãy kiểm tra điều này cho mã $[7, 4, 3]$ và mã $[8, 4, 4]$.
:::

::: exercise exr:asm-forty-eight {level=3}
Mã thặng dư bậc hai mở rộng độ dài 48 là một mã $[48, 24, 12]$ tự đối ngẫu với các trọng số khác không $12, 16, \dots, 36, 48$ và có 17296 từ trọng số 12. Chứng minh rằng các từ này cho một thiết kế $5$-$(48, 12, 8)$. Hãy tính các số $\lambda_0, \dots, \lambda_4$ của nó.
:::

::: exercise exr:asm-hexads {level=3}
Không dùng @thm:asm-assmus-mattson, hãy chứng minh rằng giá của các từ trọng số 6 của $\mathcal{G}_{12}$ tạo thành một $S(5, 6, 12)$. Hãy chỉ ra rằng hai từ trọng số 6 có giá chung năm vị trí là bội của nhau, rồi đếm.
:::

::: exercise exr:asm-split {level=3}
Cho $D$ là một bộ mười hai của $\mathcal{G}_{24}$. Chứng minh rằng một bộ tám có chung 2, 4 hoặc 6 vị trí với $D$, và các tập $O \cap D$ kích thước 6 tạo thành một $S(5, 6, 12)$ trên $D$. Có bao nhiêu bộ tám mỗi loại?
:::

::: exercise exr:asm-seven-unique {level=3}
Chứng minh rằng hai hệ Steiner $S(2, 3, 7)$ bất kỳ đều đẳng cấu. Hãy bắt đầu với ba khối đi qua một điểm.
:::

::: exercise exr:asm-plane-code {level=3}
Giả sử tồn tại một mặt phẳng xạ ảnh cấp 10, và gọi $C$ là mã nhị phân độ dài 111 sinh bởi các đường thẳng của nó.

1. Cho $c \in C$. Chứng minh rằng mọi đường thẳng có chung với $\operatorname{supp}(c)$ một số chẵn điểm nếu $\operatorname{wt}(c)$ chẵn, và một số lẻ điểm nếu $\operatorname{wt}(c)$ lẻ.
2. Chứng minh rằng $C$ có khoảng cách tối thiểu 11, và các từ trọng số 11 của nó là các đường thẳng.
:::

::: exercise exr:asm-compute {level=3 compute=true}
Hãy liệt kê 759 bộ tám của $\mathcal{G}_{24}$, và kiểm tra rằng mỗi tập trong 42504 tập năm vị trí nằm trong đúng một bộ tám. Sau đó hãy tìm $t$ lớn nhất sao cho các bộ mười hai tạo thành một $t$-thiết kế.
:::

::: exercise exr:asm-paper {level=4 source=assmusmattson1969}
Cho $C$ là một mã $[24, 12, 9]_3$ tự đối ngẫu. Mọi trọng số của nó đều chia hết cho 3.

1. Chứng minh rằng giá của các từ trọng số 9, 12 và 15 tạo thành các 5-thiết kế.
2. Hãy tìm phân bố trọng số của $C$ từ đồng nhất thức MacWilliams, và chỉ ra rằng $\lambda = 6$, $576$ và $8580$ với các thiết kế này.
3. Hãy tìm định lý trong bài báo cho các thiết kế như vậy. Hãy chuyển giả thiết và chứng minh của nó sang ký hiệu của ta, và so sánh chúng với @thm:asm-assmus-mattson.
:::
