---
title: "Bài tập"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/exercises.md
source_hash: "9e1973b2"
translator: agent
reviewed_by: ""
---

::: exercise exr:ptab-partitions-five {level=1}
Liệt kê bảy phân hoạch của 5 và vẽ biểu đồ của chúng. Tìm phân hoạch liên hợp của mỗi phân hoạch. Phân hoạch nào là liên hợp của chính nó?
:::

::: exercise exr:ptab-list-three-two {level=1}
Tìm $f^{(3, 2)}$ bằng cách viết ra mọi bảng Young chuẩn có hình dạng $(3, 2)$. Cho dãy lá phiếu của mỗi bảng Young. Kiểm tra con số của bạn bằng @eq:ptab-recurrence.
:::

::: exercise exr:ptab-hooks-four-two-one {level=1}
Tính các độ dài móc của $(4, 2, 1)$ và số $f^{(4, 2, 1)}$.
:::

::: exercise exr:ptab-weight-chain {level=1}
Cho $T$ là bảng Young với các hàng $1\,1\,2\,4$, $2\,3$ và $4$. Kiểm tra rằng nó là nửa chuẩn. Tìm trọng số của nó và xích phân hoạch của @lem:ptab-strips. Mỗi dải có những ô nào?
:::

::: exercise exr:ptab-du-three-one {level=1}
Tính $DU(3, 1)$ và $UD(3, 1)$, và kiểm tra rằng hiệu của chúng là $(3, 1)$.
:::

::: exercise exr:ptab-catalan {level=2}
Dùng công thức độ dài móc, chỉ ra rằng $f^{(n, n)} = \frac{1}{n + 1} \binom{2n}{n}$, tức là số Catalan $C_n$. Sau đó cho một song ánh từ các bảng Young chuẩn có hình dạng $(n, n)$ đến các [[dyck-path|đường Dyck]] của D2 có $2n$ bước.
:::

::: exercise exr:ptab-two-rows {level=2}
Cho $\lambda = (a, b)$ và $\mu = (c, d)$ với $\mu \subseteq \lambda$, và đặt $N = a + b - c - d$. Chỉ ra rằng

$$ f^{\lambda/\mu} = \binom{N}{a - c} - \binom{N}{a - d + 1} , $$

trong đó một hệ số nhị thức $\binom{N}{k}$ với $k > N$ là $0$. Gợi ý: đọc một bảng Young chuẩn như một đường đi trong mặt phẳng bắt đầu tại $(c, d)$, và phản xạ các đường đi vi phạm điều kiện.
:::

::: exercise exr:ptab-distributive {level=2}

1. Chỉ ra rằng $\lambda \cap (\mu \cup \nu) = (\lambda \cap \mu) \cup (\lambda \cap \nu)$ với mọi phân hoạch $\lambda, \mu, \nu$. Một dàn có quy tắc này cho infimum và supremum được gọi là dàn phân phối.
2. Chỉ ra rằng $\lambda$ phủ đúng một phân hoạch khi và chỉ khi biểu đồ của nó là một hình chữ nhật có ít nhất một ô.
:::

::: exercise exr:ptab-inverse-hg {level=2}
Cho $\lambda = (3, 2)$. Tìm phân hoạch phẳng ngược ứng với bảng $m$ có các hàng $1\,0\,2$ và $0\,1$ qua song ánh của @thm:ptab-hillman-grassl. Kiểm tra đáp số bằng cách lấy đi các đường đi một lần nữa.
:::

::: exercise exr:ptab-small-walks {level=2}

1. Viết ra các hành trình đóng độ dài 4 từ $\emptyset$ đến $\emptyset$ trong dàn Young.
2. Đếm các hành trình đóng độ dài 6 theo phân hoạch mà chúng đến được sau ba bước. So sánh với @prop:ptab-closed-walks.
:::

::: exercise exr:ptab-involution-compute {level=2 compute=true}
Tính $t_n$ với mọi $n \leq 20$ theo hai cách: bằng hệ thức truy hồi của @thm:ptab-involutions, và bằng tổng các số $f^\lambda$ tính từ công thức độ dài móc. Với $n = 20$, cách thứ hai cần bao nhiêu phân hoạch $\lambda$?
:::

::: exercise exr:ptab-hook-sum {level=2}
Với một phân hoạch $\lambda$, đặt $n(\lambda) = \sum_{i \geq 1} (i - 1) \lambda_i$. Chỉ ra rằng

