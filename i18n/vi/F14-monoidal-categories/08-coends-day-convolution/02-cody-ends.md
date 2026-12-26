---
title: Mút và đối mút như các giới hạn
source: content/F14-monoidal-categories/08-coends-day-convolution/02-cody-ends.md
source_hash: "1c0c5f8b"
translator: agent
reviewed_by: ""
---

Ta có thể tính tích phân trên một hình hộp lần lượt theo từng biến. Mút và đối mút có một quy tắc như thế không?

## Định nghĩa và sự tồn tại

Cho $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ là một hàm tử. Theo @def:kan-coend, một nêm từ $e$ tới $T$ là một họ $w_c \colon e \to T(c, c)$ với
$$ T(c, f) \circ w_c = T(f, c') \circ w_{c'} \colon e \to T(c, c') \qquad \text{với mỗi } f \colon c \to c' . $$ {#eq:cody-wedge}
Mút $\int_c T(c, c)$ là nêm phổ dụng: mỗi nêm phân tích qua nó theo đúng một cách (@fig:cody-wedge). [[coend|Đối mút]] $\int^c T(c, c)$ là đối nêm phổ dụng. Một đối mút của $T$ là một mút của $T^{\mathrm{op}}$ với giá trị trong $\mathcal{E}^{\mathrm{op}}$, nên mỗi khẳng định về mút có một khẳng định đối ngẫu về đối mút.

::: figure fig:cody-wedge {fig=f14-cody-wedge width=0.8}
Nêm phổ dụng của một hàm tử $T$. Hình vuông bên trong là điều kiện @eq:cody-wedge cho mút. Với một nêm thứ hai $v$, có đúng một mũi tên nét đứt $u$ làm cho các tam giác giao hoán với mọi vật $c$.
:::

::: proposition prop:cody-existence (Mút là bộ cân bằng)
Cho $\mathcal{C}$ là một phạm trù nhỏ, và cho $\mathcal{E}$ là một phạm trù có các tích và các bộ cân bằng. Khi đó mỗi $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ có một mút, là bộ cân bằng của hai cấu xạ
$$ \prod_{c} T(c, c) \rightrightarrows \prod_{f \colon c \to c'} T(c, c') . $$ {#eq:cody-equalizer}
Một hàm tử bảo toàn các tích và các bộ cân bằng thì bảo toàn các mút. Một cách đối ngẫu, các đối mút tồn tại nếu $\mathcal{E}$ có các đối tích và các bộ đối cân bằng, và một hàm tử bảo toàn các đối giới hạn thì bảo toàn các đối mút.
:::

::: proof
Tại $f$, hai cấu xạ có các thành phần $T(c, f) \circ \operatorname{pr}_c$ và $T(f, c') \circ \operatorname{pr}_{c'}$. Một họ $(w_c)$ từ $e$ cân bằng chúng khi và chỉ khi @eq:cody-wedge đúng. Vậy một nêm phổ dụng cũng chính là một bộ cân bằng (@def:lim-equalizer), và một hàm tử bảo toàn các tích và bộ cân bằng thì bảo toàn nêm phổ dụng.
:::

Với các tập hợp, một liên hợp trái như $S \times -$ bảo toàn các đối giới hạn (@prop:adj-exponential, @thm:adj-preserves-limits). Vậy
$$ S \times \int^c T(c, c) \cong \int^c S \times T(c, c) . $$ {#eq:cody-product-rule}

## Cấu xạ đi tới một mút và đi ra từ một đối mút

::: proposition prop:cody-hom (Hom và mút)
Cho $\mathcal{E}$ là một phạm trù nhỏ địa phương, cho $T \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{E}$ là một hàm tử và $X$ là một vật của $\mathcal{E}$. Nếu mút hoặc đối mút của $T$ tồn tại, thì tương ứng
$$ \mathcal{E} \Bigl( X, \int_c T(c, c) \Bigr) \cong \int_c \mathcal{E}(X, T(c, c)) , \qquad \mathcal{E} \Bigl( \int^c T(c, c), X \Bigr) \cong \int_c \mathcal{E}(T(c, c), X) , $$ {#eq:cody-hom}
và cả hai song ánh đều tự nhiên theo $X$.
:::

::: proof
Mút của $(c', c) \mapsto \mathcal{E}(X, T(c', c))$ trong $\mathsf{Set}$ là tập các họ $(w_c)$ thỏa @eq:cody-wedge, nên nó là tập các nêm từ $X$ tới $T$. Theo tính chất phổ dụng, $u \mapsto (w_c \circ u)_c$ là một song ánh từ $\mathcal{E}(X, \int_c T(c, c))$ tới tập này. Vậy các họ tạo thành một tập hợp cả khi $\mathcal{C}$ lớn. Song ánh này là tự nhiên theo $X$. Khẳng định thứ hai là khẳng định thứ nhất áp dụng cho $\mathcal{E}^{\mathrm{op}}$. Hàm tử trong mút của nó là $(c', c) \mapsto \mathcal{E}(T(c, c'), X)$.
:::

## Tham số và định lý Fubini

::: theorem thm:cody-fubini (Tham số và Fubini)
1. Cho $T \colon \mathcal{A}^{\mathrm{op}} \times \mathcal{A} \times \mathcal{D} \to \mathcal{E}$ là một hàm tử, và giả sử mọi mút $S(d) = \int_a T(a, a, d)$ tồn tại, với các nêm $w^d$. Khi đó có đúng một cách làm cho $S$ thành một hàm tử $\mathcal{D} \to \mathcal{E}$ sao cho mỗi $w_a^d \colon S(d) \to T(a, a, d)$ là tự nhiên theo $d$.
2. Cho $T \colon \mathcal{A}^{\mathrm{op}} \times \mathcal{A} \times \mathcal{B}^{\mathrm{op}} \times \mathcal{B} \to \mathcal{E}$ là một hàm tử, và giả sử $S(b', b) = \int_a T(a, a, b', b)$ tồn tại với mọi $b'$ và $b$. Khi đó
$$ \int_{(a, b)} T(a, a, b, b) \cong \int_b \int_a T(a, a, b, b) . $$ {#eq:cody-fubini}
Ở đây mút ở vế trái được lấy trên $\mathcal{A} \times \mathcal{B}$. Một vế tồn tại khi và chỉ khi vế kia tồn tại.
3. Nếu $\int_b T(a', a, b, b)$ cũng tồn tại với mọi $a'$ và $a$, thì
$$ \int_a \int_b T(a, a, b, b) \cong \int_b \int_a T(a, a, b, b) , $$ {#eq:cody-interchange}
và một lần nữa, một vế tồn tại khi và chỉ khi vế kia tồn tại.

Các khẳng định đối ngẫu đúng cho các đối mút.
:::

::: proof
*Phần 1.* Xét $k \colon d \to d'$. Họ $T(a, a, k) \circ w_a^d$ là một nêm từ $S(d)$ tới $T(-, -, d')$, vì $T(a, f, d') \circ T(a, a, k) = T(a, a', k) \circ T(a, f, d)$ và điều tương tự đúng cho biến thứ nhất. Vậy có đúng một $S(k)$ với
$$ w_a^{d'} \circ S(k) = T(a, a, k) \circ w_a^d \qquad \text{với mọi } a . $$ {#eq:cody-parameter}
Đây chính là tính tự nhiên của $w_a$. Cấu xạ đồng nhất của $S(d)$ thỏa mãn đẳng thức cho $k = 1_d$, và $S(k') \circ S(k)$ thỏa mãn đẳng thức cho $k' \circ k$. Vậy tính duy nhất cho thấy $S$ là một hàm tử.

*Phần 2.* Theo phần 1, $S$ là một hàm tử trên $\mathcal{B}^{\mathrm{op}} \times \mathcal{B}$. Gọi $w_a^{b', b} \colon S(b', b) \to T(a, a, b', b)$ là các nêm của nó. Ta chứng minh rằng với mỗi vật $e$, quy tắc
$$ v_{a, b} = w_a^{b, b} \circ u_b $$ {#eq:cody-fubini-rule}
là một song ánh từ các nêm $u_b \colon e \to S(b, b)$ trên $\mathcal{B}$ tới các nêm $v_{a, b} \colon e \to T(a, a, b, b)$ trên $\mathcal{A} \times \mathcal{B}$. Quy tắc này giao hoán với phép hợp thành với một cấu xạ $e' \to e$, nên nó gửi các nêm phổ dụng tới các nêm phổ dụng.

Cho $v$ là một nêm trên $\mathcal{A} \times \mathcal{B}$. Với một $b$ cố định, các cấu xạ $(f, 1_b)$ cho thấy $(v_{a, b})_a$ là một nêm trên $\mathcal{A}$. Vậy có đúng một $u_b$ thỏa @eq:cody-fubini-rule. Ta chứng minh rằng $u$ là một nêm trên $\mathcal{B}$. Với $g \colon b \to b'$ ta có, theo @eq:cody-parameter,
$$ w_a^{b, b'} \circ S(b, g) \circ u_b = T(a, a, b, g) \circ w_a^{b, b} \circ u_b = T(a, a, b, g) \circ v_{a, b} , $$
và cũng như vậy $w_a^{b, b'} \circ S(g, b') \circ u_{b'} = T(a, a, g, b') \circ v_{a, b'}$. Vế phải của hai đẳng thức này bằng nhau, theo điều kiện nêm của $v$ cho $(1_a, g)$. Một cấu xạ đi tới mút $S(b, b')$ được xác định bởi các hợp thành của nó với mọi $w_a^{b, b'}$. Vậy $S(b, g) \circ u_b = S(g, b') \circ u_{b'}$.

Ngược lại, cho $u$ là một nêm trên $\mathcal{B}$ và định nghĩa $v$ bằng @eq:cody-fubini-rule. Cùng phép tính đó, đọc từ phải sang trái, cho điều kiện nêm của $v$ với $(1_a, g)$. Điều kiện với $(f, 1_b)$ đúng vì $w^{b, b}$ là một nêm. Với $f \colon a \to a'$ và $g \colon b \to b'$ ta kết hợp hai điều kiện:
$$ \begin{aligned} T(a, f, b, g) \circ v_{a, b} &= T(a, f, b, b') \circ T(a, a, b, g) \circ v_{a, b} = T(a, f, b, b') \circ T(a, a, g, b') \circ v_{a, b'} \\ &= T(a, a', g, b') \circ T(a, f, b', b') \circ v_{a, b'} = T(a, a', g, b') \circ T(f, a', b', b') \circ v_{a', b'} . \end{aligned} $$
Số hạng cuối là $T(f, a', g, b') \circ v_{a', b'}$. Vậy $v$ là một nêm trên $\mathcal{A} \times \mathcal{B}$.

*Phần 3.* Cả hai vế đều là $\int_{(a, b)} T(a, a, b, b)$, theo phần 2 áp dụng cho $T$ và cho $T$ sau khi đổi chỗ các biến.
:::

Ở đây, $\mathcal{A}$ và $\mathcal{B}$ có thể là các phạm trù lớn.

::: check chk:cody-ends
1. Cho $\mathcal{C}$ chỉ có các cấu xạ đồng nhất. Khi đó $\int_c T(c, c)$ và $\int^c T(c, c)$ là gì?
2. Viết @eq:cody-equalizer cho $\mathcal{C} = \mathsf{B}G$ và $\mathcal{E} = \mathsf{Set}$, và mô tả mút dưới dạng một tập hợp.
3. Trong phần 2 của @thm:cody-fubini, chỗ nào trong chứng minh dùng việc $S(b, b')$ là một mút cả khi $b \neq b'$?
:::