$$ \sum_{c \in \lambda} h(c) = n(\lambda) + n(\lambda') + \lvert \lambda \rvert . $$
:::

::: exercise exr:ptab-square-rpp {level=2}
Không dùng @thm:ptab-hillman-grassl, chỉ ra rằng hàm sinh của các phân hoạch phẳng ngược có hình dạng $(2, 2)$ là

$$ \frac{1}{(1 - q)(1 - q^2)^2(1 - q^3)} . $$

Gợi ý: viết các số dưới dạng $x$, $x + u$, $x + v$ và $x + \max(u, v) + w$.
:::

::: exercise exr:ptab-lean-conjugate {level=2}
Trong Mathlib, một biểu đồ Young là một hạng của kiểu `YoungDiagram`, một tập hữu hạn các cặp số tự nhiên với một quy tắc đóng. Biểu đồ liên hợp của `μ` là `μ.transpose`. Chứng minh trong Lean rằng biểu đồ liên hợp có cùng số ô, và liên hợp của liên hợp là chính biểu đồ đó. Sau đó chứng minh rằng phép lấy liên hợp giữ nguyên thứ tự: `μ.transpose ≤ ν.transpose` khi và chỉ khi `μ ≤ ν`. Vậy phép lấy liên hợp là một phép đối xứng của dàn Young.
:::

::: exercise exr:ptab-walks-any-end {level=3}
Với $k \geq 1$ lẻ, đặt $k!! = 1 \cdot 3 \cdots k$, và đặt $(-1)!! = 1$. Chỉ ra rằng với $n \geq 0$, hệ số của $\lambda$ trong $(U + D)^n \emptyset$ là

$$ \binom{n}{\lvert \lambda \rvert} \, (n - \lvert \lambda \rvert - 1)!! \, f^\lambda $$

nếu $n - \lvert \lambda \rvert$ chẵn và $\geq 0$, và hệ số đó là 0 trong trường hợp khác. Điều này nói gì về các hành trình?
:::

::: exercise exr:ptab-two-row-count {level=3}
Chỉ ra rằng số các bảng Young chuẩn có $n$ ô và nhiều nhất hai hàng là $\binom{n}{\lfloor n/2 \rfloor}$. Sau đó mô tả các dãy lá phiếu mà số này đếm.
:::

::: exercise exr:ptab-naruse-strip {level=4}
Cho $\lambda$ là một phân hoạch có $\ell \geq 1$ hàng, và đặt $\mu = (\lambda_2 - 1, \dots, \lambda_\ell - 1)$. Khi đó $\lambda/\mu$ gồm các ô $(i, j)$ của $\lambda$ với $(i + 1, j + 1) \notin \lambda$. Ta gọi nó là viền của $\lambda$. Chứng minh công thức Naruse cho $\lambda/\mu$ theo các bước sau. Một đường đi là một dãy các ô của $\lambda$ từ $(\ell, 1)$ đến $(1, \lambda_1)$, trong đó mỗi bước đi lên 1 hoặc sang phải 1.

1. Chỉ ra rằng các tập $\lambda \setminus D$, với $D$ chạy trên các biểu đồ kích thích của $\mu$, đúng là các tập ô của các đường đi. Nói riêng, mỗi đường đi có $N = \lambda_1 + \ell - 1$ ô.
2. Gọi một ô $p$ của một đường đi là một đáy nếu nó thỏa mãn hai điều kiện. Thứ nhất, nó là ô đầu tiên, hoặc đường đi đến nó từ bên dưới. Thứ hai, nó là ô cuối cùng, hoặc đường đi rời nó sang bên phải. Một ô là một đỉnh nếu đường đi đến nó từ bên trái và rời nó đi lên. Chỉ ra rằng với mỗi đường đi, tổng các $h(p)$ theo các đáy trừ đi tổng các $h(p)$ theo các đỉnh bằng $h(1, 1) = N$.
3. Với một đường đi $A$, đặt $F(A) = \prod_{c \in A} \frac{1}{h(c)}$, và đặt $G(\lambda) = \sum_A F(A)$, với $G(\emptyset) = 1$. Dùng phần 2 để biểu diễn $N\, G(\lambda)$ qua các số $G$ của các phân hoạch nhỏ hơn.
4. Chỉ ra rằng $\frac{1}{N!} f^{\lambda/\mu}$ thỏa mãn cùng hệ thức truy hồi, bằng cách xét ô chứa số 1.
:::
